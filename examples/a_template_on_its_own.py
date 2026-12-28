"""Declare a kind of source and two narrower verbs in a template, with no code.

A narrower verb says more than the core verb it is a form of. A reader who
only asks about the core verb still finds the edge.

Run it:  uv run python examples/a_template_on_its_own.py
"""

from pathlib import Path

from pydantic import ValidationError

from lekton import (
    Record,
    Thought,
    check,
    drawn_from,
    load_template,
    pointing_at,
    read_source,
    stands,
    to_yaml,
)

template = load_template((Path(__file__).parent / "fieldwork.yaml").read_text())
VoiceMemo, Habit = template.sources["voice_memo"], template.kinds["habit"]

print("kinds of claim: ", ", ".join(template.kinds))
print("kinds of source:", ", ".join(template.sources))
for verb in template.verbs.values():
    print(f"{verb.name} is a narrower {verb.narrower_than}")

# The kind of source works like a shipped one, and its fields are enforced.
memo = VoiceMemo(system="phone", key="memo-3", seconds=41, content_hash="c19e")
assert read_source(memo.model_dump()) == memo
try:
    VoiceMemo(system="phone", key="memo-4")
except ValidationError as error:
    print(f"refused: {error.errors()[0]['loc'][0]} is {error.errors()[0]['msg'].lower()}")
else:
    raise AssertionError("a voice memo with no length should be refused")


def said(body: str, at: str) -> Thought:
    return Thought(
        record=Record(author="dana", captured_from=memo.ref(at=at)),
        body=body,
        about=["night shift"],
    )


monday = said("On Monday the night shift skipped the checklist.", "00:04")
tuesday = said("On Tuesday they skipped it again.", "00:11")
assert drawn_from(memo, [monday, tuesday])["captured_from"] == [monday, tuesday]

# The habit is made of what it was seen in, by a verb of its own.
habit = Habit(
    record=Record(author="dana"),
    body="The night shift skips the checklist.",
    about=["night shift"],
).with_link("seen_in", monday).with_link("seen_in", tuesday)
assert check(habit, known=[monday, tuesday]).complete

# Read from the other end, the edge is under its own verb and the core one.
print("points at Monday:", ", ".join(pointing_at(monday, [habit])))
assert pointing_at(monday, [habit]) == {"seen_in": [habit], "because": [habit]}

# To correct a claim is to supersede it, so the older one no longer stands.
fixed = said("It was Wednesday, not Tuesday.", "00:35").with_link("corrects", tuesday)
print(f"Tuesday stands: {stands(tuesday, [fixed])}")
assert not stands(tuesday, [fixed])

# A kind writes out with the verbs it uses, so the template stands alone.
print()
print(to_yaml(Habit, VoiceMemo))
again = load_template(to_yaml(Habit, VoiceMemo))
assert again.kinds["habit"] is Habit and again.sources["voice_memo"] is VoiceMemo
