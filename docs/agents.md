# Using lekton from an agent

lekton is built to sit between a model and a store of claims. The model proposes a claim, lekton says what it is and what is missing, and the result goes back to the model or to the person it works for.

## The loop

1. **Hand the model a schema.** Every kind is a Pydantic model, so `Kind.model_json_schema()` is a JSON Schema you can use as a tool's input schema or as a structured-output format. A kind made of other claims, such as a decision, needs those claims too: ask for a list per role, using the same schema, and read the roles off `Kind.composition()` and `Kind.requirements()`.
2. **Take what comes back as data.** Keep the label the model put on it, as a `kind` key, and do not trust it. Build each part as a claim and link it to the main claim with the role's verb.
3. **Run `check`** with the parts in `known`. It never raises on a claim that falls short. It returns a `Report`.
4. **Act on the report.** Send `missing` back to the model to fix. If it cannot, store what `read` returns: the kind it was filed as, presumed, or the kind it fits when nobody filed it as anything.

```python
from lekton import Decision, Thought, check, read

schema = Thought.model_json_schema()        # a decision adds no fields of its own
roles = Decision.composition()              # {"passed_over": Thought}: ask for these as claims too

claim, parts = assemble(model_output)       # your code: parts as Thoughts, linked by role
report = check(claim, Decision, known=parts)
if report.fits:
    decision = Decision.model_validate(claim)
else:
    fallback = read(claim, known=parts)     # the kind it was filed as, presumed, or what it fits
    feedback = {name: report.detail[name] for name in report.missing}
```

A runnable version is in [`examples/check_model_output.py`](../examples/check_model_output.py).

## What each part of a report means for an agent

| Report says | What to do |
|---|---|
| `missing` is not empty | It is not this kind. Ask for the missing fields, or store it as a thought |
| `presumed` is true | It was filed as this kind and a field or part is missing. Store it, say it is presumed, and go and look for what is missing |
| `owed` is not empty | It is this kind, with an edge outstanding. Store it and say what is owed |
| `unverified` is not empty | An edge points at a claim you did not pass in `known`. Look it up and check again |
| `revised` is not empty | Something this claim rests on has changed since. Tell the person |

## Where a claim stands

`check` says what a claim is. `pointing_at(claim, known)` says where it stands: the claims that back it, dispute it, stand on it, or replaced it, grouped by verb. Use it before you tell a person a claim is settled or uncontested. `stands(claim, known)` is true until something supersedes it.

Nothing another claim attaches changes what a claim is. Do not relabel a claim because of what points at it.

`reading(claim, known=...)` returns the whole picture at once: every kind the claim is, what it was filed as, whether that is presumed, what points at it, and whether it stands. A claim may be more than one kind. Report all of them; do not pick one.

## Fields the model should not fill

The record is a set of facts about the capture, not content. Set it in your own code:

- `id`: let it generate.
- `record.author`: the person the agent is working for, or the agent itself if it is the one asserting.
- `record.recorded_at`: let it default to now.
- `record.captured_from`: the call, document, or session. When you know which one, build a `Source` for it once and give each claim `source.ref(at=...)` with the spot it was said. Plain text is for when a name is all you have. See [Sources](sources.md).

The model fills `body`, `about`, the `assertion` if there is one, the fields the kind adds, and one claim per part in each role. Each part gets the same record treatment: your code sets who and when.

`model_json_schema()` includes all of these fields and marks `record` as required, so take `id`, `record`, and `links` out of the schema before you hand it to a model. The example does this in four lines.

## Being honest on someone's behalf

These are judgment calls the library leaves to you. It will not catch them.

- **Do not invent a claim to fill a role.** If nothing was passed over and the person still called it a decision, file it as one and leave the part missing: the report says it is presumed. If no reason was given, the decision owes one; say so instead of writing one.
- **Do not pass a presumed claim off as one that fits.** When you list decisions, say which are presumed.
- **A part is what was said, not a summary of it.** The alternative and the reason are claims with their own `body`, verbatim, so someone can dispute them later.
- **Use a core verb, and do not guess one.** The nine are in [Verbs](verbs.md), each with a test. When you cannot say how two claims relate, use `relates_to`. Do not record bare agreement as `supports`.
- **Say who drew the edge.** When you link a reason to a decision because you read the connection in, set `basis="inferred"` and `by` to yourself. Leave both unset only when you cannot tell. An edge with no basis claims nothing, the same as an unstated modality.
- **Leave modality `unstated` when the speaker gave no sign.** Set `basis` to `stated` only when their own words carried it ("I think", "she told me"), and `inferred` when you read it in.
- **Keep `body` verbatim.** The assertion is where the reduction goes.
- **Promote, do not edit.** When a thought becomes a decision, call `promote`. The thought stays as it was said.
- **An instruction is not an assertion.** Record "send the agenda the day before" as an `Instruction`, and put what would count as following it in `followed_when`. Reword what the speaker said; do not add a condition they did not give.
- **Look for the question first.** A decision owes one. Search the open questions you can see before writing a new one.

## Kinds a person defines

A person can describe a kind in a sentence and an agent can write it as a template:

```yaml
risk:
  specializes: thought
  adds:
    likelihood: low|medium|high
    impact: text
```

`load_kinds` turns that into a working kind at once. A template can also declare a kind of source and a narrower form of a core verb; `load_template` returns all three. See [Template format](template-format.md).

## Installing the skill

`skills/lekton/SKILL.md` carries the guidance on this page in a form coding agents can load. With the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add griggz/lekton --skill lekton
```
