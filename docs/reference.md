# API reference

Everything below imports from the top level: `from lekton import ...`.

## Models

All are Pydantic v2 models, so `model_validate`, `model_dump`, and `model_json_schema` work on them.

### `Thought`

The primitive. Subclass it to make a kind.

| Field | Type | Notes |
|---|---|---|
| `id` | `str` | Generated if not given |
| `record` | `Record` | Required |
| `body` | `str` | Required, not empty |
| `about` | `list[About]` | Required, at least one. A plain string is read as a thing |
| `assertion` | `Assertion \| None` | Optional |
| `sourced_from` | `list[str \| SourceRef]` | Defaults to empty. Evidence: pointers to sources, or plain text. A `Source` passed in is kept as a pointer to it |
| `links` | `list[Link]` | Defaults to empty |

Unknown fields are kept, not dropped. That is how a kind this process has never seen survives a round trip.

| Member | Returns | Meaning |
|---|---|---|
| `Thought.kind_name()` | `str` | The kind's name. `OpenQuestion` is `open_question`. A kind in a namespace has it in front, such as `acme.risk` |
| `Thought.parent()` | kind or `None` | The kind this one specializes |
| `Thought.adds()` | `dict` | The fields this kind adds to its parent |
| `Thought.composition()` | `dict[str, Role]` | Parts, verb to role. A `Role` has `kind` and `min`. Inherited. Empty for a kind with no parts |
| `Thought.requirements()` | `dict[str, kind]` | Owed edges, verb to target kind. Inherited |
| `Thought.depends_on()` | `list[kind]` | The kinds this one cannot be declared without: its parent, its parts' kinds, its owed edges' kinds |
| `Thought.is_distinct()` | `bool` | Whether structure can tell this kind from its parent |
| `claim.kind` | `str` | Same as `kind_name()`, on an instance |
| `claim.ref()` | `Ref` | A pointer to this claim at its current version |
| `claim.with_link(verb, to, *, basis=None, by=None)` | claim | A copy with one more edge. The original is unchanged |
| `claim.linked(verb)` | `list[Ref]` | Targets of this claim's edges with that verb |

Defining a subclass that redefines an inherited field raises `TypeError`.

### `Question`

A thought plus `settled_by: str` (required) and `owner: str | None`. It has no status field. See `status`.

### `Decision`

A thought that adds no fields. It is made of `passed_over: Thought` (at least one alternative, each a claim of its own) and owes `because: Thought` and `resolves: Question`. What was chosen is its own `body`.

### `Instruction`

A thought plus `followed_when: str` (required), what would count as following it, and `addressed_to: str | None`. It can be followed or refused, and is neither true nor false. If it carries an assertion, leave the modality `unstated`.

### `Record`

| Field | Type | Default |
|---|---|---|
| `author` | `str` | Required |
| `recorded_at` | `datetime` | Now, in UTC |
| `captured_from` | `str \| SourceRef \| None` | `None` |
| `version` | `int` | `1` |
| `filed_as` | `str \| None` | `None` |

`captured_from` is the one source the claim was made from: a pointer to it, or plain text when nobody recorded more than a name. A `Source` passed in is kept as a pointer to it. See [Sources](sources.md).

`filed_as` is the kind whoever recorded the claim called it. Building a claim as a kind sets it to that kind's name, on a copy of the record you passed in. A plain `Thought` leaves it empty, and a label already there is left alone. It is a label: `check` never reads it to decide what a claim is.

### `About`

`thing: str` and `role: "subject" | "object" | None`. A role is only allowed when the claim has an assertion.

### `Assertion`

| Field | Type | Default |
|---|---|---|
| `predicate` | `str` | Required |
| `value` | `str \| None` | `None` |
| `polarity` | `"+" \| "-"` | `"+"` |
| `modality` | `"asserted" \| "hypothesis" \| "forecast" \| "reported" \| "unstated"` | `"unstated"` |
| `basis` | `"stated" \| "inferred" \| None` | `None` |
| `valid_at` | `date \| None` | `None` |

An `unstated` modality with a basis is refused.

### `Ref` and `Link`

`Ref` is `id: str`, `version: int`, `graph: str | None`.

| `Link` field | Type | Default |
|---|---|---|
| `verb` | `str` | Required |
| `to` | `Ref` | Required |
| `basis` | `"stated" \| "inferred" \| None` | `None` |
| `by` | `str \| None` | `None` |

