# Typed relations between claims in scientific discourse and citation analysis

Verification key used throughout:

- **[read]** I opened the source and read the passage or table myself.
- **[extract]** I opened the page, but the text reached me through an automated extraction of that page (a summary of the fetched page, not my own reading of every line). Numbers are from the page but one step removed.
- **[snippet]** Seen only in a search-result summary. Treat as **unverified** until someone opens the source.

Sources that refused automated access (HTTP 403 or paywall) and were therefore not opened: the scite paper at MIT Press and bioRxiv, the Ciancarini et al. 2014 chapter at Springer, the Pride and Knoth 2020 PDF at CORE, and the Uren et al. KMI-TR-05-9 report (file too large to fetch).

---

## 1. CiTO: how is it structured, and which relations do people use when given the choice?

### Takeaway
Two usage studies exist and they agree: given the whole ontology, people use a small head of mostly neutral, factual relations (cites as authority, uses method, uses data, cites for information) and almost never the rhetorical ones. In a controlled experiment, 20 annotators reached Fleiss' kappa of 0.13 with 41 properties and 0.15 with 10, so cutting the list alone did not buy agreement.

### Cited Findings

**Structure**

- Shotton's 2010 CiTO groups its properties into Factual (cites, citesAsAuthority, citesAsMetadataDocument, citesAsSourceDocument, citesForInformation, obtainsBackgroundFrom, sharesAuthorsWith, usesDataFrom, usesMethodIn) and Rhetorical, with the rhetorical set split by polarity: Positive (confirms, credits, updates, extends, obtainsSupportFrom, supports), Negative (corrects, critiques, disagreesWith, qualifies, refutes) and Neutral (discusses, reviews). So `extends` and `supports` were separate positive relations from the first version, and `updates` sat beside them. [read, as tabulated in Kunnath et al. 2021, Table 5] ([Kunnath et al. 2021](https://www.osti.gov/pages/servlets/purl/1831680))

**Usage study 1: Journal of Cheminformatics pilot, 2020 to 2022 (authors chose their own CiTO types)**

