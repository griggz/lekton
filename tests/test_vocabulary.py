from __future__ import annotations

from pathlib import Path

from lekton import Decision, Instruction, Link, Question, Ref, Verb, verbs

ROOT = Path(__file__).parent.parent


def test_there_are_nine_core_verbs():
    assert list(verbs()) == [
        "because",
        "supports",
        "disputes",
        "responds_to",
        "resolves",
        "supersedes",
        "evolved_from",
        "passed_over",
        "relates_to",
    ]


def test_every_verb_says_what_it_means_and_how_to_tell_it_apart():
    for verb in verbs().values():
        assert isinstance(verb, Verb)
        assert verb.means.endswith(".")
        assert verb.test


def test_resolving_is_a_narrower_form_of_responding():
    assert verbs()["resolves"].narrower_than == "responds_to"


def test_a_narrower_verb_names_a_core_verb_that_is_not_itself_narrower():
    # One level deep: a hierarchy nobody has to walk.
    core = verbs()
    for verb in core.values():
        if verb.narrower_than is not None:
            assert core[verb.narrower_than].narrower_than is None


def test_only_the_neutral_verb_reads_the_same_both_ways():
    assert [name for name, verb in verbs().items() if verb.symmetric] == ["relates_to"]


def test_conflict_is_one_directed_verb():
    # Two claims that cannot both hold are two edges, not a verb of their own.
    assert "disputes" in verbs()
    assert "contradicts" not in verbs()
    assert not verbs()["disputes"].symmetric


def test_the_shipped_kinds_are_made_of_core_verbs_only():
    for kind in (Question, Decision, Instruction):
        used = set(kind.composition()) | set(kind.requirements())
        assert used <= set(verbs())


def test_the_vocabulary_is_declared_not_enforced():
    # A kind may name a verb of its own, and a claim may carry any verb.
    assert "seen_in" not in verbs()
    assert Link(verb="seen_in", to=Ref(id="a1", version=1)).verb == "seen_in"


def test_the_docs_define_every_core_verb_the_way_the_library_does():
    page = (ROOT / "docs" / "verbs.md").read_text()
    for verb in verbs().values():
        assert f"| `{verb.name}` | {verb.means} | {verb.test} |" in page
