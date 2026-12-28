# Examples

Each script shows one idea, prints what it does, and checks itself with asserts. The test suite runs all of them.

```bash
uv run python examples/thought_to_decision.py
```

| Script | What it shows |
|---|---|
| [thought_to_decision.py](thought_to_decision.py) | Record a thought, promote it to a decision, resolve a question |
| [define_a_kind.py](define_a_kind.py) | Your own kinds in Python, including one made of other claims |
| [kinds_from_yaml.py](kinds_from_yaml.py) | Kinds built from [kinds.yaml](kinds.yaml) with no code |
| [kinds_for_a_mind.py](kinds_for_a_mind.py) | One person's own kinds from [mind.yaml](mind.yaml): insight, regularity, practice, event, position, answer |
| [a_template_on_its_own.py](a_template_on_its_own.py) | A kind of source and two narrower verbs declared in [fieldwork.yaml](fieldwork.yaml), with no code |
| [read_a_foreign_claim.py](read_a_foreign_claim.py) | A kind you have never seen, and a claim filed as a kind its structure does not show yet |
| [check_model_output.py](check_model_output.py) | The loop for an agent: schema, check, feedback |
| [what_points_at_a_claim.py](what_points_at_a_claim.py) | Where a claim stands, read from what other people attached to it |
| [one_claim_many_readings.py](one_claim_many_readings.py) | One claim that is two kinds at once, and a different thing to each claim that points at it |
| [where_a_claim_came_from.py](where_a_claim_came_from.py) | A source held once, claims that point at the spot they were said, and what `check` reports when the source changes |