The verb is the word for the edge. The core verbs are listed by `verbs()` and defined in [Verbs](verbs.md). A kind names the ones that make it what it is in `composed_of` and `requires`, any claim may carry the rest, and a kind may declare a verb of its own. `basis` says how the edge is known, with the same words an assertion uses; `by` names who drew it when that is not the claim's author. Both default to nothing claimed. A `Link` keeps fields it does not know, so a graph that scores its edges carries the score there; the library has no scale of its own.

## Sources

A source is the material a claim came out of. It is not a claim: nothing checks it and no verb points at it. The page on [Sources](sources.md) has the reasoning and the kinds in full.

### `Source`

| Field | Type | Default |
|---|---|---|
| `kind` | `str` | The class's own name for a declared kind, `source` for a plain one |
| `system` | `str` | Required, not empty |
| `key` | `str` | Required, not empty |
| `uri` | `str \| None` | `None` |
| `content_hash` | `str \| None` | `None` |

Unknown fields are kept. A plain `Source` takes any `kind`. A declared kind refuses a `kind` other than its own with `pydantic.ValidationError`. Defining a subclass that redefines an inherited field raises `TypeError`.

| Member | Returns | Meaning |
|---|---|---|
| `Source.kind_name()` | `str` | The kind's name. `MeetingTranscript` is `meeting_transcript` |
| `source.ref(at=None)` | `SourceRef` | A pointer to this source, pinned to its current `content_hash`. `at` names the spot inside it |

The shipped kinds each add optional fields:

| Kind | Adds |
|---|---|
| `Session` | `project: str \| None` |
| `MeetingTranscript` | `meeting: str \| None`, `participants: list[str]` |
| `Thread` | `channel: str \| None`, `participants: list[str]` |
| `Document` | `title: str \| None`, `author: str \| None` |
| `DataRecord` | `table: str \| None` |

### `SourceRef`

`system: str`, `key: str`, `at: str | None`, `content_hash: str | None`. A pointer from a claim to a source. `at` is free text. `content_hash` is what the source hashed to when the claim was drawn from it.

### `source_kinds() -> dict[str, type[Source]]`

Every kind of source defined in the process, in Python or by a template, by name, the plain source first. Kept apart from `kinds()`: a source is never a kind of claim.

### `read_source(data, *, kinds=None) -> Source`

Builds a source as the kind it names. `data` is a `Source` or a plain mapping. A kind this process has never seen comes back as a plain `Source` with its kind and every field intact. Raises `pydantic.ValidationError` if the data is not a source or does not fit the kind it names.

### `drawn_from(source, known) -> dict[str, list[Thought]]`

The claims in `known` that point at this source. `captured_from` holds the claims made from it and `sourced_from` the claims that cite it as evidence. Both keys are always present. Every claim is listed, standing or not. A claim that names its source in plain text is not found.

## Verbs

### `verbs() -> dict[str, Verb]`

The nine core verbs, by name: `because`, `supports`, `disputes`, `responds_to`, `resolves`, `supersedes`, `evolved_from`, `passed_over`, `relates_to`. They are a vocabulary, not a rule. `Link.verb` accepts any text.

### `declared_verbs() -> dict[str, Verb]`

