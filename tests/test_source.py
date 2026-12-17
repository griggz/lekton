"""Sources: the material a claim came out of. A source is held once and
pointed at. It is never a claim, and nothing checks it as one.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import ValidationError

from lekton import (
    DataRecord,
    Decision,
    Document,
    MeetingTranscript,
    Record,
    Session,
    Source,
    SourceRef,
    Thought,
    Thread,
    check,
    drawn_from,
    kinds,
    promote,
    read,
    read_source,
    source_kinds,
)

SHIPPED = [Session, MeetingTranscript, Thread, Document, DataRecord]


def transcript(content_hash: str | None = "a41f") -> MeetingTranscript:
    return MeetingTranscript(
        system="notetaker",
        key="2026-12-14-planning",
        uri="https://example.com/meetings/2026-12-14-planning",
        content_hash=content_hash,
        meeting="Monday planning call",
        participants=["dana", "sam"],
    )


def said(body: str, origin: SourceRef | str | None = None, *, evidence: tuple = ()) -> Thought:
    return Thought(
        record=Record(author="dana", captured_from=origin),
        body=body,
        about=["weekly report"],
        sourced_from=list(evidence),
    )


# --- the source itself -----------------------------------------------------


def test_a_shipped_source_names_its_own_kind():
    assert transcript().kind == "meeting_transcript"
    assert Session(system="assistant", key="s-1").kind == "session"
    assert DataRecord(system="crm", key="acct-9").kind == "data_record"


def test_a_shipped_source_cannot_be_recorded_as_another_kind():
    with pytest.raises(ValidationError, match="a session cannot be recorded as a thread"):
        Session(kind="thread", system="assistant", key="s-1")


def test_a_plain_source_takes_any_kind_and_keeps_fields_it_does_not_know():
    podcast = Source(kind="podcast", system="feed", key="ep-12", episode=12)
    assert podcast.kind == "podcast"
    assert podcast.model_dump()["episode"] == 12
    # Nobody named a kind, so it is only a source.
    assert Source(system="feed", key="ep-13").kind == "source"


def test_a_source_must_say_where_it_lives_and_which_one_it_is():
    with pytest.raises(ValidationError):
        Source(system="", key="ep-12")
    with pytest.raises(ValidationError):
        Source(system="feed")


def test_a_kind_of_source_adds_fields_and_never_redefines_one():
    class VoiceMemo(Source):
        seconds: int

    memo = VoiceMemo(system="phone", key="memo-3", seconds=41)
    assert memo.kind == "voice_memo"

    with pytest.raises(TypeError, match="redefines key"):

        class Renumbered(Source):
            key: int  # type: ignore[assignment]


def test_a_source_is_not_a_claim():
    assert not issubclass(Source, Thought)
    # The two registries never mix: a session is not a kind of claim.
    assert not set(source_kinds()) & set(kinds())


def test_the_shipped_kinds_of_source_are_listed_after_the_plain_source():
    found = source_kinds()
    assert next(iter(found)) == "source"
    for kind in SHIPPED:
        assert found[kind.kind_name()] is kind


# --- the pointer -----------------------------------------------------------


def test_a_pointer_names_the_spot_and_pins_the_content_it_was_read_at():
    assert transcript().ref(at="00:14:32") == SourceRef(
        system="notetaker", key="2026-12-14-planning", at="00:14:32", content_hash="a41f"
    )


def test_a_source_passed_where_a_pointer_goes_becomes_a_pointer():
    call = transcript()
    claim = Thought(
        record=Record(author="dana", captured_from=call),
        body="We will stop sending the weekly PDF report.",
        about=["weekly report"],
        sourced_from=[call],
    )
    assert claim.record.captured_from == call.ref()
    assert claim.sourced_from == [call.ref()]


def test_plain_text_still_says_where_a_claim_came_from():
    claim = said("Nobody reads it.", "Monday planning call", evidence=("the mail logs",))
    assert claim.record.captured_from == "Monday planning call"
    assert claim.sourced_from == ["the mail logs"]


def test_a_claim_keeps_its_pointers_through_a_round_trip():
    call = transcript()
    claim = said("Nobody reads it.", call.ref(at="00:13:05"), evidence=(call.ref(), "the mail logs"))
    back = read(claim.model_dump(mode="json"))
    assert back.record.captured_from == call.ref(at="00:13:05")
    assert back.sourced_from == [call.ref(), "the mail logs"]


def test_promoting_a_thought_can_name_the_source_it_happened_in(thought):
    session = Session(system="assistant", key="s-1", content_hash="9d02")
    decision = promote(thought, Decision, captured_from=session)
    assert decision.record.captured_from == session.ref()


# --- reading claims by their source ---------------------------------------


def test_everything_drawn_from_one_source_is_found():
    call = transcript()
    other = Thread(system="chat", key="C12-1734", channel="#reports")
    decision = said("We will stop sending the weekly PDF report.", call.ref(at="00:14:32"))
    reason = said("Three opens in eight weeks, per the mail logs.", call.ref(at="00:13:05"))
    elsewhere = said("Finance pulls two numbers from it every Monday.", other.ref())

    found = drawn_from(call, [decision, reason, elsewhere])
    assert found == {"captured_from": [decision, reason], "sourced_from": []}


def test_a_claim_made_from_a_source_and_one_that_cites_it_are_kept_apart():
    call = transcript()
    made = said("We will stop sending the weekly PDF report.", call.ref(at="00:14:32"))
    citing = said("The report was retired in December.", "quarterly review", evidence=(call.ref(),))

    found = drawn_from(call, [made, citing])
    assert found == {"captured_from": [made], "sourced_from": [citing]}


def test_a_claim_that_names_its_source_in_plain_text_is_not_found():
    call = transcript()
    loose = said("We will stop sending it.", "Monday planning call")
    assert drawn_from(call, [loose]) == {"captured_from": [], "sourced_from": []}


def test_a_superseded_claim_is_still_listed_under_the_source_it_came_from():
    call = transcript()
    first = said("We will stop sending it.", call.ref(at="00:14:32"))
    second = said("We will send it monthly.", "follow-up").with_link("supersedes", first)
    # What came out of the meeting is a record, not a tally of what holds.
    assert drawn_from(call, [first, second])["captured_from"] == [first]


# --- a source that changed -------------------------------------------------


def test_a_source_that_changed_since_it_was_read_is_reported_as_revised():
    claim = said("We will stop sending it.", transcript("a41f").ref(at="00:14:32"))

    report = check(claim, sources=[transcript("b7c2")])
    assert report.revised == (
        "captured_from: notetaker 2026-12-14-planning read at a41f, now b7c2",
    )
    # It says the material moved, not that the claim is wrong.
    assert report.fits and report.complete

    assert check(claim, sources=[transcript("a41f")]).revised == ()


def test_evidence_that_changed_since_it_was_read_is_reported_too():
    claim = said("The report was retired.", "quarterly review", evidence=(transcript("a41f").ref(),))
    report = check(claim, sources=[transcript("b7c2")])
    assert report.revised == (
        "sourced_from: notetaker 2026-12-14-planning read at a41f, now b7c2",
    )


def test_a_pointer_with_no_pin_says_nothing_about_change():
    unpinned = said("We will stop sending it.", transcript(None).ref())
    assert check(unpinned, sources=[transcript("b7c2")]).revised == ()
    # And a source nobody hashed cannot be said to have changed.
    pinned = said("We will stop sending it.", transcript("a41f").ref())
    assert check(pinned, sources=[transcript(None)]).revised == ()


def test_a_source_nobody_supplied_is_not_held_against_the_claim():
    claim = said("We will stop sending it.", transcript().ref())
    report = check(claim)
    assert report.revised == () and report.unverified == ()
    assert report.complete


def test_plain_data_with_a_pointer_is_checked_the_same_way():
    data = {
        "record": {"author": "dana", "captured_from": transcript("a41f").ref().model_dump()},
        "body": "We will stop sending it.",
        "about": ["weekly report"],
    }
    assert check(data, sources=[transcript("b7c2")]).revised == (
        "captured_from: notetaker 2026-12-14-planning read at a41f, now b7c2",
    )


# --- reading a source back -------------------------------------------------


def test_a_source_reads_back_as_the_kind_it_names():
    call = transcript()
    back = read_source(call.model_dump())
    assert type(back) is MeetingTranscript
    assert back == call


def test_a_kind_of_source_this_process_has_never_seen_reads_as_a_plain_source():
    back = read_source({"kind": "podcast", "system": "feed", "key": "ep-12", "episode": 12})
    assert type(back) is Source
    assert back.kind == "podcast"
    assert back.model_dump()["episode"] == 12


def test_data_that_does_not_fit_the_kind_it_names_is_refused():
    with pytest.raises(ValidationError):
        read_source({"kind": "session", "system": "assistant"})


# --- the docs --------------------------------------------------------------


def test_the_docs_list_every_shipped_kind_of_source_and_what_it_adds():
    page = (Path(__file__).parent.parent / "docs" / "sources.md").read_text()
    for name in Source.model_fields:
        assert f"| `{name}` |" in page, f"{name} is missing from docs/sources.md"
    for kind in SHIPPED:
        row = next(
            (line for line in page.splitlines() if line.startswith(f"| `{kind.__name__}` |")), None
        )
        assert row, f"{kind.__name__} is missing from docs/sources.md"
        assert f"`{kind.kind_name()}`" in row
        for added in set(kind.model_fields) - set(Source.model_fields):
            assert f"`{added}`" in row, f"{kind.__name__}.{added} is missing from docs/sources.md"
