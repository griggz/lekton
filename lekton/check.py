"""Deciding what a claim is by its structure, not its label.

`check` is the authority. A class name or a `kind` key is a label, and a
label can be wrong. `check` looks at what the claim actually carries.

The label is kept all the same, on the record as `filed_as`. A claim
filed as a kind its structure does not yet show is presumed to be that
kind: it is held as one, and the report says it has not been shown.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from typing import Any

from pydantic import ValidationError

from .registry import kinds as all_kinds
from .thought import Link, Record, Ref, Thought

Claim = Thought | Mapping[str, Any]


@dataclass(frozen=True)
class Report:
    """What `check` found.

    missing      fields or parts the claim lacks; without them it is not this kind
    owed         required edges not yet in place; it is this kind, but incomplete
    unverified   edges that exist but point at claims that could not be looked up
    revised      linked claims that have a newer version than the one pinned
    detail       the reason behind each `missing` entry
    filed        whoever recorded it called it this kind, or one that specializes it
    """

    kind: str
    missing: tuple[str, ...] = ()
    owed: tuple[str, ...] = ()
    unverified: tuple[str, ...] = ()
    revised: tuple[str, ...] = ()
    detail: Mapping[str, str] = field(default_factory=dict)
    filed: bool = False

    @property
    def fits(self) -> bool:
        """Does the claim's structure show it is this kind?"""
        return not self.missing

    @property
    def presumed(self) -> bool:
        """Was it filed as this kind without the structure to show it?

        A presumed claim is held as its kind and is not yet shown to be one.
        Anything that lists claims of a kind should say which are which.
        """
        return self.filed and not self.fits

    @property
    def complete(self) -> bool:
        """Is it this kind with every required edge in place and looked up?"""
        return self.fits and not self.owed and not self.unverified


def _data(claim: Claim) -> dict[str, Any]:
    data = claim.model_dump() if isinstance(claim, Thought) else dict(claim)
    # A `kind` key is how plain data says what it was filed as. It decides
    # nothing, so it comes off the claim; it is kept on the record unless
    # the record already says.
    label = data.pop("kind", None)
    record = data.get("record")
    if isinstance(record, Record):
        record = record.model_dump()
    if isinstance(record, Mapping):
        given = label if isinstance(label, str) and label else None
        data["record"] = {**record, "filed_as": record.get("filed_as") or given}
    return data


def _filed_as(data: Mapping[str, Any]) -> str | None:
    record = data.get("record")
    return record.get("filed_as") if isinstance(record, Mapping) else None


def _index(known: Iterable[Thought] | Mapping[str, Thought]) -> dict[str, Thought]:
    if isinstance(known, Mapping):
        return dict(known)
    return {claim.id: claim for claim in known}


def _links(data: Mapping[str, Any]) -> list[Link]:
    links = []
    for raw in data.get("links") or []:
        try:
            links.append(raw if isinstance(raw, Link) else Link.model_validate(raw))
        except ValidationError:
            continue
    return links


def _empty(value: Any) -> bool:
    return value is None or value == "" or value == [] or value == {}


def check(
    claim: Claim,
    kind: type[Thought] | None = None,
    *,
    known: Iterable[Thought] | Mapping[str, Thought] = (),
) -> Report:
    """Check a claim against a kind. Never raises on a claim that falls short.

    `kind` defaults to the claim's own class, or the thought for plain data.
    `known` is the set of claims that edges can be looked up in.
    """
    if kind is None:
        kind = type(claim) if isinstance(claim, Thought) else Thought
    data = _data(claim)
    index = _index(known)
    missing: list[str] = []
    detail: dict[str, str] = {}

    def lacks(name: str, why: str) -> None:
        if name not in missing:
            missing.append(name)
            detail[name] = why

    # Fields. Pydantic is the judge of shape.
    try:
        kind.model_validate(data)
    except ValidationError as error:
        for problem in error.errors():
            name = str(problem["loc"][0]) if problem["loc"] else "claim"
            lacks(name, problem["msg"])
    # Required means present and not empty, whether or not the class says so.
    for name, info in kind.model_fields.items():
        if info.is_required() and _empty(data.get(name)):
            lacks(name, "required and empty")

    links = _links(data)
    unverified: list[str] = []
    revised: list[str] = []

    def targets(verb: str) -> tuple[list[Thought], int]:
        """The claims a verb points at that could be looked up, and how many could not."""
        found, lost = [], 0
        for link in links:
            if link.verb != verb:
                continue
            target = index.get(link.to.id)
            if target is None:
                lost += 1
                continue
            found.append(target)
            if target.record.version > link.to.version:
                revised.append(
                    f"{verb}: {target.id} pinned at v{link.to.version}, now v{target.record.version}"
                )
        return found, lost

    def filled(verb: str, wanted: type[Thought], least: int = 1) -> tuple[bool | None, int]:
        """Are there `least` edges with this verb to claims that fit?

        None when it cannot be told: too few were found, but enough could
        not be looked up to make the difference. Also returns how many fit.
        """
        found, lost = targets(verb)
        fitting = sum(1 for t in found if check(t, wanted, known=index).fits)
        if fitting >= least:
            return True, fitting
        return (None if fitting + lost >= least else False), fitting

    # Parts. A composite missing a role is not that composite. Parts and
    # required edges are the same check; they differ in what a gap means.
    for verb, role in kind.composition().items():
        label = f"{verb}: {role.kind.kind_name()}"
        state, fitting = filled(verb, role.kind, role.min)
        if state is None:
            unverified.append(label)
        elif not state:
            why = "no part of this kind" if role.min == 1 else f"needs {role.min}, has {fitting}"
            lacks(label, why)

    # Required edges. Owed, not disqualifying.
    owed: list[str] = []
    for verb, wanted in kind.requirements().items():
        label = f"{verb}: {wanted.kind_name()}"
        state, _ = filled(verb, wanted)
        if state is None:
            unverified.append(label)
        elif not state:
            owed.append(label)

    # Filed as a bet is filed as whatever a bet specializes too.
    label = _filed_as(data)
    filed = label == kind.kind_name()
    if label and not filed:
        named = all_kinds().get(label)
        filed = named is not None and issubclass(named, kind)

    return Report(
        kind=kind.kind_name(),
        missing=tuple(missing),
        owed=tuple(owed),
        unverified=tuple(unverified),
        revised=tuple(dict.fromkeys(revised)),
        detail=detail,
        filed=filed,
    )


