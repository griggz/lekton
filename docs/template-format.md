# Template format

A template is a YAML file that declares kinds of claims, and the kinds of source and narrower verbs that go with them. The format is the standard. The kinds in it are yours.

`load_template` builds everything a template declares with no code, and `load_kinds` does the same and returns only the kinds of claim. `to_yaml` writes a kind back out in the same format.

Every top-level key is a kind of claim except two: [`sources`](#kinds-of-source) and [`verbs`](#narrower-verbs) are sections. A kind of claim cannot take either name.

## A kind

```yaml
decision:
  specializes: thought
  parts:
    passed_over: thought
  requires:
    because: thought
    resolves: question
```

The top-level key is the kind's name, in `snake_case`. A template may also open with a [`namespace`](#namespaces) line. A kind has up to four sections:

| Key | Required | Meaning |
|---|---|---|
| `specializes` | Yes | The parent kind. The new kind is everything its parent is |
| `adds` | No | Fields the kind adds to its parent |
| `parts` | No | Other claims the kind is made of, by the role each plays |
| `requires` | No | Edges the kind owes to other claims |

Any other key is an error, so a misspelling cannot load a kind with less than you meant. Kinds load in the order they appear, so a later kind can name an earlier one.

## A template stands on its own

A kind depends on its parent, on the kinds that fill its roles, and on the kinds its owed edges point at. A decision depends on a question. A template that names a kind it does not declare, and that the loader does not already know, is an error that says which edge points where.

`to_yaml` writes a template closed by default: the kinds you ask for plus everything they depend on, each after what it needs, so `to_yaml(Decision)` declares `question` first. A kind that uses a narrower verb a template declared brings that verb, and a kind of source brings its parent. Pass `closed=False` to write only the kinds named.

A template that declares a kind the loader already has, the same way, is importing it: the loader hands back the kind it knows instead of building a second one. The shipped kinds live in `lekton/kinds.yaml` in this format, so a template of your own can name `question` and `decision` without declaring them. The same name with a different shape is refused, unless a namespace keeps the two apart.

## Namespaces

Two templates written apart may use one name for different kinds. A `namespace` line puts every kind in a template under a name of your own, so both load in one process:

```yaml
namespace: acme
risk:
  specializes: thought
  adds:
    severity: text
bet:
  specializes: thought
  parts:
    exposed_to: risk
    backs: decision
```

This declares `acme.risk` and `acme.bet`. The full name is the kind's name everywhere else: the key in what `load_kinds` returns and in `kinds()`, the `filed_as` label on a claim, and what `to_yaml` writes. A namespace may have dots of its own, such as `acme.sales`.

| A name inside the template | Means |
|---|---|
| One this template declares, such as `risk` | The kind in this namespace |
| Any other, such as `decision` | The kind with exactly that name, so the shipped kinds need nothing extra |
| One with a dot, such as `globex.risk` | That full name. This is how you reach another namespace, or your own from a second file |

What a name means depends only on the template it is in, never on what else is loaded.

The line is shorthand. A kind can be written with its full name instead, which is what `to_yaml` does, and it is how you specialize a kind while keeping its short name:

```yaml
acme.question:
  specializes: question
  adds:
    due: date
```

A namespace is part of a name and nothing more:

- It covers kinds of claim. A kind of source or a verb declared in the same template keeps the name it is written with.
- It does not change what a claim fits. Two kinds with the same shape in two namespaces both fit the same claims. The label says which was meant, and `read` and `qualifies` take `kinds=` to look at one set only.
- A bare label is never matched to a kind in a namespace. Adding a namespace to a template already in use renames its kinds, so claims filed as `risk` are not filed as `acme.risk`. They are still read by their structure. To keep them filed, update `filed_as` on their records.

## Fields

Each entry under `adds` is a field name and a type.

| Type | Written | Example value |
|---|---|---|
| Text | `text` | `"Retire it"` |
| Whole number | `integer` | `3` |
| Number | `number` | `0.8` |
| True or false | `boolean` | `true` |
| Date | `date` | `2026-11-24` |
| Date and time | `datetime` | `2026-11-24T14:30:00Z` |
| List | `[text]` | `["Port it", "Replace it"]` |
| Choice | `low\|medium\|high` | `"low"` |

A field is required unless it is marked optional with `?`:

- On the type for a plain value: `owner: text?`
- On the name for a list: `tags?: [text]`

A required text or list field must not be empty. An empty value counts as missing.

## Made of other claims

```yaml
bet:
  specializes: thought
  adds:
    thesis: text
  parts:
    backs: decision
    exposed_to: risk
```

Each entry under `parts` is a role and the kind that fills it. The role is a verb, and it is the edge on the claim: a bet carries a `backs` edge to a decision and an `exposed_to` edge to a risk. A role is filled by at least one claim of its kind; without one the claim is not this kind, and `check` lists the role in `missing`.

A role that needs more than one claim says how many:

```yaml
pattern:
  specializes: thought
  parts:
    seen_in: {kind: thought, min: 2}
```

`min` is the fewest claims of that kind the role takes. Leave it out for one. A pattern recurs, so it is seen in at least two claims; with one sighting `check` reports the role missing with the count it found.

A composite is still a thought. It has its own author, date, and things it is about. Its parts stay as they are, and each edge records the version the part was at.

**Field or part?** A field is about the claim itself: how likely, how bad, what would settle it. Something someone could disagree with on its own is a claim of its own, and belongs in a role, where it keeps its author and can be contradicted later without touching the claim that points at it. That is why a decision has no `rationale` field and a `because` role instead.

YAML reads a bare `on`, `off`, `yes`, or `no` as a boolean. Quote a verb spelled that way, or pick another word. `to_yaml` quotes them for you.

## Owed edges

```yaml
requires:
  resolves: question
```

Each entry is a verb and the kind the edge must point at. An owed edge is a completeness check, not a gate. A decision with no question is still a decision; `check` reports it as fitting and incomplete. Keep these rare.

## Kinds of source

```yaml
sources:
  voice_memo:
    specializes: source
    adds:
      seconds: integer
      place: text?
```

Each entry under `sources` is a kind of [source](sources.md): the material a claim came out of. It names a parent, which is `source`, a shipped kind such as `meeting_transcript`, or a kind declared earlier in the section. `adds` takes the same types as a kind of claim.

Those are its only two keys. A source is not a claim, so it has no `parts` and owes no edges. It cannot redefine a field it inherits.

A kind of source and a kind of claim are kept apart, so one may share a name with the other.

## Narrower verbs

```yaml
verbs:
  corrects:
    narrower_than: supersedes
    means: This claim replaces that one, which was wrong when it was said.
    test: If the older claim was right and is now out of date, it is supersedes.
```

Each entry under `verbs` is a verb of your own that is a narrower form of a [core verb](verbs.md).

| Key | Required | Meaning |
|---|---|---|
| `narrower_than` | Yes | The core verb it is a form of |
| `means` | No | The edge read aloud, from the claim that carries it to the one it names |
| `test` | No | How to tell it from the verb it is most often mistaken for |

An edge with a narrower verb is read as the core one too. `pointing_at` lists a claim that `corrects` another under both `corrects` and `supersedes`, and the corrected claim no longer stands.

The hierarchy is one level deep. `narrower_than` names a core verb that is not itself narrower, so it cannot be `resolves`.

A verb that is not a form of a core one needs no entry here. Use it in `parts` or `requires`, or on an edge.

`check` reads the verb on the edge and does not widen it: an owed `because` is not filled by a narrower form of `because`. Name the narrower verb in the kind if that is the edge it should carry.

## Rules

1. Every kind names a parent that is already defined. Only the thought has no parent, and it is not loaded from a template.
2. A kind adds fields. It cannot redefine one it inherits.
3. A composite names at least one role. Roles and owed edges are inherited and added to, never dropped.
4. A kind should add at least one required field, or declare a role of its own. A kind that adds only optional fields has the same shape as its parent, so structure cannot tell the two apart and `qualifies` and `read` will never pick it.

## The thought

Every kind descends from this. It is built into the library and printed here for reference.

```yaml
thought:
  id: text
  record:
    author: text
    recorded_at: datetime
    captured_from: text?        # or a pointer to a source, below
    version: integer
  body: text
  about:
  - thing: text
    role: subject|object?
  assertion?:
    predicate: text
    value: text?
    polarity: +|-
    modality: asserted|hypothesis|forecast|reported|unstated
    basis: stated|inferred?
    valid_at: date?
  sourced_from?: [text]         # each entry text, or a pointer to a source
  links?:
  - verb: text
    to:
      id: text
      version: integer
      graph: text?
    basis: stated|inferred?
    by: text?
```

A pointer to a source is `system: text`, `key: text`, `at: text?`, `content_hash: text?`. See [Sources](sources.md).

| Group | What it holds |
|---|---|
| `record` | Facts about the claim: who, when, out of what, which version. Not arguable |
| `body` | What was said, verbatim |
| `about` | Everything the claim touches. At least one thing |
| `assertion` | Optional. The body reduced to one statement someone can agree or disagree with |
| `sourced_from` | Evidence the claim rests on, as text or as pointers to sources. It can go stale |
| `links` | Edges to other claims. The verb is a role from `parts`, an edge from `requires`, or `evolved_from` and `supersedes`, which any claim may carry. `basis` says whether the speaker drew the edge or a reader inferred it; `by` says who, when it was not the author |

## What the format cannot say yet

- A mood. An instruction or a practice is a claim with no truth value, and the assertion's modality only says how sure the speaker is that something is so.
- Default values and numeric ranges.
- Reference types such as a person or a thing. They are `text` for now.
- Which field carries a kind's identity.
- A version for the kind itself.
