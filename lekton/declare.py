"""Kinds as data.

`declare` writes a kind out in the template format. `load_template` reads
the format back and builds everything in it at runtime, with no code
written. This is what lets a kind be shared between graphs.

The format, on a question and a decision:

    question:
      specializes: thought
      adds:
        settled_by: text
        owner: text?

    decision:
      specializes: thought
      parts:
        passed_over: thought
      requires:
        because: thought
        resolves: question

`parts` and `requires` both map a verb to a kind. A part is constitutive:
without one the claim is not this kind. A required edge is owed. A part
that takes more than one claim says so:

    pattern:
      specializes: thought
      parts:
        seen_in: {kind: thought, min: 2}

Two top-level keys are sections and not kinds. `sources` declares kinds
of source, which have a parent and fields and nothing else. `verbs`
declares narrower forms of the core verbs:

    sources:
      voice_memo:
        specializes: source
        adds:
          seconds: integer

    verbs:
      corrects:
        narrower_than: supersedes
        means: This claim replaces that one, which was wrong when it was said.

Types: text, integer, number, boolean, date, datetime, a list `[text]`,
or a choice `open|won|lost`. A trailing `?` marks a field optional, on
the type for plain values (`text?`) and on the name for lists (`tags?:`).
A required text or list field must not be empty.

A `namespace` line puts every kind in the template under one name, so two
templates can each have a `risk` in one process:

    namespace: acme
    risk:
      specializes: thought

This declares `acme.risk`. The full name is the kind's name everywhere
else: in the registry, on a claim's label, and in what `declare` writes.
The line covers kinds of claim. A kind of source or a verb in the same
template keeps the name it is written with.
"""

from __future__ import annotations

import re
import types
from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Any, Literal, Union, get_args, get_origin

import yaml
from pydantic import BaseModel, Field, create_model

from .registry import kinds as all_kinds
from .relations import Composition, Requirement, Role
from .source import Source, source_kinds
from .thought import Thought
from .vocabulary import _DECLARED, Verb, declared_verbs, verbs

_NAMES: dict[type, str] = {
    str: "text",
    int: "integer",
    float: "number",
    bool: "boolean",
    date: "date",
    datetime: "datetime",
}
_TYPES: dict[str, type] = {name: py for py, name in _NAMES.items()}

# Top-level keys that hold something other than a kind of claim.
_SECTIONS = ("verbs", "sources")


# --- writing a kind out -----------------------------------------------------


def _spell(annotation: Any) -> tuple[Any, bool]:
    """An annotation in the template's words, and whether it allows None."""
    origin = get_origin(annotation)
    if origin in (Union, types.UnionType):
        inner = [a for a in get_args(annotation) if a is not type(None)]
        optional = len(inner) < len(get_args(annotation))
        spelled = _spell(inner[0])[0] if len(inner) == 1 else "any"
        return spelled, optional
    if origin is Literal:
        return "|".join(str(a) for a in get_args(annotation)), False
    if origin in (list, tuple, set):
        (inner,) = get_args(annotation) or (Any,)
        return [_spell(inner)[0]], False
    if isinstance(annotation, type) and issubclass(annotation, BaseModel):
        return _fields(annotation.model_fields), False
    return _NAMES.get(annotation, "any"), False


