# Research

Background research behind design decisions in lekton. Each folder holds one question: a report that answers it, and the source notes the report was written from.

| Question | Report | What came of it |
|---|---|---|
| Which relations should connect one claim to another? | [Claim relation verbs](claim-relation-verbs/report.md) | The core verbs in [docs/verbs.md](../docs/verbs.md) |

## How to read these

- **The report is the short version.** It leads with conclusions and links every finding to its source.
- **The notes are the long version.** One file per body of work, each with what was found, what was inferred, and what could not be confirmed.
- **Sources were opened on the date given in each folder.** Where a primary text was paywalled or would not open, the notes say what was read in its place.
- **Unverified findings stay marked as unverified.** Check the source before you rely on one.
- **A report records what was known when a decision was made.** It is not updated when the library changes. The docs say what the library does today.

## Claim relation verbs

Compiled 2026-12-12. The question was whether a small set of verbs between claims could be grounded in established work, and which set.

| Notes | Body of work |
|---|---|
| [Discourse coherence relations](claim-relation-verbs/notes/discourse-coherence-relations.md) | RST, PDTB, SDRT, Hobbs, Kehler, the cognitive approach to coherence relations, ISO 24617-8 |
| [Argumentation relations](claim-relation-verbs/notes/argumentation-relations.md) | Dung, bipolar frameworks, Pollock, ASPIC+, AIF, argument-mining corpora |
| [Citation and scientific discourse](claim-relation-verbs/notes/citation-and-scientific-discourse.md) | CiTO, citation function classification, scite, micropublications, discourse graph tools |
| [Justification, revision, and rationale](claim-relation-verbs/notes/justification-revision-rationale.md) | Truth maintenance, belief revision, PROV, Dublin Core, design rationale, questions under discussion |
| [Knowledge-graph relation design](claim-relation-verbs/notes/knowledge-graph-relation-design.md) | SKOS, the OBO relation ontology, RDF 1.2, Wikidata, vocabulary usage studies |

The report weighs eight verbs as they were proposed before the research. Two things changed as a result, and the report gives the reasons: the symmetric `contradicts` became a directed `disputes`, and a neutral `relates_to` was added. The convergence across the five bodies of work is a synthesis made here. No single source states it as a tested claim.