The narrower verbs that templates have declared in this process, by name. Kept apart from `verbs()`, which is always the nine. See [Narrower verbs](template-format.md#narrower-verbs).

### `Verb`

| Field | Type | Meaning |
|---|---|---|
| `name` | `str` | The word on the edge |
| `means` | `str` | The edge read aloud, from the claim that carries it to the one it names |
| `test` | `str` | How to tell it from the verb it is most often mistaken for |
| `narrower_than` | `str \| None` | The broader core verb this one is a form of. `resolves` is narrower than `responds_to`. Always set on a verb a template declared |
| `symmetric` | `bool` | `True` when the edge reads the same both ways. Only `relates_to` |

`means` and `test` are empty on a verb whose template left them out.

Definitions and the tests for choosing between two verbs are in [Verbs](verbs.md).

## Declaring relations

| Call | Use |
|---|---|
| `composed_of(**roles)` | Class attribute on a kind made of other claims, verb to kind. A role is a kind, or `(kind, n)` for one that takes at least n claims: `composed_of(passed_over=Thought)`, `composed_of(seen_in=(Thought, 2))` |
| `Role(kind, min=1)` | What `composition()` returns for each verb. `min` below 1 raises `ValueError` |
| `requires(**edges)` | Class attribute on a kind that owes an edge, for example `requires(resolves=Question)` |

Both map a verb to a kind, and the verb is the edge on the claim. They differ in what a missing edge means: a part missing puts the claim in `Report.missing` (it is not this kind); a required edge missing puts it in `Report.owed` (it is this kind, incomplete). Both are inherited and added to; a subclass never drops one. `composed_of` with no roles raises `ValueError`.

```python
class Bet(Thought):
    thesis: str
    parts = composed_of(backs=Decision, exposed_to=Risk)
```

## Checking

### `check(claim, kind=None, *, known=(), sources=()) -> Report`

Checks a claim against a kind by its structure. `claim` is a `Thought` or a plain mapping. `kind` defaults to the claim's own class, or `Thought` for a mapping. `known` is the claims that edges can be looked up in: an iterable, or a mapping of id to claim. `sources` is the sources that the claim's pointers can be looked up in. A source that is not supplied is not held against the claim.

It does not raise when a claim falls short. A `kind` key in a mapping decides nothing, because a label is not evidence. It is kept as `record.filed_as`, unless the record already has one.

### `Report`

| Field | Meaning |
|---|---|
| `kind` | The kind checked against |
| `missing` | Fields or parts the claim lacks. Without them it is not this kind |
| `owed` | Required edges not in place. It is this kind, but incomplete |
| `unverified` | Edges that exist but point at claims not found in `known` |
| `revised` | Linked claims that now have a newer version than the one pinned, and sources in `sources` whose content hash differs from the one a pointer was pinned to |
| `detail` | The reason behind each `missing` entry |
| `filed` | `True` when the claim was filed as this kind, or as one that specializes it |
| `fits` | `True` when nothing is missing |
| `presumed` | `True` when it was filed as this kind and does not fit: held as one, not yet shown to be one |
| `complete` | `True` when it fits, owes nothing, and nothing is unverified |

A claim stands one of three ways against a kind. It fits, by structure. It is presumed: someone filed it as this kind and a field or part is still missing. Or it is neither. A thought nobody filed as a decision is never a presumed decision, and a presumed claim does not fill a role in another claim.

### `qualifies(claim, *, kinds=None, known=()) -> list[kind]`

The most specific kinds the claim's structure fits. Empty if it is not a valid thought. `kinds` defaults to every kind defined in the process.

### `read(data, *, kinds=None, known=()) -> Thought`

Builds a claim as the kind it was filed as, or as the most specific known kind its structure fits when that goes further. Raises `pydantic.ValidationError` if the data is not a thought.

| The data | Comes back as |
|---|---|
| Filed as a kind its structure shows | That kind, or a more specific one the structure fits |
| Filed as a kind whose parts are missing | That kind, presumed. Run `check` to see what it lacks |
| Filed as a kind whose own fields are missing | What its structure fits, with the label still on its record |
| Filed as a kind this process has never seen | Its nearest known ancestor, extra fields intact, label kept |
| Not filed as anything | The most specific kind its structure fits, with no label added |
| Fits several unrelated kinds | The one it was filed as, or a more specific kind on that line. With no label, what those kinds share |

A label also settles what structure cannot. A kind that adds only optional fields is never guessed, and comes back as itself when the claim was filed as one. Two kinds that share a verb give one claim both shapes, and the label says which it is.

### `promote(thought, kind, *, author=None, captured_from=None, **adds) -> claim`

Makes a new claim of a more specific kind. The new claim has its own id and record, carries the thought's content, and links back with `evolved_from`. `captured_from` is plain text, a `SourceRef`, or a `Source`. Pass the fields the kind adds, if any, as keyword arguments; pass an existing field again to override it. Parts are edges, so add them afterwards with `with_link`.

Raises `pydantic.ValidationError` if the added fields do not satisfy the kind, and `TypeError` if `kind` does not specialize the thought's own kind. It does not check parts or owed edges. Run `check` on the result.

### `pointing_at(claim, known, *, standing=True) -> dict[str, list[Thought]]`

The claims in `known` that carry an edge to this one, grouped by verb. This is the other end of every edge: who backs a claim, who disputes it, what stands on it, what replaced it. A verb nothing uses is absent from the result. `known` is an iterable of claims, or a mapping of id to claim.

| Rule | Meaning |
|---|---|
| Only standing claims count | An objection that was itself superseded is left out. Pass `standing=False` for the whole record |
| A replacement always counts | A `supersedes` edge is kept even when the claim that carries it was replaced in turn. Replacing the replacement does not bring the first claim back |
| A narrower verb is also the broader one | A claim that `resolves` a question is listed under `responds_to` as well. So is a verb a template declared narrower, under its core verb: a claim replaced by a narrower form of `supersedes` no longer stands |
| A claim does not point at itself | An edge from a claim to itself is ignored |
| Any verb is read | A verb a kind declared for itself is grouped like a core verb |

What points at a claim says where it stands, not what it is. `check`, `qualifies`, and `read` look only at what a claim carries and what it points at, so nothing another person attaches changes its kind.

### `reading(claim, *, kinds=None, known=()) -> Reading`

One claim read in full. It puts in one place what `qualifies`, `check`, `pointing_at`, and `stands` each say. `claim` is a `Thought`; build one from plain data with `read` first. `kinds` defaults to every kind defined in the process.

A claim can be more than one thing. Its structure may fit two kinds at once, and it is something different to each claim that points at it. Two readers who have declared different kinds read the same claim differently, and both are right.

### `Reading`

| Field | Meaning |
|---|---|
| `kinds` | The name of every kind the claim is. More than one when its structure has more than one shape. A kind that structure cannot pick is listed when the claim was filed as it and fits it |
| `filed_as` | The kind whoever recorded it called it, or `None` |
| `presumed` | `True` when it was filed as a kind its structure does not show, or as a kind not declared here |
| `pointed_at` | The claims that carry an edge to it, by verb, as `pointing_at` returns them. What it is to each of them |
| `stands` | `False` once another claim supersedes it |

Nothing in a `Reading` is stored on the claim. What a reader cannot look up changes how complete a claim is, in `check`, and does not change the kinds it reads as.

### `stands(claim, known) -> bool`

`True` until a claim in `known` supersedes it. A disputed claim still stands.

### `resolved_by(question, known) -> list[Thought]`

The claims in `known` that resolve the question and still stand. The same as `pointing_at(question, known).get("resolves", [])`.

### `status(question, known) -> "open" | "answered"`

Worked out from edges every time. Never stored.

## Kinds as data

| Call | Returns |
|---|---|
| `declare(kind)` | The kind of claim, kind of source, or `Verb` as a plain dict in the [template format](template-format.md) |
| `closure(*kinds)` | The kinds given plus every kind they depend on, in an order that loads. The thought is left out |
| `to_yaml(*kinds, closed=True)` | One or more kinds of claim, kinds of source, or verbs as a YAML template. Closed by default: a decision brings the question it resolves, and a kind brings the narrower verbs it uses, so the template stands alone. `closed=False` writes only what is named |
| `load_template(source, *, kinds=None)` | A `Template`: everything declared in a YAML string or a dict |
| `load_kinds(source, *, kinds=None)` | Loads the whole template and returns only its kinds of claim, a dict of name to kind |
| `load_kind(source, *, kinds=None)` | The single kind a template declares |
| `kinds()` | Every kind defined in the process, by name |

`Template` has three dicts by name: `kinds` (kinds of claim), `sources` (kinds of source), and `verbs` (`Verb`).

`kinds=` is the kinds of claim a template may name without declaring. It does not limit sources or verbs, which are always looked up in the process.

A kind the process already knows, declared the same way, is reused rather than built again: loading the shipped template hands back `Question`, `Decision`, and `Instruction` themselves. The same name with a different declaration is an error. Kinds of source and verbs follow the same rule. A template that fails declares no verb.

A `namespace: acme` line in a template puts its kinds under that name, so `risk` is `acme.risk` in what `load_kinds` returns, in `kinds()`, and in `filed_as`. It covers kinds of claim; kinds of source and verbs keep the names they are written with. See [Namespaces](template-format.md#namespaces). In Python, give the class its full name; a subclass does not inherit it:

```python
class Risk(Thought):
    __kind__ = "acme.risk"
    severity: str
```

Two classes with one name are not an error in Python: `kinds()` lists the later one. Give each a namespace to keep both.

`load_template` raises `ValueError` for an unknown parent, a missing `specializes`, a `namespace` that is not a name, a kind in a namespace that specializes itself, an unknown type, a key the format does not know, a part or owed edge that points at a kind not declared or known (a decision needs its question), a name already defined with a different shape, or a verb that did not come through as text (YAML reads a bare `on`, `off`, `yes`, or `no` as a boolean; quote it). It also raises `ValueError` for `sources` or `verbs` used as the name of a kind of claim, and for a verb whose `narrower_than` is missing, is not a core verb, or is itself narrower. It raises `TypeError` for a field that redefines an inherited one. `load_kinds` and `load_kind` raise the same.

The shipped kinds are also in the template format at `lekton/kinds.yaml`, and the test suite holds that file and `kinds.py` to the same declaration.
