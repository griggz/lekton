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
from .source import Source, SourceRef
from .thought import Link, Record, Ref, Thought
from .vocabulary import readings

Claim = Thought | Mapping[str, Any]


@dataclass(frozen=True)
class Report:
    """What `check` found.

    missing      fields or parts the claim lacks; without them it is not this kind
    owed         required edges not yet in place; it is this kind, but incomplete
    unverified   edges that exist but point at claims that could not be looked up
    revised      linked claims that have a newer version than the one pinned,
                 and sources whose content has changed since it was read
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


def _pointers(data: Mapping[str, Any]) -> list[tuple[str, SourceRef]]:
    """Every pointer to a source the claim carries, with the field it sits in.

    A source named in plain text is skipped: text has no identity to look up.
    """
    record = data.get("record")
    origin = record.get("captured_from") if isinstance(record, Mapping) else None
    raw = [("captured_from", origin)]
    raw += [("sourced_from", item) for item in data.get("sourced_from") or []]
    found = []
    for name, value in raw:
        if isinstance(value, Mapping):
            try:
                value = SourceRef.model_validate(value)
            except ValidationError:
                continue
        if isinstance(value, SourceRef):
            found.append((name, value))
    return found


def _names(pointer: Any, source: Source) -> bool:
    return (
        isinstance(pointer, SourceRef)
        and pointer.system == source.system
        and pointer.key == source.key
    )


def check(
    claim: Claim,
    kind: type[Thought] | None = None,
    *,
    known: Iterable[Thought] | Mapping[str, Thought] = (),
    sources: Iterable[Source] = (),
) -> Report:
    """Check a claim against a kind. Never raises on a claim that falls short.

    `kind` defaults to the claim's own class, or the thought for plain data.
    `known` is the set of claims that edges can be looked up in.
    `sources` is the set of sources that pointers can be looked up in.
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

    # Sources. A pointer pinned to content the source no longer has is
    # reported the way a pinned claim is. It does not say the claim is
    # wrong: the part it read may be untouched. A pointer with no pin, or
    # a source with no hash, says nothing either way.
    held = {(source.system, source.key): source for source in sources}
    for name, pointer in _pointers(data):
        source = held.get((pointer.system, pointer.key))
        if source is None or not pointer.content_hash or not source.content_hash:
            continue
        if source.content_hash != pointer.content_hash:
            revised.append(
                f"{name}: {pointer.system} {pointer.key} "
                f"read at {pointer.content_hash}, now {source.content_hash}"
            )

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


def pointing_at(
    claim: Thought,
    known: Iterable[Thought] | Mapping[str, Thought],
    *,
    standing: bool = True,
) -> dict[str, list[Thought]]:
    """The claims in `known` that carry an edge to this one, by verb.

    This is the other end of every edge: who backs a claim, who disputes
    it, what stands on it, what replaced it. It is worked out from their
    edges every time and never stored on the claim.

    What points at a claim says where it stands, not what it is. A claim's
    kind comes from what its own author gave it, so nothing another person
    attaches can change it.

    By default only claims that still stand are counted: an objection that
    was itself superseded no longer points at anything. A `supersedes`
    edge is the exception. Replacing the replacement does not bring the
    first claim back. Pass `standing=False` for the whole record.

    A narrower verb is also read as the broader one it is a form of: a
    claim that `resolves` a question is listed under `responds_to` as well.
    The same goes for a narrower verb a template declared, so a claim
    retired by a narrower form of `supersedes` no longer stands.
    """
    pool = list(_index(known).values())
    superseded = {
        link.to.id for other in pool for link in other.links if "supersedes" in readings(link.verb)
    }
    found: dict[str, list[Thought]] = {}
    for other in pool:
        if other.id == claim.id:
            continue
        for link in other.links:
            if link.to.id != claim.id:
                continue
            names = readings(link.verb)
            if standing and other.id in superseded and "supersedes" not in names:
                continue
            for name in names:
                carriers = found.setdefault(name, [])
                if all(seen.id != other.id for seen in carriers):
                    carriers.append(other)
    return found


