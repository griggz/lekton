"""lekton: claim kinds built from one primitive.

A thought is the primitive. Every other kind is a thought plus something:
fields it adds (is-a), claims it is made of, each in a named role
(composed_of), or an edge it owes (requires).

    from lekton import Thought, Question, Decision
"""

from .check import (
    Reading,
    Report,
    check,
    pointing_at,
    qualifies,
    read,
    reading,
    resolved_by,
    stands,
    status,
)
from .declare import closure, declare, load_kind, load_kinds, to_yaml
from .kinds import Decision, Question
from .promote import promote
from .registry import kinds
from .relations import Role, composed_of, requires
from .thought import About, Assertion, Link, Record, Ref, Thought
from .vocabulary import Verb, verbs

__all__ = [
    "About",
    "Assertion",
    "Decision",
    "Link",
    "Question",
    "Reading",
    "Record",
    "Ref",
    "Report",
    "Role",
    "Thought",
    "Verb",
    "check",
    "closure",
    "composed_of",
    "declare",
    "kinds",
    "load_kind",
    "load_kinds",
    "pointing_at",
    "promote",
    "qualifies",
    "read",
    "reading",
    "requires",
    "resolved_by",
    "stands",
    "status",
    "to_yaml",
    "verbs",
]