def _fields(model_fields: Mapping[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for name, info in model_fields.items():
        spelled, nullable = _spell(info.annotation)
        # Optional means it may be absent: it allows None, or it is a list
        # that may be empty. A plain value with a default is always present.
        optional = nullable or (isinstance(spelled, list) and not info.is_required())
        if not optional:
            out[name] = spelled
        elif isinstance(spelled, str):
            out[name] = f"{spelled}?"
        else:
            out[f"{name}?"] = spelled
    return out


def _source_parent(kind: type[Source]) -> type[Source] | None:
    return next((b for b in kind.__mro__[1:] if isinstance(b, type) and issubclass(b, Source)), None)


def _declare_source(kind: type[Source]) -> dict[str, Any]:
    parent = _source_parent(kind)
    if parent is None:
        return {kind.kind_name(): _fields(kind.model_fields)}
    body: dict[str, Any] = {"specializes": parent.kind_name()}
    adds = _fields({n: f for n, f in kind.model_fields.items() if n not in parent.model_fields})
    if adds:
        body["adds"] = adds
    return {kind.kind_name(): body}


def _declare_verb(verb: Verb) -> dict[str, Any]:
    said = {"narrower_than": verb.narrower_than, "means": verb.means, "test": verb.test}
    return {verb.name: {key: value for key, value in said.items() if value}}


def declare(kind: type[Thought] | type[Source] | Verb) -> dict[str, Any]:
    """A kind of claim, a kind of source, or a verb in the template format, as plain data.

    A kind of source belongs under `sources` in a template and a verb under
    `verbs`. `to_yaml` puts them there.
    """
    if isinstance(kind, Verb):
        return _declare_verb(kind)
    if issubclass(kind, Source):
        return _declare_source(kind)
    parent = kind.parent()
    if parent is None:
        return {kind.kind_name(): _fields(kind.model_fields)}

    body: dict[str, Any] = {"specializes": parent.kind_name()}
    adds = _fields(kind.adds())
    if adds:
        body["adds"] = adds
    own_parts = {
        verb: (
            role.kind.kind_name()
            if role.min == 1
            else {"kind": role.kind.kind_name(), "min": role.min}
        )
        for value in vars(kind).values()
        if isinstance(value, Composition)
        for verb, role in value.roles.items()
    }
    if own_parts:
        body["parts"] = own_parts
    own_requirements = {
        verb: target.kind_name()
        for value in vars(kind).values()
        if isinstance(value, Requirement)
        for verb, target in value.edges.items()
    }
    if own_requirements:
        body["requires"] = own_requirements
    return {kind.kind_name(): body}


class _TemplateDumper(yaml.SafeDumper):
    """Groups on their own lines, a list of plain types inline: `[text]`."""

    def represent_list(self, data: Any) -> yaml.Node:
        inline = all(isinstance(item, str) for item in data)
        return self.represent_sequence("tag:yaml.org,2002:seq", data, flow_style=inline)


_TemplateDumper.add_representer(list, _TemplateDumper.represent_list)


def closure(*kinds: type[Thought]) -> list[type[Thought]]:
    """The kinds given plus every kind they depend on, in an order that loads.

    Each kind comes after the kinds it depends on. The thought is left out
    as a dependency: it is built in, and a template never declares it. Asked
    for by name, it is included, so `to_yaml(Thought)` prints it for reference.
    """
    ordered: list[type[Thought]] = []

    def visit(kind: type[Thought], *, asked: bool) -> None:
        if kind in ordered or (kind is Thought and not asked):
            return
        for needed in kind.depends_on():
            visit(needed, asked=False)
        ordered.append(kind)

    for kind in kinds:
        visit(kind, asked=True)
    return ordered


def to_yaml(*kinds: type[Thought] | type[Source] | Verb, closed: bool = True) -> str:
    """One or more kinds of claim, kinds of source, or verbs as a YAML template.

    With `closed` (the default) the template also declares everything the
    given ones depend on, so it stands on its own: a decision brings the
    question it resolves, a kind brings the narrower verbs it uses, and a
    kind of source brings its parent. Pass `closed=False` to write only
    what is named.
    """
    chosen_verbs = [k for k in kinds if isinstance(k, Verb)]
    sources = [k for k in kinds if isinstance(k, type) and issubclass(k, Source)]
    claims = [k for k in kinds if isinstance(k, type) and issubclass(k, Thought)]
    if closed:
        claims = closure(*claims)
        # A parent goes before its child. The plain source is built in.
        sources = [
            step
            for kind in sources
            for step in reversed(kind.__mro__)
            if step is kind or (issubclass(step, Source) and step is not Source)
        ]
        ours = declared_verbs()
        used = [verb for kind in claims for verb in (*kind.composition(), *kind.requirements())]
        chosen_verbs += [ours[verb] for verb in used if verb in ours]

    merged: dict[str, Any] = {}
    for section, members in (("verbs", chosen_verbs), ("sources", sources)):
        if members:
            merged[section] = {name: body for m in members for name, body in declare(m).items()}
    for kind in claims:
        if kind.kind_name() in _SECTIONS:
            raise ValueError(f"{kind.kind_name()}: a template keeps this name for a section; rename the kind")
        merged.update(declare(kind))
    return yaml.dump(merged, Dumper=_TemplateDumper, sort_keys=False, default_flow_style=False)


# --- reading a kind in ------------------------------------------------------


def _class_name(kind_name: str) -> str:
    return "".join(part.capitalize() for part in re.split(r"[_.]", kind_name))


def _full_names(template: Mapping[str, Any]) -> Mapping[str, Any]:
    """The template with its `namespace` line applied to the names in it.

    A name this template declares is its own. Any other is left as written,
    so what a template means never depends on what else is loaded.
    """
    # A mapping under `namespace` is a kind that happens to be called that.
    if "namespace" not in template or isinstance(template["namespace"], Mapping):
        return template
    space = template["namespace"]
    if not isinstance(space, str) or not re.fullmatch(r"[\w-]+(\.[\w-]+)*", space):
        raise ValueError(f"a namespace is written `namespace: acme` or `namespace: acme.sales`, not {space!r}")
    bodies = {name: body for name, body in template.items() if name != "namespace"}

    def full(name: Any) -> Any:
        # A dot means the name is already written in full.
        return f"{space}.{name}" if isinstance(name, str) and name in bodies and "." not in name else name

    def target(spec: Any) -> Any:
        if isinstance(spec, Mapping) and "kind" in spec:
            return {**spec, "kind": full(spec["kind"])}
        return full(spec)

    out: dict[str, Any] = {}
    for name, body in bodies.items():
        if isinstance(body, Mapping):
            body = dict(body)
            if "specializes" in body:
                if body["specializes"] == name:
                    raise ValueError(
                        f"{name}: a kind cannot specialize itself, and in this template {name!r} is "
                        f"{full(name)!r}. To build on the {name!r} outside the namespace, leave out the "
                        f"`namespace` line and write the full name: `{full(name)}:`."
                    )
                body["specializes"] = full(body["specializes"])
            for section in ("parts", "requires"):
                if body.get(section):
                    body[section] = {verb: target(spec) for verb, spec in body[section].items()}
        out[full(name)] = body
    return out


def _parse(name: str, spec: Any) -> tuple[str, Any]:
    """One `adds` entry as a field name and a pydantic field definition."""
    optional = name.endswith("?")
    name = name.rstrip("?")
    if isinstance(spec, str) and spec.endswith("?"):
        optional, spec = True, spec[:-1]

    if isinstance(spec, list):
        if len(spec) != 1 or spec[0] not in _TYPES:
            raise ValueError(f"{name}: a list is written [type], such as [text]")
        annotation: Any = list[_TYPES[spec[0]]]
        non_empty = True
    elif isinstance(spec, str) and "|" in spec:
        annotation = Literal[tuple(choice.strip() for choice in spec.split("|"))]
        non_empty = False
    elif isinstance(spec, str) and spec in _TYPES:
        annotation = _TYPES[spec]
        non_empty = annotation is str
    else:
        raise ValueError(f"{name}: unknown type {spec!r}")

    if optional:
        return name, (annotation | None, None)
    if non_empty:
        return name, (annotation, Field(min_length=1))
    return name, (annotation, ...)


def _find(name: str, known: Mapping[str, type[Thought]], context: str, *, role: str | None = None) -> type[Thought]:
    if name not in known:
        if role is None:
            hint = ". That is a kind of source; declare this one under `sources`" if name in source_kinds() else ""
            raise ValueError(f"{context}: no kind named {name!r} is defined{hint}")
        raise ValueError(
            f"{context}: {role} points at {name!r}, which is not declared in this template "
            f"or known here. A kind depends on the kinds its edges point at; declare {name!r} "
            f"first or load it before this template."
        )
    return known[name]


def _verbs(
    edges: Mapping[Any, Any], known: Mapping[str, type[Thought]], context: str
) -> dict[str, type[Thought]]:
    """A `requires` block as verb to kind. The verb must have come through as text."""
    out: dict[str, type[Thought]] = {}
    for verb, target in edges.items():
        _text_verb(verb, context)
        out[verb] = _find(target, known, context, role=verb)
    return out


def _roles(
    parts: Mapping[Any, Any], known: Mapping[str, type[Thought]], context: str
) -> dict[str, Role]:
    """A `parts` block as verb to role: `verb: kind`, or `verb: {kind: ..., min: n}`."""
    out: dict[str, Role] = {}
    for verb, spec in parts.items():
        _text_verb(verb, context)
        if isinstance(spec, Mapping):
            unknown = set(spec) - {"kind", "min"}
            if unknown or "kind" not in spec:
                raise ValueError(f"{context}: a part is written `{verb}: kind` or `{verb}: {{kind: ..., min: n}}`")
            out[verb] = Role(_find(spec["kind"], known, context, role=verb), int(spec.get("min", 1)))
        else:
            out[verb] = Role(_find(spec, known, context, role=verb))
    return out


def _text_verb(verb: Any, context: str) -> None:
    if not isinstance(verb, str):
        # YAML 1.1 reads on, off, yes, and no as booleans. Quote them or pick another word.
        raise ValueError(
            f"{context}: the verb {verb!r} is not text. "
            "YAML reads on, off, yes, and no as true or false; quote the word or choose another."
        )


@dataclass(frozen=True)
class Template:
    """What a template declared, by name.

    kinds      kinds of claim
    sources    kinds of source
    verbs      narrower forms of the core verbs
    """

    kinds: dict[str, type[Thought]] = field(default_factory=dict)
    sources: dict[str, type[Source]] = field(default_factory=dict)
    verbs: dict[str, Verb] = field(default_factory=dict)


def _section(template: Mapping[str, Any], name: str) -> Mapping[Any, Any]:
    """One of the sections, with every entry checked to be a mapping."""
    entries = template.get(name) or {}
    if not isinstance(entries, Mapping) or not all(isinstance(b, Mapping) for b in entries.values()):
        raise ValueError(
            f"{name}: a template keeps this name for a section, written as a name and a body "
            "for each entry. A kind of claim cannot be called this."
        )
    return entries


def _load_verbs(entries: Mapping[Any, Any]) -> dict[str, Verb]:
    """Read the `verbs` section. Nothing is registered here, so a failure leaves nothing behind."""
    core, ours = verbs(), declared_verbs()
    found: dict[str, Verb] = {}
    for name, body in entries.items():
        _text_verb(name, "verbs")
        unknown = set(body) - {"narrower_than", "means", "test"}
        if unknown:
            raise ValueError(
                f"{name}: unknown key {sorted(unknown, key=str)[0]!r}. A verb has narrower_than, means, and test."
            )
        existing = core.get(name) or ours.get(name)
        if existing is not None:
            # The same rule a kind follows: the same declaration is an import.
            if declare(existing)[name] != body:
                what = "a core verb" if name in core else "a verb"
                raise ValueError(
                    f"{name}: {what} with this name is already defined and differs from this "
                    "declaration. Rename yours; a `namespace` line covers kinds of claim, not verbs."
                )
            found[name] = existing
            continue
        broader = body.get("narrower_than")
        if broader not in core:
            raise ValueError(
                f"{name}: a declared verb is a narrower form of a core verb, and narrower_than is "
                f"{broader!r}. The core verbs are {', '.join(core)}. A verb that is not a narrower "
                "form of one needs no declaration; use it in `parts` or `requires`."
            )
        if core[broader].narrower_than is not None:
            # One level deep, as the core is: a hierarchy nobody has to walk.
            raise ValueError(
                f"{name}: {broader} is itself a narrower form of {core[broader].narrower_than}. "
                f"Name {core[broader].narrower_than} instead."
            )
        said = {key: body.get(key, "") for key in ("means", "test")}
        for key, value in said.items():
            if not isinstance(value, str):
                raise ValueError(f"{name}: {key} is text")
        found[name] = Verb(name, said["means"], said["test"], narrower_than=broader)
    return found


# A class nobody refers to is collected and drops out of `source_kinds`.
# `load_kinds` does not hand back the kinds of source it built, so they are
# kept here.
_SOURCES_BUILT: list[type[Source]] = []


def _load_sources(entries: Mapping[Any, Any]) -> dict[str, type[Source]]:
    """Build every kind in the `sources` section, in order."""
    known = source_kinds()
    built: dict[str, type[Source]] = {}
    for name, body in entries.items():
        unknown = set(body) - {"specializes", "adds"}
        if unknown:
            raise ValueError(
                f"{name}: unknown key {sorted(unknown, key=str)[0]!r}. A kind of source has specializes and adds. "
                "It is not a claim, so it has no parts and owes no edges."
            )
        if "specializes" not in body:
            raise ValueError(f"{name}: a kind of source names the kind it specializes, such as source")
        if name in known:
            if declare(known[name])[name] == body:
                built[name] = known[name]
                continue
            raise ValueError(
                f"{name}: a kind of source with this name is already defined and differs from this "
                "declaration. Rename one of them; a `namespace` line covers kinds of claim, not kinds of source."
            )
        parent = body["specializes"]
        if parent not in known:
            raise ValueError(f"{name}: no kind of source named {parent!r} is defined")
        fields = dict(_parse(n, spec) for n, spec in (body.get("adds") or {}).items())
        model = create_model(_class_name(name), __base__=known[parent], **fields)
        model.__kind__ = name
        known[name] = built[name] = model
    return built


def load_template(
    source: str | Mapping[str, Any],
    *,
    kinds: Mapping[str, type[Thought]] | None = None,
) -> Template:
    """Build everything a template declares: kinds of claim, kinds of source, and verbs.

    Kinds are built in order, so later ones may use earlier ones. What the
    process already knows, declared the same way, is reused rather than
    built again. The same name with a different declaration is an error,
    unless a `namespace` line in one of them keeps the two apart.

    A `namespace` line covers the kinds of claim. Kinds of source and
    verbs keep the names they are written with.

    `kinds` is the kinds of claim the template may name without declaring.
    It defaults to every kind defined in the process.
    """
    template = yaml.safe_load(source) if isinstance(source, str) else source
    found_verbs = _load_verbs(_section(template, "verbs"))
    built_sources = _load_sources(_section(template, "sources"))
    # The sections come out first, so the namespace is applied to kinds of
    # claim and never to a section's own name.
    claims = _full_names({name: body for name, body in template.items() if name not in _SECTIONS})
    built = _load_claims(claims, dict(kinds) if kinds is not None else all_kinds())

    # Only now, so a template that fails anywhere declares no verb and
    # keeps no kind of source.
    core = verbs()
    _DECLARED.update({name: verb for name, verb in found_verbs.items() if name not in core})
    _SOURCES_BUILT.extend(kind for kind in built_sources.values() if kind not in _SOURCES_BUILT)
    return Template(kinds=built, sources=built_sources, verbs=found_verbs)


def load_kinds(
    source: str | Mapping[str, Any],
    *,
    kinds: Mapping[str, type[Thought]] | None = None,
) -> dict[str, type[Thought]]:
    """Load a template and return its kinds of claim, by name.

    The whole template is loaded. Kinds of source it declares are in
    `source_kinds()` and its verbs in `declared_verbs()`; `load_template`
    returns all three. Kinds come back under their full names.
    """
    return load_template(source, kinds=kinds).kinds


def _load_claims(
    template: Mapping[str, Any], known: dict[str, type[Thought]]
) -> dict[str, type[Thought]]:
    """Build every kind of claim, in order."""
    built: dict[str, type[Thought]] = {}

    for name, body in template.items():
        unknown = set(body) - {"specializes", "adds", "parts", "requires"}
        if unknown:
            raise ValueError(
                f"{name}: unknown key {sorted(unknown)[0]!r}. "
                "A kind has specializes, adds, parts, and requires."
            )
        if "specializes" not in body:
            raise ValueError(
                f"{name}: a kind names the kind it specializes. "
                "Only the thought has no parent, and it is not loaded from a template."
            )
        if name in known:
            # A template that declares a kind this process already has is
            # importing it, not redeclaring it. Two classes with one name and
            # one shape would both fit the same claims, and `read` would have
            # to fall back to what they share. Reuse the one we have, or
            # refuse if the template means something else by the name.
            if declare(known[name]).get(name) == body:
                built[name] = known[name]
                continue
            raise ValueError(
                f"{name}: a kind with this name is already defined and differs from this "
                "declaration. Rename one of them, or give this template a `namespace`."
            )
        # Resolve everything before building, so a template that fails
        # leaves no half-made kind behind in the registry.
        parent = _find(body["specializes"], known, name)
        fields = dict(_parse(n, spec) for n, spec in (body.get("adds") or {}).items())
        made_of = _roles(body.get("parts") or {}, known, name)
        owed = _verbs(body.get("requires") or {}, known, name)

        model = create_model(_class_name(name), __base__=parent, **fields)
        model.__kind__ = name
        if made_of:
            model.parts = Composition(**made_of)
        if owed:
            model.needs = Requirement(**owed)

        known[name] = built[name] = model
    return built


def load_kind(
    source: str | Mapping[str, Any],
    *,
    kinds: Mapping[str, type[Thought]] | None = None,
) -> type[Thought]:
    """Build the one kind a template declares."""
    built = load_kinds(source, kinds=kinds)
    if len(built) != 1:
        raise ValueError(f"expected one kind, found {len(built)}; use load_kinds")
    return next(iter(built.values()))
