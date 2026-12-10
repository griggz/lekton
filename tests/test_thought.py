from __future__ import annotations

import pytest
from pydantic import ValidationError

from lekton import Assertion, Decision, Question, Record, Thought, kinds

from .conftest import Bet, Position, Risk


def test_a_thought_needs_an_author_a_body_and_one_thing_it_is_about():
    with pytest.raises(ValidationError):
        Thought(record=Record(author="wayne"), body="Nothing to hang this on.", about=[])


def test_plain_strings_are_read_as_things(thought):
    assert [a.thing for a in thought.about] == ["traverse tool", "Postgres port", "Cypher"]
    assert thought.about[0].role == "subject"
    assert thought.about[1].role is None


def test_a_role_without_an_assertion_is_refused():
    with pytest.raises(ValidationError, match="only means something"):
        Thought(
            record=Record(author="wayne"),
            body="The traverse tool exists.",
            about=[{"thing": "traverse tool", "role": "subject"}],
        )


def test_modality_is_unstated_until_someone_says_otherwise():
    # The default must never claim firm footing for a claim nobody examined.
    assertion = Assertion(predicate="is never used by me")
    assert assertion.modality == "unstated"
    assert assertion.basis is None


def test_basis_says_how_the_modality_is_known(thought):
    assert thought.assertion.modality == "hypothesis"
    assert thought.assertion.basis == "stated"
    guessed = Assertion(predicate="is never used", modality="hypothesis", basis="inferred")
    assert guessed.basis == "inferred"


def test_an_unstated_modality_cannot_carry_a_basis():
    with pytest.raises(ValidationError, match="has no basis"):
        Assertion(predicate="is never used", basis="inferred")


def test_a_questions_assertion_is_unstated(question):
    # A question asserts nothing until its blank is filled.
    asked = question.model_copy(
        update={"assertion": Assertion(predicate="comes along in the port")}
    )
    assert asked.assertion.modality == "unstated"
    assert asked.assertion.value is None


def test_kind_names_come_from_the_class():
    assert Thought.kind_name() == "thought"
    assert Decision.kind_name() == "decision"
    assert Thought.parent() is None
    assert Decision.parent() is Thought
    assert set(Question.adds()) == {"settled_by", "owner"}


def test_every_defined_kind_is_findable_by_name():
    found = kinds()
    assert found["thought"] is Thought
    assert found["question"] is Question
    assert found["bet"] is Bet


def test_building_a_kind_files_it_as_that_kind(thought, question):
    assert question.record.filed_as == "question"
    # No one has called a plain thought anything.
    assert thought.record.filed_as is None


def test_filing_does_not_change_a_record_shared_between_claims():
    shared = Record(author="wayne")
    asked = Question(
        record=shared,
        body="Does the traverse tool come along?",
        about=["traverse tool"],
        settled_by="A call on whether to port it.",
    )
    assert asked.record.filed_as == "question"
    assert shared.filed_as is None


def test_a_label_already_on_the_record_is_left_alone():
    # A claim filed as a kind this process cannot build is held as what it
    # can be, and keeps the name it came in under.
    held = Question(
        record=Record(author="wayne", filed_as="open_question"),
        body="Does the traverse tool come along?",
        about=["traverse tool"],
        settled_by="A call on whether to port it.",
    )
    assert held.record.filed_as == "open_question"


def test_a_kind_may_not_redefine_what_it_inherits():
    with pytest.raises(TypeError, match="redefines body"):

        class Shout(Thought):
            body: int


def test_a_kind_with_no_required_addition_is_not_distinct():
    assert Risk.is_distinct()
    assert Bet.is_distinct()
    assert not Position.is_distinct()


def test_an_edge_says_how_it_is_known_and_who_drew_it(decision, question):
    # The default claims nothing, as modality does on an assertion.
    assert decision.links[0].basis is None
    assert decision.links[0].by is None

    stated = decision.with_link("resolves", question, basis="stated")
    inferred = decision.with_link("resolves", question, basis="inferred", by="extractor v3")
    assert stated.links[-1].basis == "stated" and stated.links[-1].by is None
    assert inferred.links[-1].by == "extractor v3"

    # A graph's own score on an edge rides along; the library keeps no scale of its own.
    raw = {**inferred.links[-1].model_dump(), "score": 0.6}
    from lekton import Link

    assert Link.model_validate(raw).model_dump()["score"] == 0.6
    assert "score" not in Link.model_fields


def test_linking_returns_a_copy(decision, question):
    before = list(decision.links)
    linked = decision.with_link("resolves", question)
    assert decision.links == before
    assert linked.linked("resolves") == [question.ref()]
    assert len(linked.links) == len(before) + 1
