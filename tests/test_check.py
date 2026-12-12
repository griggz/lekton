from __future__ import annotations

import pytest
from pydantic import ValidationError

from lekton import Decision, Question, Record, Role, Thought, check, composed_of, qualifies, read, status

from .conftest import Bet, Position


# --- label against structure ------------------------------------------------


def test_a_label_does_not_make_a_claim_fit(thought):
    labelled = {**thought.model_dump(), "kind": "decision"}
    report = check(labelled, Decision)
    assert not report.fits
    assert report.missing == ("passed_over: thought",)


def test_structure_makes_a_decision_whatever_the_label(decision, alternative, rationale):
    # The same content held as a plain thought still qualifies as a decision.
    plain = Thought.model_validate(decision.model_dump())
    parts = [alternative, rationale]
    assert type(plain) is Thought
    assert check(plain, Decision, known=parts).fits
    assert qualifies(plain, known=parts) == [Decision]
    assert type(read(plain, known=parts)) is Decision


def test_a_decision_adds_no_fields_only_roles():
    assert Decision.adds() == {}
    assert Decision.composition() == {"passed_over": Role(Thought)}
    assert Decision.requirements() == {"because": Thought, "resolves": Question}
    assert Decision.is_distinct()


def test_an_empty_required_field_counts_as_missing(question):
    data = {**question.model_dump(), "settled_by": ""}
    assert "settled_by" in check(data, Question).missing


def test_data_that_is_not_a_thought_qualifies_as_nothing():
    assert qualifies({"body": "no record, nothing it is about"}) == []
    with pytest.raises(ValidationError):
        read({"body": "no record, nothing it is about"})


def test_indistinct_kinds_are_never_guessed(thought):
    # Position adds nothing required, so every thought would "be" one.
    assert qualifies(thought) == [Thought]


# --- filed as a kind the structure does not show yet --------------------------


def test_a_claim_filed_as_a_decision_is_held_as_one_and_presumed(thought):
    labelled = {**thought.model_dump(), "kind": "decision"}
    claim = read(labelled)
    assert type(claim) is Decision
    assert claim.record.filed_as == "decision"

    report = check(claim)
    assert not report.fits  # the label did not soften the check
    assert report.presumed
    assert report.missing == ("passed_over: thought",)


def test_a_claim_nobody_filed_is_never_presumed(thought):
    # Without this, every thought would be a decision waiting on its parts.
    report = check(thought, Decision)
    assert not report.filed
    assert not report.presumed
    assert type(read(thought.model_dump())) is Thought


def test_a_presumed_decision_is_shown_once_its_part_is_linked(thought, alternative):
    presumed = read({**thought.model_dump(), "kind": "decision"})
    shown = presumed.with_link("passed_over", alternative)
    report = check(shown, known=[alternative])
    assert report.fits
    assert report.filed
    assert not report.presumed


def test_the_label_survives_storage():
    filed = Decision(
        record=Record(author="wayne"),
        body="Retire the traverse tool in the Postgres port.",
        about=["traverse tool"],
    )
    stored = filed.model_dump(mode="json")
    assert "kind" not in stored  # the class is not in the data; the record carries the label
    back = read(stored)
    assert type(back) is Decision
    assert back == filed


def test_reading_is_not_filing(decision, alternative, rationale):
    # Nobody called this a decision. Its structure shows one, so it is read
    # as one, and its record still says no one filed it.
    unlabelled = decision.model_dump()
    unlabelled["record"]["filed_as"] = None
    claim = read(unlabelled, known=[alternative, rationale])
    assert type(claim) is Decision
    assert claim.record.filed_as is None
    assert not check(claim, known=[alternative, rationale]).filed


def test_a_label_the_fields_cannot_back_stays_on_the_record(thought):
    # Filed as a question with nothing that would settle it. It cannot be
    # held as a question, and the record still says what it was filed as.
    claim = read({**thought.model_dump(), "kind": "question"})
    assert type(claim) is Thought
    assert claim.record.filed_as == "question"
    report = check(claim, Question)
    assert report.presumed
    assert "settled_by" in report.missing


def test_the_record_outranks_a_kind_key(thought):
    data = thought.model_dump()
    data["record"]["filed_as"] = "decision"
    claim = read({**data, "kind": "question"})
    assert claim.record.filed_as == "decision"


def test_a_label_picks_between_kinds_structure_cannot_tell_apart(thought):
    # Position adds nothing required, so structure never guesses it. Filed
    # as one, it is one: there is nothing left for it to show.
    claim = read({**thought.model_dump(), "kind": "position"})
    assert type(claim) is Position
    report = check(claim)
    assert report.fits and not report.presumed


