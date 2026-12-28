<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/griggz/lekton/main/assets/logo-dark.svg">
    <img src="https://raw.githubusercontent.com/griggz/lekton/main/assets/logo-light.svg" alt="lekton: what can be said" width="400">
  </picture>
</p>

# lekton

Claim kinds built from one primitive.

lekton is a Python library for defining the kinds of claims a knowledge graph holds: a decision, a question, a risk, or kinds of your own. Each kind is declared as structure a program can check.

## The problem

Today a claim type is a name and a sentence. A person or a model reads that sentence and decides what counts. Two readers decide differently, and nothing can check which one was right. A model extracting claims from a transcript has only that prose to go on. Two people's "decision" types cannot be compared or combined, because each is only a description.

```yaml
# a kind as a sentence
decision: "A choice made between options."

# a kind as structure
decision:
  specializes: thought
  parts:
    passed_over: thought
  requires:
    because: thought
    resolves: question
```

## What lekton does

lekton declares a kind by what it is made of. A decision is a thought that points at what it passed over, at its reason, and at the question it answers.

From that declaration a program can tell a model what to look for, check a claim against the kind and report exactly what is missing, read someone else's kind and see what it shares with yours, and build larger kinds out of smaller ones.

## No ontology up front

The only thing lekton requires is a thought: who said it, what they said, and one thing it is about. A claim does not have to say what kind it is. Its kind is worked out from what it carries and what it points at, each time it is read.

So the kinds can come later. Record thoughts and the edges between them today, declare a kind next month, and the claims already recorded are that kind with nothing rewritten. A thought becomes a decision when it gains an edge to what it passed over.

Most graphs store a type on the node, chosen when the node is written. Changing the types then means migrating the data. Here the type is a reading of the structure, and the structure is the claims and the edges between them.

A thought is the primitive. Every other kind of claim is a thought plus something, and there are only three ways to add:

| Relation | Meaning | In code |
|---|---|---|
| is-a | The kind adds fields to its parent and never removes any | Subclass it |
| made-of | The kind is made of other claims, each in a named role | `composed_of(...)` |
| requires | The kind owes an edge to another claim | `requires(...)` |

The name is Stoic. A *lekton* is "what can be said": the content of an utterance, apart from its words. The Stoics sorted lekta into kinds (assertions, questions, commands) about 2,300 years ago.

The mark is a lambda, the first letter of λεκτόν, drawn as two strokes: a thought, and what you add to it.

Status: v0. The shape of the shipped kinds may still change.

```bash
pip install lekton
```

## Background

`lekton` makes the nodes of a knowledge graph easier to define, generate, and curate. It treats claims as separate from things. A person, a company, or a tool is a thing. What someone decided or believed about it is a claim. Every claim is about at least one thing, and every claim has an author and a time.

Things already have standards. schema.org and Wikidata describe people, organizations, and places, and individual fields keep their own ontologies, such as the Open Energy Ontology for energy systems. Those standards exist because the world mostly agrees on what a person or a power plant is.

I have not found an open standard for how to structure a claim. Nanopublications, Wikidata's statement model, and PROV-O cover who said something and when. Nothing covers the kinds. Claims are more complex than things, and one person structures a claim differently than the next.

So `lekton` builds claims in layers of abstraction. A thought is the most basic claim. The first layer above it holds kinds that add something to a thought, such as a question, a decision, or an instruction. Layers above that combine kinds from the first, so one claim can be made of others.

The open work is defining that first layer: which kinds belong in it, and what each one adds. The library ships a question, a decision, and an instruction as the start.

Everything past the first layer should become standard by adoption, not decree. Nobody decreed schema.org. Usage made it the standard.

