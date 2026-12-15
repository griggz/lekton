"""What other claims attach to a claim: who backs it, who disputes it,
what stands on it, what replaced it. Read from their edges, never stored
on the claim itself.
"""

from __future__ import annotations

from lekton import Decision, Record, Thought, composed_of, pointing_at, qualifies, resolved_by, stands


def say(body: str, author: str = "wayne") -> Thought:
    return Thought(record=Record(author=author), body=body, about=["traverse tool"])


def test_what_points_at_a_claim_is_grouped_by_verb(thought):
    backing = say("Nobody on my team has run it this year either.", "dana").with_link("supports", thought)
    more = say("The usage log shows no calls since March.", "sam").with_link("supports", thought)
    objection = say("The finance export still calls it nightly.", "lee").with_link("disputes", thought)

    found = pointing_at(thought, [backing, more, objection])
    assert found == {"supports": [backing, more], "disputes": [objection]}


def test_a_claim_nothing_points_at_has_nothing(thought, alternative):
    assert pointing_at(thought, [alternative]) == {}


def test_a_claim_does_not_point_at_itself(thought):
    odd = thought.with_link("supports", thought)
    assert pointing_at(odd, [odd]) == {}


def test_a_superseded_claims_edges_no_longer_count(thought):
    objection = say("The finance export still calls it nightly.", "lee").with_link("disputes", thought)
    withdrawn = say("The finance export moved off it in June. I was wrong.", "lee").with_link(
        "supersedes", objection
    )
    everything = [objection, withdrawn]
    assert pointing_at(thought, everything) == {}
    # The edge is still there for anyone who asks for the whole record.
    assert pointing_at(thought, everything, standing=False) == {"disputes": [objection]}


def test_a_replacement_still_counts_after_it_is_replaced_itself(thought):
    second = say("I never use it, and neither does anyone on the team.").with_link("supersedes", thought)
    third = say("Nobody in the company uses it.").with_link("supersedes", second)
    # Replacing the replacement does not bring the first claim back.
    assert pointing_at(thought, [second, third]) == {"supersedes": [second]}
    assert not stands(thought, [second, third])


def test_a_claim_stands_until_something_supersedes_it(thought):
    objection = say("The finance export still calls it nightly.", "lee").with_link("disputes", thought)
    assert stands(thought, [objection])  # disputed, and still standing
    replacement = say("I do not use it, though finance does.").with_link("supersedes", thought)
    assert not stands(thought, [objection, replacement])


def test_a_claim_that_resolves_a_question_also_responds_to_it(question, decision):
    floated = say("We could keep it behind a flag.", "dana").with_link("responds_to", question)
    answer = decision.with_link("resolves", question)

    found = pointing_at(question, [floated, answer])
    assert found["resolves"] == [answer]
    assert found["responds_to"] == [floated, answer]


def test_a_verb_of_your_own_is_read_like_any_other(thought):
    pattern = say("Tools nobody asked for go unused.").with_link("seen_in", thought)
    assert pointing_at(thought, [pattern]) == {"seen_in": [pattern]}


def test_the_claims_a_decision_rests_on_can_see_the_decision(decision, alternative, rationale):
    # The same edges, read from the other end: what was this an alternative to,
    # and what stands on this reason?
    assert pointing_at(alternative, [decision]) == {"passed_over": [decision]}
    assert pointing_at(rationale, [decision]) == {"because": [decision]}


def test_resolved_by_is_what_points_at_a_question_and_resolves_it(question, decision):
    answer = decision.with_link("resolves", question)
    reversal = say("Someone does use it after all. Retiring it is off.").with_link("supersedes", answer)
    assert resolved_by(question, [answer]) == pointing_at(question, [answer])["resolves"]
    assert resolved_by(question, [answer, reversal]) == []


def test_known_may_be_a_mapping_of_id_to_claim(thought):
    backing = say("Nobody on my team has run it this year either.", "dana").with_link("supports", thought)
    assert pointing_at(thought, {backing.id: backing}) == {"supports": [backing]}


def test_what_others_attach_does_not_change_what_a_claim_is(thought, alternative):
    class Contested(Thought):
        parts = composed_of(disputes=Thought)

    objection = say("The finance export still calls it nightly.", "lee").with_link("disputes", thought)
    # The objection is the claim that disputes. The thought it points at is
    # still a thought: a kind is what a claim's own author built.
    everything = [thought, objection, alternative]
    assert qualifies(thought, known=everything) == [Thought]
    assert Contested in qualifies(objection, known=everything)
    assert Decision not in qualifies(thought, known=everything)