def test_a_label_picks_between_unrelated_kinds_that_both_fit(thought, alternative):
    # Two kinds can share a verb, and then one claim has both shapes. A
    # decision that resolves its question has an answer's shape too.
    class Alarm(Thought):
        parts = composed_of(flags=Thought)

    class Caution(Thought):
        parts = composed_of(flags=Thought)

    flagged = thought.with_link("flags", alternative).model_dump()
    assert set(qualifies(flagged, known=[alternative])) == {Alarm, Caution}

    # Nobody filed it: structure cannot choose, so it is what the two share.
    assert type(read(flagged, known=[alternative])) is Thought

    # Filed as one of them, it is that one.
    for label, kind in (("alarm", Alarm), ("caution", Caution)):
        claim = read({**flagged, "kind": label}, known=[alternative])
        assert type(claim) is kind
        report = check(claim, known=[alternative])
        assert report.fits and not report.presumed


def test_structure_still_goes_further_down_the_line_a_claim_was_filed_on(thought, alternative):
    class Sighting(Thought):
        parts = composed_of(spotted_in=Thought)

    class Echo(Thought):
        parts = composed_of(spotted_in=Thought)

    class ConfirmedSighting(Sighting):
        confirmed_by: str

    seen = {
        **thought.with_link("spotted_in", alternative).model_dump(),
        "confirmed_by": "a second observer",
        "kind": "sighting",
    }
    # It fits an echo and a confirmed sighting. Filed as a sighting, the
    # label rules out the echo and structure carries it to the more specific kind.
    assert type(read(seen, known=[alternative])) is ConfirmedSighting


def test_filed_as_a_kind_is_filed_as_what_that_kind_specializes(thought):
    class Reversal(Decision):
        reverses: str

    claim = read({**thought.model_dump(), "kind": "reversal", "reverses": "the port"})
    assert type(claim) is Reversal
    assert check(claim, Decision).presumed
    assert not check(claim, Question).filed


def test_a_presumed_part_does_not_fill_a_role(thought, risk):
    # A bet resting on a presumed decision has not been shown either.
    presumed = read({**thought.model_dump(), "kind": "decision"})
    bet = (
        Bet(
            record=Record(author="wayne"),
            body="We can drop arbitrary Cypher and nobody will miss it.",
            about=["traverse tool"],
            thesis="No one uses it",
        )
        .with_link("backs", presumed)
        .with_link("exposed_to", risk)
    )
    report = check(bet, known=[presumed, risk])
    assert report.missing == ("backs: decision",)
    assert report.presumed


# --- parts ------------------------------------------------------------------


def test_a_part_we_cannot_see_is_unverified_not_missing(decision):
    # The edge is there. Whether its target is a thought cannot be told.
    report = check(decision)
    assert report.fits
    assert "passed_over: thought" in report.unverified
    assert not report.complete


def test_a_part_that_does_not_fit_its_role_does_not_fill_it(decision, risk):
    def bet(*parts) -> Bet:
        made = Bet(
            record=Record(author="wayne"),
            body="We can drop arbitrary Cypher and nobody will miss it.",
            about=["traverse tool"],
            thesis="No one uses it",
        )
        for verb, part in parts:
            made = made.with_link(verb, part)
        return made

    everything = [decision, risk, *decision_parts(decision)]
    assert check(bet(("backs", decision), ("exposed_to", risk)), known=everything).fits

    # A risk in the `on` role is not a decision, so the role is unfilled.
    report = check(bet(("backs", risk), ("exposed_to", risk)), known=everything)
    assert not report.fits
    assert report.missing == ("backs: decision",)

    # One role filled and the other absent.
    report = check(bet(("backs", decision)), known=everything)
    assert report.missing == ("exposed_to: risk",)


def decision_parts(decision) -> list[Thought]:
    """Stand-ins for a decision's parts, so a check can see past the edge."""
    return [
        Thought(record=Record(author="wayne"), body="a part", about=["traverse tool"]).model_copy(
            update={"id": ref.id}
        )
        for ref in [*decision.linked("passed_over"), *decision.linked("because")]
    ]


def test_a_part_revised_after_the_fact_shows_up_without_changing_the_claim(
    decision, alternative, rationale
):
    newer = alternative.model_copy(
        update={"record": alternative.record.model_copy(update={"version": 2})}
    )
    report = check(decision, known=[newer, rationale])
    assert report.fits
    assert report.revised == (f"passed_over: {alternative.id} pinned at v1, now v2",)


def test_roles_are_inherited_and_added_to(decision):
    class Reversal(Decision):
        parts = composed_of(undoes=Decision)

    assert Reversal.composition() == {"passed_over": Role(Thought), "undoes": Role(Decision)}
    assert Reversal.requirements() == Decision.requirements()


