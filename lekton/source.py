"""The source: the material a claim came out of.

A source is not a claim. Nobody disputes a transcript; they dispute what
was said in it, and that is a claim with an author of its own. It is not
listed in `about` either: what a claim came out of and what it is about
are separate questions, kept in separate places.

lekton holds a pointer to the material and never the material itself.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from typing import Any, ClassVar

from pydantic import BaseModel, ConfigDict, Field, model_validator


class SourceRef(BaseModel):
    """A pointer from a claim to a source, pinned to the content it was read at.

    `system` and `key` say which source. `at` says where inside it: a
    timestamp, a message, a line range, in whatever form the system uses.
    `content_hash` is what the source hashed to when the claim was drawn
    from it, the way a `Ref` pins a claim's version. Left unset, nobody
    recorded it, and nothing can be said about whether the source has
    changed since.

    The shape is the specific resource of the W3C Web Annotation Data
    Model: a source, a selector for the part of it, and a state for the
    version read. The exact words are the claim's own `body`.
    """

    system: str = Field(min_length=1)
    key: str = Field(min_length=1)
    at: str | None = None
    content_hash: str | None = None


class Source(BaseModel):
    """The material itself: a session, a transcript, a thread, a document, a record.

    Subclass it to make a kind of source: a subclass adds fields and never
    redefines one. A plain `Source` takes any `kind` and keeps fields it
    does not know, for material none of the declared kinds describe.

    A source's kind is a fact about it, recorded once. A claim's kind is
    read from its structure each time. The difference is deliberate:
    people differ on what a decision is, and nobody differs on whether
    something is a transcript.
    """

    model_config = ConfigDict(extra="allow")

    kind: str = ""  # filled in by the class; a plain source may name any
    system: str = Field(min_length=1)  # where it lives: the app or the store
    key: str = Field(min_length=1)  # which one, stable within its system
    uri: str | None = None  # how to open the full material
    content_hash: str | None = None  # what the material hashes to now

    # Set by load_template when the kind's name does not come from a class name.
    __kind__: ClassVar[str | None] = None

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs: Any) -> None:
        # The same rule a claim kind follows: add to the parent, never redefine it.
        super().__pydantic_init_subclass__(**kwargs)
        parent = next(b for b in cls.__mro__[1:] if isinstance(b, type) and issubclass(b, Source))
        own = set(cls.__dict__.get("__annotations__", {}))
        clashes = sorted(own & set(parent.model_fields))
        if clashes:
            raise TypeError(
                f"{cls.__name__} redefines {', '.join(clashes)}. "
                f"A kind of source adds fields to {parent.kind_name()}; "
                "it does not change the ones it inherits."
            )

    @model_validator(mode="after")
    def _a_declared_kind_names_itself(self) -> Source:
        named = type(self).kind_name()
        if not self.kind:
            self.kind = named
        elif type(self) is not Source and self.kind != named:
            raise ValueError(f"a {named} cannot be recorded as a {self.kind}")
        return self

    @classmethod
    def kind_name(cls) -> str:
        """The kind's name: `MeetingTranscript` is `meeting_transcript`. The plain source is `source`."""
        declared = cls.__dict__.get("__kind__")
        if declared:
            return declared
        return re.sub(r"(?<!^)(?=[A-Z])", "_", cls.__name__).lower()

    def ref(self, at: str | None = None) -> SourceRef:
        """A pointer to this source as it reads now. `at` names the spot inside it."""
        return SourceRef(system=self.system, key=self.key, at=at, content_hash=self.content_hash)


# The shipped kinds are sorted by what sort of material it is, not by the
# app that holds it. Two notetakers both make a meeting transcript, and
# the app is the `system`. Each docstring says how to tell the kind from
# the one it is most often mistaken for.


class Session(Source):
    """A working session between a person and a model.

    Its turns were written to a model. People writing to each other is a thread.
    """

    project: str | None = None  # the workspace or project it ran in


class MeetingTranscript(Source):
    """What was said aloud in a meeting, taken down.

    It was spoken first and written second. The meeting itself is a
    thing: an event that happened, which claims can be about.
    """

    meeting: str | None = None  # the event it is a record of
    participants: list[str] = Field(default_factory=list)


class Thread(Source):
    """Messages people wrote to each other, in order: a chat thread, an email chain.

    It was written a turn at a time by more than one person. One body of
    text written to be read whole is a document.
    """

    channel: str | None = None  # the channel, mailbox, or list it ran in
    participants: list[str] = Field(default_factory=list)


class Document(Source):
    """A body of text written to be read as a whole: a doc, a page, a file.

    It is prose with an author. An entry with named fields in a system of
    record is a data record.
    """

    title: str | None = None
    author: str | None = None


class DataRecord(Source):
    """An entry in a system of record: a CRM record, a table row, a data asset.

    It is fields and values a system keeps, not prose. The `key` is the
    entry, and `table` is what it is an entry in.
    """

    table: str | None = None  # the table, object type, or collection


def source_kinds() -> dict[str, type[Source]]:
    """Every kind of source the process knows, the plain source first. A later kind with the same name wins."""
    found: dict[str, type[Source]] = {Source.kind_name(): Source}
    queue: list[type[Source]] = [Source]
    while queue:
        for sub in queue.pop(0).__subclasses__():
            found[sub.kind_name()] = sub
            queue.append(sub)
    return found


def read_source(
    data: Source | Mapping[str, Any],
    *,
    kinds: Iterable[type[Source]] | None = None,
) -> Source:
    """Build a source as the kind it names.

    A kind this process has never seen comes back as a plain `Source`
    with its kind and every field intact. Raises if the data is not a
    source, or does not fit the kind it names.
    """
    payload = data.model_dump() if isinstance(data, Source) else dict(data)
    pool = {k.kind_name(): k for k in kinds} if kinds is not None else source_kinds()
    kind = pool.get(payload.get("kind") or "", Source)
    return kind.model_validate(payload)


__all__ = [
    "DataRecord",
    "Document",
    "MeetingTranscript",
    "Session",
    "Source",
    "SourceRef",
    "Thread",
    "read_source",
    "source_kinds",
]
