# lekton development guidelines

> **Audience**: coding agents and human developers working on this repository. To *use* lekton, read [`llms.txt`](llms.txt) and [`skills/lekton/SKILL.md`](skills/lekton/SKILL.md).

lekton is a small Python library (Python 3.10 or later, Pydantic v2) for defining kinds of claims from one primitive, the thought.

## Workflow

```bash
uv sync
```

```bash
uv run pytest
```

Run the tests before you call anything done. They also run every script in `examples/`.

## Repository structure

| Path | Contents |
|---|---|
| `lekton/` | The package. `thought.py` is the primitive, `kinds.py` the shipped kinds, `vocabulary.py` the core verbs, `source.py` the material claims come out of, `check.py` the structural check, `declare.py` the template format, which also declares kinds of source and narrower verbs |
| `tests/` | pytest suite |
| `examples/` | Runnable scripts, one idea each |
| `docs/` | Markdown documentation |
| `skills/` | Skills for agents that use lekton |
| `research/` | Background research behind design decisions: a report and its source notes per question. A record of what was known at the time, not kept in step with the code |
| `assets/` | Logo files |
| `llms.txt` | Index of the docs for agents |

## What the library is for

A claim is content someone put into words that is about things and can be taken up: disputed, answered, or followed. A thing has an identity and is pointed at; claims are about things. A source is the material a claim came out of; it is held once and pointed at. The library fixes the shape of a claim and reports what is missing. It does not police how carefully anyone uses it.

| | What the library does |
|---|---|
| Shape | Enforces it |
| Completeness | Reports it, never blocks |
| Diligence | Stays out of it |

Hold to this when you add anything. Do not add a strict mode, a quality score, or a check that rejects a claim for being incomplete.

## Rules

- **`check` is the authority.** A class name or a `kind` key is a label. Decide what a claim is by its structure.
- **A label is kept and never trusted.** What a claim was filed as lives on `Record.filed_as`. `read` holds a claim as the kind it was filed as, and `check` reports it as `presumed` until its structure shows it. A presumed claim does not fill a role, and nothing may pass it off as one that fits.
- **A kind adds; it never redefines.** The library raises on a subclass that changes an inherited field. Keep it that way.
- **`Thought`, `Question`, and `Decision` are the opinionated core.** Do not change their fields without the maintainer's say.
- **Required edges are owed, not gates.** A missing edge belongs in `Report.owed`. A missing part belongs in `Report.missing`.
- **A field is about the claim; a claim about the world is a part.** If someone could disagree with it on its own, it is a thought in a role, not a string field. `Decision` adds no fields for this reason.
- **Verbs are few, and each has a written test.** The core verbs live in `lekton/vocabulary.py` and `docs/verbs.md`, held together by a test. Do not add one without a test that tells it from its nearest neighbour, and do not split one by kind of reason or kind of dispute. They are declared, never enforced.
- **A source is not a claim, and its kind is a fact.** Do not give a source verbs, a report, or a structural check. What someone says about a source is a claim. Sort a shipped kind of source by the sort of material, never by the app that holds it; the app is the `system`.
- **Defaults must not overclaim.** `modality` defaults to `unstated` for this reason.
- **Docs and examples must be true.** If you change behavior, update `docs/reference.md`, the README, and any example it touches. Add an example to `llms.txt` when you add one.
- **This is a public repository.** Do not add names of private projects, customers, or people.

## Code standards

- Type hints on everything public. The package ships `py.typed`.
- Comments say why, not what.
- Export public names from `lekton/__init__.py` and list them in `__all__`.
- Test names read as sentences: `test_a_decision_without_a_question_is_a_decision_that_owes_one`.

## Commits and pull requests

- Conventional commit messages: `feat:`, `fix:`, `docs:`, `chore:`.
- Work on a branch and open a pull request into `main`.

## Releases

A published GitHub release is the only way into PyPI. `.github/workflows/publish.yml` builds and uploads it with trusted publishing, so no token is stored in the repository.

1. Set `version` in `pyproject.toml` and run `uv sync` so `uv.lock` matches. Merge that to `main`.
2. Publish a GitHub release tagged `v<version>` on `main`. The workflow refuses a tag that does not match the package version.

A version on PyPI can never be replaced. The README is the PyPI page, so its links and images use full URLs.
