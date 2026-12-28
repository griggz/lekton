"""lekton: claim kinds built from one primitive.

A thought is the primitive. Every other kind is a thought plus something:
fields it adds (is-a), claims it is made of, each in a named role
(composed_of), or an edge it owes (requires).

    from lekton import Thought, Question, Decision, Instruction
"""

from .check import (
    Reading,
    Report,
    check,
    drawn_from,
    pointing_at,
    qualifies,
    read,
    reading,
    resolved_by,
    stands,
    status,
)
from .declare import Template, closure, declare, load_kind, load_kinds, load_template, to_yaml
from .kinds import Decision, Instruction, Question
from .promote import promote
from .registry import kinds
from .relations import Role, composed_of, requires
from .source import (
    DataRecord,
    Document,
    MeetingTranscript,
    Session,
    Source,
    SourceRef,
    Thread,
    read_source,
    source_kinds,
)
from .thought import About, Assertion, Link, Record, Ref, Thought
from .vocabulary import Verb, declared_verbs, verbs

__all__ = [
    "About",
    "Assertion",
    "DataRecord",
    "Decision",
    "Document",
    "Instruction",
    "Link",
    "MeetingTranscript",
    "Question",
    "Reading",
    "Record",
    "Ref",
    "Report",
    "Role",
    "Session",
    "Source",
    "SourceRef",
    "Template",
    "Thought",
    "Thread",
    "Verb",
    "check",
    "closure",
    "composed_of",
    "declare",
    "declared_verbs",
    "drawn_from",
    "kinds",
    "load_kind",
    "load_kinds",
    "load_template",
    "pointing_at",
    "promote",
    "qualifies",
    "read",
    "read_source",
    "reading",
    "requires",
    "resolved_by",
    "source_kinds",
    "stands",
    "status",
    "to_yaml",
    "verbs",
]