- 15 articles carried explicit CiTO annotations over the pilot. That was about 8% of the journal's output for 2020 to 2022. Authors annotated on average 75% of their bibliography, and 5 articles annotated 100%. [extract] ([Editorial, "A look back at a pilot of the citation typing ontology", J. Cheminform. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898928/))
- The editors suggested a list of annotations but did not restrict authors to it. Authors had to add annotations as extra text in each bibliography entry, often by hand. The editorial calls the inclusion of annotations "burdensome on authors and editors", says the real-world usage of the annotations is unclear, and ends official support for CiTO annotation. [extract] ([Editorial 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898928/))
- Which types the 15 articles used (number of articles using each type at least once, tallied from the paper's Tables 1 and 2): citesAsAuthority 13, usesMethodIn 11, citesAsDataSource 7, usesDataFrom 7, agreesWith 6, citesForInformation 5, extends 5, discusses 2, and one article each for cites, citesAsEvidence, citesAsMetadataDocument, citesAsPotentialSolution, citesAsRecommendedReading, citesAsRelated, citesAsSourceDocument, containsAssertionFrom, documents, obtainsBackgroundFrom, repliesTo. That is 19 distinct types. Not used at all: disagreesWith, retracts, updates. [extract; the per-article tally was produced by the extraction from the paper's tables, not printed as a single table in the paper] ([Willighagen 2023, "Two years of explicit CiTO annotations"](https://pmc.ncbi.nlm.nih.gov/articles/PMC9897605/))
- Across all CiTO-typed citations recorded in Wikidata (603 annotations on 494 citations, from 387 citing articles in 141 journals, as of 25 August 2022): citesAsAuthority accounts for 226 of 603 (about 37%) and usesMethodIn for 102 (about 17%). The Journal of Cheminformatics is the largest single source (335 annotated citations in 32 articles) and is the only journal the author knows of that uses CiTO explicitly in its articles. [extract] ([Willighagen 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9897605/))

**Usage study 2: controlled annotation experiment (Ciancarini, Di Iorio, Nuzzolese, Peroni, Vitali, ESWC 2014)**

- Design: 20 subjects in two groups of 10 annotated 105 citations from the Balisage conference proceedings. One group had all 41 CiTO properties (T41). The other had 10 (T10): citesAsDataSource, citesAsPotentialSolution, citesAsRecommendedReading, citesAsRelated, citesForInformation, credits, critiques, includesQuotationFrom, obtainsBackgroundFrom, usesMethodIn. The 10 were chosen because they had shown moderate agreement (Fleiss' k above 0.33) in a preliminary experiment on the same data. [extract, from the authors' slide deck, not the paper] ([Nuzzolese slides for the ESWC 2014 paper](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610); paper DOI [10.1007/978-3-319-07443-6_39](https://doi.org/10.1007/978-3-319-07443-6_39), not opened)
- In T41, 37 of 41 properties were used at least once, an average of 21.7 per subject. Never selected by anyone: parodies, plagiarizes, repliesTo, ridicules. [extract, slides] ([slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610))
- Global Fleiss' kappa: 0.13 for T41 and 0.15 for T10. The slides call this "very low" and state that the number of properties available did not appear to affect agreement. [extract, slides] ([slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610))
- Properties with moderate per-property agreement (k above 0.5). T41: citesAsPotentialSolution 0.66, citesAsRecommendedReading 0.60, agreesWith 0.54, usesMethodIn 0.54, citesAsDataSource 0.52. T10: citesAsPotentialSolution 0.71, includesQuotationFrom 0.69, citesAsDataSource 0.63, citesAsRecommendedReading 0.52. [extract, slides] ([slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610))
- Clustering of how annotators substituted properties for each other put disputes, critiques, derides and refutes in one cluster, and confirms, credits and obtainsSupportFrom in another. The authors read this as evidence that properties within a cluster are near-equivalent or taxonomically related. [extract, slides] ([slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610))
- The authors' recommendations for CiTO: reduce the number of rarely used properties, identify the most-used neutral properties, define explicit relations between properties, support customised properties, and extend examples and labels. [extract, slides] ([slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610))

### Inferences
- The two studies agree on the shape of real use: a head of four or five relations carries most annotations, and the head is about **what the citing work takes from the cited work** (authority, method, data, information), not about agreement or disagreement. Negative relations were effectively unused by authors typing their own citations (disagreesWith: zero articles in the pilot).
- The properties humans agree on are the ones with a concrete, checkable referent in the text: a method that was used, a dataset that was used, a quotation, a proposed solution. The properties that require judging stance (credits, critiques, confirms) do not reach moderate agreement even in a 10-item list.
- The clustering result says the fine negative verbs (disputes, critiques, refutes) and the fine positive verbs (confirms, credits, obtainsSupportFrom) behave as two buckets in annotators' heads. That is empirical backing for one "supports" and one "contradicts" edge, not several of each.
- Reducing 41 to 10 moved kappa from 0.13 to 0.15. Vocabulary size is not the main driver of disagreement; unclear decision criteria are.

### Gaps
- The exact per-property counts in the Ciancarini experiment (the "most used" chart) are in a figure the extraction could not read. The Springer chapter is paywalled.
- No usage statistics were found for Pensoft journals or for CiteULike's CiTO support. A search returned nothing specific to Pensoft. The 2023 editorial mentions CiteULike only as the one bibliography tool known to have had native CiTO support.
- Peroni and Shotton 2012 (the FaBiO and CiTO paper) was not opened. A search summary attributed to Shotton's 2010 paper the remark that most users employ a subset of the properties; I did not confirm this on the page. [snippet, unverified] ([Shotton 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC2903725/))
- A search summary reported that an earlier experiment by the same Bologna group found human-to-human agreement of K = 0.72 against human-to-machine K = 0.57 for CiTO typing with the CiTalO tool. I could not open the source, and K = 0.72 and 0.57 are also exactly Teufel et al.'s 2006 figures, so this may be a conflation. Unverified.

---

## 2. Citation function classification: label sets, agreement, and why the label sets shrank

### Takeaway
Label sets went from 15 (Garfield) and 13 (Spiegel-Rösing) through 12 (Teufel 2006) to 6 (Jurgens 2018) to 3 (SciCite 2019). The stated reasons are consistent: fine classes are too rare to learn or to count, they need field knowledge or mind-reading to assign, and adjacent classes overlap. The one careful human-agreement study (Teufel) shows that collapsing 12 classes to 4 or 3 barely changed human kappa (0.72, 0.76, 0.75); what made the scheme reliable was a rule that only explicitly signalled functions count, plus 25 pages of guidelines.

### Cited Findings

**The schemes and their sizes**

- Garfield (1965) proposed 15 reasons why authors cite, but only defined the categories and did not study how often each occurs. [read] ([Kunnath et al. 2021, section 4.1](https://www.osti.gov/pages/servlets/purl/1831680))
- Moravcsik and Murugesan (1975) used four binary dimensions on 30 theoretical high-energy physics articles (575 references): conceptual or operational, evolutionary or juxtapositional, organic or perfunctory, confirmative or negational. [read] ([Kunnath et al. 2021, Table 3](https://www.osti.gov/pages/servlets/purl/1831680)) They found 40% of citations were perfunctory. [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf))
- Spiegel-Rösing (1977) used 13 categories on 66 articles and 2,309 citations. Category 8 is "cited source substantiates a statement or assumption"; category 11 is "results of citing article prove, verify, substantiate data or interpretation of cited source"; category 12 is the same for disprove; category 2 is "cited source is the specific point of departure for the research question". 80% of the 2,309 citations fell in category 8. [read] ([Kunnath et al. 2021, Table 3 and section 4.1](https://www.osti.gov/pages/servlets/purl/1831680))
- Garzone and Mercer (2000) used ten groups containing 34 classes by the count in Kunnath's table (negational 7, affirmational 5, assumptive 4, tentative 1, methodological 5, interpretational or developmental 3, future research 1, use of conceptual material 2, contrastive 2, reader alert 4). [read] ([Kunnath et al. 2021, Table 5](https://www.osti.gov/pages/servlets/purl/1831680))
- Teufel, Siddharthan and Tidhar (2006): 12 categories under four top-level groups. Weakness (Weak). Contrast or comparison (CoCoGM, CoCo-, CoCoR0, CoCoXY). Positive: PBas "author uses cited work as basis or starting point", PUse "author uses tools/algorithms/data/definitions", PModi "author adapts or modifies tools/algorithms/data", PMot (cited work motivates the present one), PSim (similar), PSup "author's work and cited work are compatible/provide support for each other". Neutral (Neut). [read] ([Teufel et al. 2006, Figure 2](https://aclanthology.org/W06-1613.pdf))
- Abu-Jbara et al. (2013): 6 classes. Criticizing 14.7%, Comparison 8.5%, Use 17.7%, Substantiating 7%, Basis 5%, Neutral 47%. [read] ([Kunnath et al. 2021, Table 5](https://www.osti.gov/pages/servlets/purl/1831680))
- Jurgens, Kumar, Hoover, McFarland and Jurafsky (2018): 6 classes. Background, Motivation, Uses, Extension ("Extends P's data, methods, etc."), Comparison or Contrast, Future. [read] ([Jurgens et al. 2018, Table 1](https://aclanthology.org/Q18-1028.pdf))
- Cohan, Ammar, van Zuylen and Cady (2019), SciCite: 3 classes. Background information, Method, Result comparison. [read] ([Cohan et al. 2019, Table 1](https://aclanthology.org/N19-1361.pdf))
- Pride and Knoth (2020), the ACT dataset: the same six classes as Jurgens, labelled by the citing authors themselves (11,233 citations). [read for the classes and distribution via Kunnath Table 5; snippet for "883 authors"] ([Kunnath et al. 2021](https://www.osti.gov/pages/servlets/purl/1831680); [Pride and Knoth 2020 record](https://oro.open.ac.uk/id/eprint/70520))

**Distributions: what annotators actually assign**

| Scheme | Neutral or background | Uses or method | Extends or basis | Support | Negative or contrast |
|---|---|---|---|---|---|
| Teufel 2006 (12 classes, 2,829 citations) | Neut 62.7% | PUse 15.8% | PBas 1.5%, PModi 1.6% | PSup 1.1%, PSim 3.8% | Weak 3.1%, CoCo- 1.0%; neutral contrasts 7.6% |
| Jurgens 2018 (6 classes, 1,969 citations) | Background 1,021 (51.8%) | Uses 365 (18.5%) | Extension 73 (3.7%) | no class | Compare or Contrast 344 (17.5%) |
| Pride and Knoth 2020 (authors labelling own citations, 11,233) | Background 54.61% | Uses 15.51% | Extension 6.22% | no class | Compare or Contrast 12.05% |
| SciCite 2019 (3 classes, 11,020) | Background 58% | Method 29% | folded into Background | no class | Result comparison 13% |

Sources, all [read]: [Teufel et al. 2006, Figure 3](https://aclanthology.org/W06-1613.pdf); [Jurgens et al. 2018, Table 2](https://aclanthology.org/Q18-1028.pdf); [Kunnath et al. 2021, Table 5](https://www.osti.gov/pages/servlets/purl/1831680); [Cohan et al. 2019, Table 2](https://aclanthology.org/N19-1361.pdf). Remaining classes: Jurgens Motivation 98 and Future 68; Pride and Knoth Motivation 9.92% and Future 1.7%; Teufel PMot 2.2%.

**Inter-annotator agreement**

- Teufel et al. 2006: three annotators (the authors), 26 articles, 548 citations, 12 categories: Kappa = 0.72. Collapsed to four top-level classes (Weak, Positive, Contrast, Neutral): human K = 0.76. Collapsed to three sentiment classes (negative, positive, neutral): human K = 0.75. [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf))
- How Teufel got 0.72 at 12 classes: "One of our most fundamental principles is thus to only mark explicitly signalled citation functions." Annotators had to point to textual evidence and type it into the tool. Guidelines ran to 25 pages and about 150 rules with a decision tree. Annotators were "not allowed to use in-depth knowledge of the field or of the authors". [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf))
- Teufel names the two hard boundaries for humans: similarity versus use (PSim versus PUse), where authors do not want to admit they are using someone else's method, and "whether the authors *continue* somebody's research (i.e., consider their research as intellectual ancestry, i.e. PBas), or whether they simply *use* the work (PUse)". [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf))
- Jurgens et al. 2018: all citations were doubly annotated by two trained NLP annotators and then fully adjudicated. No kappa appears in the annotation section. [read, pages 391 to 398 and the appendix; pages 399 to 404 not read] ([Jurgens et al. 2018](https://aclanthology.org/Q18-1028.pdf))
- SciCite 2019: crowdsourced (850 workers, 29,926 annotations, 3.74 per sentence), instances with confidence of 0.7 or below discarded, and on 100 samples re-annotated by an expert the agreement with the crowd was 86%. [read] ([Cohan et al. 2019](https://aclanthology.org/N19-1361.pdf))
- CiTO with 41 or 10 properties: Fleiss' k = 0.13 and 0.15 (see section 1).

**Stated reasons for shrinking**

- Jurgens et al.: "many schemes include either fine-grained distinctions that are too rare to reliably identify or subjective classifications that require detailed knowledge of the field or author". They collapsed comparison and contrast into one class because "many citation contexts ... contain signals of both comparison and contrast". They dropped sentiment altogether because "negative sentiment is rare in practice" and "can be quite subjective to classify due to textual mixtures of praise and criticism". [read] ([Jurgens et al. 2018, section 2](https://aclanthology.org/Q18-1028.pdf))
- Cohan et al.: "Most existing datasets contain citation categories that are too fine-grained. Some of these intent categories are very rare or not useful in meta analysis of scientific publications." And: "many of the categories defined in previous work such as motivation, extension or future work, can be considered as background information providing more context for the current research topic." [read] ([Cohan et al. 2019, section 3.2](https://aclanthology.org/N19-1361.pdf))
- Kunnath et al.'s survey of 60 papers: "the inter-annotator agreement decreases substantially in the case of the fine-grained, with the annotators experiencing difficulties in choosing between similar or overlapping categories", and granularity is sometimes reduced because of "the complications associated with such annotation procedures". Datasets are "highly skewed, with the majority of the instances belonging to the category corresponding to the background work, perfunctory or neutral category". [read] ([Kunnath et al. 2021, section 2.2](https://www.osti.gov/pages/servlets/purl/1831680))
- Teufel on why earlier sociological categories were dropped: distinctions such as "paying homage to pioneers" are "difficult to operationalise without deep knowledge of the field and its participants". [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf))

**How the 12 mapped onto the 6**

- Jurgens' appendix converts Teufel's classes: PBas to Extends, PModi to Extends, PUse to Uses, PMot to Motivation, Neut and CoCoXY to Background, and Weak, CoCoGM, CoCo-, CoCoR0, PSim and **PSup** to Comparison or Contrast. So when the scheme shrank, "provides support" did not survive as its own class; it was folded in with similarity and contrast as one "alignment" class. "Basis" and "modifies" survived as Extends, separate from Uses. [read] ([Jurgens et al. 2018, Appendix A](https://aclanthology.org/Q18-1028.pdf))

### Inferences
- Shrinkage happened for machine and statistical reasons (rare classes cannot be learned or counted) more than for human-agreement reasons. In the only study that measured humans at several granularities, 12, 4 and 3 classes gave 0.72, 0.76 and 0.75. A small set is not automatically a reliable set; a set whose every member has a textual test is.
- Across four independent datasets the same proportions recur: roughly half to two thirds neutral or background, 15 to 30% "uses", 1.5 to 6% "extends or builds on", about 1% explicit support, 1 to 4% explicit criticism. Any typed-edge scheme applied to real material should expect the same skew: most links are plain mentions.
- Citing authors labelling their own citations (Pride and Knoth) chose Extension 6.22% of the time, against 3.7% from third-party annotators in Jurgens. The people who know their own intent see more "builds on" than readers can detect from the text, which suggests the relation is real but under-signalled in prose.
- In the citation-function lineage, "support" is the weakest survivor: it has 1.1% frequency in Teufel, no class of its own in Jurgens, ACT or SciCite. That tradition asks what a paper does with another paper. The "supports or contradicts" question was picked up by a different lineage (scite, micropublications, discourse graphs), covered below.

### Gaps
- I did not open Garfield's original list of 15 reasons or Moravcsik and Murugesan's paper; both are reported through Teufel 2006 and Kunnath 2021.
- Jurgens et al. do not report a kappa in the pages I read. If one is wanted, pages 399 to 404 of the paper should be checked.
- Abu-Jbara et al. 2013 agreement figures were not retrieved.

---

## 3. scite (Nicholson et al. 2021): three classes, why three, and how accurate

### Takeaway
Confirmed: scite classifies each citation statement as supporting, contrasting or mentioning. The three follow from one test, whether the citing statement presents new evidence for or against the cited claim; everything else, including positive or negative wording without evidence, is "mentioning". The paper's own per-class accuracy figures reached me only through a search summary (contrasting F about 0.59, supporting about 0.65, mentioning about 0.97) and need checking against the paper; an independent audit on a narrow sample found much lower accuracy, which scite's authors dispute on definitional grounds.

### Cited Findings
- scite "shows the citing text around each citation and classifies it as supporting, contrasting, or merely mentioning the cited work", built from over 25 million full-text articles and more than 880 million classified citation statements. [extract, paraphrase of the abstract on the repository record] ([Nicholson et al. 2021, repository record](https://digitalcommons.unl.edu/scholcom/247); journal page, not opened because of HTTP 403: [Quantitative Science Studies 2(3): 882-898](https://direct.mit.edu/qss/article/2/3/882/102990/scite-A-smart-citation-index-that-displays-the))
- The classification rule, quoted from page 888 of the 2021 paper by its own authors: "scite focuses on the authors' reasons for citing a paper. (...) We consider that for capturing the reliability of a claim, a classification decision into supporting or contrasting must be backed by scientific arguments. The evidence involved in our assessment of citation intent is directed to the factual information presented in the citation context, usually statements about experimental facts and reproducibility results or presentation of a theoretical argument against or agreeing with the cited paper." [read] ([Rife, Nicholson, Uppala and Rosati 2025, Hypothesis 37(1)](https://journals.indianapolis.iu.edu/index.php/hypothesis/article/download/28018/25854/59138))
- scite deliberately separates this from sentiment: "statements that refer to another paper with a positive or negative valence are deliberately classified by Scite as mentioning". Their worked examples (reprinted from the 2021 paper's Table 1): a statement saying "Consistent with these findings" but citing two earlier studies without new evidence is **mentioning**; a statement calling a paper "now-discredited" without presenting contrary evidence is **mentioning**; "In contrast to several studies ... we found no group differences" is **contrasting**. [read] ([Rife et al. 2025, Table 1](https://journals.indianapolis.iu.edu/index.php/hypothesis/article/download/28018/25854/59138))
- Scale of the rare class: "over 6.4 million contrasting citations in the Scite database" against over 64,000 retractions in the literature at the time of writing. [read] ([Rife et al. 2025](https://journals.indianapolis.iu.edu/index.php/hypothesis/article/download/28018/25854/59138))
- Kunnath et al. describe scite's taxonomy as "(1) Supporting, (2) Disrupting and (3) Mentioning based on the level of evidence provided by citations" (their wording for the second class). [read] ([Kunnath et al. 2021, section 4.3](https://www.osti.gov/pages/servlets/purl/1831680))
- Reported performance of the deployed SciBERT classifier: contrasting precision .852, recall .451, F .590; supporting precision .741, recall .576, F .648; mentioning precision .962, recall .984, F .973. Production thresholds were set so every class has precision above 80%. Estimated distribution of citation statements from manual annotation: 92.6% mentioning, 6.5% supporting, 0.8% contrasting. **[snippet, unverified: from a search summary of the paper's PDF; a second copy of the paper surfaced different per-class numbers (96.3, 55.3, 20.5) for an unidentified metric]** ([MIT Press PDF, not opened](https://direct.mit.edu/qss/article-pdf/2/3/882/1970740/qss_a_00146.pdf))
- Independent audit (Bakker, Theis-Mahon and Brown 2023): of 324 citations to retracted publications in systematic reviews, 98 were classified in scite. scite labelled 2 supporting and 96 mentioning. The human coders labelled 42 supporting, 39 mentioning and 17 contrasting. F-measures ranged from 0.0 to 0.58. [extract, abstract page] ([Bakker et al. 2023, Hypothesis 35(2)](https://journals.indianapolis.iu.edu/index.php/hypothesis/article/view/26528))
- scite's reply: Bakker et al. coded a citation as supporting if it was included "without indication of its retracted status or significant critique", and contrasting if the retraction or concerns were discussed. That "bears no resemblance" to scite's training definitions, so the audit measured a different construct. [read] ([Rife et al. 2025](https://journals.indianapolis.iu.edu/index.php/hypothesis/article/download/28018/25854/59138))

### Inferences
- "Why three" has a structural answer: one evidential question with two polar answers and a residue. Supporting and contrasting are defined by a positive test (new evidence for or against); mentioning is everything that fails the test. The design depends on having a large honest default, not on having found exactly three kinds of citation.
- The Bakker and Rife exchange is the most direct evidence in this whole area about what goes wrong with a small vocabulary: two teams used the **same three words** and disagreed on 40 of 42 "supporting" cases because one meant "presents confirming evidence" and the other meant "relies on without objection". The second meaning is "uses as a basis", which is a different relation. A three-word set does not prevent this; only the operational definition does.
- If the snippet figures hold, the machine is precise but misses about half of real support and contrast (recall 0.58 and 0.45), and pushes the misses into "mentioning". For a graph this means typed support or contradiction edges produced automatically will be trustworthy when present and badly incomplete.

### Gaps
- I could not open the scite paper itself (MIT Press and bioRxiv returned HTTP 403; the repository PDF also refused). The training-set size, any inter-annotator figure for scite's annotators, and the per-class table must be confirmed from the paper before being quoted.
- The 2021 paper's own explanation of why it did not adopt CiTO or a richer scheme was not seen.

---

## 4. Micropublications (Clark, Ciccarese and Goble 2014): relations between claims and the minimal core

### Takeaway
The model has two relations that matter, supports and challenges. Supports is transitive and builds a directed acyclic graph rooted at the claim, so it is the "what this stands on" relation as much as the "backs this up" relation. The paper argues explicitly for a minimal entry point: a statement with its attribution, with everything else optional.

### Cited Findings
- "The supports property is a transitive relation between Representations." Within a micropublication the support relations form a directed acyclic graph rooted at the Claim. Data supporting a Statement and a Method supporting Data are specialisations (supportedByData, supportedByMethod), and the body uses a `supportedBy` relation linking a Statement to References, Data or other annotated Statements. [extract] ([Clark, Ciccarese and Goble 2014, J. Biomedical Semantics](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/))
- "The challenges property is inferred when a Representation either directlyChallenges another" or challenges it indirectly by undercutting something that supports it (indirectlyChallenges). So challenge has two forms, rebuttal of the thing and undercut of its support, both rolling up to one `challenges`. [extract] ([Clark et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/))
- Minimal form: "the minimal form of a micropublication is a simple statement, with its attribution." Using the model "does not by any means require deploying all of its concepts", and "There is a simple entry point beyond which you need go no further." [extract] ([Clark et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/))
- The model is "grounded in Toulmin-Verheij" argumentation and cites unipolar and bipolar argumentation frameworks. It deliberately avoids separate backing and warrant classes because those roles shift across a network: what is a claim in one micropublication is support in another. [extract] ([Clark et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/))
- Against statement-only models: "purely statement-based models are too underfeatured to deal with scientific controversy and evidentiary requirements". The minimal micropublication is described as like a nanopublication with text in place of triples. One motivation was "to address shortcomings in SWAN by means of a systematic re-thinking of the model". [extract] ([Clark et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/))
- The paper describes nine use cases. [extract] ([Clark et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/))

### Inferences
- Micropublications does **not** separate "the grounds this claim stands on" from "another claim that backs it". Both are `supports`, read in one direction as supportedBy. The role (ground versus corroboration) comes from position in the graph, not from the edge type. A design that wants both `because` and `supports` is making a finer cut than this model does, and should be able to say what test tells them apart.
- The direct or indirect split in challenges is the only place this model subdivides a relation, and it subdivides by **target** (the claim itself, or its support), not by strength or tone. That is a structural distinction a graph can compute, which is why it was kept.
- There is no "extends", "builds on" or "supersedes" relation between claims in this model. Lineage is handled by a claim in one micropublication being quoted as support in another.

### Gaps
- The exact definitions of directlyChallenges and indirectlyChallenges and the class and property counts sit in the paper's additional files, which were not opened.
- The paper's detailed comparison with SWAN (Additional file 3) was not opened.

---

## 5. Nanopublications and related models: are relations between assertions typed, or only provenance?

### Takeaway
The nanopublication model types provenance, not discourse. A nanopublication is an assertion plus its provenance plus publication info; the published model defines no supports or contradicts relation between assertions. The relations that do exist between nanopublications are life-cycle ones: a new version supersedes an old one, and an author can retract.

### Cited Findings
- Structure: three named graphs (assertion, provenance, publication info) plus a head graph. Nanopublications "were from the start defined as being immutable". The only inter-nanopublication links described in the 2018 overview are indexes and sub-indexes that define sets and dataset versions. It defines no supports, contradicts, approves or derived-from relation between assertions, and does not discuss retraction. [extract] ([Kuhn et al. 2018, "Nanopublications: A Growing Resource of Provenance-Centric Scientific Linked Data"](https://ar5iv.labs.arxiv.org/html/1809.06532))
- What the provenance and publication-info graphs actually contain, by share of 10,803,231 nanopublications in which a namespace appears in predicate position: provenance graph prov 98.95%, rdf 95.66%, dc 48.38%, pav 37.36%; publication-info graph dc 100%, swan 49.61%, prov 40.81%, pav 39.28%. [extract] ([Kuhn et al. 2018, Table II](https://ar5iv.labs.arxiv.org/html/1809.06532))
- Versioning: because nanopublications are immutable, a change produces a new nanopublication with a "superseding" relation "pointing from a new version of a nanopublication to its previous version". Current tooling uses `npx:supersedes` for a corrected version and `npx:retracts` for a retraction; a retraction is itself a nanopublication and is valid only if signed with the same key as the one it retracts. To object to someone else's nanopublication you publish your own that comments on or disputes it. **[snippet, unverified on an opened page]** ([Kuhn et al., "Reliable Granular References to Changing Linked Data"](https://arxiv.org/pdf/1708.09193); [nanopub library docs on retraction](https://nanopub.readthedocs.io/en/latest/publishing/retraction.html))
- Micropublications' authors on the difference: "Nanopublications model only the indicated statement." [extract] ([Clark et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/))
- Open Research Knowledge Graph: the domain model centres on a ResearchContribution that relates a research problem, a research method and at least one research result, stored as statements with identifiable, annotatable edges. No source found describes typed supports or contradicts relations between claims in ORKG. **[snippet, unverified]** ([Jaradeh et al. 2019](https://arxiv.org/pdf/1901.10816))

### Inferences
- The split is clean and useful: the nanopublication world treats **supersedes** and **retracts** as relations about the record (which version stands), signed by the original author, and leaves agreement and disagreement to other layers. That is prior art for keeping `supersedes` apart from `contradicts`: one replaces, the other disputes, and only the author can do the first.
- ORKG avoids claim-to-claim relations entirely and gets comparability by giving contributions shared properties. It is evidence that a research knowledge graph can be useful with no argumentative edges at all, which sets a floor on how much the edges must carry.

### Gaps
- The `npx:` vocabulary definitions were not opened, so the exact predicate names and whether approval or disapproval predicates exist are unconfirmed.
- ORKG documentation was not opened.

---

## 6. Discourse graph tools: relation sets, and what users actually applied

### Takeaway
ClaiMaker offered 32 relation labels in six classes and designed for labels to be swappable "dialect" over a small set of base classes with polarity. Discourse Graphs shipped three relations and found that even those were under-used: people made nodes readily and typed relations rarely. No study found reports a frequency table of which relation types users picked.

### Cited Findings

**ScholOnto and ClaiMaker (Buckingham Shum and colleagues)**

- ClaiMaker's link taxonomy has six relation classes with 32 labelled relations, each carrying a polarity. General: is-about, uses/applies/is-enabled-by, improves-on, impairs. Problem-related: addresses, solves. Supports/Challenges: proves, refutes, is-evidence-for, is-evidence-against, agrees-with, disagrees-with, is-consistent-with, is-inconsistent-with. Taxonomic: part-of, example-of, subclass-of. Similarity: eight relations from is-identical-to to is-not-analogous-to. Causal: seven relations from predicts to prevents. [read] ([Mancini and Buckingham Shum 2006, KMI-06-14, Table 1](https://research-archive.stem.open.ac.uk/stemra-data/uploads/sites/90/2025/02/kmi-06-14.pdf))
- The design principle: the user gets "a taxonomy of argumentative relations, consisting of base relational classes articulated into more specific 'dialect' links identified by labels that scholars and researchers understand and use. Links are defined by their *type* (the base relational class to which they belong), and *polarity*". The dialect "can be modified without affecting computational services that operate on the base relational classes". [read] ([Mancini and Buckingham Shum 2006](https://research-archive.stem.open.ac.uk/stemra-data/uploads/sites/90/2025/02/kmi-06-14.pdf))
- The abstract argues that "the use of a small set of cognitive relational primitives in the underlying ontology" is what makes computational services over the network possible. [read] ([Mancini and Buckingham Shum 2006](https://research-archive.stem.open.ac.uk/stemra-data/uploads/sites/90/2025/02/kmi-06-14.pdf))
- Note the placement: "uses/applies/is-enabled-by" and "improves-on" are in the General class, not in Supports/Challenges. "Addresses" and "solves" are a class of their own. [read] ([Mancini and Buckingham Shum 2006, Table 1](https://research-archive.stem.open.ac.uk/stemra-data/uploads/sites/90/2025/02/kmi-06-14.pdf))

**SWAN (Ciccarese et al. 2008)**

- SWAN's discourse-relationships module includes agreesWith, alternativeTo, arisesFrom, cites, consistentWith and disagreesWith, which the W3C alignment note maps wholesale onto SIOC's single `related_to`. **[snippet, unverified]** ([W3C SWAN/SIOC alignment note](https://www.w3.org/TR/2009/NOTE-hcls-swansioc-20091020))
- The W3C SWAN note's examples use refersTo and citesAsSupportiveEvidence, and it states that "The discourse relationships have been defined without constraining domains and ranges." [extract] ([W3C HCLS SWAN note](https://www.w3.org/TR/hcls-swan/))

**Discourse Graphs (Chan and colleagues)**

- The shipped base grammar had four node types (Question, Claim, Evidence, Source) and three relations: evidence informs a question, evidence supports a claim, evidence opposes a claim. [extract; the extraction garbled the target of one relation, and the names match what the earlier pass confirmed] ([Chan et al. 2024, "Steps Towards an Infrastructure for Scholarly Synthesis"](https://arxiv.org/html/2407.20666v2))
- Adoption evidence: a survey with 41 responses, of which 23 (56%) were current users; about 30 estimated daily active users; interviews with 5; data exports from 4 users. The paper says discourse graphs "have not yet gained widespread acceptance". [extract] ([Chan et al. 2024](https://arxiv.org/html/2407.20666v2))
- What users did with relations: "explicit relations such as SupportedBy were less frequently present." Users "relied on the built in low-friction means of relating nodes" such as indentation. One user's export had "essentially no discourse relations". "To enable more specific semantics, such as differentiating between support and oppose relations, users had to manually specify and execute the relevant patterns." The authors conclude that "user-friendly recognition of discourse relations remained an open problem in the extension." [extract] ([Chan et al. 2024](https://arxiv.org/html/2407.20666v2))
- How users extended the grammar: mostly new **node** types (hypothesis, result, conclusion, issue, term, and for a design team opportunity, constraint, solution). New relations "were less common than the new nodes created". The relations users did add include substantiates (claim to conclusion), consistentWith (to find sibling evidence for the same claim), and constrains, enables and jointly-necessary. The extraction found no user-added "builds on", "extends" or "derived from". [extract] ([Chan et al. 2024](https://arxiv.org/html/2407.20666v2))
- One user on the cost of maintaining relations: "It is a real pain point to have to reorganize the relationships each time in the visual editor." [extract] ([Chan et al. 2024](https://arxiv.org/html/2407.20666v2))

### Inferences
- ClaiMaker's architecture is the most directly reusable idea here: a handful of base classes with polarity that the machine reasons over, with human-readable labels layered on top and free to vary. Its Supports/Challenges class is four positive and negative pairs of decreasing strength (proves and refutes, evidence for and against, agrees and disagrees, consistent and inconsistent), all of which reduce to one signed edge.
- In ClaiMaker "improves-on" and "uses" sit outside Supports/Challenges, and "addresses" and "solves" sit in a separate problem class. So the oldest worked-out scheme already separates three things: evidential stance, dependence or improvement, and answering a problem.
- Discourse Graphs is field evidence that even three relations are more than users will type by hand. Users model by making things (nodes) and nesting them; typed edges get created when the tool infers them from structure. For a library, that argues for few edges whose presence can be checked structurally, and against expecting authors to choose among near-synonyms.
- When Discourse Graphs users did add relations, they added dependency and constraint relations (enables, constrains, jointly necessary) and a weaker support (consistentWith), not lineage relations.

### Gaps
- No frequency data on which ClaiMaker relations users chose. The user-evaluation report (Uren, Buckingham Shum, Bachler and Li, KMI-TR-05-9, later in IJHCS) exceeded the fetch size limit and was not read. ([KMI-TR-05-9](https://kmi.open.ac.uk/publications/pdf/KMI-TR-05-9.pdf))
- The Chan et al. paper gives no counts of relations per type in the exported graphs. The final 30,000 characters of the paper were not read.
- SWAN's full relation list and hierarchy were not confirmed from the ontology file; whether `inconsistentWith` and `inResponseTo` exist is unverified.
- Semantic Scholar's production citation intents were not researched separately; SciCite (section 2) is the published basis for its three intents.

---

## 7. Is there a convergent small core, and where does "builds on / extends" sit?

### Takeaway
There are two convergent cores, not one, and they answer different questions. The evidential core is supports, contradicts and a neutral remainder (scite, micropublications, Discourse Graphs, ClaiMaker's Supports/Challenges class, every sentiment collapse). The functional core is background, uses, extends, compares (Teufel's top level, Jurgens, ACT, SciCite). "Builds on / extends" belongs to the functional core. It is never merged with "supports" in any scheme; when it disappears it is merged with "uses" or with background.

### Cited Findings
- Evidential core, three values: scite's supporting, contrasting, mentioning ([Rife et al. 2025](https://journals.indianapolis.iu.edu/index.php/hypothesis/article/download/28018/25854/59138)); micropublications' supports and challenges ([Clark et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/)); Discourse Graphs' supports, opposes, informs ([Chan et al. 2024](https://arxiv.org/html/2407.20666v2)); Teufel's sentiment collapse to positive, negative, neutral, on which humans reach K = 0.75 ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf)); polarity schemes of positive, negative, neutral in Abu-Jbara 2013 and others ([Kunnath et al. 2021, section 4.4](https://www.osti.gov/pages/servlets/purl/1831680)). [read or extract as marked above]
- Functional core: Teufel's four top-level groups (weakness, contrast, agreement or usage, neutral); Jurgens' six; SciCite's three (background, method, result comparison). [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf); [Jurgens et al. 2018](https://aclanthology.org/Q18-1028.pdf); [Cohan et al. 2019](https://aclanthology.org/N19-1361.pdf))
- Where "extends / builds on / basis" appears as a relation distinct from "supports":
  - CiTO 2010: `extends` and `supports` are separate positive rhetorical properties, alongside `obtainsSupportFrom`, `confirms` and `updates`. [read via Kunnath Table 5] ([Kunnath et al. 2021](https://www.osti.gov/pages/servlets/purl/1831680))
  - Teufel 2006: PBas (basis or starting point), PModi (adapts or modifies) and PUse (uses) are three classes, all separate from PSup (provide support for each other). [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf))
  - Spiegel-Rösing 1977: category 2 "specific point of departure" is separate from category 8 "substantiates a statement" and category 11 "results of citing article ... substantiate ... cited source". [read] ([Kunnath et al. 2021, Table 3](https://www.osti.gov/pages/servlets/purl/1831680))
  - Pham and Hoffmann 2003: Basis, Support, Limitation, Comparison. Le et al. 2006: "paper is based on the cited work" separate from "cited work supports this work". Abu-Jbara 2013: Basis 5% separate from Substantiating 7% and Use 17.7%. Li et al. 2013: "Based on" 2.8% separate from "Corroboration" 3.6%. [read] ([Kunnath et al. 2021, Table 5](https://www.osti.gov/pages/servlets/purl/1831680))
  - Jurgens 2018 and Pride and Knoth 2020: Extension is a class; support is not. [read] ([Jurgens et al. 2018](https://aclanthology.org/Q18-1028.pdf))
  - ClaiMaker: improves-on is in General, outside Supports/Challenges. [read] ([Mancini and Buckingham Shum 2006](https://research-archive.stem.open.ac.uk/stemra-data/uploads/sites/90/2025/02/kmi-06-14.pdf))
  - Moravcsik and Murugesan's "evolutionary or juxtapositional" dimension is glossed by Teufel as "own work is based on the cited work vs. own work is an alternative to it", an axis independent of "confirmative vs. negational". When Jochim and Schütze annotated it, 89.8% of citations were evolutionary and 10.2% juxtapositional, while 91.4% were confirmative and 8.6% negational. [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf); [Kunnath et al. 2021, Table 5](https://www.osti.gov/pages/servlets/purl/1831680))
- Where "extends" was merged away, and into what:
  - SciCite folded extension, motivation and future work into Background. [read] ([Cohan et al. 2019](https://aclanthology.org/N19-1361.pdf))
  - Valenzuela et al. 2015 grouped "using the work" and "extending the work" together as Important (14.6%), against related work and comparison as Incidental (85.4%). [read] ([Kunnath et al. 2021, Table 4](https://www.osti.gov/pages/servlets/purl/1831680))
  - Hernández-Alvarez et al. 2016 put "based on, supply" inside Use (16.1%). [read] ([Kunnath et al. 2021, Table 5](https://www.osti.gov/pages/servlets/purl/1831680))
- Absent: the purely evidential schemes (scite, micropublications, base Discourse Graphs) have no extends or builds-on relation at all. [read or extract as above]

### Inferences
- Stated plainly, the small core that recurs across both lineages is: **supports, contradicts (called contrasting, challenges, opposes or disputes), uses or is-based-on, compares-with, and a neutral mention**. Extends appears in most functional schemes as a rare sixth.
- "Supports" and "extends" lie on different axes. Moravcsik and Murugesan made them separate dimensions in 1975 (confirmative or negational; evolutionary or juxtapositional), and no later scheme ever merged the two with each other. A claim can extend another without offering evidence for it, and can support another without building on it.
- "Extends" is unstable in the other direction: its neighbour is "uses". Schemes that drop it put it into use, basis, or background. That matches Teufel's report that continue-versus-use is one of the two hardest human judgments.
- The relation most schemes use for "what this stands on" is use or basis, and it is the most common non-neutral relation everywhere (15 to 30%). Explicit support is about 1 to 7%, explicit contradiction about 1 to 4%, and extension 1.5 to 6%.

### Gaps
- None of these sources studied relations between **claims** in a personal or team knowledge graph with decisions and questions in it. All frequency data is about citations between papers. The transfer to claim-level edges is an inference.

---

## 8. How well do humans and machines tell "supports" from "builds on" from "mentions"?

### Takeaway
Mentions versus anything else is easy for both (F around 0.86 to 0.97). Supports and builds-on are the weak classes for machines (F from 0.37 to 0.65 in the classic systems) and builds-on versus uses is a named difficulty for humans. No study was found that measures confusion between supports and builds-on specifically, because no modern dataset has both as classes.

### Cited Findings
- Teufel 2006, machine against one annotator, 12 classes, 2,829 citations: overall K = 0.57, accuracy 0.77, macro-F 0.57. Per-class F: Neut 0.86, PMot 0.69, CoCoGM 0.64, PUse 0.63, CoCoXY 0.62, Weak 0.60, PBas 0.58, CoCoR0 0.57, PSim 0.48, **PSup 0.47**, **PModi 0.37**, CoCo- 0.28. Collapsing to four classes raised macro-F to 0.68 (K = 0.59); to three sentiment classes, macro-F 0.71 (K = 0.58). [read] ([Teufel et al. 2006, Figures 4 to 6](https://aclanthology.org/W06-1613.pdf))
- Human agreement on the same scheme: K = 0.72 at 12 classes, with continue-versus-use and similar-versus-use named as the difficult calls. [read] ([Teufel et al. 2006](https://aclanthology.org/W06-1613.pdf))
- Jurgens 2018, six classes: macro-F1 0.530, against 0.410 for the best prior system. Error analysis: "a main challenge is incorporating information external to the citing sentence"; a sentence that reads as Background turns out to be Uses once the preceding sentence is seen. [read] ([Jurgens et al. 2018, section 3.3](https://aclanthology.org/Q18-1028.pdf))
- Cohan 2019: macro-F1 67.9 on the six-class ACL-ARC data and 84.0 on three-class SciCite. On ACL-ARC the Extension class had 5 test instances and Future 5, Motivation 7, so per-class scores for them (Extension F1 between 44 and 75 across models) rest on almost nothing. Reported error pattern: false positives into Background, and "the model failing to properly differentiate the USE category with BACKGROUND". [read] ([Cohan et al. 2019, Tables 3 to 7](https://aclanthology.org/N19-1361.pdf))
- scite, if the snippet figures hold: supporting F 0.648 (recall 0.576), contrasting F 0.590 (recall 0.451), mentioning F 0.973. [snippet, unverified] ([MIT Press PDF, not opened](https://direct.mit.edu/qss/article-pdf/2/3/882/1970740/qss_a_00146.pdf))
- Humans using the same three words with different definitions: scite 2 supporting and 96 mentioning, human coders 42 supporting, 39 mentioning, 17 contrasting, on the same 98 citations. [extract] ([Bakker et al. 2023](https://journals.indianapolis.iu.edu/index.php/hypothesis/article/view/26528))
- Jochim and Schütze (2012), on the Moravcsik and Murugesan facets: the most difficult facet for automatic classification was confirmative versus negational, and the easiest conceptual versus operational. [read] ([Kunnath et al. 2021, section 4.3](https://www.osti.gov/pages/servlets/purl/1831680))
- CiTO per-property human agreement: agreesWith k = 0.54 and usesMethodIn k = 0.54 were among the few to reach moderate agreement; no figure was reported for `extends` or `supports` among the moderate ones. [extract, slides] ([slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610))
- Large language models: a 2025 study of open LLMs on SciCite and ACL-ARC is reported, secondhand, at 63.7% macro-F1 on ACL-ARC and 78.3% on SciCite in context, rising to 68.5% and 86.8% with fine-tuning. **[snippet, unverified, figures secondhand]** ([Koloveas and Chatzopoulos 2025](https://arxiv.org/html/2502.14561v3))

### Inferences
- The gap between three-class and six-class performance (84 against 68 for the same model; apparently about the same for LLMs) is the cost of the fine functional distinctions, and Extension is one of the classes that cost is paid on.
- Both humans and machines fail in the same direction: uncertain cases fall into the neutral class. A scheme should expect "mentions" to absorb under-signalled support and extension, and should treat the neutral edge as "relation not established", not as "no relation".
- Stance (confirm or negate) is harder for machines than function (use or not), per Jochim and Schütze, and scite's low contrasting recall is consistent with that. Function has surface cues ("we use", "following"); stance needs the content of both claims.

### Gaps
- No confusion matrix between support and extension exists in the sources read, because Jurgens, ACT and SciCite have no support class and scite has no extension class. Teufel's data has both (PSup and PBas) but the paper prints no confusion matrix.
- LLM-era per-class results were not opened.

---

## 9. Mapping the eight proposed verbs to this research

### Takeaway
Supports and contradicts have clear, convergent counterparts. Because has a clear counterpart that the literature usually splits in two (evidential basis, material use). Supersedes has a counterpart in the versioning layer, not the discourse layer. Resolves and responds_to have thin but real counterparts. Evolved_from is where the literature's "extends" lives, with a boundary problem. Passed_over has nothing in this literature. The evidence does not favour adding a separate "builds on / extends" verb on top of supports and because.

### Cited Findings

| Proposed verb | Verdict | What this research has |
|---|---|---|
| **passed_over** (an alternative a decision rejected) | Nothing | No citation or scientific-discourse vocabulary read here records a rejected option. Nearest neighbours are symmetric or evaluative, not decisional: SWAN `alternativeTo` [snippet], Moravcsik and Murugesan's "juxtapositional" (own work is an alternative to the cited work) [read, [Teufel 2006](https://aclanthology.org/W06-1613.pdf)], Teufel's CoCo- (own work stated superior, 1.0%) [read]. This verb comes from design-rationale traditions, which were outside this brief. |
| **because** (what a claim stands on) | Clear counterpart, usually split further | Micropublications `supports` read as supportedBy, transitive, forming a graph rooted at the claim [extract, [Clark 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/)]. Spiegel-Rösing category 8, "cited source substantiates a statement or assumption": 80% of 2,309 citations [read, [Kunnath 2021](https://www.osti.gov/pages/servlets/purl/1831680)]. CiTO `citesAsAuthority` (226 of 603 Wikidata annotations), `usesMethodIn` (102), `usesDataFrom`, `citesAsEvidence`, `obtainsSupportFrom` [extract, [Willighagen 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9897605/)]. Teufel PUse 15.8% and PBas 1.5%; Jurgens Uses 18.5%; SciCite Method 29% [read]. The split the literature makes: evidential grounds (authority, evidence) versus material use (method, data). This is the most-used non-neutral relation in every dataset. |
| **resolves** (settles a question) | Partial counterpart | ClaiMaker's Problem-related class: `solves`, distinct from `addresses` [read, [Mancini and Buckingham Shum 2006](https://research-archive.stem.open.ac.uk/stemra-data/uploads/sites/90/2025/02/kmi-06-14.pdf)]. CiTO `citesAsPotentialSolution`, the property with the highest human agreement in the CiTO experiment (k = 0.66 and 0.71) [extract, [slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610)]. Discourse Graphs has Question nodes but only `informs` pointing at them; nothing settles a question there [extract, [Chan 2024](https://arxiv.org/html/2407.20666v2)]. |
| **responds_to** (a reply or offered option that settles nothing) | Partial counterpart, rare in use | ClaiMaker `addresses` (as against `solves`) [read]. Discourse Graphs `informs` (evidence bears on a question without settling it) [extract]. CiTO `repliesTo`: used by 1 of 15 pilot articles (a letter response) and by no annotator in the 41-property experiment [extract, [Willighagen 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9897605/), [slides](https://www.slideshare.net/slideshow/evaluating-citation-functions-in-cito-cognitive-issues/35297610)]. ClaiMaker's addresses and solves pair is direct precedent for keeping responds_to and resolves as two verbs. |
| **supersedes** (replaces an earlier claim) | Clear counterpart, in a different layer | Nanopublications: new version supersedes old; retraction is separate and author-signed [snippet for `npx:supersedes` and `npx:retracts`; extract for immutability and versioning, [Kuhn 2018](https://ar5iv.labs.arxiv.org/html/1809.06532)]. CiTO `updates`, `corrects`, `retracts`: `updates` and `retracts` were used by none of the 15 pilot articles [extract, [Willighagen 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9897605/)]. No citation-function scheme has a supersedes class. The literature treats it as record-keeping about which version stands, not as an argumentative move. |
| **evolved_from** (a later form of the same idea) | Counterpart exists, but broader and with a soft edge | This is the literature's "extends / basis / continuation": CiTO `extends` (5 of 15 pilot articles); Teufel PBas 1.5% and PModi 1.6%; Jurgens Extension 3.7%; Pride and Knoth Extension 6.22% when authors label their own; Moravcsik and Murugesan "evolutionary"; ClaiMaker `improves-on` [read or extract as cited in section 7]. The literature's relation covers building on **anyone's** work, not only a later form of the same idea, and its boundary with "uses" is the one Teufel flags as hard for humans. |
| **supports** (another claim backs this one) | Clear counterpart | scite supporting; micropublications `supports`; Discourse Graphs `supports`; ClaiMaker proves, is-evidence-for, agrees-with, is-consistent-with; CiTO `supports`, `confirms`, `agreesWith`; Spiegel-Rösing category 11; Teufel PSup 1.1% [read or extract as cited above]. Rare when defined strictly: 6.5% in scite's estimate [snippet], 1.1% in Teufel, 3.6% "corroboration" in Li et al. 2013 [read, Kunnath Table 5]. |
| **contradicts** (cannot both hold) | Clear counterpart, but the literature's version is weaker | scite contrasting (estimated 0.8% of statements [snippet]; "over 6.4 million" in absolute terms [read]); micropublications `challenges`, split into direct and indirect (undercut) [extract]; Discourse Graphs `opposes`; ClaiMaker refutes, is-evidence-against, disagrees-with, is-inconsistent-with; CiTO `disagreesWith`, `refutes`, `disputes` (disagreesWith used by none of the 15 pilot articles). Almost every source uses a weaker word (challenges, opposes, contrasts) than strict logical incompatibility. Only ClaiMaker lists both "refutes" and "is-inconsistent-with". |

### Inferences

**On a separate "builds on / extends" verb in addition to supports and because: the evidence does not favour it.**

- Builds-on is real and is not support. Every scheme that has both keeps them apart, and Moravcsik and Murugesan put them on independent axes. So it must not be folded into `supports`.
- But its unstable boundary is with use and basis, which is `because`. Teufel names continue-versus-use as a hard human call; Valenzuela and Hernández-Alvarez merge extending with using; SciCite dissolved it into background as too rare to matter; third-party annotators find it 1.5 to 3.7% of the time. A ninth verb would sit exactly on the least reliable boundary in the literature.
- The proposed set already has two verbs on that side of the line: `because` (stands on) and `evolved_from` (later form of). The literature's "extends" divides between them: building on someone else's claim is standing on it (`because`); a reworked version of one's own earlier idea is `evolved_from`. The research supports covering builds-on with those two and writing down which one takes which case, and does not support a third verb between them.
- The one caution in the other direction: when authors label their own links, extension roughly doubles (6.22% against 3.7%). The relation is more common in intent than in text. If the graph's edges are authored by the person who holds the intent, the reliability objection is weaker than the citation literature suggests. That is a reason to make `evolved_from`'s definition explicit about whether it covers other people's ideas, not a reason for a ninth verb.

**Other points the mapping raises**

- `because` and `supports` are one relation in micropublications, read in two directions. The literature that does separate them (Spiegel-Rösing's category 8 against 11; scite's rule that only new evidence counts as supporting) separates them by **who brings the evidence and when**: grounds the claim was made on, against independent backing that arrived separately. scite and Bakker et al. used the word "supporting" for those two different things and disagreed on 40 of 42 cases. If both verbs are kept, that test should be the stated difference.
- `contradicts` as "cannot both hold" is stricter than anything in common use here. The literature's working relation is "presents evidence against" or "challenges", and micropublications' useful subdivision is by target (the claim, or its support). A strict reading will leave the common weaker case with no verb.
- `supersedes` is well precedented as distinct from `contradicts`, and the nanopublication precedent adds a constraint worth noting: superseding is something the author of the earlier record does; anyone else can only dispute.
- The frequency data predicts how the eight will be used: `because` heavily, `supports` and `contradicts` rarely, `evolved_from` rarely, and a large volume of links that fit none of them. Every scheme that worked had an honest neutral bucket (mentioning, informs, background, Neut) holding half to nine tenths of all links. The proposed eight have no neutral verb; `responds_to` is the nearest and is narrower.

### Gaps
- `passed_over`, `resolves` and `responds_to` are decision and question verbs. Their proper prior art is IBIS, QOC and design rationale, which this brief did not cover. The thin findings above should not be read as "no prior art exists".
- PROV's `wasDerivedFrom` and `wasRevisionOf`, the obvious prior art for `evolved_from` and `supersedes`, were not researched here.
- All frequencies are for citations between papers. Nothing read here measures edge use in a graph of one person's or one team's claims, questions and decisions.
