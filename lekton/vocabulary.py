"""The core verbs: the words for an edge from one claim to another.

A kind is told apart mostly by what it points at, so the verbs are where
most of the meaning lives. There are few of them on purpose. A verb is
here only if a written test tells it from its nearest neighbour.

These are declared, not enforced. A kind may name a verb of its own in
`composed_of` or `requires`, and a claim may carry any verb at all. A
template may say that a verb of its own is a narrower form of a core one,
so a reader who has never seen the word still knows what it amounts to.

An edge runs from the claim that carries it to the claim it names. That
is also who is speaking: the author of the claim that carries the edge.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Verb:
    """One verb: a core one, or a narrower one a template declared.

    means           the edge read aloud, from the claim that carries it to the one it names
    test            how to tell it from the verb it is most often mistaken for
    narrower_than   the broader core verb this one is a form of, if any
    symmetric       true when the edge reads the same in both directions

    A verb from a template may leave `means` and `test` empty.
    """

    name: str
    means: str
    test: str
    narrower_than: str | None = None
    symmetric: bool = False


_CORE = (
    Verb(
        "because",
        "This claim stands on that one.",
        "If that claim were withdrawn, this one would owe a new footing. It is the "
        "author's own footing, whether a reason for acting or grounds for believing.",
    ),
    Verb(
        "supports",
        "This claim backs that one, with grounds of its own.",
        "If this claim were withdrawn, that one would still stand. Agreement that "
        "brings no grounds is not support.",
    ),
    Verb(
        "disputes",
        "This claim takes issue with that one.",
        "It runs one way, from the challenger to what it challenges. Two claims that "
        "cannot both hold dispute each other: two edges.",
    ),
    Verb(
        "responds_to",
        "This claim is offered in answer to that one.",
        "It replies; it need not settle anything. An option floated against a question "
        "responds to it.",
    ),
    Verb(
        "resolves",
        "This claim settles that question.",
        "Every claim that resolves a question also responds to it. Whether it settles "
        "the question is someone's judgment, so say who drew the edge.",
        narrower_than="responds_to",
    ),
    Verb(
        "supersedes",
        "This claim replaces that one, which no longer stands.",
        "The older claim is kept and stops standing. Replacing a claim is not "
        "disputing it: what was right and is now out of date was not wrong.",
    ),
    Verb(
        "evolved_from",
        "This claim is a later form of the same idea.",
        "The earlier claim may still stand. Name only the immediate predecessor. "
        "Building on a different idea is `because`.",
    ),
    Verb(
        "passed_over",
        "This decision chose something else over that claim.",
        "It runs from a decision to an alternative it rejected. The reason for "
        "rejecting it is a claim of its own.",
    ),
    Verb(
        "relates_to",
        "These two claims are related, and nobody has said how.",
        "It means the relation is not established, not that there is none. Use it "
        "in place of a guess.",
        symmetric=True,
    ),
)


def verbs() -> dict[str, Verb]:
    """The core verbs, by name."""
    return {verb.name: verb for verb in _CORE}


# Verbs that templates have declared. Kept apart from the core so that
# `verbs()` stays the shared set and never grows by loading a file.
_DECLARED: dict[str, Verb] = {}


def declared_verbs() -> dict[str, Verb]:
    """The narrower verbs templates have declared in this process, by name."""
    return dict(_DECLARED)


def readings(verb: str) -> tuple[str, ...]:
    """Every verb an edge with this one can be read as: itself, then the broader one if it has one."""
    known = verbs().get(verb) or _DECLARED.get(verb)
    if known is None or known.narrower_than is None:
        return (verb,)
    return (verb, known.narrower_than)
