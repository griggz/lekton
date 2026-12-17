"""Point a claim at the material it came out of, and find it again.

A source is the material: a session, a transcript, a thread, a document.
It is held once. Each claim drawn out of it keeps the words that were
said and a pointer to where they were said, so a reader can go and check.

Run it:  uv run python examples/where_a_claim_came_from.py
"""

from lekton import (
    Decision,
    MeetingTranscript,
    Record,
    Source,
    Thought,
    Thread,
    check,
    drawn_from,
    read_source,
)

# 1. A meeting was transcribed. The source is the transcript. lekton holds
#    where it is and what it hashed to, never the text.
call = MeetingTranscript(
    system="notetaker",
    key="2026-12-14-planning",
    uri="https://example.com/meetings/2026-12-14-planning",
    content_hash="a41f",
    meeting="Monday planning call",
    participants=["dana", "sam"],
)
print(f"a {call.kind} in {call.system}")
assert call.kind == "meeting_transcript"


def said(author: str, body: str, at: str) -> Thought:
    """One thing someone said on the call, with the spot it was said at."""
    return Thought(
        record=Record(author=author, captured_from=call.ref(at=at)),
        body=body,
        about=["weekly report"],
    )


# 2. Three claims are drawn out of it. Each is its own claim with its own
#    author, and each points at the minute it was said.
reason = said("sam", "Three opens in eight weeks, per the mail logs.", "00:13:05")
option = said("sam", "We could send it monthly instead.", "00:13:40")
decision = Decision(
    record=Record(author="dana", captured_from=call.ref(at="00:14:32")),
    body="We will stop sending the weekly PDF report.",
    about=["weekly report"],
).with_link("because", reason).with_link("passed_over", option)

# 3. A week later someone cites the call in a chat thread. That claim was
#    made in the thread, and the call is its evidence.
thread = Thread(system="chat", key="C12-1734", channel="#reports")
later = Thought(
    record=Record(author="lee", captured_from=thread),
    body="The weekly report was retired at the planning call.",
    about=["weekly report"],
    sourced_from=[call],
)
claims = [reason, option, decision, later]

# 4. Everything from one meeting. Made from it and citing it are kept apart.
found = drawn_from(call, claims)
print(f"made from the call: {len(found['captured_from'])}, citing it: {len(found['sourced_from'])}")
assert found == {"captured_from": [reason, option, decision], "sourced_from": [later]}

# 5. The transcript is corrected, so its content hashes differently. Each
#    claim was pinned to the content it read, and the report says so. It
#    does not say the claim is wrong: the minute it read may be untouched.
corrected = call.model_copy(update={"content_hash": "b7c2"})
report = check(decision, known=claims, sources=[corrected])
print("after the correction:", report.revised[0])
assert report.revised == ("captured_from: notetaker 2026-12-14-planning read at a41f, now b7c2",)
assert report.fits

#    Which claims should someone look at again?
reread = [c.body for c in found["captured_from"] if check(c, sources=[corrected]).revised]
assert len(reread) == 3

# 6. A source is not a claim. Nothing checks it, and it is not a kind of
#    thought. What someone said about the transcript would be a claim.
assert not isinstance(call, Thought)

# 7. Material none of the shipped kinds describe is a plain source with a
#    kind of its own and whatever fields it needs.
episode = Source(kind="podcast", system="feed", key="ep-12", episode=12)
back = read_source(episode.model_dump())
print(f"a kind nobody declared reads back as a {back.kind}, fields intact")
assert type(back) is Source and back.kind == "podcast" and back.model_dump()["episode"] == 12
