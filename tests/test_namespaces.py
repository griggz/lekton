"""Two templates written apart may use one name for different kinds. A
namespace is the front of a kind's name, and it is what keeps them apart
in one process.
"""

from __future__ import annotations

import pytest

from lekton import (
    Decision,
    Question,
    Record,
    Role,
    Thought,
    check,
    declare,
    kinds,
    load_kind,
    load_kinds,
    qualifies,
    read,
    reading,
    to_yaml,
)

# Two teams, one word. Each means something different by it.
FREIGHT = """
snag:
  specializes: thought
  adds:
    port_of_call: text
"""
CLINIC = """
snag:
  specializes: thought
  adds:
    ward: text
"""


def say(kind: type[Thought], **adds: str) -> Thought:
    return kind(record=Record(author="dana"), body="It is stuck again.", about=["intake"], **adds)


# --- the collision -----------------------------------------------------------


def test_two_templates_that_share_a_name_collide_without_a_namespace():
    ours = load_kinds(FREIGHT)
    with pytest.raises(ValueError, match="already defined and differs.*namespace"):
        load_kinds(CLINIC)
    assert kinds()["snag"] is ours["snag"]  # the first one is left as it was


def test_two_templates_that_share_a_name_load_side_by_side_in_namespaces():
    freight = load_kinds("namespace: freight\n" + FREIGHT)
    clinic = load_kinds("namespace: clinic\n" + CLINIC)

    assert list(freight) == ["freight.snag"]
    assert list(clinic) == ["clinic.snag"]
    found = kinds()
    assert found["freight.snag"] is freight["freight.snag"]
    assert found["clinic.snag"] is clinic["clinic.snag"]


def test_a_claim_is_read_back_as_the_kind_from_its_own_namespace():
    freight = load_kind("namespace: freight\n" + FREIGHT)
    clinic = load_kind("namespace: clinic\n" + CLINIC)
    for kind, adds in ((freight, {"port_of_call": "Oslo"}), (clinic, {"ward": "4B"})):
        claim = say(kind, **adds)
        assert claim.record.filed_as == kind.kind_name()
        back = read(claim.model_dump(), kinds=[Thought, freight, clinic])
        assert type(back) is kind
        assert check(back).filed
        assert reading(back, kinds=[Thought, freight, clinic]).kinds == (kind.kind_name(),)


def test_a_namespace_does_not_change_what_a_claim_fits():
    # Two kinds with one shape both fit, whoever declared them. The names
    # now say which is which, and the label still picks.
    template = "bind:\n  specializes: thought\n  adds:\n    knot: text\n"
    ours = load_kind("namespace: freight\n" + template)
    theirs = load_kind("namespace: clinic\n" + template)
    pool = [Thought, ours, theirs]
    claim = say(theirs, knot="reef")
    assert qualifies(claim, kinds=pool) == [ours, theirs]
    assert type(read(claim.model_dump(), kinds=pool)) is theirs


def test_a_bare_label_is_not_matched_to_a_kind_in_a_namespace():
    # Which namespace was meant is not on the record, so nothing guesses.
    kind = load_kind("namespace: freight\nberth:\n  specializes: thought\n  adds:\n    note: text?\n")
    data = {**say(Thought).model_dump(), "kind": "berth"}
    back = read(data, kinds=[Thought, kind])
    assert type(back) is Thought
    assert back.record.filed_as == "berth"
    assert not check(back, kind).filed


# --- names inside a template -------------------------------------------------


def test_a_name_the_template_declares_is_its_own_and_any_other_is_as_written():
    built = load_kinds("""
namespace: freight
question:
  specializes: thought
  adds:
    asked_at_port: text
delay:
  specializes: thought
  parts:
    delays: question
    delayed_by: {kind: question, min: 2}
    logged_as: decision
  requires:
    settles: question
""")
    own = built["freight.question"]
    assert own is not Question
    delay = built["freight.delay"]
    assert delay.parent() is Thought
    assert delay.composition() == {
        "delays": Role(own),
        "delayed_by": Role(own, 2),
        "logged_as": Role(Decision),
    }
    assert delay.requirements() == {"settles": own}


