# Discourse coherence relations: how many relations between statements, and which small core the field converged on

Verification tags used on every finding:
- **[read]** I extracted and read the document's own text or page images.
- **[fetched]** The page was opened, but I only saw the fetch tool's summary of it, not the raw text.
- **[snippet]** Search-result snippet only; the page itself was not opened. Treat as unverified.

Direct quotation is kept to a minimum; definitions are paraphrased from the cited pages.

## 1. What are the major inventories, how big is each, and how is each organized?

### Takeaway
Inventory size runs from 2 relations to several hundred depending on how finely one cuts, but every scheme that has a hierarchy puts 3 to 5 families at the top and treats everything below as refinement. PDTB says so outright: a small core set of semantic relations sits at the class level and can be refined into an open set.

### Cited Findings

**Rhetorical Structure Theory (Mann and Thompson 1988)**
- The RST site sorts relations three ways. Presentational: Antithesis, Background, Concession, Enablement, Evidence, Justify, Motivation, Preparation, Restatement, Summary. Subject matter: Circumstance, Condition, Elaboration, Evaluation, Interpretation, Means, Non-volitional Cause, Non-volitional Result, Otherwise, Purpose, Solutionhood, Unconditional, Unless, Volitional Cause, Volitional Result. Multinuclear: Conjunction, Contrast, Disjunction, Joint, List, Multinuclear Restatement, Sequence. [fetched] [RST site definitions](https://www.sfu.ca/rst/01intro/definitions.html)
- RST defines each relation by its intended effect on the reader, not by content. Subject-matter relations aim for the reader to recognize the relation; presentational relations aim to increase some inclination in the reader (belief, desire to act, positive regard). [read] [Moore and Pollack 1992, quoting Mann and Thompson 1987](https://aclanthology.org/J92-4007.pdf)
- The RST Discourse Treebank (Carlson, Marcu and Okurowski 2001) used 78 relations partitioned into 16 classes: Attribution, Background, Cause, Comparison, Condition, Contrast, Elaboration, Enablement, Evaluation, Explanation, Joint, Manner-Means, Topic-Comment, Summary, Temporal, Topic-Change. The Explanation class holds evidence, explanation-argumentative and reason. The Topic-Comment class holds problem-solution, question-answer, statement-response, topic-comment and comment-topic. [read] [Carlson, Marcu and Okurowski 2001](https://aclanthology.org/W01-1605.pdf)
- Conflict on the count: Demberg, Scholman and Asr (2019) describe RST-DT as having 72 relation labels in 16 classes, not 78. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893); contradicted by [Carlson et al. 2001](https://aclanthology.org/W01-1605.pdf)
- A current RST-family corpus (GUM, under eRST, Zeldes et al. 2024) uses 32 labels in 14 coarse classes. [fetched] [Zeldes et al. 2024](https://arxiv.org/html/2403.13560v1)

**Penn Discourse Treebank**
- PDTB-2 (Prasad et al. 2008): three levels (class, type, subtype) with four classes at the top: Temporal, Contingency, Comparison, Expansion. The authors state that the hierarchy reflects a small core set of semantic relations (citing Kehler 2002), represented at the class level, which can be refined in many ways into an open set, with added relations inheriting the meaning of their parent. [read] [Prasad et al. 2008](http://www.lrec-conf.org/proceedings/lrec2008/pdf/754_paper.pdf)
- PDTB-2 had separate "pragmatic" sense tags: Pragmatic Cause, Pragmatic Condition, Pragmatic Contrast, Pragmatic Concession. [read] [Prasad et al. 2008](http://www.lrec-conf.org/proceedings/lrec2008/pdf/754_paper.pdf)
- Demberg et al. count 43 relation labels in PDTB 2.0 across the three levels. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- PDTB-3 (Prasad, Webber and Lee 2018) keeps the same four Level-1 classes. Level 2, read from the paper's Figure 1: Temporal (Synchronous, Asynchronous); Contingency (Cause, Condition, Negative-condition, Purpose); Comparison (Contrast, Similarity, Concession); Expansion (Conjunction, Disjunction, Equivalence, Instantiation, Level-of-detail, Substitution, Exception, Manner). Level 3 now only encodes which argument plays which role (for example Reason versus Result). The 22-sense count from the earlier pass comes from counting the belief and speech-act variants as separate senses. [read] [Prasad, Webber and Lee 2018](https://aclanthology.org/W18-4710.pdf)
- PDTB-3 simplified PDTB-2 by (a) restricting Level 3 to direction, (b) eliminating rare or difficult-to-annotate senses, in particular the subtypes under Contrast, Condition and Alternative, (c) replacing the separate pragmatic senses with belief and speech-act features, and (d) removing List because it could not be distinguished from Conjunction. [read] [Prasad, Webber and Lee 2018](https://aclanthology.org/W18-4710.pdf)
- PDTB-3 added Hypophora as a new relation type for a question followed by a response that fulfils (or says it cannot fulfil) the information need. The authors treat it as involving dialogue acts, which they hold distinct from discourse relations. [read] [Prasad, Webber and Lee 2018](https://aclanthology.org/W18-4710.pdf)

**Segmented Discourse Representation Theory (Asher and Lascarides 2003)**
- The ISO standard's mapping table lists these SDRT relations: Explanation, Result, Consequence, Contrast, Parallel, Continuation, Alternation, Elaboration, Narration, Background. The SDRT-based corpora DISCOR and ANNODIS add Precondition, Commentary/Comment, Attribution, Source, Goal, Conditional, Flashback, Entity-Elaboration, Frame, Temporal-location. [read] [ISO 24617-8:2016, Table 11](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)
- The STAC corpus (Asher et al. 2016), SDRT applied to multiparty chat, uses 16 relations: Comment, Clarification_question, Elaboration, Acknowledgment, Continuation, Explanation, Conditional, Question-answer_pair, Alternation, Q-Elab, Result, Background, Narration, Correction, Parallel, Contrast. Question-answer pair is the most frequent (2,541 of 10,513 relation instances). [read] [Asher et al. 2016](https://aclanthology.org/L16-1432.pdf)
- STAC's authors note that Correction, where a speaker corrects an earlier contribution by herself or someone else, is almost non-existent in annotation models for single-authored text. [read] [Asher et al. 2016](https://aclanthology.org/L16-1432.pdf)

**Hobbs (1985)**
- Wolf and Gibson (2005) base their set on Hobbs (1985) and give a correspondence table with these Hobbs relations: Occasion, Cause, Explanation, Evaluation, Background, Exemplification, Elaboration, Parallel, Contrast, Violated expectation. They report that Hobbs has no Condition and no Attribution relation; they added both. [read] [Wolf and Gibson 2005](https://aclanthology.org/J05-2005.pdf)
- Wolf and Gibson's own set (11 labels): Temporal sequence, Cause-effect, Condition, Elaboration, Example, Generalization, Similarity, Contrast, Violated expectation, Attribution, Same. They fold Hobbs's Cause and Explanation into one Cause-effect relation with direction, and fold Evaluation and Background into Elaboration. [read] [Wolf and Gibson 2005](https://aclanthology.org/J05-2005.pdf)
- Hobbs's theory is the one framework that does not distinguish a pragmatic (belief or speech-act) variant of relations. [read] [ISO 24617-8:2016, section 4.4](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)

**Kehler (2002), after Hume**
- Kehler extended Hobbs with a typology built on three classes of connection among ideas first stated by Hume: Resemblance, Contiguity (in time or place), and Cause or Effect. Confirmed members: Parallel and Elaboration under Resemblance; Occasion under Contiguity; Result, Explanation and Violated Expectation under Cause-Effect. [fetched] [Kehler, Kertz, Rohde and Elman 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC3424618)
- Hobbs first pointed out that Hume's principles could organize coherence relations but did not pursue it. [snippet] [CSLI page for Kehler 2002](https://web.stanford.edu/group/cslipublications/cslipublications/site/1575862166.shtml)

**Cross-framework unification (DISRPT 2025)**
- The DISRPT 2025 shared task mapped 306 distinct original labels found across its corpora (six frameworks, 16 languages, 39 corpora) onto 17 unified labels: Alternation, Attribution, Cause, Comment, Concession, Condition, Conjunction, Contrast, Elaboration, Explanation, Frame, Mode, Organization, Purpose, Query, Reformulation, Temporal. Five discourse experts built the mapping. [read] [Braud et al. 2025, DISRPT overview](https://aclanthology.org/2025.disrpt-1.1.pdf)
- The organizers say the result is close to the ISO standard, with Attribution, Frame, Comment and Organization added. They kept Contrast and Concession separate because the datasets do, merged synchronous and asynchronous into Temporal because many corpora do not distinguish them, and created Query to cover dialogue phenomena (acknowledgment, clarification question) plus monologue relations such as interpretation, evaluation and problem-solution. [read] [Braud et al. 2025](https://aclanthology.org/2025.disrpt-1.1.pdf)
- A participating team warns that the same unified label can be used in subtly different ways across corpora. [fetched] [DeDisCo system paper 2025](https://arxiv.org/html/2509.11498v4)

### Inferences
- The top levels line up across independent theories. Kehler's Cause-Effect, PDTB's Contingency and CCR's causal operation are one family. Kehler's Resemblance splits into PDTB's Expansion (positive: elaboration, parallel, example) and Comparison (negative: contrast). Kehler's Contiguity is PDTB's Temporal. So "3 to 5 families" is not an accident of one scheme.
- Counts above about 20 come from three multipliers, none of which is a new kind of relation: argument direction (Reason versus Result), a pragmatic variant (belief or speech act), and domain subtypes (six kinds of Elaboration). Schemes that removed those multipliers (PDTB-3, ISO) landed near 20.
- Monologue-trained inventories (RST, PDTB, Hobbs, Kehler) have little or nothing for reply, answer and correction. Those live in dialogue-oriented inventories (SDRT/STAC, ISO's two dependence relations).

### Gaps
- Kehler's full list (Contrast, Exemplification, Generalization, Exception, Denial of Preventer are usually attributed to him) could not be confirmed from an opened page; the book is not online. Unverified.
- Asher and Lascarides (2003) itself was not opened; the SDRT inventory is taken from the ISO standard's table and the STAC paper.
- Hobbs (1985) itself was not opened; the list is via Wolf and Gibson's correspondence table.
- The PDTB 3.0 annotation manual at LDC was down for maintenance on the day of research. PDTB-3 details come from the authors' 2018 paper instead. Token counts for Cause+Belief versus plain Cause were not obtained.

## 2. Is there a paper that directly asks "how many relations and which ones"? What did it conclude?

### Takeaway
Yes. Hovy (1990) surveyed roughly 25 researchers and more than 350 proposed relations and found that 16 core relations in 3 principal types cover essentially all of them; new relations turn out to be subtypes. Knott and Dale answered the same question with a linguistic test: a relation earns a place only if some cue phrase picks it out.

### Cited Findings

**Hovy 1990, "Parsimonious and Profligate Approaches to the Question of Discourse Structure Relations"** (INLG workshop). All [read] from [Hovy 1990](https://aclanthology.org/W90-0117.pdf).
- The parsimonious position is Grosz and Sidner (1986): two intentional relations, Dominance and Satisfaction-Precedence, suffice, and seeking a fixed set of semantic relations is hopeless because there is no closed set.
- The profligate position: some tens of interclausal relations are needed. Published lists typically held between seven and thirty relations.
- Hovy collected more than 350 relations from 26 researchers (linguists, computational linguists, philosophers, AI researchers) and merged them into a hierarchy with 16 relations on the second tier under three top-level types borrowed from Halliday: Elaboration, Enhancement, Extension.
- The 16 second-tier relations, read from his Figure 2: under Elaboration: Identification, ElabObject, ElabPart, ElabGenerality, Interpretation, Restatement. Under Enhancement: Circumstance, Background, Solutionhood. Under Extension: Sequence, Cause/Result, Enablement, GeneralCondition, Comparative, Exhortation, LogicalRelation.
- Each relation carries a count of how many researchers proposed it, which Hovy offers as a vote of confidence. Highest counts: Cause/Result 14, Contrast 14, GeneralSpecific 14, AbstractInstance 13, Elaboration 10, Identification 10, Restatement 9, Enablement 9, ObjectAttribute 9. Others: Evidence 7, Condition 7, Otherwise 7, Sequence 6, Purpose 6, Concession 6, Antithesis 6, Motivation 5, Conjunction 5, Justification 3, Disjunction 2, Solutionhood 1.
- Evidence, Justification and Motivation sit together as three children of a single Support node (itself under Exhortation). Hovy glosses them as support for a claim, for the speaker's act, and for the hearer's act.
- Conclusion: the hierarchy is bounded at the top and open at the bottom. Relations not yet in it are likely to be subtypes of ones already there. While building it, after the top three levels were half-established only one new second-level relation (Identification) had to be added. He expects growth mainly at the bottom.
- He argues rhetorical relations are simply the most general semantic relations, so the two belong in one taxonomy, and that the two intentional relations are an independent dimension, not competitors.
- He explicitly does not claim the hierarchy is complete or correct in detail; he offers it as a common starting point.

**Hovy and Maier, "Parsimonious or Profligate: How Many and Which Discourse Structure Relations?"**
- A later, longer version with Elisabeth Maier exists as a DTIC technical report (ADA278715) and is cited elsewhere as an unpublished 1995 manuscript. [snippet] [DTIC ADA278715](https://apps.dtic.mil/sti/pdfs/ADA278715.pdf)
- Maier and Hovy (1993), "Organising discourse structure relations using metafunctions", in Horacek and Zock (eds.), New Concepts in Natural Language Generation, pp. 69 to 86, is the published reorganization. [snippet] [DTIC ADA278715 search record](https://apps.dtic.mil/sti/pdfs/ADA278715.pdf)

**Knott and Dale 1994; Knott 1993, 1996**
- Knott and Dale, "Using linguistic phenomena to motivate a set of coherence relations", Discourse Processes 18(1), 35 to 62, 1994. [fetched] [Edinburgh record](https://www.dai.ed.ac.uk/papers/documents/jp699.html)
- Knott (1993) states the problem: few researchers use identical relation sets and many use relations found in no other set. He argues descriptive adequacy alone cannot fix a set, since many different sets describe the same texts and nothing constrains the level of detail (why split Result into volitional and non-volitional and not into immediate and delayed?). [read] [Knott 1993](https://aclanthology.org/W93-0213.pdf)
- His criterion: if relations are things people actually use in processing text, the language should have a way to signal each one, so a relation belongs in the set if a cue phrase can be found that picks it out. He doubts psychological experiments are sharp enough to settle fine-grained distinctions. [read] [Knott 1993](https://aclanthology.org/W93-0213.pdf)
- Method reported there: an informal test for identifying cue phrases applied to 120 pages of academic text, yielding a corpus of over 100 cue phrases, arranged into a taxonomy by whether one phrase can substitute for another. [read] [Knott 1993](https://aclanthology.org/W93-0213.pdf)
- Knott's 1996 Edinburgh thesis develops this into two tests (a cue-phrase test and a substitutability test) and derives feature-based relation definitions, in which a cue phrase often signals individual features and not a whole relation. [fetched] [Knott 1996 thesis record](https://era.ed.ac.uk/handle/1842/583)

### Inferences
- Hovy and Knott reach the same shape by different routes: a bounded top and an open bottom. That matches PDTB's stated design and ISO's "open, extensible" wording. The defensible claim is not "there are N relations" but "there are a handful of families, and depth is a choice".
- Knott's test doubles as a design check for a verb set: if no ordinary connective or phrase distinguishes two proposed verbs, the distinction is unlikely to be one writers reliably make.
- Knott's finding that cue phrases mark features, not whole relations, anticipates the later move (CCR, PDTB-3, ISO) to treat relations as bundles of features.
- Hovy's proposer counts are an early convergence measure: cause, contrast and elaboration-by-specificity were each proposed by about half of his 26 sources.

### Gaps
- The Hovy and Maier report could not be opened (DTIC returned 403 on two URLs). The widely repeated description of it (about 70 relations organized as ideational, interpersonal and textual) is from memory and is unverified here.
- Knott and Dale (1994) full text is paywalled; its content is represented by Knott's 1993 workshop paper and thesis abstract. The final size of Knott's taxonomy was not confirmed.

## 3. What is the Cognitive approach to Coherence Relations (CCR) and its "unifying dimensions" work? Does it claim a small set of dimensions generates the larger inventories?

### Takeaway
CCR (Sanders, Spooren and Noordman 1992) says relations are not atoms but combinations of four primitives: basic operation (causal or additive), polarity (positive or negative), source of coherence (semantic or pragmatic, later objective or subjective), and order (basic or non-basic). The 2018 "unifying dimensions" paper adds a few features and claims PDTB, RST and SDRT labels can be re-described as values on these dimensions, as an interface between frameworks, not a replacement.

### Cited Findings
- The four primitives, as stated by members of the CCR group: polarity (positive or negative), basic operation (causal or additive), source of coherence (objective or subjective), order of the segments (basic or non-basic). What sets them apart from other possible features is that all concern the meaning the relation adds beyond the two segments taken alone. [read] [Scholman, Evers-Vermeul and Sanders 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- Definitions. Causal: an implication (P leads to Q) can be deduced between the segments. Additive: the segments are simply conjoined (P and Q). Positive: the propositions are linked as stated. Negative: the negated counterpart of one of them functions in the relation. [read] [Hoek, Scholman and Sanders 2021](https://aclanthology.org/2021.discann-1.1.pdf)
- Source of coherence. Objective: the segments are connected by their propositional content and the speaker merely reports. Subjective: the speaker is actively constructing the relation, by reasoning or by performing a speech act in one or both segments; these typically express an opinion, argument, claim or conclusion. The terms were originally semantic and pragmatic. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- Temporality was not in the original proposal (temporal relations were filed under positive additive); it was added later as a third basic operation for descriptive adequacy, and the group notes there is still discussion about how basic it is. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- The original 1992 paper (Discourse Processes 15(1), 1 to 35) combines the four primitives into 12 classes of relations and reports a classification experiment supporting them. [snippet] [UU repository record](https://dspace.library.uu.nl/handle/1874/295270)
- Cognitive evidence cited for the primitives: positive relations are acquired before negative ones and additive before causal; causal relations, once acquired, are processed faster and recalled better than additive ones; objective causals are processed faster than subjective causals. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- "Unifying dimensions in coherence relations: How various annotation frameworks are related" (Sanders, Demberg, Hoek, Scholman, Torabi Asr, Zufferey, Evers-Vermeul), Corpus Linguistics and Linguistic Theory 17(1), 1 to 71, online 2018, print 2021. It proposes that PDTB, RST and SDRT can be related through the CCR dimensions extended with finer features, and tests this on PDTB and RST annotations of the same newspaper texts. [snippet] [De Gruyter record](https://www.degruyterbrill.com/document/doi/10.1515/cllt-2016-0078/html)
- A later paper using that framework lists the dimensions as: basic operation (causal, additive); source of coherence (objective, subjective); implication order (basic, non-basic; causal relations only); polarity (positive, negative); temporality (for temporal relations: synchronous, chronological, anti-chronological). Additional features: specificity, list and alternative for additive relations; conditional and goal-oriented for causal relations. [fetched] [Fu 2023, arXiv 2311.00451](https://ar5iv.labs.arxiv.org/html/2311.00451)
- In this approach relation labels are not mapped onto intermediate labels; they are described by their values on the dimensions. Example: a Reason relation is positive, causal, objective, non-basic order; Cause and Concession differ on one dimension only (polarity). [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- The ISO standard itself shows the decomposition working as a mapping: its Cause relation corresponds to four CCR cells (causal, positive, semantic or pragmatic, basic or non-basic), Concession to causal-negative, Contrast to additive-negative, Conjunction to additive-positive. [read] [ISO 24617-8:2016, Table 10](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)
- Limits acknowledged by the group: there is not necessarily a one-to-one correspondence between full CCR labels and other frameworks' labels. [read] [Hoek et al. 2021](https://aclanthology.org/2021.discann-1.1.pdf)
- A user of the mapping reports the dimensions are heavily imbalanced and often under-specified for a given label, and that mapping tables contain unavoidable errors and inconsistencies. [fetched] [Fu 2023](https://ar5iv.labs.arxiv.org/html/2311.00451)

### Inferences
- Two dimensions crossed (causal or additive, positive or negative) already yield the four families every inventory has: cause (causal positive), concession (causal negative), addition or elaboration (additive positive), contrast (additive negative). Temporal sequence is the fifth, added to CCR after the fact.
- The claim is generative in a weak sense: the dimensions re-describe existing labels and expose which labels differ by one feature. The group does not claim the dimensions predict every label in RST-DT, and the extra features (specificity, list, alternative, conditional, goal) are an admission that four primitives are not enough to recover the larger inventories.
- For a typed-edge design this suggests a split between the verb (the family) and properties on the edge or its endpoints (direction, whether an endpoint is a belief or act).

### Gaps
- Neither Sanders et al. (1992) nor Sanders et al. (2018/2021) could be opened (Utrecht repository and De Gruyter both refused the fetch). The dimension list is from later papers by co-authors and by Fu (2023). The paper's own per-dimension agreement numbers between PDTB and RST-DT were not obtained.

## 4. What is ISO 24617-8 (DR-Core), what are its core relations, and how does it map across RST, PDTB and SDRT?

### Takeaway
ISO 24617-8:2016 is a published international standard that defines 20 core relations chosen because they appear in some form across existing frameworks: 18 semantic relations plus 2 dialogue dependence relations. It is deliberately flat, open and extensible, describes meaning in informational terms, and puts the semantic-versus-pragmatic distinction on the arguments, not on the relation.

### Cited Findings
All [read] from the standard's own text, [ISO 24617-8:2016(E), first edition 2016-12-15](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf), unless marked.

- Full title: Language resource management, Semantic annotation framework (SemAF), Part 8: Semantic relations in discourse, core annotation schema (DR-core).
- The 20 core relations with symmetry (Table 1): 1 Cause (asymmetric), 2 Condition (A), 3 Negative condition (A), 4 Purpose (A), 5 Manner (A), 6 Concession (A), 7 Contrast (symmetric), 8 Exception (A), 9 Similarity (S), 10 Substitution (A), 11 Conjunction (S), 12 Disjunction (S), 13 Exemplification (A), 14 Elaboration (A), 15 Restatement (S), 16 Synchrony (S), 17 Asynchrony (A), 18 Expansion (A), 19 Functional dependence (A), 20 Feedback dependence (A).
- Paraphrased definitions of the ones most relevant to claim graphs. Cause: one argument is an explanation for the other. Concession: an expected causal link is cancelled or denied. Contrast: differences between the two are highlighted. Substitution: the two are alternatives and one is the favoured or chosen one (roles: Disfavoured-alternative, Favoured-alternative). Disjunction: the two are alternatives with respect to some situation, non-exclusively. Elaboration: same situation, more detail. Restatement: same situation from a different perspective. Functional dependence: one argument is a dialogue act with a responsive function and the other is the act it responds to.
- Responsive dialogue acts that can stand in a Functional dependence, per the standard (drawn from ISO 24617-2): Agreement, Disagreement, Answer, Confirm, Disconfirm, Correction, Accept/Decline/Address Request, Accept/Decline/Address Offer, Accept/Decline/Address Suggest, and several social acts. The standard notes this relation cannot be expressed by a discourse connective.
- Granularity rationale: the chosen relations are the minimal description that has been more or less successfully implemented in annotation efforts to date. The set is explicitly not fixed and can be extended with finer relations, coarser abstractions, or additional relations at the same grain.
- Scope exclusions: no global discourse structure (trees or graphs over the whole text); strictly semantic relations only, excluding presentational relations; attribution is not treated as a discourse relation; argument extent and adjacency are left unconstrained.
- Pragmatic variants (section 4.4): every framework except Hobbs's distinguishes cases where an argument is an implicit belief or dialogue act. The standard names RST's Cause versus Evidence/Justify as exactly this semantic versus pragmatic split. Frameworks disagree on which relations admit it (CCR: all; PDTB and RST: only some). DR-core allows it for all relations but encodes it as a feature on the argument (type belief or dialogue act), because what differs is the semantic status of the arguments, not the relation.
- Mapping to RST and RST Treebank (Table 8). Cause covers RST's Volitional cause, Non-volitional cause, Volitional result, Non-volitional result, Evidence and Justify, and RST-DT's Cause, Consequence, Result, Evidence, Explanation-argumentative and Reason. Concession covers RST Concession and RST-DT Antithesis, Concession, Preference. Substitution maps to RST Antithesis. Conjunction and Disjunction both map to RST Joint. Elaboration covers RST Elaboration (most kinds) and Summary. RST Motivation, Enablement, Background and Solutionhood do not appear in the table.
- The standard cautions that the correspondence with RST's presentational relations is not strict, since RST defines them by speaker intention, though that subset might also be viewed as subject-matter relations.
- Mapping to Hobbs and GraphBank (Table 9). Cause covers Hobbs's Explanation, Cause and Evaluation. Concession is Violated expectation. Similarity and Conjunction are Parallel. Asynchrony is Occasion. No Hobbs counterpart for Condition, Purpose, Manner, Exception, Substitution, Disjunction.
- Mapping to PDTB-2 and CCR (Table 10). Cause covers PDTB Reason, Result and Justification (the pragmatic cause). Concession is Expectation and Contra-expectation. Contrast is Juxtaposition and Opposition. Substitution is Chosen alternative. Expansion is EntRel.
- Mapping to SDRT, DISCOR, ANNODIS (Table 11). Cause is Explanation and Result. Condition is Consequence. Concession and Contrast both map to SDRT Contrast. Conjunction is Continuation. Disjunction is Alternation. Exemplification, Elaboration, Restatement and Manner all map to SDRT Elaboration. Asynchrony is Narration. No SDRT counterpart for Exception, Substitution, Synchrony.
- Bunt and Prasad's summary paper (ISA-12, 2016) confirms the count of 20, the flat set as a pivot between frameworks, and that the two dependence relations come from dialogue-act work under ISO 24617-2. Its question-answer example is annotated as an answer act with a functional dependence on the question. [read] [Bunt and Prasad 2016](https://let.uvt.nl/general/people/bunt/docs/ISA-12-DR-core-revised.pdf)
- The ISO catalogue lists the standard as confirmed in 2022. [snippet] [ISO catalogue](https://www.iso.org/standard/60780.html)
- Empirical check of the ISO mapping: Demberg et al. note that the ISO proposal does not differentiate semantic from pragmatic causal relations and that, where ISO is coarser than RST-DT and PDTB, its mapping diverges from the other two proposals (Chiarcos's OLiA and the Sanders dimensions). [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)

### Inferences
- ISO DR-core is the closest thing to an agreed small core with a standards body behind it. Its 18 text relations reduce further: SDRT covers them with about 10 labels, and DISRPT 2025 with 17 while adding four ISO lacks.
- The standard's handling of Cause is the strongest single precedent for one "because" verb: one relation spanning real-world cause, evidence for a belief, and justification of a speech act, with the difference carried by what kind of thing sits at the end of the edge.
- The standard separates "responds to" (Functional dependence, a relation) from "answers" (a communicative function of the responding act). In its model, answering is a kind of responding, distinguished by a property of the node.

### Gaps
- The copy read is the PDF hosted on the project leader's university page; it carries ISO's title page and copyright marks, so I treat it as the standard's text, but I did not compare it with the copy sold by ISO.

## 5. Inter-annotator agreement: at which level of granularity do humans agree, and which distinctions are unreliable?

### Takeaway
Trained annotators agree at the family level (PDTB: 94%) and lose ground with each level of refinement (84%, then 80%). RST relation labelling reaches kappa of roughly 0.6 to 0.8 after long training, and collapsing 78 relations to 16 classes helps only slightly. The specific distinctions that repeatedly fail are objective versus subjective source, contrast versus concession, list versus conjunction, elaboration versus everything, and almost anything on implicit relations.

### Cited Findings

**PDTB**
- PDTB-2 sense agreement, percent agreement between two annotators: 94% at class level (4 classes), 84% at type level, 80% at subtype level. Disagreement at a higher level counted as disagreement at all lower levels. [read] [Prasad et al. 2008](http://www.lrec-conf.org/proceedings/lrec2008/pdf/754_paper.pdf)
- PDTB-2 argument-span agreement (exact match): 90.2% for explicit connectives, 85.1% for implicit ones. [read] [Prasad et al. 2008](http://www.lrec-conf.org/proceedings/lrec2008/pdf/754_paper.pdf)
- An earlier PDTB study reported agreement between 59.6% and 95.7% depending on what was measured (Miltsakaki et al. 2004, as cited). [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- PDTB-3's redesign is itself reliability evidence: the authors dropped senses for rarity or annotator difficulty (subtypes of Contrast, Condition, Alternative), dropped List as indistinguishable from Conjunction, and demoted the pragmatic senses to features. [read] [Prasad, Webber and Lee 2018](https://aclanthology.org/W18-4710.pdf)

**RST**
- RST-DT, kappa over hierarchical structures, final results for six pairs of taggers on pre-segmented text: units 0.95 to 1.00; spans 0.78 to 0.93; nuclearity 0.69 to 0.88; relations (full 78-label set) 0.60 to 0.79; relations collapsed to 16 classes 0.62 to 0.82. [read] [Carlson, Marcu and Okurowski 2001](https://aclanthology.org/W01-1605.pdf)
- The same three taggers started at 0.60 on relations (April 2000) and reached 0.76 to 0.79 by November after months of guideline work; the tagging manual ran over 80 pages. [read] [Carlson et al. 2001](https://aclanthology.org/W01-1605.pdf)
- Reported as percentages averaged over annotator pairs (Carlson et al. 2003, as cited): about 86.8% on spans, 80.7% on nuclearity, 72% on relation. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- A Dutch RST corpus reported kappa 0.57 (Van der Vliet et al. 2011, as cited); a PDTB-inspired Arabic scheme reported 0.57 (Al-Saif and Markert 2010, as cited). [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- For RST trees, a human agreement score of .571 on full labelled relations is cited from Morey, Muller and Asher (2017). [fetched] [Zeldes et al. 2024](https://arxiv.org/html/2403.13560v1)

**Hobbs-style and SDRT**
- Discourse GraphBank (11 labels, 135 texts, two annotators): relation labelling agreement 0.876, kappa 0.836. Most disagreement was driven by Elaboration, where one annotator marked a relation and the other marked none. [read] [Wolf and Gibson 2005](https://aclanthology.org/J05-2005.pdf)
- STAC (SDRT, 16 labels, four naive annotators after training): kappa 0.72 on attachment, 0.58 on relation labelling, exact match. [read] [Asher et al. 2016](https://aclanthology.org/L16-1432.pdf)

**CCR primitives, non-expert annotators (40 students)**
- Kappa among annotators per primitive: polarity .73; order .47; basic operation .42; source of coherence .31. Against the expert annotation: polarity .86; order .61; basic operation .49; source of coherence .31. Percent agreement ran from 54% (source of coherence) to 96% (polarity). [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- Had the annotators needed all four primitives right to produce an end label, they would have been correct on 36% (implicit instruction) to 42% (explicit instruction) of relations. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- The authors' conclusion: polarity and order can be applied reliably by untrained annotators; basic operation and source of coherence are problematic. Subjective relations were often labelled objective. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)

**CCR, two expert coders, by connective (TED talks)**
- Percent agreement and kappa on the full label: because 84%, .68; in addition 82%, .57; even though 78%, .58; and 74%, .58; but 58%, .39; no connective 66%, .58. [read] [Hoek, Scholman and Sanders 2021](https://aclanthology.org/2021.discann-1.1.pdf)
- Most disagreement on "but" was on basic operation, that is, negative additive versus negative causal, which is the contrast versus concession (denial of expectation) distinction in other frameworks. The authors call it notoriously difficult in corpus coding, citing Robaldo and Miltsakaki (2014) and Degand and Zufferey (2013). [read] [Hoek et al. 2021](https://aclanthology.org/2021.discann-1.1.pdf)
- They also note that many studies report only overall agreement or agreement after reconciliation, so per-relation reliability data is scarce, and that discourse annotation in general shows low agreement (citing Artstein and Poesio 2008; Spooren and Degand 2010). [read] [Hoek et al. 2021](https://aclanthology.org/2021.discann-1.1.pdf)

**Two expert corpora on the same text (PDTB versus RST-DT, Wall Street Journal)**
- 5,141 PDTB relations (76% of the overlapping corpus) could be aligned to RST-DT relations. Agreement between the frameworks is reasonable for explicit relations and low for implicit ones. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- Explicit: about 79% to 81% of PDTB temporal relations landed in the expected RST classes; about 73% of RST Antithesis mapped to PDTB Contrast and 15% to Concession; about 62% of PDTB Contrast mapped to RST Contrast, Antithesis or Concession. Explicit PDTB Conjunction was often RST List (57%). [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- Implicit: fewer than 40% of PDTB Cause.Reason relations had a causal label in RST-DT. Implicit PDTB relations were often labelled Elaboration-additional in RST-DT. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- Named sources of systematic mismatch: contrast versus concession; ambiguous connectives (as, when, but, while); Background and Circumstance being read as causal or contrastive; the list criterion; segmentation; and PDTB's connective-insertion procedure biasing against plain additive readings. The authors recommend coarser distinctions where the present ones cannot be made reliably, and reporting agreement separately for explicit and implicit relations. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)

### Inferences
- Humans agree on which family (4 to 5 way choice, above 90% for trained annotators) and on polarity. They do not reliably agree much below that without long manuals and months of calibration.
- Collapsing RST-DT from 78 labels to 16 classes moved kappa by only about .03. That means RST disagreements are mostly between classes, not within them, so coarsening RST's own classes is not enough; the classes themselves overlap (Elaboration, Background, Explanation).
- The unreliable distinctions share a trait: they depend on reading the writer's intent or expectations, not the content (subjective versus objective, concession versus contrast, evidence versus cause, list versus conjunction). The reliable ones are visible in the content (negation, time order, whether something is conditional).
- Wolf and Gibson's high kappa (0.84) with only 11 labels and merged cause and explanation is consistent with: fewer, content-defined labels are learnable.
- Elaboration is a sink category in every corpus. A verb meaning "says more about" would likely be over-used and under-informative.
- Kappa and percent figures above are not comparable across studies (different label counts, chance corrections, segmentation given or not). They support the ordering of difficulty, not a league table.

### Gaps
- No per-sense agreement table for PDTB-2 or PDTB-3 was found; only the three aggregate levels for PDTB-2. No published PDTB-3 agreement figures were located.
- Spooren and Degand (2010), the standard reference for poor kappa in coherence coding, could not be opened (fetch timed out); it is cited only through Hoek et al.
- Robaldo and Miltsakaki (2014) and Degand and Zufferey (2013) on contrast versus concession were not opened.
- No agreement figure specific to RST's Evidence, Justify or Motivation labels was found.

## 6. Do the theories separate "evidence for believing" from "reason or motivation for acting", and how robust is that distinction in annotation?

### Takeaway
In theory, yes, nearly all of them. In practice, no: it is the least reliably annotated distinction in the field, the same pair of statements routinely satisfies both readings, and the two most recent consolidations (PDTB-3 and ISO 24617-8) removed it from the relation and made it a feature of the arguments.

### Cited Findings
- RST draws three presentational relations apart from its subject-matter causes. Evidence: the satellite increases the reader's belief in the nucleus. Justify: the satellite increases the reader's readiness to accept the writer's right to present the nucleus. Motivation: the nucleus is an unrealized action by the reader and the satellite increases the reader's desire to perform it. Volitional Cause, by contrast, is subject matter: the satellite could have caused the agent's volitional action. [fetched] [RST site definitions](https://www.sfu.ca/rst/01intro/definitions.html)
- The ISO standard identifies RST's Cause versus Evidence/Justify as the semantic versus pragmatic distinction, known elsewhere as internal versus external, ideational versus pragmatic, and content versus metatalk. Hobbs's theory is the only framework that lacks it. [read] [ISO 24617-8:2016, section 4.4](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)
- CCR treats it as one primitive, source of coherence, applicable to every relation; reasoning to a conclusion and performing a speech act both count as subjective. In subjective causals the paraphrase uses claim and reason in place of consequence and cause. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- That primitive had the lowest agreement of the four: kappa .31 among annotators and .31 against experts, 54% to 57% raw agreement, under both instruction types. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- PDTB-2 had Pragmatic Cause (subtype Justification) as a separate sense. PDTB-3 removed all Level-2 pragmatic senses and replaced them with +Belief and +SpeechAct features attached to an argument; the authors say the features should be seen as properties of the arguments, not of the relation. [read] [Prasad, Webber and Lee 2018](https://aclanthology.org/W18-4710.pdf)
- ISO DR-core has one Cause relation covering RST's four cause/result relations plus Evidence and Justify, RST-DT's Evidence, Explanation-argumentative and Reason, PDTB's Reason, Result and Justification, and both semantic and pragmatic CCR causals. The pragmatic reading is marked by typing an argument as belief or dialogue act. Its stated reason: what differs in those cases is the status of the arguments, not the relation. [read] [ISO 24617-8:2016, sections 4.4 and 6.9](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)
- Moore and Pollack (1992) show the two readings co-occur. Their example ("Bush supports big business. He's sure to veto House Bill 1711.") satisfies both RST's Evidence (presentational) and Volitional Cause (subject matter). A second example is a Condition at the informational level and either Enablement or Motivation at the intentional level depending on the speaker's plan. They conclude there is no one-to-one mapping between informational and intentional relations and that a discourse needs both levels at once. [read] [Moore and Pollack 1992](https://aclanthology.org/J92-4007.pdf)
- Mann and Thompson's own guidance, as reported there, was that when both an Evidence and a subject-matter reading fit, the analyst picks one by the intent ascribed to the writer. [read] [Moore and Pollack 1992](https://aclanthology.org/J92-4007.pdf)
- The three published mapping proposals disagree about where the line falls: OLiA maps RST-DT's Evidence only to PDTB's Pragmatic cause; ISO maps semantic RST-DT labels to Justification as well; the Sanders dimensions treat RST-DT's Reason and Explanation-argumentative as semantic and PDTB's Justification as pragmatic. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- In aligned data, implicit relations labelled Evidence or Explanation-argumentative in RST-DT were often labelled Instantiation or Specification in PDTB. The authors' explanation: an example can at the same time serve as evidence for a claim, so one corpus captured the ideational function and the other the intentional one. [fetched] [Demberg et al. 2019](https://ar5iv.labs.arxiv.org/html/1704.08893)
- Hovy's 1990 merge of 26 researchers' lists kept Evidence, Justification and Motivation distinct but as siblings under one Support node, proposed by 7, 3 and 5 sources respectively. [read] [Hovy 1990](https://aclanthology.org/W90-0117.pdf)
- Motivation specifically (support for the reader's action) is an RST relation with no named counterpart in PDTB, SDRT, Hobbs or ISO; it is absent from the ISO mapping table. [read] [ISO 24617-8:2016, Table 8](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)

### Inferences
- The distinction is real but it is not a property of the link. Whether a "because" is evidence or cause or motivation depends on what the supported thing is: a fact, a belief, a speech act, or an action. ISO and PDTB-3 both reached that conclusion independently of each other's corpora and encoded it on the endpoint.
- Evidence-for-belief versus motivation-for-action is a second cut inside the pragmatic side, and only RST makes it as a relation. Everyone else gets it from the type of the nucleus (is it an action?). In a claim graph where decisions and factual claims are already different kinds of node, the edge does not need to repeat it.
- The data point that an example doubles as evidence means "supports" and "elaborates/instantiates" will also blur in practice.

### Gaps
- No study was found that measures agreement on RST Evidence versus Motivation versus Justify directly.
- PDTB-3 token counts for Cause+Belief and Cause+SpeechAct were not obtained (manual unavailable), so the claim that these are rare in news text is unverified here.

## 7. Which relation families appear in every inventory? The intersection, stated plainly.

### Takeaway
Five families appear in every inventory examined: cause/explanation, contrast/opposition (with concession as its hard-to-separate neighbour), elaboration/specification, addition/parallel, and temporal sequence. Condition and alternation are near-universal. Question-answer, correction and attribution appear only in some.

### Cited Findings
Built from the ISO standard's four mapping tables, read directly ([ISO 24617-8:2016, Tables 8 to 11](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)), plus the per-framework sources in section 1.

| Family | RST | PDTB | SDRT | Hobbs | Kehler | CCR | ISO | DISRPT 2025 |
|---|---|---|---|---|---|---|---|---|
| Cause / explanation | Vol. and Non-vol. Cause/Result, Evidence, Justify | Contingency.Cause | Explanation, Result | Cause, Explanation | Cause-Effect: Result, Explanation | causal, positive | Cause | Cause, Explanation |
| Concession / denied expectation | Concession | Comparison.Concession | folded into Contrast | Violated expectation | Violated Expectation | causal, negative | Concession | Concession |
| Contrast | Contrast, Antithesis | Comparison.Contrast | Contrast | Contrast | (unverified) | additive, negative | Contrast | Contrast |
| Elaboration / example / restatement | Elaboration, Restatement, Summary | Level-of-detail, Instantiation, Equivalence | Elaboration | Elaboration, Exemplification | Resemblance: Elaboration | additive, positive (+specificity) | Elaboration, Exemplification, Restatement | Elaboration, Reformulation |
| Addition / parallel | Joint, List | Conjunction, Similarity | Continuation, Parallel | Parallel | Resemblance: Parallel | additive, positive | Conjunction, Similarity | Conjunction |
| Temporal sequence | Sequence | Temporal | Narration | Occasion | Contiguity: Occasion | temporality (added later) | Synchrony, Asynchrony | Temporal |
| Condition | Condition, Otherwise | Condition | Consequence | none | not confirmed | causal + conditional feature | Condition, Negative condition | Condition |
| Alternation | Disjunction, Joint | Disjunction | Alternation | none | not confirmed | additive + alternative feature | Disjunction | Alternation |
| Purpose | Purpose | Purpose (new in PDTB-3) | via Explanation; Goal in ANNODIS | none | not confirmed | causal + goal feature | Purpose | Purpose |
| Chosen over an alternative | Antithesis | Substitution (was Chosen alternative) | none | none | not confirmed | additive, negative | Substitution | not confirmed |
| Question and answer / response | Solutionhood; RST-DT Topic-Comment class | Hypophora (PDTB-3) | Question-answer pair, Q-Elab, Acknowledgment | none | none found | none | Functional dependence | Query |
| Correction | none | none | Correction (dialogue) | none | none found | none | Correction as a responsive act under Functional dependence | under Query (not confirmed) |

- Hovy's 1990 survey independently ranks the same families highest by number of proposers: Cause/Result 14, Contrast 14, General-Specific 14, Abstract-Instance 13, Elaboration 10. [read] [Hovy 1990](https://aclanthology.org/W90-0117.pdf)
- STAC's authors observe that Elaboration, Explanation, Continuation, Parallel, Contrast, Alternation and Conditional have variants in many text annotation models beyond SDRT, while Question-answer pair, Q-Elab, Acknowledgment and Correction are what dialogue adds. [read] [Asher et al. 2016](https://aclanthology.org/L16-1432.pdf)
- PDTB's four top classes are Temporal, Contingency, Comparison, Expansion; Kehler's three are Cause-Effect, Resemblance, Contiguity. [read] [Prasad et al. 2008](http://www.lrec-conf.org/proceedings/lrec2008/pdf/754_paper.pdf); [fetched] [Kehler et al. 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC3424618)

### Inferences
- The strict intersection across all seven sources is five: cause, contrast (including concession, which SDRT does not split off and annotators cannot reliably split off), elaboration, addition, temporal sequence.
- Of those five, only cause and contrast are obviously relations between claims as claims. Elaboration, addition and sequence describe how a text is laid out, which a knowledge graph of separately stored claims mostly does not need.
- The relations a claim graph cares about most (answers, replies, corrections, chosen-over) are exactly the ones outside the monologue core. They are attested, but in dialogue-oriented inventories and in ISO's dialogue-act layer, with less reliability evidence behind them.
- Nothing in any inventory relates a statement to a later version of itself across time. Discourse relations hold inside one text at one moment.

### Gaps
- Kehler column is only partly verified. DISRPT's Table 7 (which original labels fall under each of the 17) was not read in full, so the cells marked "not confirmed" are open.

## 8. How do the eight proposed verbs map onto what discourse research has, and does the research support merging "reason" and "foundation"?

### Takeaway
Four verbs have clear counterparts (because, supports, resolves, responds_to), one has a clear but rare counterpart (passed_over), one exists only in dialogue inventories (supersedes), one is only loosely matched (contradicts), and one has nothing (evolved_from). The research supports one verb for reason and foundation, with the difference carried by the kind of node the edge points at.

### Cited Findings

| Verb | Verdict | Counterparts found | Notes |
|---|---|---|---|
| **because** (what a claim stands on) | Clear counterpart. Research splits it further in theory and re-merges it in practice. | ISO Cause; PDTB Contingency.Cause (Reason/Result, +Belief, +SpeechAct); RST Volitional/Non-volitional Cause plus Evidence, Justify, Motivation; SDRT Explanation; Hobbs Explanation; Kehler Cause-Effect; CCR causal positive. | The most widely proposed relation in Hovy's survey (14 of 26 sources). ISO folds real-world cause, evidence and justification into this one relation. |
| **supports** (another claim backs this one) | Clear counterpart, but in ISO and PDTB-3 it is the same relation as because with a belief-typed argument. | RST Evidence (raises the reader's belief in the nucleus); RST-DT Explanation class (evidence, explanation-argumentative, reason); PDTB-2 Pragmatic Cause: Justification; PDTB-3 Cause+Belief; CCR subjective causal (claim and argument); Hovy's Support node. | Source-of-coherence agreement is kappa .31. Examples and evidence blur in aligned corpora. |
| **resolves** (settles a question) | Clear counterpart in dialogue-aware inventories; absent from the classic monologue core. | SDRT Question-answer pair; RST Solutionhood (nucleus is a solution to the problem in the satellite); RST-DT question-answer and problem-solution under Topic-Comment; PDTB-3 Hypophora; ISO Functional dependence with an Answer act; DISRPT Query. | None of these separates settling from merely answering. STAC's Question-answer pair includes partial and indirect answers; PDTB-3 Hypophora includes responses saying the question cannot be answered. |
| **responds_to** (a reply or offered option that settles nothing) | Clear counterpart. | ISO Functional dependence (a responsive act and the act it responds to; covers Answer, Agreement, Disagreement, Correction, Address/Accept/Decline Offer, Suggest, Request); SDRT Comment, Acknowledgment, Q-Elab, Clarification question; RST-DT statement-response, comment. | ISO treats answering as one kind of responding, distinguished by the function of the responding act. That is a precedent for resolves being a special case of responds_to. |
| **passed_over** (an alternative a decision rejected) | Clear counterpart, low frequency, defined between the two alternatives and not between a decision and an option. | ISO Substitution (alternatives, one favoured; roles Disfavoured-alternative and Favoured-alternative); PDTB-2 Chosen alternative, renamed Substitution in PDTB-3; RST Antithesis (ISO's mapping). Unranked alternatives: ISO Disjunction, SDRT Alternation, DISRPT Alternation. | No SDRT or Hobbs counterpart for Substitution. Research has "chosen instead of", with direction, but no notion of the deciding act. |
| **supersedes** (replaces an earlier claim) | Only in dialogue inventories; nothing in monologue frameworks. | SDRT Correction (a speaker corrects a previous contribution, her own or another's); ISO Correction as a responsive dialogue act. | STAC's authors say Correction is almost non-existent in models for single-authored text. It carries no versioning or time semantics, only "this corrects that". |
| **contradicts** (cannot both hold) | Loose match only. Discourse research has contrast and concession, neither of which means logical incompatibility. | Closest: RST Antithesis (the two are in contrast such that the reader cannot hold positive regard for both); PDTB-2 Contrast.Opposition (eliminated in PDTB-3); ISO Disagreement and Disconfirm as responsive acts. Contrast (ISO: differences are highlighted) and Concession (an expected causal link is denied) are weaker. | Contrast versus concession is the field's canonical unreliable distinction (58% raw agreement on "but"). A symmetric "cannot both hold" relation is not in any of these inventories. |
| **evolved_from** (a later form of the same idea) | Nothing. | Nearest: ISO Restatement (same situation, different perspective), PDTB-3 Equivalence, DISRPT Reformulation, Elaboration (same situation, more detail), RST Summary. | All are synchronic relations inside one text. None expresses lineage across time. This verb would have to be justified from a different literature (provenance or versioning), not this one. |

Sources for the table, all cited above: [ISO 24617-8:2016](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf) [read]; [Prasad, Webber and Lee 2018](https://aclanthology.org/W18-4710.pdf) [read]; [Asher et al. 2016](https://aclanthology.org/L16-1432.pdf) [read]; [Carlson et al. 2001](https://aclanthology.org/W01-1605.pdf) [read]; [RST site definitions](https://www.sfu.ca/rst/01intro/definitions.html) [fetched]; [Hovy 1990](https://aclanthology.org/W90-0117.pdf) [read]; [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf) [read]; [Hoek et al. 2021](https://aclanthology.org/2021.discann-1.1.pdf) [read]; [Braud et al. 2025](https://aclanthology.org/2025.disrpt-1.1.pdf) [read].

**On merging "reason" and "foundation" into one verb.** The research supports it. Specific grounds, each cited above:
- ISO 24617-8 defines a single Cause relation that covers RST's causes, Evidence and Justify and PDTB's Reason and Justification, and states that in the belief and speech-act cases what differs is the status of the arguments, not the relation. [read] [ISO 24617-8:2016](https://let.uvt.nl/general/people/bunt/docs/ISO_24617-8.pdf)
- PDTB-3 removed its separate pragmatic cause sense and replaced it with a feature on the argument, for the same stated reason. [read] [Prasad, Webber and Lee 2018](https://aclanthology.org/W18-4710.pdf)
- When the distinction is annotated as a property of the relation, it is the least reliable one measured: kappa .31. [read] [Scholman et al. 2016](https://aclanthology.org/2016.dnd-7.7.pdf)
- A single pair of statements can be both Evidence and Volitional Cause at once, and there is no one-to-one mapping between the informational and intentional readings. [read] [Moore and Pollack 1992](https://aclanthology.org/J92-4007.pdf)
- Wolf and Gibson reached kappa 0.84 with Hobbs's Cause and Explanation merged into one directed relation. [read] [Wolf and Gibson 2005](https://aclanthology.org/J05-2005.pdf)

### Inferences
- The same grounds apply to because versus supports: in ISO and PDTB-3 terms these are one relation, and whether the supported thing is a decision, a belief or a fact is read off the node. If both verbs are kept, the research predicts they will be the pair users confuse most. The one difference the literature does respect is direction and centrality (RST's nucleus and satellite): "A stands on B" is asymmetric either way.
- resolves versus responds_to is well motivated as kind-of, not as two unrelated verbs: every source models "answer" as a response with an extra property. What the literature does not supply is a test for "settled". That judgment is the designer's to define.
- passed_over has the firmest unexpected backing: a standards-level relation with named roles for the favoured and disfavoured alternative. The literature's version links the two options, though; linking the decision to the rejected option is a design choice beyond it.
- contradicts and evolved_from are the two verbs this literature cannot underwrite. For contradicts the nearest relations are rhetorical (taking a side) or dialogic (disagreeing), and the neighbouring contrast/concession distinction is unreliable. For evolved_from there is no counterpart at all.
- supersedes rests on one relation (Correction) from dialogue corpora with modest labelling agreement overall (kappa 0.58 for STAC labels as a whole).
- By the reliability evidence, the verbs most likely to be applied consistently are the ones whose test is visible in content or structure (a question got an answer; one option was chosen over another; this replaces that). The ones that require reading intent (supports versus because; contradicts versus merely contrasts) are where agreement will be lowest.

### Gaps
- Argumentation-mining and textual-entailment research, where support/attack and contradiction are first-class and have their own agreement figures, is outside this brief and was not searched. It is the natural place to ground supports and contradicts.
- No discourse source was found that distinguishes an answer that settles a question from one that does not, or that models a rejected option relative to a decision act.
- Per-relation agreement for Substitution, Correction, Question-answer pair and Hypophora was not found; only corpus-level figures.
