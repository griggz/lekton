"""Read claims from somewhere else: a kind you have never seen, and a label the structure does not back yet.

Run it:  uv run python examples/read_a_foreign_claim.py
"""

from lekton import Decision, Record, Thought, check, qualifies, read

# 1. A claim arrives from another graph. Its kind, "vendor_selection", is
#    not defined here. It has everything a decision has, plus two fields.
#    Its parts live in that graph too, so the edges carry a graph name.
foreign = {
    "kind": "vendor_selection",
    "id": "a1b2c3",
    "record": {"author": "sam", "recorded_at": "2026-10-02T15:00:00Z", "version": 3},
    "body": "We are going with Northwind for payroll.",
    "about": [{"thing": "payroll"}, {"thing": "Northwind"}],
    "links": [
        {"verb": "passed_over", "to": {"id": "d4e5f6", "version": 1, "graph": "sam"}},
        {"verb": "passed_over", "to": {"id": "0718aa", "version": 1, "graph": "sam"}},
        {"verb": "because", "to": {"id": "b2c3d4", "version": 2, "graph": "sam"}},
    ],
    "vendor": "Northwind",
    "contract_ends": "2027-09-30",
}

claim = read(foreign)
print(f"labelled {foreign['kind']!r}, read as a {claim.kind}")
print(f"extra fields kept: vendor={claim.vendor}, contract_ends={claim.contract_ends}")
assert type(claim) is Decision
assert claim.model_dump()["contract_ends"] == "2027-09-30"  # nothing dropped
assert claim.record.filed_as == "vendor_selection"  # and what Sam called it is kept

# The parts could not be looked up, and the report says so rather than
# pretending. Fetch them from Sam's graph and check again with `known`.
report = check(claim)
print(f"unverified until Sam's claims are fetched: {report.unverified}")
assert report.fits and not report.complete

# 2. A claim arrives filed as a decision with nothing passed over. Whoever
#    sent it had a reason to call it one, so it is held as one. The label
#    does not make it fit: the report says it is presumed, and why.
filed = {
    "kind": "decision",
    "record": {"author": "sam"},
    "body": "We should probably look at switching payroll vendors.",
    "about": ["payroll"],
    "urgency": "low",
}

claim = read(filed)
report = check(claim)
print(f"filed as 'decision': held as a {claim.kind}, extra field kept: urgency={claim.urgency!r}")
print(f"fits={report.fits}, presumed={report.presumed}, missing={report.missing}")
print(f"what its structure shows: {[k.kind_name() for k in qualifies(claim)]}")
assert type(claim) is Decision
assert not report.fits and report.presumed
assert qualifies(claim) == [Thought]

# 3. The missing part is a job for someone: go and find what was passed
#    over. Once it is linked, the same claim is a decision by structure.
alternative = Thought(
    record=Record(author="sam"),
    body="Staying with the current vendor through the next renewal.",
    about=["payroll"],
)
shown = claim.with_link("passed_over", alternative)
report = check(shown, known=[alternative])
print(f"with the alternative linked: fits={report.fits}, presumed={report.presumed}")
assert report.fits and not report.presumed

# 4. A thought nobody filed as anything is never presumed to be a decision.
plain = Thought(record=Record(author="sam"), body="Payroll ran late twice.", about=["payroll"])
assert not check(plain, Decision).presumed
