# Verbs

A verb is the word for an edge from one claim to another. A kind is told apart mostly by what it points at, so the verbs carry most of the meaning.

There are nine core verbs. `verbs()` returns them as data, each with what it means and the test that tells it from its nearest neighbour.

```python
from lekton import verbs

for verb in verbs().values():
    print(verb.name, "-", verb.means)
```

## Reading an edge

An edge runs from the claim that carries it to the claim it names. Read it in that order: "this claim `because` that claim."

The claim that carries the edge is also who is speaking. `because` sits on a claim as its author's own footing. `supports` sits on someone else's claim and points back.

To read an edge from the other end, use `pointing_at(claim, known)`. It returns the claims that carry an edge to this one, grouped by verb.

```python
from lekton import pointing_at

found = pointing_at(position, everything)
found.get("supports", [])   # the claims that back it
found.get("disputes", [])   # the claims that take issue with it
found.get("because", [])    # the claims that stand on it
```

What points at a claim says where it stands. It does not change what the claim is.

## The nine

| Verb | Read it as | How to tell it apart |
|---|---|---|
| `because` | This claim stands on that one. | If that claim were withdrawn, this one would owe a new footing. It is the author's own footing, whether a reason for acting or grounds for believing. |
| `supports` | This claim backs that one, with grounds of its own. | If this claim were withdrawn, that one would still stand. Agreement that brings no grounds is not support. |
| `disputes` | This claim takes issue with that one. | It runs one way, from the challenger to what it challenges. Two claims that cannot both hold dispute each other: two edges. |
| `responds_to` | This claim is offered in answer to that one. | It replies; it need not settle anything. An option floated against a question responds to it. |
| `resolves` | This claim settles that question. | Every claim that resolves a question also responds to it. Whether it settles the question is someone's judgment, so say who drew the edge. |
| `supersedes` | This claim replaces that one, which no longer stands. | The older claim is kept and stops standing. Replacing a claim is not disputing it: what was right and is now out of date was not wrong. |
| `evolved_from` | This claim is a later form of the same idea. | The earlier claim may still stand. Name only the immediate predecessor. Building on a different idea is `because`. |
| `passed_over` | This decision chose something else over that claim. | It runs from a decision to an alternative it rejected. The reason for rejecting it is a claim of its own. |
| `relates_to` | These two claims are related, and nobody has said how. | It means the relation is not established, not that there is none. Use it in place of a guess. |

`resolves` is a narrower form of `responds_to`. `relates_to` is the only verb that reads the same in both directions.

## Which verb, when two seem to fit

| The choice | The test |
|---|---|
| `because` or `supports` | Whose claim carries the edge, and what happens on withdrawal. The author's own footing is `because`. Backing that arrived separately is `supports`. |
| `because` or `evolved_from` | A different idea this one stands on is `because`. An earlier form of this same idea is `evolved_from`. |
| `supersedes` or `disputes` | `supersedes` retires the older claim. `disputes` leaves both standing and marks the disagreement. |
| `supersedes` or `evolved_from` | `supersedes` says the older claim no longer holds. `evolved_from` says only where this one came from. |
| `responds_to` or `resolves` | Use `resolves` when the question is settled by it. Otherwise `responds_to`. |
| Any verb or `relates_to` | If you would be guessing, use `relates_to`. |

## What is not a verb

- **Agreement with nothing added.** "I agree" is a fact about a speaker. Recording it as `supports` would say grounds were offered when none were.
- **Builds on.** Standing on someone else's claim is `because`. A reworked form of the same idea is `evolved_from`.
- **Kinds of grounds.** A reason for acting and evidence for believing are both `because`. The kinds of claim at each end say which it is.
- **Kinds of dispute.** Attacking a conclusion and attacking the step that led to it are both `disputes`.
- **Conditions and order in time.** A condition is a field on the claim. Order comes from `recorded_at` and `valid_at`.

## Declared, not enforced

The core verbs are a vocabulary. `Link.verb` is plain text, and nothing rejects a verb that is not on the list.

A kind may declare a verb of its own in `composed_of` or `requires`, such as `seen_in` for a regularity or `backs` for a bet. Reach for a core verb first, so that two graphs mean the same thing by the same word.

## A narrower verb of your own

When your verb is a more exact form of a core one, say so in a [template](template-format.md#narrower-verbs). A reader who has never seen the word can still read the edge as the core verb.

```yaml
verbs:
  corrects:
    narrower_than: supersedes
    means: This claim replaces that one, which was wrong when it was said.
    test: If the older claim was right and is now out of date, it is supersedes.
```

`load_template` declares it for the process, and `declared_verbs()` lists what has been declared. `verbs()` still returns the nine.

`pointing_at` then lists the edge under both verbs, the way it lists `resolves` under `responds_to`. A claim that something `corrects` no longer stands. `check` does not widen a verb: a role or an owed edge is filled only by the verb it names.

A verb is narrower than one core verb, and that verb is not itself narrower. A test is worth writing even though the library does not ask for one: it is what lets two people use the word the same way.

## How kinds use them

The shipped kinds are made of core verbs and nothing else.

| Kind | Made of | Owes |
|---|---|---|
| `Decision` | `passed_over` | `because`, `resolves` |
| `Question` | Nothing. It is told apart by a field | Nothing |
| `Instruction` | Nothing. It is told apart by a field | Nothing |

A question's status is worked out from the `resolves` edges that point at it, less any that a later claim `supersedes`. That is `pointing_at` with one verb picked out.

## Where this set came from

The nine were held up against five bodies of research: discourse coherence, argumentation, citation typing, truth maintenance and provenance, and ontology design. The report and its source notes are in [`research/claim-relation-verbs/`](../research/claim-relation-verbs/report.md).

Three findings shaped the set:

- **Direction is what people and models label reliably.** For or against holds up. Finer splits mostly do not.
- **A small set does not buy agreement. A written test does.** That is why each verb has one.
- **The edge says one claim bears on another. The claims say what kind of bearing.** That is why reasons and evidence share a verb.

## Not here yet

- **Reserved names for the reverse direction.** One direction is stored, and `pointing_at` reads it from the other end. There is no agreed word yet for `because` read backwards.
- **Disputing an edge.** An edge cannot be the target of another edge. To dispute that one claim supports another, state it as a claim and dispute that.
- **Grounds that work together.** Two `because` edges do not say whether both are needed or either would do.