def qualifies(
    claim: Claim,
    *,
    kinds: Iterable[type[Thought]] | None = None,
    known: Iterable[Thought] | Mapping[str, Thought] = (),
) -> list[type[Thought]]:
    """The most specific kinds a claim's structure fits.

    Empty if it is not even a thought. Kinds that cannot be told from
    their parent by structure (see `Thought.is_distinct`) are skipped.
    """
    pool = list(kinds) if kinds is not None else list(all_kinds().values())
    index = _index(known)
    fitting = [k for k in pool if k.is_distinct() and check(claim, k, known=index).fits]
    return [k for k in fitting if not any(o is not k and issubclass(o, k) for o in fitting)]


def read(
    data: Claim,
    *,
    kinds: Iterable[type[Thought]] | None = None,
    known: Iterable[Thought] | Mapping[str, Thought] = (),
) -> Thought:
    """Build a claim as the kind it was filed as, or as the most specific
    known kind its structure fits when that goes further.

    A claim filed as a kind its structure does not show comes back as that
    kind, presumed: run `check` on it to see what it still lacks. If it
    lacks the fields the kind adds it cannot be held as one, and comes back
    as what its structure fits with the label still on its record.

    A claim whose structure fits several unrelated kinds comes back as the
    one it was filed as. If nobody filed it, structure cannot choose, and
    it comes back as what those kinds share.

    A kind this process has never seen comes back as its nearest known
    ancestor with its extra fields intact. Raises if the data is not a thought.
    """
    payload = _data(data)
    label = _filed_as(payload)
    pool = list(kinds) if kinds is not None else list(all_kinds().values())
    best = qualifies(payload, kinds=pool, known=known)

    def build(kind: type[Thought]) -> Thought:
        claim = kind.model_validate(payload)
        # Building a kind files it as that kind, and reading is not filing.
        # A claim nobody labelled leaves here with no label.
        if claim.record.filed_as != label:
            claim.record = claim.record.model_copy(update={"filed_as": label})
        return claim

    # A later kind with the same name wins, as it does in the registry.
    filed = next((k for k in reversed(pool) if k.kind_name() == label), None)
    if filed is not None:
        backed = [k for k in best if issubclass(k, filed)]
        if backed:
            # Two kinds can share a verb, and then one claim has both
            # shapes: a decision that resolves its question looks like an
            # answer too. The label says which line it was filed on, and
            # structure still says how far down that line it goes.
            best = backed
        else:
            try:
                return build(filed)
            except ValidationError:
                pass  # it lacks the fields this kind adds; the label stays on the record
    if not best:
        return build(Thought)  # raises, saying why
    if len(best) == 1:
        return build(best[0])
    # It fits unrelated kinds at once. Fall back to what they share.
    for shared in best[0].__mro__:
        if issubclass(shared, Thought) and all(issubclass(k, shared) for k in best):
            return build(shared)
    return build(Thought)


def resolved_by(question: Thought, known: Iterable[Thought]) -> list[Thought]:
    """The claims that resolve a question and still stand.

    A claim stands until another claim supersedes it.
    """
    pool = list(known)
    superseded = {ref.id for claim in pool for ref in claim.linked("supersedes")}
    return [
        claim
        for claim in pool
        if claim.id not in superseded
        and any(ref.id == question.id for ref in claim.linked("resolves"))
    ]


def status(question: Thought, known: Iterable[Thought]) -> str:
    """`open` or `answered`. Worked out from edges every time; never stored."""
    return "answered" if resolved_by(question, known) else "open"


__all__ = ["Claim", "Ref", "Report", "check", "qualifies", "read", "resolved_by", "status"]
