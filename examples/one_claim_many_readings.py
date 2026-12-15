"""One claim can be several things at once, depending on what is connected to it.

Its own structure may fit two kinds. It is something different to each
claim that points at it. And two readers who have declared different
kinds read it differently, and both are right.

Run it:  uv run python examples/one_claim_many_readings.py
"""

from lekton import Decision, Question, Record, Thought, composed_of, reading


class Answer(Thought):
    """A claim that settles a question."""

    parts = composed_of(resolves=Question)


def say(author: str, body: str, kind: type[Thought] = Thought) -> Thought:
    return kind(record=Record(author=author), body=body, about=["pricing"])


question = Question(
    record=Record(author="dana"),
    body="How do we price the new tier?",
    about=["pricing"],
    settled_by="A pricing model we commit to.",
)
flat = say("sam", "Charge a flat monthly fee.")

# 1. Dana records one claim and gives it two edges of her own: what it
#    passed over, and the question it settles.
usage = (
    say("dana", "We price the new tier by usage.")
    .with_link("passed_over", flat)
    .with_link("resolves", question)
)

# 2. Later, three people build on it. Each records a claim of their own
#    and points it at Dana's. Nobody touches what Dana wrote.
billing = say("lee", "We build metering into billing this quarter.", Decision).with_link("because", usage)
seats = say("kim", "We keep per-seat pricing for the old tier.", Decision).with_link("passed_over", usage)
worry = say("sam", "Usage pricing makes revenue hard to forecast.").with_link("disputes", usage)
everything = [question, flat, usage, billing, seats, worry]

found = reading(usage, known=everything)

# 3. By its own structure it is two kinds at once. It passed something
#    over, so it is a decision. It settles a question, so it is an answer.
print("it is:", sorted(found.kinds))
assert sorted(found.kinds) == ["answer", "decision"]

# 4. It is something different to each claim that points at it.
for verb, claims in found.pointed_at.items():
    for other in claims:
        print(f"  to {other.record.author}'s claim: {verb}")
assert found.pointed_at == {"because": [billing], "passed_over": [seats], "disputes": [worry]}

# It is the reason Lee's decision stands on, the alternative Kim's decision
# rejected, and the thing Sam disputes. Disputed, and still standing.
assert found.stands

# 5. A reader who never declared an answer kind sees a decision and
#    nothing else. Neither reading is wrong.
theirs = reading(usage, kinds=[Thought, Question, Decision], known=everything)
print("to a reader with no answer kind, it is:", list(theirs.kinds))
assert theirs.kinds == ("decision",)

# 6. What a reader cannot see changes how complete the claim is, not what
#    it is. Without the flat-fee claim in view it is still a decision.
partial = [claim for claim in everything if claim.id != flat.id]
assert "decision" in reading(usage, known=partial).kinds

# 7. None of this was stored. Dana's claim carries her two edges and
#    nothing about who built on it.
assert [link.verb for link in usage.links] == ["passed_over", "resolves"]
