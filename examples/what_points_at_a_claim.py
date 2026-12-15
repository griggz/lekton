"""See where a claim stands from what other people attached to it.

Nobody records "three people back this and one disputes it." Each person
records their own claim and points it at the one they are talking about.
The tally is read off those edges.

Run it:  uv run python examples/what_points_at_a_claim.py
"""

from lekton import Record, Thought, pointing_at, qualifies, stands


def say(author: str, body: str) -> Thought:
    return Thought(record=Record(author=author), body=body, about=["weekly report"])


# 1. Dana says something. It is a plain thought.
position = say("dana", "Nobody reads the weekly PDF report. We should stop sending it.")

# 2. Over the week, three people respond. Each writes a claim of their own
#    and points it at Dana's. Nobody edits what Dana said.
sam = say("sam", "Three opens in eight weeks, per the mail logs.").with_link("supports", position)
lee = say("lee", "My team stopped opening it in the spring.").with_link("supports", position)
kim = say("kim", "Finance pulls two numbers from it every Monday.").with_link("disputes", position)
week_one = [position, sam, lee, kim]

found = pointing_at(position, week_one)
backed_by = [claim.record.author for claim in found["supports"]]
disputed_by = [claim.record.author for claim in found["disputes"]]
print(f"backed by {backed_by}, disputed by {disputed_by}")
assert backed_by == ["sam", "lee"] and disputed_by == ["kim"]

# 3. A disputed claim still stands. Disputing marks a disagreement; it
#    does not retire anything.
assert stands(position, week_one)

# 4. What others attach says where a claim stands. It does not change
#    what the claim is. Dana's claim is still a thought.
assert qualifies(position, known=week_one) == [Thought]

# 5. Kim learns finance has moved to the dashboard, and replaces her own
#    objection. A superseded claim's edges no longer count.
kim_again = say("kim", "Finance moved to the dashboard last month. No objection.").with_link(
    "supersedes", kim
)
week_two = [*week_one, kim_again]

found = pointing_at(position, week_two)
print(f"a week later: backed by {len(found['supports'])}, disputed by {len(found.get('disputes', []))}")
assert "disputes" not in found
assert not stands(kim, week_two)

# The objection is not erased. It is there for anyone who asks for the record.
record = pointing_at(position, week_two, standing=False)
assert [claim.record.author for claim in record["disputes"]] == ["kim"]

# 6. Each edge lives on the claim of the person who drew it. Sam's claim
#    says what it backs; Dana's claim says nothing about who backs it.
assert sam.linked("supports") == [position.ref()]
assert position.links == []
print("nobody recorded the tally; it was read off the edges")
