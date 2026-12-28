"""The two sections of a template that are not kinds of claim: `sources`
and `verbs`. Names here are used once each, because kinds and verbs are
registered per process.
"""

from __future__ import annotations

import gc

import pytest
from pydantic import ValidationError

from lekton import (
    MeetingTranscript,
    Record,
    Session,
    Source,
    Thought,
    Verb,
    check,
    declare,
    declared_verbs,
    drawn_from,
    kinds,
    load_kinds,
    load_template,
    pointing_at,
    read_source,
    source_kinds,
    stands,
    to_yaml,
    verbs,
)

ALL_THREE = """
verbs:
  noticed_in:
    narrower_than: because
    means: This claim generalizes that one.
    test: If that claim is a reason and not an instance, it is because.

sources:
  field_note:
    specializes: source
    adds:
      place: text
      tags?: [text]

tendency:
  specializes: thought
  parts:
    noticed_in: {kind: thought, min: 2}
"""


def say(body: str) -> Thought:
    return Thought(record=Record(author="dana"), body=body, about=["weekly report"])


# --- all three at once -------------------------------------------------------


def test_a_template_alone_declares_a_kind_of_source_a_verb_and_a_kind_of_claim():
    built = load_template(ALL_THREE)
    assert list(built.kinds) == ["tendency"]
    assert list(built.sources) == ["field_note"]
    assert built.verbs["noticed_in"] == Verb(
        "noticed_in",
        "This claim generalizes that one.",
        "If that claim is a reason and not an instance, it is because.",
        narrower_than="because",
    )


def test_loading_the_same_template_twice_hands_back_the_same_things():
    first, second = load_template(ALL_THREE), load_template(ALL_THREE)
    assert second.kinds["tendency"] is first.kinds["tendency"]
    assert second.sources["field_note"] is first.sources["field_note"]
    assert second.verbs == first.verbs


def test_a_kind_writes_out_with_the_verbs_it_uses_and_loads_again():
    import yaml

    built = load_template(ALL_THREE)
    written = to_yaml(built.kinds["tendency"], built.sources["field_note"])
    assert yaml.safe_load(written) == yaml.safe_load(ALL_THREE)
    assert load_template(written) == built
    assert "verbs:" not in to_yaml(built.kinds["tendency"], closed=False)


def test_load_kinds_loads_the_whole_template_and_returns_the_kinds_of_claim():
    built = load_kinds(
        """
sources:
  whiteboard: {specializes: source}
verbs:
  rebuts: {narrower_than: disputes}
retort:
  specializes: thought
  parts: {rebuts: thought}
"""
    )
    assert list(built) == ["retort"]
    # Nothing here holds the class, and it is still known after a collection.
    gc.collect()
    assert "whiteboard" in source_kinds()
    assert declared_verbs()["rebuts"].narrower_than == "disputes"


# --- kinds of source ---------------------------------------------------------


def test_a_kind_of_source_from_a_template_works_like_a_shipped_one():
    note = load_template(ALL_THREE).sources["field_note"]
    page = note(system="notebook", key="p-12", place="loading dock", content_hash="a1")
    assert page.kind == "field_note"
    assert read_source(page.model_dump()) == page

    claim = Thought(
        record=Record(author="dana", captured_from=page.ref(at="line 3")),
        body="The dock is empty by six.",
        about=["loading dock"],
    )
    assert drawn_from(page, [claim])["captured_from"] == [claim]
    changed = page.model_copy(update={"content_hash": "b2"})
    assert check(claim, sources=[changed]).revised

    with pytest.raises(ValidationError):  # the field it adds is required
        note(system="notebook", key="p-13")
    with pytest.raises(ValidationError, match="cannot be recorded as a thread"):
        note(kind="thread", system="notebook", key="p-12", place="loading dock")


def test_a_kind_of_source_keeps_a_name_no_class_name_would_give():
    memo = load_template({"sources": {"memo_2": {"specializes": "source"}}}).sources["memo_2"]
    assert memo.kind_name() == "memo_2"
    assert memo(system="phone", key="1").kind == "memo_2"


def test_a_kind_of_source_may_specialize_a_shipped_one_or_an_earlier_one():
    built = load_template(
        {
            "sources": {
                "sales_call": {"specializes": "meeting_transcript", "adds": {"account": "text"}},
                "renewal_call": {"specializes": "sales_call"},
            }
        }
    ).sources
    assert issubclass(built["sales_call"], MeetingTranscript)
    assert issubclass(built["renewal_call"], built["sales_call"])
    # Closed, it brings its parents, each before what needs it, and once.
    written = to_yaml(built["renewal_call"], built["sales_call"])
    order = [written.index(f"  {name}:\n") for name in ("meeting_transcript", "sales_call", "renewal_call")]
    assert order == sorted(order)
    assert load_template(written).sources["meeting_transcript"] is MeetingTranscript


def test_a_kind_of_source_declared_in_python_writes_out_in_the_same_format():
    assert declare(Session) == {"session": {"specializes": "source", "adds": {"project": "text?"}}}
    assert load_template(to_yaml(Session)).sources == {"session": Session}


def test_a_kind_of_source_is_never_a_kind_of_claim():
    load_template(ALL_THREE)
    assert "field_note" not in kinds()
    assert "tendency" not in source_kinds()


