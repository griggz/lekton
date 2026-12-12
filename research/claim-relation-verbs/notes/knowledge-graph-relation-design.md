# Knowledge-graph and ontology practice for designing a relation vocabulary (with attention to relations between statements)

Reading notes. Every finding carries the URL of a page or PDF that was opened during this research. Three kinds of evidence are distinguished:

- **[direct]** means the wording was read in the source text itself (PDFs converted to text and read locally).
- **[via fetch]** means the page was opened through a fetch tool that returns short quotes plus paraphrase; the quotes are the tool's extraction of the page and long passages are paraphrased.
- **[UNVERIFIED]** means the claim comes from a search snippet, a secondary citation, or memory, and was not confirmed on an opened page.

Dates shown for living documents (RDF 1.2, CiTO, Wikidata reports) are the dates the pages displayed when read on 2026-12-12.

---

## 1. Small relation cores that lasted (SKOS, OBO Relation Ontology, Dublin Core): why small, why precisely defined, and what went wrong elsewhere

### Takeaway
The durable cores are tiny (SKOS: 3 semantic relations plus 5 mapping relations; Smith et al. 2005: 10 relations; PROV-O starting point: 9 properties; Dublin Core: one `relation` with 13 or so paired refinements) and their authors give the same three reasons: a relation only gets in if a simple definition can be agreed, a small set is what people will actually adopt, and shared relations are the precondition for combining data and detecting errors. The failure they were reacting to was not "too many relations" as such but relations used without definitions, so the same word (part_of, sameAs) carried several meanings.

### Cited Findings