def stands(claim: Thought, known: Iterable[Thought] | Mapping[str, Thought]) -> bool:
    """Does the claim still stand? It does until another claim supersedes it.

    A disputed claim still stands. Disputing marks a disagreement;
    superseding retires the claim.
    """
    return not pointing_at(claim, known).get("supersedes")


@dataclass(frozen=True)
class Reading:
    """One claim read in full, given the kinds declared and the claims known.

    kinds        every kind it is, most specific first; more than one when it has more than one shape
    filed_as     the kind whoever recorded it called it, if anyone did
    presumed     it was filed as a kind its structure does not show, or one not declared here
    pointed_at   the claims that carry an edge to it, by verb: what it is to each of them
    stands       false once another claim supersedes it
    """

    kinds: tuple[str, ...]
    filed_as: str | None = None
    presumed: bool = False
    pointed_at: Mapping[str, list[Thought]] = field(default_factory=dict)
    stands: bool = True


def reading(
    claim: Thought,
    *,
    kinds: Iterable[type[Thought]] | None = None,
    known: Iterable[Thought] | Mapping[str, Thought] = (),
) -> Reading:
    """Everything that can be said about one claim, in one place.

    A claim can be more than one thing. Its own structure may fit two
    kinds at once, and it is something different to each claim that
    points at it: a reason to one, a rejected alternative to another.
    None of that is stored. It is read from the claim, the kinds this
    reader has declared, and the claims this reader can see, so two
    readers may read the same claim differently and both be right.
    """
    pool = list(kinds) if kinds is not None else list(all_kinds().values())
    index = _index(known)
    fits = qualifies(claim, kinds=pool, known=index)
    label = claim.record.filed_as
    filed = next((k for k in reversed(pool) if k.kind_name() == label), None)

    # Held on the label alone when the kind is not declared here.
    presumed = label is not None
    if filed is not None:
        report = check(claim, filed, known=index)
        presumed = report.presumed
        # A kind that adds nothing required is never guessed from structure.
        # Filed as one and fitting it, the claim is one.
        if report.fits and not any(issubclass(k, filed) for k in fits):
            fits = [k for k in fits if not issubclass(filed, k)] + [filed]

    attached = pointing_at(claim, index)
    return Reading(
        kinds=tuple(k.kind_name() for k in fits),
        filed_as=label,
        presumed=presumed,
        pointed_at=attached,
        stands=not attached.get("supersedes"),
    )


def drawn_from(
    source: Source, known: Iterable[Thought] | Mapping[str, Thought]
) -> dict[str, list[Thought]]:
    """The claims in `known` that point at this source, by how.

    `captured_from` holds the claims made out of it: everything said in
    one meeting. `sourced_from` holds the claims that cite it as evidence.
    Both keys are always there.

    Every claim is listed, standing or not. This is the record of what
    came out of the material, not a tally of what still holds. A claim
    that names its source in plain text is not found, because text has no
    identity to match.
    """
    found: dict[str, list[Thought]] = {"captured_from": [], "sourced_from": []}
    for claim in _index(known).values():
        if _names(claim.record.captured_from, source):
            found["captured_from"].append(claim)
        if any(_names(pointer, source) for pointer in claim.sourced_from):
            found["sourced_from"].append(claim)
    return found


def resolved_by(
    question: Thought, known: Iterable[Thought] | Mapping[str, Thought]
) -> list[Thought]:
    """The claims that resolve a question and still stand."""
    return pointing_at(question, known).get("resolves", [])


def status(question: Thought, known: Iterable[Thought] | Mapping[str, Thought]) -> str:
    """`open` or `answered`. Worked out from edges every time; never stored."""
    return "answered" if resolved_by(question, known) else "open"


__all__ = [
    "Claim",
    "Reading",
    "Ref",
    "Report",
    "check",
    "drawn_from",
    "pointing_at",
    "qualifies",
    "read",
    "reading",
    "resolved_by",
    "stands",
    "status",
]