@pytest.mark.parametrize(
    ("body", "message"),
    [
        ({"specializes": "source", "requires": {"because": "thought"}}, "owes no edges"),
        ({"adds": {"place": "text"}}, "names the kind it specializes"),
        ({"specializes": "thought"}, "no kind of source named 'thought'"),
        ({"specializes": "source", "adds": {"place": "somewhere"}}, "unknown type"),
    ],
)
def test_a_kind_of_source_that_cannot_be_built_is_refused_with_a_reason(body, message):
    with pytest.raises(ValueError, match=message):
        load_template({"sources": {"bad_source": body}})


def test_a_kind_of_source_may_not_redefine_what_it_inherits():
    with pytest.raises(TypeError, match="redefines key"):
        load_template({"sources": {"rekeyed_source": {"specializes": "source", "adds": {"key": "integer"}}}})


def test_a_shipped_kind_of_source_cannot_be_declared_differently():
    with pytest.raises(ValueError, match="already defined and differs"):
        load_template({"sources": {"session": {"specializes": "source", "adds": {"model": "text"}}}})


def test_a_kind_of_source_written_as_a_kind_of_claim_is_pointed_to_its_section():
    with pytest.raises(ValueError, match="declare this one under `sources`"):
        load_template({"misfiled_memo": {"specializes": "source"}})


# --- narrower verbs ----------------------------------------------------------


def test_an_edge_with_a_narrower_verb_is_found_under_the_core_one_too():
    load_template(ALL_THREE)
    seen = say("It was late on Monday.")
    general = say("It is always late.").with_link("noticed_in", seen)
    assert pointing_at(seen, [general]) == {"noticed_in": [general], "because": [general]}


def test_a_claim_replaced_by_a_narrower_verb_no_longer_stands():
    load_template({"verbs": {"retracts": {"narrower_than": "supersedes"}}})
    first = say("Finance reads it.")
    objection = say("Nobody reads it.").with_link("disputes", first)
    second = say("I was wrong about that.").with_link("retracts", objection)

    assert not stands(objection, [second])
    # Its edges stop counting, as they would if it had been superseded.
    assert pointing_at(first, [objection, second]) == {}
    # Replacing the replacement does not bring the first claim back.
    third = say("Let me put it better.").with_link("retracts", second)
    assert not stands(objection, [second, third])


def test_declaring_a_verb_leaves_the_core_as_it_was():
    before = verbs()
    load_template(ALL_THREE)
    assert verbs() == before
    assert "noticed_in" in declared_verbs()
    assert not set(declared_verbs()) & set(verbs())


def test_a_core_verb_declared_the_same_way_is_an_import():
    built = load_template(to_yaml(verbs()["resolves"]))
    assert built.verbs["resolves"] is verbs()["resolves"]
    assert "resolves" not in declared_verbs()


def test_a_narrower_verb_does_not_fill_the_edge_a_kind_owes():
    # `check` reads the verb on the edge, as it does for the core pair:
    # a claim that resolves a question does not fill a `responds_to` role.
    built = load_template(
        """
verbs:
  prompted_by: {narrower_than: because}
errand:
  specializes: thought
  requires: {because: thought}
"""
    )
    reason = say("The printer is out of paper.")
    errand = built.kinds["errand"](record=Record(author="dana"), body="Buy paper.", about=["printer"])
    assert check(errand.with_link("prompted_by", reason), known=[reason]).owed == ("because: thought",)
    assert check(errand.with_link("because", reason), known=[reason]).complete


@pytest.mark.parametrize(
    ("name", "body", "message"),
    [
        ("bad_verb", {"means": "Something."}, "a narrower form of a core verb"),
        ("bad_verb", {"narrower_than": "causes"}, "narrower_than is 'causes'"),
        ("bad_verb", {"narrower_than": "resolves"}, "Name responds_to instead"),
        ("bad_verb", {"narrower_than": "because", "symmetric": True}, "unknown key 'symmetric'"),
        ("bad_verb", {"narrower_than": "because", "means": 3}, "means is text"),
        ("because", {"narrower_than": "supports"}, "a core verb with this name"),
        (True, {"narrower_than": "because"}, "quote the word"),
    ],
)
def test_a_verb_that_cannot_be_declared_is_refused_with_a_reason(name, body, message):
    with pytest.raises(ValueError, match=message):
        load_template({"verbs": {name: body}})
    assert "bad_verb" not in declared_verbs()


def test_the_same_verb_with_a_different_meaning_is_refused():
    load_template({"verbs": {"builds_on": {"narrower_than": "because"}}})
    with pytest.raises(ValueError, match="a verb with this name is already defined and differs"):
        load_template({"verbs": {"builds_on": {"narrower_than": "evolved_from"}}})


def test_a_template_that_fails_later_on_declares_no_verb():
    with pytest.raises(ValueError, match="no kind named 'hunch'"):
        load_template(
            {
                "verbs": {"orphaned_by": {"narrower_than": "because"}},
                "lost_guess": {"specializes": "hunch"},
            }
        )
    assert "orphaned_by" not in declared_verbs()


# --- the section names -------------------------------------------------------


@pytest.mark.parametrize("name", ["sources", "verbs"])
def test_a_kind_of_claim_cannot_take_the_name_of_a_section(name):
    with pytest.raises(ValueError, match="keeps this name for a section"):
        load_template({name: {"specializes": "thought"}})


def test_a_kind_named_like_a_section_in_python_cannot_be_written_out():
    class Sources(Thought):
        count: int

    with pytest.raises(ValueError, match="rename the kind"):
        to_yaml(Sources)


def test_the_plain_source_prints_for_reference():
    assert declare(Source)["source"]["system"] == "text"