**Smith et al. 2005, "Relations in biomedical ontologies", Genome Biology 6:R46**
- The problem statement: even is_a and part_of "are not always used in consistent fashion both within and between ontologies", and ontologies specify relations "in informal ways, often providing no definitions at all". [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Concrete damage from an undefined relation: "the pre-2004 versions of GO allowed at least three different readings of the expression 'part of'", and three of the four usage rules in GO's then-current documentation were incorrect. [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Damage from too FEW relations: because GO had "no direct means of asserting location relations", curators forced location into is_a and part_of, producing statements the authors call erroneous; the paper also ties a "paucity" of relation types to multiple-inheritance errors ("multiple inheritance often goes hand in hand with errors in ontology construction"). [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Damage from two relations with no drawn boundary: derives_from and develops_from were used with "no clear distinction ... between the two". [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- The set they define is ten relations in four groups: foundational (is_a, part_of), spatial (located_in, contained_in, adjacent_to), temporal (transformation_of, derives_from, preceded_by), participation (has_participant, has_agent). [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Stated reason for the size: the suite "has been designed to be sufficiently small to attract wide acceptance". [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Inclusion criteria: a relation had to be "general-purpose" (apply across all biological domains), show "a high degree of universality", and admit "a simple formal definition". "Those relations for which an appropriate simple definition could not be agreed upon were not included." [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Stated payoff of formal definitions: relational expressions "used in a uniform way" and "the automatic detection of errors". The authors also note the limit of logic alone: description logics "can do no more than guarantee consistent reasoning according to the definitions provided to them". [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Method of definition: class-level relations are defined through instance-level primitives using an "all-some" form (every instance of A stands in the instance-level relation to some instance of B). The paper says one "cannot make sense of what it means to say cell nucleus part_of cell" without going down to instances. [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Note on scope: the fetch found no criticism of the UMLS Semantic Network's large relation set in this paper; its critique is aimed at informal and undefined relations and at having too few of them. [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)

**OBO Foundry Principle 7 (Relations), the institutional follow-through**
- "Existing relations MUST be reused. New relations SHOULD be submitted to the Relations Ontology (RO)." [via fetch] [OBO Foundry FP-007](https://obofoundry.org/principles/fp-007-relations.html)
- Reason given: a reasoner "can only detect logical inconsistencies between ontologies and infer new axioms" if the ontologies "use the same relations". [via fetch] [OBO Foundry FP-007](https://obofoundry.org/principles/fp-007-relations.html)
- RO today describes itself as "a collection of relations intended primarily for standardization across ontologies", and ships a "Minimal subset" (ro/core.owl) alongside the full set, i.e. the core/extension split is preserved even after the ontology grew. [via fetch] [OBO Foundry RO page](https://obofoundry.org/ontology/ro.html)

**SKOS (W3C Recommendation, 2009)**
- Three semantic relations (broader, narrower, related), "Mirroring the fundamental categories of relations that are used in vocabularies such as thesauri". SKOS "does not, however, propose a standard set of such specializations", leaving finer distinctions to extensions. [via fetch] [SKOS Primer §2.3 and Appendix](https://www.w3.org/TR/skos-primer/)
- Design stance on precision versus restraint: where there was doubt about including a formal constraint, "the constraint has not been stated formally"; "Applications that require more constrained behaviour may define extensions to the SKOS vocabulary." [via fetch] [SKOS Reference §1.6](https://www.w3.org/TR/skos-reference/)
- The mapping relations (closeMatch, exactMatch, broadMatch, narrowMatch, relatedMatch) exist as a second small tier; closeMatch was deliberately made non-transitive while exactMatch is transitive, so users have a weaker relation to reach for when strict equivalence is not meant. [via fetch] [SKOS Reference §10](https://www.w3.org/TR/skos-reference/)

**Dublin Core (DCMI Metadata Terms, issued 2020-01-20)**
- One generic `relation` ("A related resource.") with named refinements declared as sub-properties: conformsTo, hasFormat/isFormatOf, hasPart/isPartOf, hasVersion/isVersionOf, references/isReferencedBy, replaces/isReplacedBy, requires/isRequiredBy, source. [via fetch] [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)
- `replaces`: a related resource that is "supplanted, displaced, or superseded" by the described resource. `isVersionOf`: a related resource of which the described resource is "a version, edition, or adaptation", with the comment "Changes in version imply substantive changes in content rather than differences in format." [via fetch] [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)
- Each `dcterms:` property is a sub-property of its legacy `/elements/1.1/` counterpart, so old and new data interoperate through the hierarchy. [via fetch] [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)

**PROV-O (W3C Recommendation, 2013), same shape**
- Starting-point set is 3 classes and 9 properties; expanded and qualified terms are layered on top "to provide an incremental introduction to the ontology". [via fetch] [PROV-O](https://www.w3.org/TR/prov-o/)

**AIF (Argument Interchange Format), same argument for a claim-relation vocabulary**
- "In order to promote this common understanding, the core ontology should be kept as basic as possible and the various elements of the ontology should be clearly defined." [direct] [AIF Specification, Univ. of Dundee, 2011, §1](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- A small shared core as interlingua cuts translation cost to "n instead of n² functions for n argumentation formats". [direct] [AIF Specification §1](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)

**What goes wrong with large, loosely defined relation sets (empirical)**
- Across Linked Open Data (LOD-a-lot, about 28 billion unique triples from about 650k datasets) there are 1,308,946 observed properties. They are "poorly linked": the ratio of equivalence sets to properties "tends to 1, indicating that few properties are declared equivalent to other properties", and about 88.7% of property equivalence sets are isolated (outside any hierarchy). The authors conclude "it is reasonable to suspect a high number of conceptual duplicates" and "The situation for properties is even worse" than for classes. [direct] [Asprino, Beek, Ciancarini, van Harmelen, Presutti 2019, "Observing LOD using Equivalent Set Graphs", arXiv:1906.08097, Table 1 and §6](https://arxiv.org/pdf/1906.08097)
- DBpedia versus Wikidata in 2014: "DBpedia, e.g., has over 18,000 properties while Wikidata has little more than 1,000". [direct] [Erxleben, Günther, Krötzsch, Mendez, Vrandečić 2014, ISWC, §1](https://iccl.inf.tu-dresden.de/w/images/3/3a/Wikidata-RDF-export-2014.pdf)
- schema.org additions frequently go unused: of 389 new properties in one change set, 109 "could not be observed until 2014"; in a later change set "109 out of 190 newly introduced properties were not used at all in the 2014 corpus"; 113 of 233 new classes were never observed. [direct] [Meusel, Bizer, Paulheim 2015, WIMS, §4.1](https://www.uni-mannheim.de/media/Einrichtungen/dws/Files_Research/Web-based_Systems/pub/Meusel-etal-Schema-org-Adoption-WIMS2015.pdf)
- owl:sameAs is the standard cautionary tale of one loosely used relation: a later survey attributes to Halpin et al. (ISWC 2010, "When owl:sameAs isn't the Same") an estimate that up to 20% of sameAs links are erroneous, against 2.8% in Hogan et al. 2012. [UNVERIFIED: search snippet of the survey, original not opened] [Raad et al., "The sameAs Problem" survey](https://ar5iv.labs.arxiv.org/html/1907.10528)

### Inferences
- The primary sources argue for small AND defined, and treat the two as linked: the admission test in Smith et al. ("no agreed simple definition, no entry") is what keeps the set small. Size is a consequence of the definitional bar, not a target in itself.
- Smith et al. also document the opposite failure: with too few relations, people overload the ones they have (location forced into part_of). A core therefore needs a sanctioned extension route, or the core verbs get stretched. Every surviving core examined here ships one (SKOS §1.6 and Primer §4.7, OBO sub-property rule, DC refinements, PROV expanded terms).
- The pairs that caused trouble (derives_from versus develops_from; exactMatch versus the looser thing people meant) were near-synonyms with no stated boundary. For any two verbs that could plausibly be used for the same link, the definitions should say what separates them.

### Gaps
- No primary source was opened that criticises a specific large relation inventory (for example the UMLS Semantic Network) by name. The request anticipated that Smith et al. made this argument; the fetched text does not show it.
- The Halpin et al. sameAs figure was not confirmed in the original paper.
- The current number of relations in RO was not stated on the page opened. (From memory it is several hundred; unverified.)

---

## 2. Relation hierarchies: one relation as a narrower form of another (RDFS/OWL, SKOS, CiTO, PROV, OBO)

### Takeaway
Yes: "small core plus optional narrower sub-relations, where the narrower statement entails the broader one" is the recognised pattern, written into RDFS/OWL semantics, recommended by the SKOS Primer, mandated by OBO, and used wholesale by CiTO, PROV-O and Dublin Core. The caution is empirical: in real Linked Data almost nobody uses the hierarchy mechanism, so the core has to be sufficient on its own and the hierarchy should be shallow.

### Cited Findings
- Semantics of a sub-property: `SubObjectPropertyOf(:hasWife :hasSpouse)` means "whenever B is known to be A's wife, it is also known to be A's spouse", and not the reverse. [via fetch] [OWL 2 Primer §4.5](https://www.w3.org/TR/owl2-primer/)
- Hogan et al. state the rule as: for sub-property, x–p→y implies x–q→y (example: "venue" sub-property of "location"). [via fetch] [Hogan et al. 2021, "Knowledge Graphs", Table 4.2](https://kgbook.org/)
- SKOS Primer §4.7 tells users to "create their own properties and classes and attach them to the standard SKOS vocabulary elements" using rdfs:subPropertyOf, with the worked example of `ex:broaderGeneric`, `ex:broaderPartitive` and `ex:broaderInstantive` under `skos:broader`. Stated benefit: a reasoner "will yield the inference of a skos:broader statement", so tools that only know plain SKOS still work. [via fetch] [SKOS Primer §4.7](https://www.w3.org/TR/skos-primer/)
- SKOS's own hierarchy: broader is a sub-property of broaderTransitive, narrower of narrowerTransitive, and broaderTransitive, narrowerTransitive and related are each sub-properties of semanticRelation. The mapping properties hang off the same tree (broadMatch under broader, narrowMatch under narrower, relatedMatch under related, exactMatch under closeMatch). [via fetch] [SKOS Reference §8.3, §10](https://www.w3.org/TR/skos-reference/)
- OBO makes it a rule: when an ontology needs a relation narrower than an existing RO one, "the new relation MUST be asserted to be a sub-property of the RO relation"; and for any new relation, "if a suitable RO parent exists ... the relation MUST be declared a sub-property of that parent." [via fetch] [OBO Foundry FP-007](https://obofoundry.org/principles/fp-007-relations.html)
- CiTO: "CiTO contains just two main object properties, cito:cites and its inverse cito:isCitedBy", "each of which has forty-one sub-properties". The sub-properties of cites include supports, confirms, disputes, refutes, disagrees with, agrees with, critiques, extends, updates, corrects, obtains background from, uses data from, cites as evidence, and replies to. The page listed 100 object properties in total; version shown was 2.9.2. [via fetch] [CiTO documentation](https://sparontologies.github.io/cito/current/cito.html)
- PROV-O: `prov:wasInfluencedBy` is the super-property of all influence relations; `prov:wasDerivedFrom` has narrower forms `wasRevisionOf` (derived entity contains substantial content from the original, such as two editions of a book), `wasQuotedFrom` and `hadPrimarySource`. Guidance: the more specific sub-properties "should be used when applicable". [via fetch] [PROV-O](https://www.w3.org/TR/prov-o/)
- Dublin Core: thirteen-plus refinements declared as sub-properties of `relation`. [via fetch] [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)
- How much the mechanism is used in the wild: among 1,308,946 LOD properties there are only 147,606 hierarchy edges; about 88.7% of property equivalence sets are isolated; the maximum hierarchy height is 14 but "almost all ES (∼100%) belong to flat hierarchies". The authors: "We speculate that ontology engineers put more care into designing their classes than they put in designing their properties." [direct] [Asprino et al. 2019, Table 1 and §6](https://arxiv.org/pdf/1906.08097)

### Inferences
- The interoperability claim in the question holds exactly as posed: if graph A uses `supports` and graph B uses `supportsWithData` declared as a sub-relation of `supports`, a consumer that knows only the core reads B's edges as `supports`. This is the SKOS Primer's broaderPartitive example with different words.
- The entailment runs one way only (narrow implies broad). A consumer that sees `supports` may not assume any narrower verb.
- Because sub-relation declarations are so rarely published or consumed in practice, the declaration should travel with the data (or the library), not live in a separate document a consumer has to go and find; and a consumer with no declaration at all should fail soft by treating an unknown verb as unknown, not as the nearest core verb.
- A single top relation above the core (SKOS `semanticRelation`, PROV `wasInfluencedBy`, CiTO `cites`, DC `relation`) is the norm in every vocabulary examined. It gives "these two are linked somehow" a name and a home for verbs that have no core parent.

### Gaps
- CiTO's individual property definitions were not visible in the portion of the page that was read, so the exact definitions of cito:supports, cito:disputes and cito:repliesTo are not quoted here.
- No source was found that states an optimal depth for a property hierarchy.

---

## 3. Formal properties of relations: direction, inverses, symmetry, transitivity

### Takeaway
The standards declare, per relation, its direction (in prose, in the definition), whether it is symmetric, whether it is transitive, what it is the inverse of, and what it is disjoint with. On inverses the most explicit guidance (PROV-O Appendix B) is: pick one direction as the stored form, do not define both as first-class, but reserve a name for the inverse so nobody invents their own. On transitivity the SKOS lesson is: keep the asserted relation direct and non-transitive, and provide the transitive closure as a separate derived relation above it.

### Cited Findings

**Direction**
- SKOS fixes direction in words because the name alone is ambiguous: "A triple <A> skos:broader <B> asserts that <B>, the object of the triple, is a broader concept than <A>, the subject of the triple." [via fetch] [SKOS Reference §8.1](https://www.w3.org/TR/skos-reference/)
- Dublin Core definitions are phrased from the described resource outward (for example `replaces`: a related resource that is supplanted "by the described resource"), so each definition carries its direction. [via fetch] [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)
- OBO asks that for a new relation "An effort to specify a domain and range for the relation SHOULD be made". [via fetch] [OBO Foundry FP-007](https://obofoundry.org/principles/fp-007-relations.html)

**Inverses**
- PROV-O "intentionally avoids defining too many properties' inverses". Reason one: "When all inverses are defined for all properties, modelers may choose from two logically equivalent properties when making each assertion", and "developers consuming the assertions may need to exert extra effort to handle both". Reason two, pulling the other way: "the absence of defined inverses can lead to a different risk to interoperability", namely people minting their own (`my:hadDerivation`, `your:ledTo`). Resolution: PROV-O "reserves the names of the PROV-O inverses" through a `prov:inverse` annotation on each property (wasDerivedFrom reserves hadDerivation). [via fetch] [PROV-O Appendix B](https://www.w3.org/TR/prov-o/)
- SKOS declares the pair formally ("skos:narrower is owl:inverseOf the property skos:broader") but the Primer warns that the second direction can be omitted only if "an OWL reasoner is used to infer it" before the data is used. [via fetch] [SKOS Reference S25; SKOS Primer §2.3.1](https://www.w3.org/TR/skos-primer/)
- Property-graph guidance: storing both `NEXT` and `PREVIOUS` makes one relationship redundant, because the query language "also allows bi-directional matches". [via fetch] [Neo4j, Modeling designs](https://neo4j.com/docs/getting-started/data-modeling/modeling-designs/)
- Smith et al.: "Inverses can be unproblematically defined for all instance-level relations." For class-level relations "the issue of corresponding inverses is more problematic": cell nucleus part_of cell holds, but cell has_part cell nucleus does not (not every cell has a nucleus). [via fetch] [Smith et al. 2005, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- Dublin Core states inverses only in comments ("This property is an inverse property of ...") on the page read; no owl:inverseOf declarations were visible there. [via fetch] [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)
- CiTO goes the other way and ships a named inverse for each sub-property (is supported by, is disputed by, is cited as evidence by, has reply from), which is how it reaches 100 object properties from 41 kinds of citation. [via fetch] [CiTO documentation](https://sparontologies.github.io/cito/current/cito.html)
- Hogan et al. define inverse as: x–p→y if and only if y–q→x. [via fetch] [Hogan et al. 2021, Table 4.2](https://kgbook.org/)

**Symmetry**
- "skos:related is an instance of owl:SymmetricProperty." closeMatch, exactMatch and relatedMatch are symmetric too. [via fetch] [SKOS Reference S23, S44](https://www.w3.org/TR/skos-reference/)
- OWL definitions: symmetric "relates A with B exactly if it relates B with A"; asymmetric means if A is linked to B then B is never linked to A; irreflexive means "no individual can be related to itself". [via fetch] [OWL 2 Primer §6.1](https://www.w3.org/TR/owl2-primer/)
- Symmetry can fail to carry over between levels: class-level adjacent_to "is not a symmetric relation, in contrast to its instance-level counterpart". [via fetch] [Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)
- AIF does NOT treat conflict as symmetric: conflict schemes have a conflicting element and a conflicted element, and "symmetry is not automatically assumed so that for a symmetrical conflict a scheme has to be applied twice." [direct] [AIF Specification §1.3.2](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)

**Transitivity**
- SKOS: broader and narrower "are only used to assert a direct (i.e., immediate) hierarchical link", and "to support this usage convention, the properties skos:broader and skos:narrower are not declared as transitive properties." Because "Some applications need to make use of both direct and indirect hierarchical links", there is a transitive super-property (broaderTransitive) which lets the direct-link information "be preserved". [via fetch] [SKOS Reference §8.1, §8.6.6](https://www.w3.org/TR/skos-reference/)
- "skos:related is not defined as a transitive property", because transitivity would produce unwanted links. [via fetch] [SKOS Primer §2.3.2](https://www.w3.org/TR/skos-primer/)
- exactMatch is transitive, closeMatch deliberately is not. [via fetch] [SKOS Reference §10.1](https://www.w3.org/TR/skos-reference/)
- Smith et al. tabulate transitivity, symmetry, reflexivity and antisymmetry for every relation (their Table 3): is_a and part_of are transitive, reflexive and antisymmetric; transformation_of, derives_from and preceded_by are transitive; "containment is not a transitive relation". [via fetch] [Smith et al. 2005, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)

**Disjointness between relations**
- "skos:related is disjoint with the property skos:broaderTransitive" (two concepts cannot be both associated and hierarchically linked), and "skos:exactMatch is disjoint with each of the properties skos:broadMatch and skos:relatedMatch." [via fetch] [SKOS Reference S27, S46](https://www.w3.org/TR/skos-reference/)
- OWL: "two properties are disjoint if there are no two individuals that are interlinked by both properties." [via fetch] [OWL 2 Primer §6.1](https://www.w3.org/TR/owl2-primer/)

### Inferences
- "Store one direction, derive the inverse" is best practice in the PROV-O and property-graph sources, with one condition PROV-O adds: publish the inverse's name so readers and UIs have a word for the reverse reading. SKOS and CiTO store-or-infer both, and SKOS's own Primer admits this only works if a reasoner runs.
- The per-relation table in Smith et al. (Table 3) is the model deliverable: one row per relation, one column per formal property, filled in even when the answer is "none".
- Because edges between individual claims are instance-level links, Smith et al.'s inverse problem (which arises only for class-level all-some relations) does not apply; every verb between two particular claims has a well-defined inverse.
- The SKOS split between an asserted direct link and a derived transitive closure is the pattern for any "chain" relation (version lineages, replacement chains): assert only the immediate predecessor, compute the ancestry.

### Gaps
- No source was found that gives a general rule for choosing WHICH direction to store. PROV-O's choice (past-pointing: the later thing points to the earlier thing it came from) is a convention observable in its property names, not a rule the opened text stated.
- PROV-O's reserved-inverse table itself was not read line by line; only the rationale and the wasDerivedFrom/hadDerivation example were confirmed.

---

## 4. Relations between statements: RDF reification, named graphs, RDF 1.2 triple terms, Wikidata's statement model, n-ary relations

### Takeaway
Every mainstream approach ends at the same place: to say something about a statement you give the statement (or one occurrence of it) an identifier, and then that identifier can be the subject or object of ordinary relations. RDF 1.2 standardises this as a "reifier" linked by `rdf:reifies` to a "triple term" that is not thereby asserted. Wikidata gives every statement an ID, a rank, qualifiers and references, keeps wrong and disputed statements instead of deleting them, but does not allow a statement to be the subject or object of another statement: "statement disputed by" and "statement supported by" are qualifiers whose value is an entity (who disputes or supports), not another statement.

### Cited Findings

**RDF 1.2 (the current standard-track answer)**
- Status when read: RDF 1.2 Concepts was a "W3C Candidate Recommendation Draft 16 November 2026"; the RDF 1.2 Primer was a W3C Group Note Draft dated 04 December 2026. Neither is yet a full Recommendation. [via fetch] [RDF 1.2 Concepts](https://www.w3.org/TR/rdf12-concepts/); [RDF 1.2 Primer](https://www.w3.org/TR/rdf12-primer/)
- "A triple term is an RDF triple used as an RDF term within another triple." In standard RDF 1.2 a triple term may appear only in object position. [via fetch] [RDF 1.2 Concepts §1.5, §3.1](https://www.w3.org/TR/rdf12-concepts/)
- "A reifying triple is a triple where the predicate is rdf:reifies and the object is a triple term." "The subject of that triple is called a reifier, and it can be the subject or object of other triples." [via fetch] [RDF 1.2 Concepts §1.5](https://www.w3.org/TR/rdf12-concepts/)
- A triple term "denotes a proposition" and is not claimed true merely by being mentioned: "a triple can appear as a triple term, an asserted triple, or both." "An asserted triple is a claim that the corresponding proposition is true." [via fetch] [RDF 1.2 Concepts §1.5, §1.8, §3.6](https://www.w3.org/TR/rdf12-concepts/)
- The Primer on purpose: triple terms are "used to relate to propositions, not to state them", which covers suggestions, disputed claims and unknown propositions; one statement may have multiple reifiers describing different circumstances (its example types Alice's claim as an `rdf:Statement` with a date and a creator). [via fetch] [RDF 1.2 Primer §3.5](https://www.w3.org/TR/rdf12-primer/)

**Named graphs**
- RDF leaves their meaning open: "the graph name is not required to denote the graph" and "RDF does not place any formal restrictions on what resource the graph name may denote." [via fetch] [RDF 1.2 Concepts §4](https://www.w3.org/TR/rdf12-concepts/)
- Erxleben et al. on why Wikidata did not use them: RDF 1.1 gives named graphs "a 'minimal semantics' meaning that entailment is not defined", and with them "essential parts of the modelled data are encoded as annotations on graph names, for which no current standard provides any semantics." [direct] [Erxleben et al. 2014 §4.2](https://iccl.inf.tu-dresden.de/w/images/3/3a/Wikidata-RDF-export-2014.pdf)
- Hogan et al. call named graphs "the most flexible" higher-arity option, because one named graph can hold several edges sharing a context, and RDF* "the least flexible", because without an edge identifier it cannot pair different groups of context values on one edge (their example: two separate presidency periods for the same person and office). [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)

**Classic RDF reification and its critics**
- The RDF reification vocabulary "has been discussed controversially since it is rather inefficient (using four triples to represent one reified triple), and since it lacks a formal semantics (to relate reified and original triple)." [direct] [Erxleben et al. 2014 §4.1](https://iccl.inf.tu-dresden.de/w/images/3/3a/Wikidata-RDF-export-2014.pdf)
- Hogan et al. note for all reification forms that a reified edge does not assert the edge it reifies. [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)
- Head-to-head on Wikidata data across five SPARQL engines (standard reification, n-ary relations, singleton properties, named graphs): "we found no clear winner between standard reification, n-ary predicates and named graphs"; singleton properties were most concise in triples but four of five engines "struggled with the high number of unique predicates"; n-ary relations were "the only model with built-in support for SPARQL property paths". [direct] [Hernández, Hogan, Krötzsch 2015, "Reifying RDF: What Works Well With Wikidata?", Conclusions](https://iccl.inf.tu-dresden.de/w/images/5/52/Hernandez-Hogan-Kroetzsch-RDF-reification-evaluation-SSWS2015.pdf)

**W3C Note, "Defining N-ary Relations on the Semantic Web" (Noy and Rector, Working Group Note, 12 April 2006)**
- Use cases that force a relation to become its own individual: a relation needing an extra attribute ("Christine has breast tumor with high probability"), several aspects of one relation, a relation with no distinguished participant (a purchase with buyer, seller, object, amount), and ordered arguments. [via fetch] [N-ary Relations Note](https://www.w3.org/TR/swbp-n-aryRelations/)
- Pattern 1: create a class for the relation and make each relation instance an individual with a property to each participant (a "reified relation"). [via fetch] [N-ary Relations Note](https://www.w3.org/TR/swbp-n-aryRelations/)
- The Note separates this from RDF statement reification: RDF reification is for adding information about a triple (such as its source), whereas in n-ary relations the extra arguments "do not usually characterize the statement" but the relation instance itself. [via fetch] [N-ary Relations Note](https://www.w3.org/TR/swbp-n-aryRelations/)
- Costs it lists: the relation individuals need names or blank nodes; the new class "limits the use of many OWL constructs"; inverses become more work because each participant link needs its own. [via fetch] [N-ary Relations Note](https://www.w3.org/TR/swbp-n-aryRelations/)

**Wikidata's statement model**
- Structure: a Statement has a subject, a main snak (property plus value, or "some value", or "no value"), a rank, optional qualifier snaks, and reference records. Qualifiers "store additional information that does not directly refer to the subject", such as the period a claim applied. [via fetch] [Wikibase DataModel](https://www.mediawiki.org/wiki/Wikibase/DataModel)
- A statement's subject must be an Entity and a snak's value must be a data value or an Entity; statements are neither, so by the grammar a statement cannot be the subject or object of another statement and can only be annotated through qualifiers and references. (This is the fetch tool's reading of the grammar; the page does not state it as a rule.) [via fetch] [Wikibase DataModel](https://www.mediawiki.org/wiki/Wikibase/DataModel)
- Statements are claims with sources, not facts. A deprecated statement can be a correct record of a wrong claim: "the statement is not wrong – the historic document that is given as a reference really made the erroneous claim." [via fetch] [Wikibase DataModel](https://www.mediawiki.org/wiki/Wikibase/DataModel)
- Erxleben et al.: qualifiers "provide additional context information for the claim" and references "support the claim"; a no-value statement beside a valued one is "not contradictory" and "This might even be desirable to capture conflicting claims of different references." "Wikidata statements can even be argued to be the primary subjects that Wikidata collects information about. In this sense, representing Wikidata objects by RDF individuals is not a technical workaround but a modelling goal." [direct] [Erxleben et al. 2014 §2.2, §3.2, §4.1](https://iccl.inf.tu-dresden.de/w/images/3/3a/Wikidata-RDF-export-2014.pdf)
- Ranks: preferred ("the most current statement or statements that best represent consensus"), normal ("provides no judgement or evaluation of a value's accuracy and currency"), deprecated ("used for statements that are known to include errors"). [via fetch] [Wikidata Help:Ranking](https://www.wikidata.org/wiki/Help:Ranking)
- Keep, do not delete: "Marking erroneous statements as deprecated instead of simply deleting such statements has three benefits", one being that it "allows other users to know not to re-add the value". Editors record why with the qualifier "reason for deprecated rank (P2241)". [via fetch] [Wikidata Help:Ranking](https://www.wikidata.org/wiki/Help:Ranking)
- Superseded is not the same as wrong: deprecation "does not apply to correct historical information"; such statements keep normal rank with start and end dates ("all positions held in the past should be given the normal rank"). [via fetch] [Wikidata Help:Ranking](https://www.wikidata.org/wiki/Help:Ranking)
- Ranks as a default filter: "deprecated statements will never be used unless that is specifically requested." In RDF each statement is a node (`wds:`) reached by `p:`, with `ps:` for the value, `pq:` for qualifiers and `prov:wasDerivedFrom` for references, plus a shortcut "truthy" triple (`wdt:`) for best-rank statements only; deprecated statements never get a truthy triple. The simple form exists because it is "convenient to search, index and match". [via fetch] [Wikidata Help:Ranking](https://www.wikidata.org/wiki/Help:Ranking); [Wikibase RDF Dump Format](https://www.mediawiki.org/wiki/Wikibase/Indexing/RDF_Dump_Format)
- "statement disputed by" (P1310): "entity that disputes a given statement"; data type Item; instance of Wikidata qualifier; scope constraint "as qualifier". One example on the page pairs it with deprecated rank and reason "disputed". [via fetch] [Wikidata P1310](https://www.wikidata.org/wiki/Property:P1310)
- "statement supported by" (P3680): "entity that supports a given statement"; data type Item; qualifier only; aliases include "according to" and "claimed by"; constraint note "Please provide clear and specific attribution." [via fetch] [Wikidata P3680](https://www.wikidata.org/wiki/Property:P3680)

**Claim-to-claim relation vocabularies outside RDF plumbing**
- CiTO's sub-properties of `cites` (supports, disputes, refutes, agrees with, replies to, updates, extends, corrects) are plain binary relations between two works, and CiTO also offers a reified form: "the reifying class is cito:Citation", with `hasCitingEntity`, `hasCitedEntity` and `hasCitationCharacterization`. [via fetch] [CiTO documentation](https://sparontologies.github.io/cito/current/cito.html)
- AIF: relations between two propositions always pass through a scheme node (see section 5). [direct] [AIF Specification §1.2](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)

### Inferences
- Current best practice, read across these sources: (a) the thing related is an identified statement-occurrence (RDF 1.2 reifier, Wikidata statement ID), not the bare proposition, because the same proposition can be asserted by different parties in different circumstances; (b) mentioning a statement must not assert it; (c) keep a cheap direct form for the common case and a full form for when annotation is needed (Wikidata truthy versus full; PROV unqualified versus qualified; CiTO property versus cito:Citation).
- A design in which each claim is already a first-class node with its own identity has done step (a) at the outset. Edges between claims are then ordinary binary relations between identified things, and none of the reification machinery is needed to express "claim A contradicts claim B". Reification only re-enters if the EDGE itself needs to be talked about (section 5).
- Wikidata treats dispute and support as attribution (who disputes), not as a link to a counter-statement. A vocabulary with claim-to-claim `supports` and `contradicts` is doing something Wikidata's model cannot, and its nearer precedents are CiTO and AIF.
- Wikidata's rank guidance draws a line worth copying: replaced-but-was-right (keep, date it) versus wrong (deprecate with a reason). That is the same line as between superseding a claim and contradicting it.

### Gaps
- Vrandečić and Krötzsch 2014 ("Wikidata: a free collaborative knowledgebase", CACM 57(10), 78-85, DOI 10.1145/2629489) could not be opened (HTTP 403 at cacm.acm.org; author page under maintenance). Its design principles, including the often-cited plurality principle, are therefore [UNVERIFIED] here; the equivalent points above are sourced from Erxleben et al. 2014 and the Wikibase data model page instead.
- RDF 1.2 Concepts was only read to about its first 100,000 characters; no passage comparing triple terms to the RDF 1.1 reification vocabulary was seen.
- Usage counts for P1310 and P3680 were not shown on their pages.

---

## 5. Plain edge or a node of its own? The case for reifying relations, and when it is over-engineering

### Takeaway
Three independent traditions say the same thing: make the relation a node when the relation itself needs to carry something (an author, a date, evidence, a type of reasoning) or needs to be the target of another relation (attacked, preferred, supported). AIF does this for every link between two claims. PROV-O and Neo4j treat it as an upgrade applied only where needed, and say so: the qualified form "is more verbose" and the plain form "should be favored" when there is nothing extra to say.

### Cited Findings

**AIF: every relation between two claims is a node**
- Two node types: information nodes (I-nodes, propositions) and scheme nodes (S-nodes). S-nodes are rule application nodes (RA), "which denote specific inference relations", conflict application nodes (CA), "which denote specific conflict relations", and preference application nodes (PA), "which denote specific preference relations". [direct] [AIF Specification §1.2](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- Edges are any node pairs except I-to-I: "I-nodes can only be connected to other I-nodes via S-nodes, that is, there must be a scheme that expresses the rationale behind the relation between I-nodes." [direct] [AIF Specification, Definition 1.1](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- What this buys: a relation can itself be attacked. In the worked example, "Dr. Phil is not reliable" does not conflict with the conclusion; it conflicts with the inference node RA1 (the application of Expert Opinion). A preference node can likewise prefer one inference over another. S-nodes "can be connected to other S-nodes directly". [direct] [AIF Specification §1.3.2, §1.3.3, Figures 4 and 5](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- Nodes "can have various attributes (e.g. creator, date)". [direct] [AIF Specification §1.2](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- Inference, conflict and preference "are treated as genera of a more abstract class of schematic relationships", "which allows the three types of relationship to be treated in more or less the same way, which in turn greatly simplifies the ontological machinery". [direct] [AIF Specification §1.3](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- Consequence for edges: in the original AIF papers "it is argued that edges in a graph need not be typed and that the meaning of edges can always be inferred when necessary from the types of nodes they connect." The 2011 spec reports "some exceptional situations": an edge between an RA-node and a PA-node can mean two different things, so "we need to know which forms are fulfilled by the nodes" (premise, conclusion, preferred element, and so on). [direct] [AIF Specification §1.2](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)

**Wikidata: the statement is the unit**
- Statements are reified by design, "not a technical workaround but a modelling goal", so each can carry rank, qualifiers and references. [direct] [Erxleben et al. 2014 §4.1](https://iccl.inf.tu-dresden.de/w/images/3/3a/Wikidata-RDF-export-2014.pdf)
- The cost is acknowledged ("RDF leads to a rather complex representation where information is distributed across many triples") and offset by a simplified export: statements without qualifiers as single triples, with the warning that "omitting qualifiers may change the meaning of the statement substantially". [direct] [Erxleben et al. 2014 §4, §4.3](https://iccl.inf.tu-dresden.de/w/images/3/3a/Wikidata-RDF-export-2014.pdf)

**PROV-O: plain by default, qualified on demand**
- The Qualification Pattern "restates an unqualified influence relation by using an intermediate class" (prov:used becomes a prov:Usage node that can carry prov:atTime, a role, and so on). [via fetch] [PROV-O](https://www.w3.org/TR/prov-o/)
- The qualified form "is more verbose", so the unqualified form "should be favored" when no extra properties are needed. Consumers "should recognize both qualified and unqualified forms, and treat the qualified form as implying the unqualified form." [via fetch] [PROV-O](https://www.w3.org/TR/prov-o/)

**Property-graph modelling guides**
- Hogan et al.: in a plain edge-labelled graph "we cannot directly annotate an edge", and the fix is "we could add a new node"; property graphs put the annotation on the edge; "directed-edge labelled graphs offer a more minimal model, while property graphs offer a more flexible one", and either converts to the other "without loss of information". [via fetch] [Hogan et al. 2021 §2.1.3](https://kgbook.org/)
- Neo4j: a relationship cannot connect more than two nodes; this "can be solved by using an intermediary node". Intermediate nodes are for data that "need to be in the graph but don't seem to fit neatly into the initial model", and for sharing one context among several participants. [via fetch] [Neo4j, Modeling designs](https://neo4j.com/docs/getting-started/data-modeling/modeling-designs/)
- On timing: you "rarely recognize the need for them at the outset of the data modeling", so expect to add them by refactoring. [via fetch] [Neo4j, Modeling designs](https://neo4j.com/docs/getting-started/data-modeling/modeling-designs/)

**When it is over-engineering**
- PROV-O's own rule (above): no extra properties to state means use the plain edge. [via fetch] [PROV-O](https://www.w3.org/TR/prov-o/)
- The n-ary Note's cost list: more individuals to name, OWL constructs that stop working, inverses that multiply. [via fetch] [N-ary Relations Note](https://www.w3.org/TR/swbp-n-aryRelations/)
- Query cost is real but bounded: reified models need extra joins through the statement identifier, and no reification model clearly beat the others. [direct] [Hernández et al. 2015](https://iccl.inf.tu-dresden.de/w/images/5/52/Hernandez-Hogan-Kroetzsch-RDF-reification-evaluation-SSWS2015.pdf)
- RDF*-style "edge as term, no edge ID" is too little: it cannot hold two differently qualified occurrences of the same edge. [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)

### Inferences
- The test the sources converge on: does anything need to point AT the relation, or hang OFF it? If an edge needs an author, a timestamp or a provenance marker, edge properties (property-graph style) suffice. If an edge needs to be disputed, supported or preferred by other content, it needs identity, which means a node.
- When the nodes of the graph are themselves claims, there is a third option the generic guides do not consider: a disputed relation can be written as a claim whose content is the relation ("A supports B"), and that claim then takes part in the ordinary verbs. This is AIF's move (the inference is a node) reached without making every edge a node.
- AIF's untyped edges versus typed nodes is the mirror image of typed edges versus untyped nodes. AIF's experience is a warning for both: inferring one from the other "always" works until two structures look alike, and then an explicit role marker is needed.
- PROV-O's rule that the qualified form implies the unqualified one is the compatibility guarantee to copy: a consumer that only reads plain edges must still see the edge.

### Gaps
- The original AIF papers (Chesñevar et al. 2006, Knowledge Engineering Review 21(4), 293-316; Rahwan and Reed 2009) were not opened; their positions are reported through the 2011 Dundee specification, which cites them. [UNVERIFIED at the original]
- No source was found giving a quantitative threshold (for example a share of edges needing annotation) at which reifying everything becomes preferable.

---

## 6. Types on nodes versus types inferred from edges

### Takeaway
Inferring what a node is from the relations it takes part in is established practice with three named mechanisms: OWL defined classes (membership is entailed by a property restriction), SHACL targets and shapes (nodes are selected by the predicates they carry, regardless of any type label, and checked for structure), and AIF forms (a node "fulfils" premise, conclusion or conflicting element by its position). The same sources supply the caveats: under the open-world assumption a missing edge proves nothing, universal restrictions are satisfied vacuously, and SHACL keeps "has this type label" and "conforms to this shape" as two separate questions.

### Cited Findings

**OWL: classes defined by edges**
- Class constructors exist "in order to define new classes as combination of others". With SubClassOf they give "necessary, but not sufficient, conditions for a class"; with EquivalentClasses the two classes "contain exactly the same individuals", so anything meeting the condition is inferred to be a member. Example: Parent defined as `hasChild some Person`. [via fetch] [OWL 2 Primer §4.2, §5.1, §5.2](https://www.w3.org/TR/owl2-primer/)
- Hogan et al. list the class features that define membership from a node's edges: Has Value (x is of type c iff x–p→y), Has Self, Some Values (x is of type c iff there is some a with x–p→a and a of type d), All Values, Cardinality and Qualified Cardinality. [via fetch] [Hogan et al. 2021, Table 4.3](https://kgbook.org/)
- Caveat stated there: All Values is satisfied vacuously when no such edge exists, so it can infer types wrongly. The OWL Primer makes the same point with `hasChild only HappyPerson`, which also matches people with no children. [via fetch] [Hogan et al. 2021 §4](https://kgbook.org/); [OWL 2 Primer §5.2](https://www.w3.org/TR/owl2-primer/)
- Open world: a fact absent from an OWL document "may simply be missing (but possibly true), following the open-world assumption". OWL is "not a schema language for syntax conformance". [via fetch] [OWL 2 Primer §2](https://www.w3.org/TR/owl2-primer/)
- Domain and range also type nodes from edges: defining a property's domain or range indicates "the class(es) of entities" at either end. [via fetch] [Hogan et al. 2021 §3.1.1](https://kgbook.org/)

**SHACL (W3C Recommendation, 20 July 2017): select and check by structure**
- `sh:targetSubjectsOf` targets "the set of nodes in a data graph DG that are subjects of triples in DG with predicate p"; `sh:targetObjectsOf` does the same for objects. No rdf:type is involved. `sh:targetClass`, by contrast, selects by the stored type. [via fetch] [SHACL §2.1.3](https://www.w3.org/TR/shacl/)
- Conformance is a yes/no result about structure ("A focus node conforms to a shape if and only if ..."); the text read does not say that conforming assigns a type. [via fetch] [SHACL §3.5](https://www.w3.org/TR/shacl/)
- Results are graded and reported: severities `sh:Info`, `sh:Warning`, `sh:Violation`; "The specific values of sh:severity have no impact on the validation." [via fetch] [SHACL §2.1.4](https://www.w3.org/TR/shacl/)
- Hogan et al. on the division of labour: "semantic schemata allow for inferring new graph data, validating schemata allow for validating existing graph data." Shapes can be open (extra properties allowed) or closed. [via fetch] [Hogan et al. 2021 §3.1.2](https://kgbook.org/)
- Emergent schema: "a data graph will often exhibit latent structures that can be automatically extracted as an emergent schema". [via fetch] [Hogan et al. 2021 §3.1.3](https://kgbook.org/)

**AIF: roles by position**
- Nodes in an argument graph "fulfil (i.e. instantiate) specific argumentation-theoretic forms": premise, conclusion, conflicting element, conflicted element, preferred element, dispreferred element. An RA-node must have "at least one direct predecessor that fulfils the form premise and exactly one direct successor that fulfils the form conclusion". [direct] [AIF Specification §1.1, Definition 1.1](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- A proposition has no intrinsic kind; the same I-node is a conclusion of one inference and a premise of the next. One formalisation defines schemes "as combinations of classes of statements in OWL Description Logic (DL) and let the machinery of DL handle fulfilment". [direct] [AIF Specification §1.3, footnote 1](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)
- Limit: structure alone was ambiguous in "some exceptional situations", which is why forms had to be recorded. [direct] [AIF Specification §1.2](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)

**Evidence that stored type labels drift**
- In LOD, "only 31.7%" of class equivalence sets have at least one instance, and about 67% of top-level class sets have none; the authors read this as designers who "over-engineer ontologies beyond their actual requirements". Properties, by contrast, "are mostly instantiated (∼90%), which suggests that they are defined in response to actual need." [direct] [Asprino et al. 2019 §5, §6](https://arxiv.org/pdf/1906.08097)
- On the web, "the actually deployed data can heavily deviate from the standard definitions", including "the usage of elements in a context in which they are not supposed to be used". [direct] [Meusel, Bizer, Paulheim 2015 §1](https://www.uni-mannheim.de/media/Einrichtungen/dws/Files_Research/Web-based_Systems/pub/Meusel-etal-Schema-org-Adoption-WIMS2015.pdf)
- A 2025 arXiv study reports that misuse of Wikidata's instance-of and subclass-of labels affects at least 40% of sampled entities in most domains. [UNVERIFIED: search snippet only] [arXiv:2511.04926](https://arxiv.org/pdf/2511.04926)

### Inferences
- "A claim's kind is what its edges show" is the OWL defined-class idea, and specifically the Some Values form: "a Decision is a claim with a `resolves` edge to a Question" has the same shape as "a Parent is a person with a `hasChild` edge to a Person".
- "Keep the filed label, report it as presumed until the structure shows it" maps onto SHACL more closely than onto OWL: `sh:targetClass` uses the stored label to decide what to check, the shape checks the structure, and the outcome is a report with severities, not a rejection. OWL would silently infer; SHACL reports the gap.
- Kind definitions should be built from edges that are PRESENT (existential conditions). Definitions that depend on an edge being absent, or on "all edges of this type point to X", inherit the vacuous-truth and open-world problems the sources warn about. A node with no edges yet has no shown kind, which is different from having shown itself not to be that kind.
- The LOD figures give an empirical reason to prefer typing by edges: people define relations when they need them and use them (about 90% instantiated), while class labels are invented ahead of need and left empty (about two thirds of top-level classes uninstantiated).
- AIF shows the limit: when two kinds have the same edge signature, a recorded role is the tiebreaker. Keeping the filed label is that tiebreaker.

### Gaps
- No peer-reviewed comparison was found that tests stored labels against structurally inferred types for accuracy in a claim or argument graph.
- "Duck typing" as a term does not appear in the ontology sources read; the correspondence to structural typing is this note's framing.
- The Wikidata 40% figure was not confirmed in the paper itself.

---

## 7. Empirical studies of relation vocabulary use

### Takeaway
Relation usage is heavily skewed wherever it has been measured: property usage in Linked Open Data follows Zipf's law, about a tenth of a percent of properties account for the million-plus-use tier, and many defined terms are never used at all. The exact "top N relations cover X% of edges" figure for a single graph was not found in an opened source.

### Cited Findings
- LOD-a-lot (about 28 billion unique triples): 1,305,364 property equivalence sets. Of these, 1,173,510 (89.9%) are used more than once, 558,864 (42.8%) more than 10 times, 246,719 (18.9%) more than 100 times, 79,473 (6.1%) more than 1,000 times, 1,762 (0.13%) more than a million times, and 34 more than a billion times. Percentages computed here from the paper's Table 1 counts. [direct] [Asprino et al. 2019, Table 1](https://arxiv.org/pdf/1906.08097)
- The same paper: "the dimension of ESs follows the Zipf's law ... many ESs with few instances and few ESs with many instances", "a trend already observed in the early stages of the Semantic Web". About 10% of properties (131,854 sets) have no use at all. [direct] [Asprino et al. 2019 §5](https://arxiv.org/pdf/1906.08097)
- Earlier baseline, as reported by Asprino et al.: Ding and Finin (2006) "reported that 95% of semantic web terms (properties and classes) have no instances" (without inference). [direct for the report; UNVERIFIED at the original] [Asprino et al. 2019 §5](https://arxiv.org/pdf/1906.08097)
- Classes are worse than properties: only 31.7% of class equivalence sets have any instance. [direct] [Asprino et al. 2019 §5](https://arxiv.org/pdf/1906.08097)
- schema.org on the web (Microdata, Web Data Commons 2012 to 2014): 109 of 389 properties added in one release were never observed through 2014 (28%); 109 of 190 added in a later release were unused in the 2014 crawl (57%); 113 of 233 added classes were never observed (48%). [direct] [Meusel, Bizer, Paulheim 2015 §4.1](https://www.uni-mannheim.de/media/Einrichtungen/dws/Files_Research/Web-based_Systems/pub/Meusel-etal-Schema-org-Adoption-WIMS2015.pdf)
- Wikidata, top-100 property report dated 2 November 2026: cites work (P2860) 313,989,623; series ordinal (P1545) 212,904,566; author name string (P2093) 152,303,038; instance of (P31) 129,238,063; retrieved (P813) 126,726,044; stated in (P248) 126,383,454; reference URL (P854) 93,308,673. The 100th property (InChIKey, P235) stands at 2,864,429. [via fetch; the unit was reported as "item pages" and may be uses] [Wikidata Top100 properties report](https://www.wikidata.org/wiki/Wikidata:Database_reports/List_of_properties/Top100)
- Wikidata item mix: scholarly articles were 39.7% of items (45,991,546 of 115,913,183) in a breakdown the page itself marks as outdated; the site reported 124,381,301 items. [via fetch] [Wikidata:Statistics](https://www.wikidata.org/wiki/Wikidata:Statistics)
- Wikidata in 2014: "more than 15 million entities, including over 34 million statements" with "little more than 1,000" properties; 23,225,184 reference pointers resolved to only 124,068 distinct references. [direct] [Erxleben et al. 2014 §1, §2.2](https://iccl.inf.tu-dresden.de/w/images/3/3a/Wikidata-RDF-export-2014.pdf)

### Inferences
- On the Wikidata report's own numbers the first-ranked property is used roughly 110 times as often as the hundredth, and three of the top seven (retrieved, stated in, reference URL) are provenance properties attached to statements, not relations between entities. In the largest open knowledge graph, a large share of all relation use is statements about statements.
- The skew supports a small core on practical grounds: whatever is defined, most use will concentrate in a handful of relations, and the schema.org data shows that relations added speculatively have roughly even odds of never being used.
- The skew does not show that the long tail is worthless. Asprino et al. read the 90% instantiation rate of properties as evidence that properties are "defined in response to actual need". The tail is where the narrower verbs live; it just should not be in the core.

### Gaps
- No opened source gives a cumulative share ("the top k properties account for x% of statements") for Wikidata, schema.org or LOD. Wikidata's total statement and total property counts were not on the pages read, so shares could not be computed. (From memory Wikidata has over 12,000 properties; unverified.)
- LODStats, Linked Open Vocabularies usage studies, and Schmachtenberg, Bizer and Paulheim's 2014 best-practice adoption study were not opened.
- No usage study specific to argument or claim graphs (for example relation-type frequencies in AIFdb) was found.

---

## 8. Hogan et al. 2021, "Knowledge Graphs" (ACM Computing Surveys): context, provenance, statements about statements

### Takeaway
The survey treats "statements about statements" as one case of context, defined as the scope in which data are held true, and lays out four ways to represent it: as ordinary data, by reification, by higher-arity models (named graphs, property graphs, RDF*), and by annotations with their own algebra. It does not crown a winner; it ranks flexibility (named graphs most, RDF* least) and says the choice of graph model is often secondary to practical factors.

### Cited Findings
- Context is the "scope of truth": the setting in which some data are held to be true. It can attach to nodes, to edges, or to whole sub-graphs, and the examples are temporal, geographic and provenance. [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)
- Direct representation: treat context as data, for example by turning a relation into a node so it can carry dates. Standards named: the Time Ontology and the PROV Data Model. [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)
- Reification, three forms: RDF reification (a node for the edge, linked to its subject, predicate and object); n-ary relations (an edge node between source and target); singleton properties (a unique edge label linked to the original label). In none of them does the reified form assert the edge. [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)
- Higher-arity: named graphs are "the most flexible"; property graphs put context on the edge; RDF* is "the least flexible", since without an edge ID it cannot keep separate groups of context values on one edge. [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)
- Annotations: Temporal RDF (edges with intervals), Fuzzy RDF (edges with a degree of truth, example 0.8), and Annotated RDF, a domain-independent scheme where annotation values form an idempotent commutative semi-ring with meet and join, so annotations combine automatically under inference. [via fetch] [Hogan et al. 2021 §3.3](https://kgbook.org/)
- Provenance is one form of context; for Web data "tracking the source of data becomes of key importance", and named graphs let sources be told apart. [via fetch] [Hogan et al. 2021 §2.1.4, §3.3](https://kgbook.org/)
- On choosing a model: "property graphs can be translated to/from directed edge-labelled graphs without loss of information"; "Often the choice of model will be secondary to other practical factors". [via fetch] [Hogan et al. 2021 §2.1.3](https://kgbook.org/)
- Three roles of schema: semantic ("allows for defining the meaning of high-level terms", including sub-properties, domain, range), validating ("A shape targets a set of nodes in a data graph and specifies constraints on those nodes"), emergent. "Semantic schema are typically defined for incomplete graph data". [via fetch] [Hogan et al. 2021 §3.1](https://kgbook.org/)
- On assumptions: for an organisation that cannot have complete knowledge the open-world assumption is the appropriate one, though it makes yes/no answers hard, which motivates local closed-world assumptions. [via fetch] [Hogan et al. 2021 §3.1](https://kgbook.org/)
- Property features catalogued in Table 4.2: sub-property, domain, range, equivalence, inverse, disjointness, transitive, symmetric, asymmetric, reflexive, irreflexive, functional, inverse-functional, key, chain. [via fetch] [Hogan et al. 2021 §4](https://kgbook.org/)

### Inferences
- In the survey's terms, an edge between two claims that needs an author and a date is "context on an edge", and a claim graph whose edges are themselves disputable needs edge identity, which rules out the RDF*-without-ID option for the same reason the survey gives.
- Table 4.2 is a ready checklist of what could be declared for each verb. For a small claim vocabulary the applicable rows are sub-property, domain, range, inverse, symmetric or asymmetric, irreflexive, transitive, and disjointness.

### Gaps
- The survey's passages on Wikidata qualifiers and ranks (its later chapters) were not reached; only the first roughly 200,000 characters of the online book were read.
- Section and table numbers are those of the online book at kgbook.org and may differ from the ACM Computing Surveys pagination. The arXiv mirror (ar5iv) rendered only as far as §3.1.3.

---

## 9. Applying the findings to the proposed eight-verb core (passed_over, because, resolves, responds_to, supersedes, evolved_from, supports, contradicts)

### Takeaway
Eight verbs is squarely the size of the cores that lasted, and inferring a claim's kind from its edges has direct precedent (OWL defined classes, SHACL predicate targets, AIF forms). What best practice would add is the paperwork: one definition per verb that fixes direction and what separates it from its neighbour, a table of formal properties, one stored direction with a reserved inverse name, a declared way to add narrower verbs, and a decision on three overlaps the current glosses leave open (because versus supports, resolves versus responds_to, supersedes versus evolved_from).

### Cited Findings
Each requirement below restates a finding sourced earlier in these notes; the link is to the governing source.

- **Size.** Comparable cores: 10 relations ([Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/)), 3 plus 5 ([SKOS Reference](https://www.w3.org/TR/skos-reference/)), 9 starting properties ([PROV-O](https://www.w3.org/TR/prov-o/)), 3 genera of relation between claims: inference, conflict, preference ([AIF Specification](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)).
- **Admission test.** A verb belongs in the core only if a simple definition can be agreed and it is general-purpose; otherwise it waits. ([Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/))
- **Definitions must fix direction in words.** SKOS does not trust the name: "A skos:broader B asserts that B ... is a broader concept than A." ([SKOS Reference §8.1](https://www.w3.org/TR/skos-reference/)) An effort to state domain and range is expected. ([OBO FP-007](https://obofoundry.org/principles/fp-007-relations.html))
- **Definitions must separate near neighbours.** derives_from and develops_from went wrong for want of a drawn line. ([Smith et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175958/))
- **One stored direction, inverse name reserved.** ([PROV-O Appendix B](https://www.w3.org/TR/prov-o/)); redundant reverse edges are discouraged in property graphs. ([Neo4j](https://neo4j.com/docs/getting-started/data-modeling/modeling-designs/))
- **Declare symmetry explicitly, and note that conflict is not symmetric by default in AIF.** ([SKOS Reference S23](https://www.w3.org/TR/skos-reference/); [AIF Specification §1.3.2](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf))
- **Assert direct links; derive transitive closure separately.** ([SKOS Reference §8.1, §8.6.6](https://www.w3.org/TR/skos-reference/))
- **Declare which verbs exclude each other between the same pair.** ([SKOS Reference S27, S46](https://www.w3.org/TR/skos-reference/))
- **Narrower verbs are declared as sub-relations of a core verb and entail it.** ([SKOS Primer §4.7](https://www.w3.org/TR/skos-primer/); [OBO FP-007](https://obofoundry.org/principles/fp-007-relations.html); [CiTO](https://sparontologies.github.io/cito/current/cito.html))
- **Plain edge by default; a richer form only when the edge must carry or receive something, and the rich form implies the plain one.** ([PROV-O](https://www.w3.org/TR/prov-o/))
- **Existing-vocabulary neighbours.** supersedes: dcterms:replaces ("supplanted, displaced, or superseded"). evolved_from: dcterms:isVersionOf, prov:wasRevisionOf under prov:wasDerivedFrom. ([DCMI Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/); [PROV-O](https://www.w3.org/TR/prov-o/)) supports, contradicts-like and reply verbs: CiTO supports, disputes, refutes, replies to; Wikidata statement supported by (P3680) and statement disputed by (P1310). ([CiTO](https://sparontologies.github.io/cito/current/cito.html); [P3680](https://www.wikidata.org/wiki/Property:P3680); [P1310](https://www.wikidata.org/wiki/Property:P1310)) because, contradicts, passed_over: AIF inference (RA), conflict (CA) and preference (PA) applications. ([AIF Specification](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf))
- **Superseded is not contradicted.** Wikidata keeps correct-but-outdated statements at normal rank with dates and reserves deprecation for error. ([Wikidata Help:Ranking](https://www.wikidata.org/wiki/Help:Ranking))
- **Kind from edges.** OWL: a class can be defined so that membership follows from having an edge of a given type to a node of a given type ([OWL 2 Primer §5](https://www.w3.org/TR/owl2-primer/); [Hogan et al. Table 4.3](https://kgbook.org/)). SHACL: nodes are selected by the predicates they are subject or object of, independent of type label, and non-conformance is reported with a severity ([SHACL §2.1.3, §2.1.4](https://www.w3.org/TR/shacl/)). AIF: a proposition is a premise or a conclusion by position ([AIF Specification, Definition 1.1](https://arg-tech.org/wp-content/uploads/2011/09/aif-spec.pdf)).

### Inferences

**What best practice would require of the set as a whole**

1. A definition for each verb in the form "A verb B means ...", naming which end is which and what kind of claim is expected at each end where that matters (resolves expects a question at the object end; passed_over expects a decision at the subject end).
2. A formal-properties table in the manner of Smith et al.'s Table 3. A first pass, as inference from the one-line glosses given, to be checked against the real definitions:

| Verb | Symmetric? | Transitive as asserted? | Irreflexive | Inverse name to reserve | Note |
|---|---|---|---|---|---|
| passed_over | no (asymmetric) | no | yes | passed_over_by | AIF preference analogue; subject is the decision |
| because | no (asymmetric) | no; a chain of grounds is derivable | yes | grounds / is_ground_for | AIF inference analogue |
| resolves | no (asymmetric) | no | yes | resolved_by | object end is a question |
| responds_to | no | no | yes | has_response | see overlap 2 |
| supersedes | no (asymmetric) | assert direct only; derive the chain | yes | superseded_by | dcterms:replaces |
| evolved_from | no (asymmetric) | assert direct only; derive lineage | yes | evolved_into | dcterms:isVersionOf, prov:wasRevisionOf |
| supports | no (asymmetric) | no | yes | supported_by | see overlap 1 |
| contradicts | yes, if defined as "cannot both hold" | no | yes | itself | see note on symmetry |

3. One stored direction per verb. For the symmetric verb, store once and read both ways.
4. A stated extension rule: a new verb is declared as narrower than exactly one core verb, and any reader that does not know it may read it as that core verb. Keep the hierarchy one level deep; the LOD evidence is that deeper property hierarchies do not get used.
5. Optionally a single top relation ("is related to") above all eight, as SKOS, PROV, CiTO and Dublin Core all have, to give unparented custom verbs somewhere to attach.
6. Disjointness notes where two verbs must not both hold between the same ordered pair (supports and contradicts being the obvious one). Consistent with SKOS §1.6 and with a library that reports and does not block, these are things to report, not to reject.

**Three overlaps the glosses leave open**

- **Overlap 1: because versus supports.** "A because B" (A stands on B) and "B supports A" (B backs A) describe the same pair from opposite ends. Unless the definitions separate them, this is the situation PROV-O Appendix B warns about: two logically equivalent ways to record one link, and consumers who must check both. Defensible separations exist in the precedents: AIF distinguishes the author's own inference (an RA application, part of the argument as made) from other material; Wikidata distinguishes a statement's own references from "statement supported by" a third party. So `because` could be the grounds the claim's author gave, and `supports` backing asserted from outside, possibly by someone else and possibly later. If no such line is intended, one of the two should be the reserved inverse name of the other. The gloss for supports ("another claim backs this one") also leaves the stored direction unstated.
- **Overlap 2: resolves versus responds_to.** responds_to is glossed by what it does not do ("settles nothing"). Under sub-relation semantics a verb defined by exclusion cannot be the parent of the verb it excludes, and under open-world reading "settles nothing" cannot be shown by any edge that is present. Two clean options: define responds_to positively ("is offered in answer to") and make resolves a narrower verb of it, so every resolution is also a response; or keep them as siblings and declare them disjoint. The first matches the SKOS/PROV habit of a general relation with a stronger special case (related/broader is not the model here; wasDerivedFrom/wasRevisionOf is).
- **Overlap 3: supersedes versus evolved_from.** Dublin Core keeps replacement and versioning apart; PROV makes revision a kind of derivation. The definitions should say whether a later form of the same idea also supersedes the earlier form, or whether an idea can evolve while its earlier statement stands. Wikidata's rank guidance supports keeping both distinct from contradicts: replaced-but-was-right is not wrong.

**Symmetry of contradicts.** As glossed ("cannot both hold") it is a symmetric logical relation and should be declared so. AIF's directed conflict and Wikidata's and CiTO's "disputes" are a different, asymmetric relation (one party attacking another's claim). If that directed sense is wanted, it is a candidate narrower or separate verb, not a second reading of contradicts.

**passed_over is partly n-ary.** A rejection involves a decision, the alternative, and the question the decision answered. A binary edge from decision to alternative is sufficient as long as the question is reachable through the decision's resolves edge; this is the n-ary Note's Use Case 3 handled by letting an existing node (the decision) serve as the relation individual.

**Plain edge or node.** Keep the eight as plain typed edges with provenance on the edge, per PROV-O's "favor the unqualified form". Because the nodes are claims, an edge that someone wants to dispute can be restated as a claim about the two claims, which then takes part in the eight verbs itself. That reaches AIF's capability (an inference can be attacked) without AIF's cost (every link a node).

**Precedent for inferring a claim's kind from its edges.** Yes, three ways. It is an OWL defined class of the Some Values form; it is SHACL's `targetSubjectsOf`/`targetObjectsOf` plus a shape; and it is AIF's "fulfils the form". Holding the filed label as presumed until the structure shows it corresponds to SHACL's split between the stored type (which picks what to check) and the shape (which checks it), with the outcome reported at a severity. Two cautions from the same sources: build kind definitions from edges that are present, never from absent ones (open world, vacuous universals); and expect a few structurally identical cases where the filed label is the only tiebreaker (AIF's "exceptional situations").

### Gaps
- The formal-properties table and the reading of the three overlaps are inferences from a one-line gloss of each verb, not from the library's actual definitions. They should be rechecked against those.
- No source tested this particular eight-verb set, and no study was found measuring inter-annotator agreement on claim-relation verbs of this kind, which is the empirical test of whether the definitions separate the verbs in practice.
- Whether a decision-rejection relation like passed_over has a named equivalent in an established vocabulary beyond AIF's preference application was not established; IBIS-style issue/position/argument vocabularies were not researched here.