def test_another_namespace_is_reached_by_the_full_name():
    base = load_kind("namespace: freight\n" + FREIGHT)
    built = load_kind(
        "namespace: clinic\nrelapse:\n  specializes: freight.snag\n  adds:\n    seen_again: text\n"
    )
    assert built.kind_name() == "clinic.relapse"
    assert built.parent() is base


def test_a_kind_written_with_its_full_name_needs_no_namespace_line():
    # The way to specialize a kind and keep its short name.
    built = load_kind("clinic.question:\n  specializes: question\n  adds:\n    bed: text\n")
    assert built.kind_name() == "clinic.question"
    assert built.parent() is Question

    with pytest.raises(ValueError, match="cannot specialize itself.*full name"):
        load_kind("namespace: clinic\nquestion:\n  specializes: question\n  adds:\n    bed: text\n")


def test_a_kind_in_a_namespace_survives_the_round_trip():
    source = """
namespace: clinic
symptom:
  specializes: thought
  adds:
    onset: text
diagnosis:
  specializes: thought
  parts:
    diagnosed_from: {kind: symptom, min: 2}
  requires:
    treated_with: decision
"""
    built = load_kinds(source)
    diagnosis = built["clinic.diagnosis"]
    assert declare(diagnosis) == {
        "clinic.diagnosis": {
            "specializes": "thought",
            "parts": {"diagnosed_from": {"kind": "clinic.symptom", "min": 2}},
            "requires": {"treated_with": "decision"},
        }
    }
    assert load_kinds(source)["clinic.diagnosis"] is diagnosis  # loaded twice, built once
    shipped = {"thought": Thought, "question": Question, "decision": Decision}
    again = load_kinds(to_yaml(diagnosis), kinds=shipped)  # a process that never saw it
    assert list(again) == ["clinic.symptom", "question", "decision", "clinic.diagnosis"]
    assert again["clinic.diagnosis"] is not diagnosis
    assert declare(again["clinic.diagnosis"]) == declare(diagnosis)


def test_loading_a_template_leaves_the_data_passed_in_alone():
    template = {"namespace": "clinic", "chart": {"specializes": "thought", "adds": {"chart_no": "text"}}}
    before = {**template, "chart": dict(template["chart"])}
    kind = load_kind(template)
    assert kind.kind_name() == "clinic.chart"
    assert template == before


@pytest.mark.parametrize("bad", ["", "a b", ".clinic", "clinic.", "a..b", 7, None])
def test_a_namespace_that_is_not_a_name_is_refused(bad):
    with pytest.raises(ValueError, match="namespace is written"):
        load_kinds({"namespace": bad, "slip": {"specializes": "thought", "adds": {"slip_no": "text"}}})


def test_a_kind_may_still_be_called_namespace():
    built = load_kind({"namespace": {"specializes": "thought", "adds": {"prefix_text": "text"}}})
    assert built.kind_name() == "namespace"


def test_a_kind_written_in_python_takes_a_namespace_in_its_full_name():
    class Snag(Thought):
        __kind__ = "yard.snag"
        crane: str

    class WorseSnag(Snag):
        cost: str

    assert Snag.kind_name() == "yard.snag"
    assert kinds()["yard.snag"] is Snag
    assert say(Snag, crane="3").record.filed_as == "yard.snag"
    # A kind built on another is not in its namespace unless it says so.
    assert WorseSnag.kind_name() == "worse_snag"


def test_a_namespace_covers_the_kinds_of_claim_and_leaves_sources_and_verbs_as_written():
    from lekton import load_template

    template = load_template(
        """
namespace: orchard
sources:
  pruning_log:
    specializes: source
    adds:
      plot: text
verbs:
  regrafts:
    narrower_than: supersedes
    means: This claim replaces that one after the tree was grafted again.
blight:
  specializes: thought
  adds:
    severity: text
"""
    )
    assert list(template.kinds) == ["orchard.blight"]
    assert list(template.sources) == ["pruning_log"]
    assert list(template.verbs) == ["regrafts"]


def test_a_kind_in_a_namespace_may_be_called_what_a_section_declares():
    from lekton import load_template

    template = load_template(
        """
namespace: cellar
sources:
  cask_book:
    specializes: source
cask_book:
  specializes: thought
"""
    )
    assert list(template.kinds) == ["cellar.cask_book"]
    assert list(template.sources) == ["cask_book"]
