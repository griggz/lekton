"""One claim, read in full: every kind it is, what it was filed as, what
it is to the claims that point at it, and whether it still stands.
"""

from __future__ import annotations

from lekton import Decision, Question, Record, Thought, composed_of, read, reading

from .conftest import Position


class Pledge(Thought):
    """Shares no verb with any other kind in the suite, so it fits nothing by accident."""

    parts = composed_of(pledges=Thought)


# A reading depends on the kinds the reader has declared, and kinds are
# registered per process. Other tests declare kinds with a decision's
# shape, so these tests name the kinds they read with.
OURS = [Thought, Question, Decision, Pledge, Position]


def say(body: str, author: str = "wayne") -> Thought:
    return Thought(record=Record(author=author), body=body, about=["traverse tool"])


def test_a_plain_thought_reads_as_a_thought_nobody_filed(thought):
    found = reading(thought)
    assert found.kinds == ("thought",)
    assert found.filed_as is None
    assert not found.presumed
    assert found.pointed_at == {}
    assert found.stands


def test_one_claim_can_be_two_kinds_at_once(decision, alternative, rationale):
    promise = say("We will ship the replacement before retiring it.")
    both = decision.with_link("pledges", promise)
    found = reading(both, kinds=OURS, known=[alternative, rationale, promise])
    assert set(found.kinds) == {"decision", "pledge"}
    assert not found.presumed


def test_a_reading_depends_on_the_kinds_the_reader_has_declared(decision, alternative, rationale):
    promise = say("We will ship the replacement before retiring it.")
    both = decision.with_link("pledges", promise)
    # A reader who never declared a pledge sees a decision and nothing else.
    found = reading(both, kinds=[Thought, Question, Decision], known=[alternative, rationale, promise])
    assert found.kinds == ("decision",)


def test_a_reading_says_what_a_claim_is_to_the_claims_that_point_at_it(decision, alternative, rationale):
    built_on = Decision(
        record=Record(author="dana"), body="Drop the Cypher docs too.", about=["traverse tool"]
    ).with_link("because", decision)
    objection = say("Finance still calls it nightly.", "lee").with_link("disputes", decision)

    found = reading(decision, kinds=OURS, known=[alternative, rationale, built_on, objection])
    assert found.kinds == ("decision",)
    assert found.pointed_at == {"because": [built_on], "disputes": [objection]}
    assert found.stands  # disputed, and still standing


def test_the_same_claim_is_a_different_thing_to_each_claim_that_points_at_it(thought):
    stands_on_it = say("So we can drop it from the port.").with_link("because", thought)
    chose_otherwise = (
        Decision(record=Record(author="dana"), body="Keep it for one more release.", about=["traverse tool"])
        .with_link("passed_over", thought)
    )
    found = reading(thought, known=[stands_on_it, chose_otherwise])
    # A reason to one claim, a rejected alternative to another, and still one thought.
    assert found.kinds == ("thought",)
    assert found.pointed_at == {"because": [stands_on_it], "passed_over": [chose_otherwise]}


def test_a_claim_filed_ahead_of_its_structure_reads_as_presumed(thought):
    filed = read({**thought.model_dump(), "kind": "decision"})
    found = reading(filed)
    assert found.filed_as == "decision"
    assert found.presumed
    assert found.kinds == ("thought",)  # what its structure shows today


def test_a_label_for_a_kind_structure_cannot_pick_shows_in_the_reading(thought):
    # Position adds nothing required, so structure never guesses it. Filed
    # as one, it is one, and there is nothing left for it to show.
    filed = read({**thought.model_dump(), "kind": "position"})
    found = reading(filed)
    assert found.kinds == ("position",)
    assert not found.presumed
    assert type(filed) is Position


def test_a_kind_this_reader_has_not_declared_is_held_on_the_label_alone(decision, alternative, rationale):
    data = decision.model_dump()
    data["record"]["filed_as"] = "vendor_selection"
    foreign = read(data, kinds=OURS, known=[alternative, rationale])
    found = reading(foreign, kinds=OURS, known=[alternative, rationale])
    assert found.kinds == ("decision",)
    assert found.filed_as == "vendor_selection"
    assert found.presumed


def test_a_superseded_claim_reads_as_no_longer_standing(thought):
    replacement = say("I do not use it, though finance does.").with_link("supersedes", thought)
    found = reading(thought, known=[replacement])
    assert not found.stands
    assert found.pointed_at == {"supersedes": [replacement]}