The longer argument is in [From Knowledge to Context](https://griggz.com/writing/from-knowledge-to-context).

## What a claim is

A claim is content someone put into words. Two marks tell it from a thing:

1. **It is about things.** It takes something as its subject.
2. **It can be taken up.** Agreed with or disputed, answered, followed or refused. It need not be; it can be.

A thing has an identity and is pointed at. A report, a process, a painting, a team: each has an author or a founder, and none of them can be disputed. What they say, do, or cost can be, and those are claims about them. A claim also has an author and a time, which is what lets a graph keep it and tell one from another, but so do many things. Provenance makes a claim recordable. Aboutness and force make it a claim.

The line is enforced in the shape: a claim carries a `record` and is `about` at least one thing; a thing appears in `about`.

The second mark sorts claims at the top. The Stoics did this first, by what an utterance admits of:

| It admits of | The Stoics called it | In lekton |
|---|---|---|
| Agreement or dispute | an assertion | `assertion`, with a modality |
| An answer | a question | `Question` |
| Being followed or refused | a command | `Instruction` |

The same words can be any of the three. "Send the agenda the day before" is an instruction. "Every demo that went well, the agenda went out the day before" is an assertion. "The agenda step of the demo process" is a thing. One word, "pattern," gets used for all three, which is why structure decides and the label does not.

Claims come in particulars and generalities, as things come in individuals and categories. "This demo went well" is particular. "Demos go well when the agenda goes out early" is general, and it is made of particulars: a regularity is seen in two or more claims. A kind, such as decision or regularity, is a category of claim, which is what a template declares.

## What this library is for

It gives you the building blocks to programmatically define the kinds of claims you make.

- **Compose.** A person or an agent can build a kind from a few parts, then build larger kinds out of those, until they have an ontology of claims.
- **Deconstruct.** Any kind can be taken apart into its parent, the fields it adds, the claims it is made of, and the edges it owes. That includes someone else's, so you can see what makes their ontology theirs.
- **Test.** A kind is structure, so a claim can be checked against it in code. You can write tests against your claims.

It does not police how you use them.

| | What the library does | Example |
|---|---|---|
| Shape | Enforces it | A thought is about at least one thing. A composite fills every role it declares |
| Completeness | Reports it, never blocks | A decision with no question is `owed`, not rejected |
| Diligence | Stays out of it | Whether your extractor worked hard on modality |

The library makes claims comparable. Whether they are good is up to the system you build around it. There is no strict mode, on purpose.

## A thought

```python
from lekton import Thought, Question, Decision, Record, Assertion

thought = Thought(
    record=Record(author="wayne", captured_from="working session"),
    body="I do not think I ever use the traverse tool.",
    about=[{"thing": "traverse tool", "role": "subject"}, "Postgres port"],
    assertion=Assertion(
        predicate="is never used by me", modality="hypothesis", basis="stated"
    ),
)
```

- `record` holds facts about the thought: who, when, out of what, which version, and the kind it was filed as. Nobody has to agree with a claim to agree on its record.
- `body` is what was said, verbatim.
- `about` is everything it touches. There must be at least one.
- `assertion` is optional: the body reduced to one statement someone can agree or disagree with.

### Modality

An assertion carries the speaker's footing. The statement stays the same; the footing changes how much weight it can bear.

| Modality | The footing |
|---|---|
| `asserted` | I am telling you it is so |
| `hypothesis` | My guess, not checked |
| `forecast` | About the future; nobody can check it yet |
| `reported` | Someone else's word, passed along |
| `unstated` | Nobody said, and it could not be told. The default |

`unstated` is the default so that a claim nobody examined never passes as a firm one. A question's assertion stays `unstated`: nothing is asserted until its blank is filled.

`basis` says how the modality is known: `stated` when the speaker's own words carried it ("I think", "Dave told me"), `inferred` when whoever recorded the claim read it in. An `unstated` modality has no basis.

Modality is not confidence. It is the kind of footing, not how sure the speaker is.

## Your own kinds

```python
from lekton import composed_of

class Risk(Thought):                 # is-a: two fields about the claim itself
    likelihood: str
    impact: str

class Bet(Thought):                  # made-of: a bet backs a decision, exposed to a risk
    thesis: str
    parts = composed_of(backs=Decision, exposed_to=Risk)
```

Each role in `composed_of` is a verb. A bet carries a `backs` edge to a decision and an `exposed_to` edge to a risk; the parts stay as they were said, and the bet only points at them.

**When is something a field, and when is it a part?** A field is about the claim: how likely, how bad, what would settle it. A claim about the world is another claim, and it belongs in a role. The test is whether someone could disagree with it on its own. If they could, it is a thought with its own author and time, and it can be disputed or superseded later without touching the claim that points at it.

That is why `Decision` adds no fields:

```python
class Decision(Thought):
    parts = composed_of(passed_over=Thought)
    needs = requires(because=Thought, resolves=Question)
```

What was chosen is the decision's own body. Each alternative is a claim linked with `passed_over`, the reason is a claim linked with `because`, and the question it answers is owed. A thought with a `passed_over` edge is a decision, by structure.

An instruction can be followed or refused, and is neither true nor false. What it carries that an assertion does not is what would count as following it, the way a question carries what would settle it:

```python
from lekton import Instruction

send = Instruction(
    record=Record(author="dana"),
    body="Send the agenda the day before.",
    about=["demos"],
    followed_when="The agenda went out the day before the demo.",
)
```

`Question`, `Decision`, and `Instruction` ship with the library because we hold an opinion about what they are. Everything else is yours to define.

## Verbs

A verb is the word for an edge from one claim to another. Kinds are told apart mostly by what they point at, so the verbs carry most of the meaning. There are nine, and `verbs()` returns them as data.

| Verb | Read it as |
|---|---|
| `because` | This claim stands on that one. |
| `supports` | This claim backs that one, with grounds of its own. |
| `disputes` | This claim takes issue with that one. |
| `responds_to` | This claim is offered in answer to that one. |
| `resolves` | This claim settles that question. |
| `supersedes` | This claim replaces that one, which no longer stands. |
| `evolved_from` | This claim is a later form of the same idea. |
| `passed_over` | This decision chose something else over that claim. |
| `relates_to` | These two claims are related, and nobody has said how. |

An edge runs from the claim that carries it to the claim it names, and that claim's author is the one speaking. `because` is a claim's own footing. `supports` is backing that arrives from someone else's claim.

Each verb has a written test that tells it from its nearest neighbour, in [Verbs](https://github.com/griggz/lekton/blob/main/docs/verbs.md). The verbs are declared, not enforced: a kind may name one of its own, as `Bet` does with `backs`. A template may declare one as a narrower form of a core verb, and readers then find the edge under both.

The set was held up against five bodies of research on how statements relate. The report and its source notes are in [`research/`](https://github.com/griggz/lekton/tree/main/research).

## Structure decides, not the label

`check` reports what a claim is by what it carries. It never raises on a claim that falls short.

```python
from lekton import check, promote

alternative = Thought(
    record=Record(author="wayne"),
    body="A read-only SQL tool with the same gating could replace it.",
    about=["traverse tool"],
)
decision = promote(
    thought, Decision,
    body="Retire the traverse tool in the Postgres port.",
).with_link("passed_over", alternative)

report = check(decision, known=[alternative])
report.fits        # True: it passed something over
report.complete    # False
report.owed        # ('because: thought', 'resolves: question')
```

A report separates four things:

| Field | Meaning |
|---|---|
| `missing` | Fields or parts it lacks. Without them it is not this kind |
| `owed` | Required edges not in place. It is this kind, but incomplete |
| `unverified` | Edges that exist but point at claims that could not be looked up |
| `revised` | Linked claims that now have a newer version than the one pinned, and sources that changed since they were read |

A claim can be filed as a kind before its structure shows it: a decision recorded before anyone wrote down what it passed over. The label is kept on the record as `filed_as`, `read` holds the claim as that kind, and the report says it is presumed until the part is linked.

```python
from lekton import read

filed = read({
    "kind": "decision",
    "record": {"author": "wayne"},
    "body": "Retire the traverse tool in the Postgres port.",
    "about": ["traverse tool"],
})

report = check(filed)
report.fits        # False: nothing passed over yet
report.presumed    # True: filed as a decision, not yet shown to be one
```

A thought nobody filed as a decision is never presumed to be one, and a presumed claim does not fill a role in another claim.

Related functions:

- `promote(thought, Kind, **adds)` makes a new claim with its own record and an `evolved_from` edge. The thought is left alone. Parts are edges, so add them afterwards with `with_link`.
- `with_link(verb, to, basis=..., by=...)` records how an edge is known, with the same `stated` or `inferred` an assertion uses, and who drew it. An edge nobody examined claims nothing. The library keeps no weights; a graph that scores its edges carries the score on the `Link` as an extra field.
- `qualifies(claim)` returns the most specific kinds a claim's structure fits.
- `read(data)` builds a claim as the kind it was filed as, or as the most specific known kind its structure fits when that goes further. A kind this process has never seen comes back as its nearest known ancestor, extra fields intact.
- `status(question, claims)` returns `open` or `answered`. It is worked out from edges every time and never stored.
- `pointing_at(claim, claims)` returns the claims that carry an edge to this one, grouped by verb: who backs it, who disputes it, what stands on it, what replaced it. `stands(claim, claims)` is true until something supersedes it.
- `reading(claim, known=claims)` returns all of it in one place: every kind the claim is, what it was filed as, what it is to each claim that points at it, and whether it stands. A claim can be two kinds at once, and a reason to one claim while it is a rejected alternative to another.

## Sources

A source is the material a claim came out of: a session, a meeting transcript, a thread, a document, a record. It is not a claim. Nobody disputes a transcript, only what was said in it. It is held once, and each claim drawn out of it keeps a pointer to the spot it was said.

```python
from lekton import MeetingTranscript, drawn_from

call = MeetingTranscript(
    system="notetaker", key="2026-12-14-planning", content_hash="a41f"
)
claim = Thought(
    record=Record(author="dana", captured_from=call.ref(at="00:14:32")),
    body="We will stop sending the weekly PDF report.",
    about=["weekly report"],
)

drawn_from(call, [claim])["captured_from"]    # everything said in that meeting
```

Every source carries a kind, the system it lives in, a key, a link to the material, and a content hash. Five kinds ship, sorted by the sort of material and not by the app that holds it: `Session`, `MeetingTranscript`, `Thread`, `Document`, and `DataRecord`. Subclass `Source` or declare one in a template for a kind of your own, or use a plain `Source` with any kind and whatever fields you need.

The pointer is pinned to the content it read. Pass the sources to `check` and a source that has changed since shows up in `revised`. Plain text still works in both `captured_from` and `sourced_from`. More in [Sources](https://github.com/griggz/lekton/blob/main/docs/sources.md).

## Kinds as data

A kind can be written out as a template and built back from one, with no code.

```python
from lekton import to_yaml, load_kinds

print(to_yaml(Question, Decision))
```

```yaml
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
```

`to_yaml` writes a template closed: a decision brings the question it resolves, so what it writes loads on its own. The shipped kinds are in this format at `lekton/kinds.yaml`, and a template of yours can name them without declaring them.

```python
built = load_kinds("""
hazard:
  specializes: thought
  adds:
    likelihood: low|medium|high
    impact: text
""")
Hazard = built["hazard"]
```

Types: `text`, `integer`, `number`, `boolean`, `date`, `datetime`, a list `[text]`, or a choice `a|b|c`. A trailing `?` marks a field optional. A required text or list field must not be empty.

Two templates written apart may use one name for different kinds. A `namespace` line keeps them apart in one process:

```yaml
namespace: acme
risk:
  specializes: thought
  adds:
    severity: text
```

This declares `acme.risk`, which is its name on every claim filed as one. A kind with no namespace keeps its plain name. More in [Template format](https://github.com/griggz/lekton/blob/main/docs/template-format.md#namespaces).

A template can also declare kinds of source and narrower forms of the core verbs. `load_template` returns everything it declares.

```python
from lekton import load_template

template = load_template("""
sources:
  voice_memo:
    specializes: source
    adds:
      seconds: integer
verbs:
  corrects:
    narrower_than: supersedes
    means: This claim replaces that one, which was wrong when it was said.
""")
VoiceMemo = template.sources["voice_memo"]
```

A claim that something `corrects` is superseded, so it no longer stands. More in [Template format](https://github.com/griggz/lekton/blob/main/docs/template-format.md).

## Rules the library enforces

1. A claim is about at least one thing.
2. A kind adds to its parent. Redefining an inherited field is an error.
3. A composite names at least one role, and a claim fills a role with edges to claims of that kind, as many as the role asks for. Without them, the claim is not that kind.
4. A required edge is a completeness check, not a gate. A decision with no question is still a decision.
5. A kind that adds nothing required cannot be told from its parent by structure, so `qualifies` and `read` never guess it. `read` returns one only for a claim filed as that kind.
6. An `unstated` modality carries no basis.
7. A label is kept and never makes a claim fit. A claim filed as a kind its structure does not show is held as that kind and reported as presumed. Where structure fits more than one kind, the label says which.

## Not here yet

- Whether an instruction was followed. An instruction says what would count as following it; nothing yet works out from other claims whether anyone did.
- For verbs: an agreed word for reading an edge backwards, and a way to dispute an edge. See [Verbs](https://github.com/griggz/lekton/blob/main/docs/verbs.md).
- Storage, a graph, or an MCP server. This is the model layer only.
- Versioning beyond the pin on an edge.
- Versions of a kind's own definition.
- Reference types for a person and a thing. They are plain text for now.
- For sources: a structured way to name the spot inside one.

## For agents

lekton is meant to be picked up by an agent working for a person, as much as by the person.

| If you are | Start here |
|---|---|
| An agent that needs the docs | [`llms.txt`](https://github.com/griggz/lekton/blob/main/llms.txt), an index of every page as Markdown |
| An agent recording claims for someone | [`skills/lekton/SKILL.md`](https://github.com/griggz/lekton/blob/main/skills/lekton/SKILL.md) |
| Wiring lekton into tool calls or structured output | [Using lekton from an agent](https://github.com/griggz/lekton/blob/main/docs/agents.md) |
| Working on this repository | [`AGENTS.md`](https://github.com/griggz/lekton/blob/main/AGENTS.md) |

More in [`docs/`](https://github.com/griggz/lekton/tree/main/docs), and runnable scripts in [`examples/`](https://github.com/griggz/lekton/tree/main/examples).

## Development

```bash
uv sync
```

```bash
uv run pytest
```

## License

Apache-2.0. See [LICENSE](https://github.com/griggz/lekton/blob/main/LICENSE).
