# Sources

A source is the material a claim came out of: a session, a meeting transcript, a thread, a document, a record in some system. It is held once. Each claim drawn out of it keeps the words that were said and a pointer to where they were said.

## What a source is not

| It is not | Because |
|---|---|
| A claim | Nobody disputes a transcript. They dispute what was said in it, and that is a claim with its own author |
| A thing a claim is about | What a claim came out of and what it is about are separate questions. One goes on the record, the other in `about` |
| The material | lekton holds where the material is and what it hashed to. It never holds the text |

A meeting is a thing: an event that happened, which claims can be about. Its transcript is a source.

## What every source carries

| Field | Meaning |
|---|---|
| `kind` | What sort of material it is. Set by the class for a declared kind |
| `system` | Where it lives: the app or the store |
| `key` | Which one, stable within its system |
| `uri` | How to open the full material. Optional |
| `content_hash` | What the material hashes to now. Optional |

A source is identified by its `system` and `key` together.

A source's kind is a fact about it, recorded once. A claim's kind is read from its structure each time. The difference is deliberate: people differ on what a decision is, and nobody differs on whether something is a transcript.

## The shipped kinds

The kinds are sorted by what sort of material it is, not by the app that holds it. Two notetakers both make a meeting transcript, and the app is the `system`.

| Kind | Name | What it is | Tell it from | Adds |
|---|---|---|---|---|
| `Session` | `session` | A working session between a person and a model | A thread: its turns were written to a model, not to other people | `project` |
| `MeetingTranscript` | `meeting_transcript` | What was said aloud in a meeting, taken down | A thread: it was spoken first and written second | `meeting`, `participants` |
| `Thread` | `thread` | Messages people wrote to each other, in order | A document: it was written a turn at a time by more than one person | `channel`, `participants` |
| `Document` | `document` | A body of text written to be read as a whole | A data record: it is prose with an author | `title`, `author` |
| `DataRecord` | `data_record` | An entry in a system of record: a CRM record, a table row, a data asset | A document: it is fields and values a system keeps | `table` |

Every added field is optional.

## A kind of your own

Subclass `Source` to declare a kind. It adds fields and never redefines one.

```python
from lekton import Source

class VoiceMemo(Source):
    seconds: int
```

The same kind in a [template](template-format.md#kinds-of-source), with no code:

```yaml
sources:
  voice_memo:
    specializes: source
    adds:
      seconds: integer
```

`load_template` builds it and returns it under `sources`. From then on `read_source` knows it by name.

For material you have not declared a kind for, use a plain `Source`. It takes any `kind` and keeps fields it does not know.

```python
episode = Source(kind="podcast", system="feed", key="ep-12", episode=12)
```

`read_source(data)` builds a source as the kind it names. A kind this process has never seen comes back as a plain `Source` with its kind and every field intact.

## Pointing a claim at a source

A claim does not hold its source. It holds a `SourceRef`, a pointer.

| Field | Meaning |
|---|---|
| `system`, `key` | Which source |
| `at` | Where inside it: a timestamp, a message, a line range, in whatever form the system uses. Optional |
| `content_hash` | What the source hashed to when the claim was drawn from it. Optional |

`source.ref(at=...)` makes one, pinned to the source as it reads now.

A claim points at sources in two places:

| Field | Holds | How many |
|---|---|---|
| `record.captured_from` | The source the claim was made from | One |
| `sourced_from` | Sources cited as evidence | Any number |

```python
from lekton import MeetingTranscript, Record, Thought

call = MeetingTranscript(system="notetaker", key="2026-12-14-planning", content_hash="a41f")

claim = Thought(
    record=Record(author="dana", captured_from=call.ref(at="00:14:32")),
    body="We will stop sending the weekly PDF report.",
    about=["weekly report"],
)
```

Both fields still take plain text, for when nobody recorded more than a name. Pass a `Source` itself and the claim keeps a pointer to it.

The pointer has the shape of the specific resource in the W3C [Web Annotation Data Model](https://www.w3.org/TR/annotation-model/): a source, a selector for the part of it, and a state for the version read. The exact words are the claim's own `body`.

## Reading claims by their source

`drawn_from(source, known)` returns the claims that point at a source.

| Key | Holds |
|---|---|
| `captured_from` | The claims made from it: everything said in one meeting |
| `sourced_from` | The claims that cite it as evidence |

Every claim is listed, standing or not. A claim that names its source in plain text is not found, because text has no identity to match.

## A source that changed

A pointer is pinned to the content it read, the way an edge is pinned to a claim's version. Pass the sources to `check` and a pointer whose source now hashes differently is listed in `Report.revised`.

```python
corrected = call.model_copy(update={"content_hash": "b7c2"})
check(claim, sources=[corrected]).revised
# ('captured_from: notetaker 2026-12-14-planning read at a41f, now b7c2',)
```

It says the material changed. It does not say the claim is wrong: the part it read may be untouched. A pointer with no pin, a source with no hash, and a source nobody supplied each say nothing.

## Not here yet

- A structured `at`. It is free text, so two systems may spell the same spot differently.
- Fetching or hashing the material. A graph supplies the hash.
- A reduced form of a source for a claim shared with people who cannot open the material.
- When the material is from. A plain date rides along as an extra field for now.
