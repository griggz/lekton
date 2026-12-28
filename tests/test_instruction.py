"""An instruction can be followed or refused. Structure tells it from an assertion."""

from __future__ import annotations

import pytest

from lekton import Decision, Instruction, Record, Thought, check, promote, qualifies, read, reading


@pytest.fixture
def send() -> Instruction:
    return Instruction(
        record=Record(author="dana"),
        body="Send the agenda the day before.",
        about=["demos"],
        followed_when="The agenda went out the day before the demo.",
    )


@pytest.fixture
def seen() -> Thought:
    return Thought(
        record=Record(author="dana"),
        body="Every demo that went well, the agenda went out the day before.",
        about=["demos"],
    )


def test_structure_tells_an_instruction_from_an_assertion(send, seen):
    unlabelled = send.model_dump()
    unlabelled["record"]["filed_as"] = None
    assert qualifies(unlabelled) == [Instruction]
    assert type(read(unlabelled)) is Instruction
    assert check(send).complete
    assert not check(seen, Instruction).fits


def test_an_instruction_filed_without_what_counts_as_following_it_is_presumed(send):
    bare = send.model_dump(exclude={"followed_when"})
    held = read(bare)
    report = check(held, Instruction)
    assert type(held) is Thought
    assert held.record.filed_as == "instruction"
    assert report.presumed and report.missing == ("followed_when",)


def test_an_empty_followed_when_counts_as_missing(send):
    assert check({**send.model_dump(), "followed_when": ""}, Instruction).missing == ("followed_when",)


def test_a_thought_already_recorded_is_promoted_to_an_instruction_and_left_alone(seen, send):
    noted = Thought(record=Record(author="dana"), body=send.body, about=["demos"])
    marked = promote(noted, Instruction, followed_when=send.followed_when)
    assert check(marked).complete
    assert marked.linked("evolved_from") == [noted.ref()]
    assert qualifies(noted) == [Thought]


def test_a_decision_can_be_an_instruction_too(decision, alternative):
    both = Decision.model_validate(
        {**decision.model_dump(), "followed_when": "The port ships without the tool."}
    )
    assert set(reading(both, known=[alternative]).kinds) >= {"decision", "instruction"}
    assert type(read(both, known=[alternative])) is Decision