# --- a role that takes more than one claim -----------------------------------


class Pattern(Thought):
    """Recurring means seen in at least two claims."""

    parts = composed_of(seen_in=(Thought, 2))


def sightings(n: int) -> list[Thought]:
    return [
        Thought(record=Record(author="wayne"), body=f"sighting {i}", about=["traverse tool"])
        for i in range(n)
    ]


def pattern(*seen: Thought) -> Pattern:
    made = Pattern(record=Record(author="wayne"), body="It keeps happening.", about=["traverse tool"])
    for claim in seen:
        made = made.with_link("seen_in", claim)
    return made


def test_a_role_with_a_minimum_counts_its_parts():
    assert Pattern.composition() == {"seen_in": Role(Thought, min=2)}
    one, two = sightings(2)
    report = check(pattern(one), known=[one])
    assert not report.fits
    assert report.missing == ("seen_in: thought",)
    assert report.detail["seen_in: thought"] == "needs 2, has 1"
    assert check(pattern(one, two), known=[one, two]).fits


def test_parts_that_cannot_be_seen_may_make_up_the_count():
    one, two = sightings(2)
    # One sighting verified, one edge to a claim not in `known`: cannot be told.
    report = check(pattern(one, two), known=[one])
    assert report.fits
    assert report.unverified == ("seen_in: thought",)


def test_a_part_of_the_wrong_kind_does_not_count_towards_the_minimum(question):
    one = sightings(1)[0]

    class Casebook(Thought):
        parts = composed_of(cases=(Question, 2))

    book = (
        Casebook(record=Record(author="wayne"), body="Cases.", about=["traverse tool"])
        .with_link("cases", question)
        .with_link("cases", one)
    )
    report = check(book, known=[question, one])
    assert report.detail["cases: question"] == "needs 2, has 1"


def test_a_role_takes_at_least_one_claim():
    with pytest.raises(ValueError, match="at least one"):
        Role(Thought, min=0)


# --- required edges ---------------------------------------------------------


def test_a_decision_without_a_question_is_a_decision_that_owes_one(
    decision, alternative, rationale
):
    report = check(decision, known=[alternative, rationale])
    assert report.fits
    assert not report.complete
    assert report.owed == ("resolves: question",)


def test_a_decision_without_a_reason_owes_one(alternative):
    bare = Decision(
        record=Record(author="wayne"),
        body="Retire the traverse tool.",
        about=["traverse tool"],
    ).with_link("passed_over", alternative)
    report = check(bare, known=[alternative])
    assert report.fits
    assert report.owed == ("because: thought", "resolves: question")


def test_a_decision_linked_to_its_question_is_complete(decision, question, alternative, rationale):
    report = check(
        decision.with_link("resolves", question), known=[question, alternative, rationale]
    )
    assert report.complete


def test_an_edge_to_a_claim_we_cannot_see_is_unverified(decision, question, alternative, rationale):
    report = check(decision.with_link("resolves", question), known=[alternative, rationale])
    assert report.fits
    assert report.owed == ()
    assert report.unverified == ("resolves: question",)
    assert not report.complete


def test_resolving_something_that_is_not_a_question_does_not_count(
    decision, thought, alternative, rationale
):
    report = check(decision.with_link("resolves", thought), known=[thought, alternative, rationale])
    assert report.owed == ("resolves: question",)


# --- reading a kind this process has never seen -----------------------------


def test_a_foreign_kind_comes_back_as_its_nearest_known_ancestor(decision, alternative, rationale):
    # Another graph's claim: its record carries no label of ours.
    data = decision.model_dump()
    data["record"]["filed_as"] = None
    foreign = {
        **data,
        "kind": "vendor_selection",
        "vendor": "Postgres",
        "contract_ends": "2027-06-30",
    }
    claim = read(foreign, known=[alternative, rationale])
    assert type(claim) is Decision
    assert claim.record.filed_as == "vendor_selection"  # what it was called is kept
    assert claim.vendor == "Postgres"  # nothing dropped
    assert claim.model_dump()["contract_ends"] == "2027-06-30"


# --- a question's status is worked out, never stored ------------------------


def test_a_question_is_open_until_something_resolves_it(question, decision):
    assert "status" not in Question.model_fields
    assert status(question, [decision]) == "open"
    answer = decision.with_link("resolves", question)
    assert status(question, [answer]) == "answered"


def test_a_question_reopens_when_its_answer_is_superseded(question, decision):
    answer = decision.with_link("resolves", question)
    reversal = Thought(
        record=Record(author="wayne"),
        body="Someone does use it after all. Retiring it is off.",
        about=["traverse tool"],
    ).with_link("supersedes", answer)
    assert status(question, [answer, reversal]) == "open"
