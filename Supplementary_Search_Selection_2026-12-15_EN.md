# Supplementary Material: Search and Selection

**CNNs versus Audio Transformers for the Classification and Detection of Biophony in Passive Acoustic Monitoring in the Amazon and Neotropical Ecosystems: A Systematic Review with Structured Narrative Synthesis and Descriptive Forest Plots without Pooling** (manuscript v13, 18 December 2026)

Protocol registered on the Open Science Framework (OSF), DOI 10.17605/OSF.IO/FC52A (11 December 2026). This supplement reports the search and selection process as executed on 13 December 2026, with the citation chasing decision and the post-extraction adjudications closed on 15 December 2026. It was prepared on 15 December 2026 from the primary project records listed in Section 10. Items that could not be verified in those records are marked NR (not reported), and no count was reconstructed by estimation. Package version 1.1 (18 December 2026) aligns the title above with manuscript v13, completes the sensitivity list in Section 9, and replaces internal record file names in Section 10 with generic record descriptions; no count, date of execution or conclusion was changed.

## 1. Scope, levels, and eligibility in brief

The review compares systems based on convolutional neural networks (CNNs) with systems based on audio Transformers. Pretraining and adaptation regime are treated as moderators and sources of asymmetry between arms. The estimand is therefore a difference between systems under the conditions evaluated in each study, not a pure isolated architecture effect.

Records were organised in three levels. Level 1 covers Amazonian and Neotropical field passive acoustic monitoring (PAM). Level 2 covers global PAM and wildlife bioacoustics outside the Level 1 geography. Level 3 covers public benchmarks, curated datasets, competitions run as standardised benchmarks, and foundation model evaluations. The quantitative contrast required a direct head-to-head comparison of the two families on the same dataset and the same test split, with an eligible paired metric reported by architecture: macro-F1, or mean average precision (mAP), including class-mean average precision (cmAP) in the mAP family. Accuracy was never converted to F1. Preprints were eligible. The temporal cut-off was 2021 onwards, and the languages were English and Portuguese. Metrics were not included in the search strings, because that would have restricted retrieval unduly; they were verified during screening and full-text assessment.

Exclusion at full text applied to studies with only one architecture, reviews or opinion pieces without original data, studies without a metric by architecture, work outside bioacoustics, and, for the quantitative strata, studies whose comparator values were imported from earlier publications without re-execution in the article itself (Section 8).

## 2. Exact search strings

Strings were prepared on 11 December 2026 and executed without alteration of terms or criteria. Four concept blocks were combined.

| Block | Content |
|---|---|
| A. CNNs | "convolutional neural network" OR CNN OR ResNet OR EfficientNet OR ConvNeXt OR BirdNET OR Perch |
| B. Transformers | transformer OR "audio spectrogram transformer" OR AST OR "vision transformer" OR BEATs OR AVES OR BirdMAE OR HuBERT OR wav2vec |
| C. Bioacoustics and PAM | bioacoustics OR "passive acoustic monitoring" OR soundscape OR "bird sound" OR birdsong |
| D. Geography (Level 1) | Amazon OR neotropical OR Neotropics OR "South America" OR Brazil OR Brasil OR Colombia OR Peru OR "Latin America" |

### 2.1 String S1 (Level 1, strict geographic scope)

```
("convolutional neural network" OR CNN OR ResNet OR EfficientNet OR ConvNeXt OR BirdNET OR Perch)
AND
(transformer OR "audio spectrogram transformer" OR AST OR "vision transformer" OR BEATs OR AVES OR BirdMAE OR HuBERT OR wav2vec)
AND
(bioacoustics OR "passive acoustic monitoring" OR soundscape OR "bird sound" OR birdsong)
AND
(Amazon OR neotropical OR Neotropics OR "South America" OR Brazil OR Brasil OR Colombia OR Peru OR "Latin America")
```

### 2.2 String S1-PT (Portuguese variant for SciELO, LILACS/BVS, and Google Scholar)

```
("rede neural convolucional" OR CNN OR BirdNET)
AND
(transformer OR "transformador de áudio")
AND
(bioacústica OR "monitoramento acústico passivo" OR "paisagem acústica")
AND
(Amazônia OR neotropical OR Brasil)
```

### 2.3 String S2 (Level 2, global PAM, no geography block)

```
("convolutional neural network" OR CNN OR ResNet OR EfficientNet OR ConvNeXt OR BirdNET OR Perch)
AND
(transformer OR "audio spectrogram transformer" OR AST OR "vision transformer" OR BEATs OR AVES OR BirdMAE OR HuBERT OR wav2vec)
AND
(bioacoustics OR "passive acoustic monitoring" OR soundscape OR "bird sound" OR birdsong)
```

### 2.4 String S3 (Level 3, BEANS and BirdSet benchmarks) and targeted forms

The original S3 was:

```
(BEANS OR BirdSet)
AND
(transformer OR "audio spectrogram transformer" OR AST OR BEATs OR AVES OR BirdMAE)
AND
(CNN OR "convolutional neural network" OR ResNet OR EfficientNet OR ConvNeXt OR Perch OR BirdNET)
```

S3 in this form performed poorly in OpenAlex, because "BEANS" also matches the common noun (coffee, beans, and related topics), returning 4,576 hits in the 11 December 2026 pilot, almost entirely noise. It was therefore replaced, before the definitive searches, by two targeted forms, which were the forms actually executed:

| Targeted form | Literal query |
|---|---|
| S3a | `BirdSet` |
| S3b | `BEANS benchmark bioacoustics` |

Both targeted forms retrieved the seed studies (BirdSet, BEANS, AVES, the foundation models comparative review, BIRB, and NatureLM-audio) in the pilot. One adaptation was source specific: OpenAlex rejects the wildcard character `*` with HTTP 400, so OpenAlex queries used the terms without `*`. The wildcard remains valid in Google Scholar and Semantic Scholar, but no wildcard was needed in the strings above.

## 3. Sources, dates, strategies, filters, and counts

All definitive searches were executed on 13 December 2026. Executing them implemented the registered protocol and was not an amendment. Pilot counts from 11 December 2026 (OpenAlex S1 1,019; S2 3,634; BirdSet 105; BEANS 129) are not the definitive searches and do not define k. They are reported here only to distinguish them from the definitive counts.

### 3.1 Counts by source

| Source and interface | Date | String | Filter | Records returned | Records exported to the screening pool |
|---|---|---|---|---|---|
| Semantic Scholar, web interface | 13 Dec 2026 | S1 literal | No year filter applied (the Date Range control opened empty) | 4 | Not exported in bulk; first titles only, via the initial pool v1 |
| Semantic Scholar, web interface | 13 Dec 2026 | S2 literal | No year filter applied (Date Range empty) | 3 | Not exported in bulk; first titles only, via pool v1 |
| Semantic Scholar, web interface | 13 Dec 2026 | S3a `BirdSet` | None, and preset "Last 5 years" (URL years 2024 to 2026) | 13 without filter; 13 with preset | Not exported in bulk |
| Semantic Scholar, web interface | 13 Dec 2026 | S3b `BEANS benchmark bioacoustics` | None, then 2021 to 2026 | 481 without filter; 264 with the 2021 to 2026 filter | Not exported in bulk |
| Google Scholar, web interface | 13 Dec 2026 | S1 literal | Since 2021 (`as_ylo=2021`) | Approximately 1,060 | No bulk export available; included records registered manually via pool v1 |
| Google Scholar, web interface | 13 Dec 2026 | S1 literal + `site:arxiv.org` | Since 2021 (`as_ylo=2021`) | Approximately 1,060 | No bulk export |
| Google Scholar, web interface | 13 Dec 2026 | S1 literal + `site:biorxiv.org` | Since 2021 (`as_ylo=2021`) | Approximately 1,060 | No bulk export |
| SciELO, web interface | 13 Dec 2026 | S1-PT literal | None (0 without filter, hence 0 with a 2021 onwards filter) | 0 | 0 |
| LILACS/BVS, web interface | 13 Dec 2026 | S1-PT literal | None (0 without filter, hence 0 with a 2021 onwards filter) | 0 in LILACS Plus and in the complete collection | 0 |
| OpenAlex, API `search=` | 13 Dec 2026 | S1 | From 2021 (`from_publication_date:2021-01-01`) | 1,038 | 1,038 |
| OpenAlex, API `search=` | 13 Dec 2026 | S2 | From 2021 | 3,695 | 3,695 |
| OpenAlex, API `search=` | 13 Dec 2026 | S3a `BirdSet` | From 2021 | 106 | 106 |
| OpenAlex, API `search=` | 13 Dec 2026 | S3b `BEANS benchmark bioacoustics` | From 2021 | 128 | 128 |

Exact clock times for the web interface searches are not recorded. No OpenAlex document-type filter was applied in the definitive export: the exported records include articles, conference papers, preprints, dissertations, reviews, books and other types, as recorded in the export files. The only filter applied was the 2021-onwards restriction (`from_publication_date:2021-01-01`).

### 3.2 Strategy notes by source

**OpenAlex** was the main exportable source and supplied the screening pool. Its `search=` parameter ranks by relevance and is not a strict Boolean search. The counts above are therefore the raw pool, not k, and screening proceeded through the relevance ordered pool as described in Section 5. All returned records were exported (1,038 + 3,695 + 106 + 128 = 4,967 records before deduplication).

**Semantic Scholar** was searched through the normal web interface. The literal Boolean strings S1 and S2 returned only 4 and 3 results, which shows that the web interface interprets the Boolean syntax very restrictively; these counts are not comparable with the OpenAlex relevance counts and should not be read as evidence that only 4 and 3 relevant records exist. The targeted forms behaved more usefully (BirdSet 13; BEANS benchmark bioacoustics 264 with the 2021 to 2026 filter). Complete result lists were not exported in bulk from Semantic Scholar. Semantic Scholar was also used for citation chasing (snowballing) from five seed studies on 13 December 2026: BirdSet (70 citations, 92 references), AVES (111 citations, 38 references), Foundation Models for Bioacoustics (19 citations, 85 references), AVEX, What Matters for Bioacoustic Encoding (16 citations, 73 references), and BioMamba, State Space Models for Bioacoustics (1 citation, 33 references). Candidate records noted during snowballing entered the initial pool v1 where identified; snowballing counts are not added to the database search counts.

**Google Scholar** returned approximately 1,060 results for S1 since 2021. The count is approximate because Scholar reports rounded totals and displays at most about 1,000 results. The `site:` operator did not visibly restrict the results: S1 with `site:arxiv.org` and S1 with `site:biorxiv.org` each also returned approximately 1,060 results, including records from other domains. Preprint coverage therefore rests on the main pool and on the other sources, not on the `site:` variants. No bulk export is available from Google Scholar, so the approximately 1,060 Scholar records could not be merged record by record into the screening pool; only records identified manually entered pool v1. This limits the search.

**SciELO and LILACS/BVS** returned 0 documents for the literal S1-PT string. Because the result was 0 without a year filter, it is also 0 with a 2021 onwards filter. No Portuguese language record entered the pool through these two sources.

**Preprints and other routes.** arXiv, bioRxiv, EcoEvoRxiv, institutional repositories, and conference working notes entered through the pool, snowballing, and the full-text retrieval stage. There was no broad institutional access to subscription databases; absence or limitation of access was recorded rather than circumvented. Only lawful open access copies were retrieved.

### 3.3 Non-definitive API attempts, rate limits, and API keys

Earlier automated attempts did not produce definitive searches and contribute no counts. On 10 and 11 December 2026 the OpenAlex and Semantic Scholar APIs returned HTTP 429 (rate limit) from the project machine. On 13 December 2026, between 10:21 and 10:26 (America/Sao_Paulo, UTC-03:00), the Semantic Scholar Graph API (`graph/v1/paper/search`, no key, `year=2021-`, fields title, abstract, year, venue, externalIds, publicationTypes, and authors) returned HTTP 429 for S1, S2, S3a, and S3b, each after one repetition following a 60 second pause; 0 records were exported and no further requests were made to that provider in that round. Direct HTTP requests and text fetches to `search.scielo.org` and `pesquisa.bvsalud.org` returned HTTP 403 in four attempts at about 10:24 on 13 December 2026. The definitive SciELO, LILACS/BVS, Semantic Scholar, and Google Scholar searches were then run in the reviewer's own browser, where they opened without 429, 403, or captcha barriers, apart from one interactive captcha in an earlier Google Scholar access test on 13 December 2026, resolved manually by the reviewer, and a brief automatic verification in LILACS/BVS that cleared on its own. Access tests are not definitive searches and are not counted as such, except that the SciELO and LILACS/BVS zero results obtained in the browser are the definitive zero counts reported above.

An API key was not required for any definitive count. A free Semantic Scholar API key was requested on 13 December 2026 but had not arrived when the searches were completed through the web interface, and it proved dispensable for the definitive searches. The 11 December 2026 OpenAlex pilot was run with an API key; whether an API key was used for the definitive OpenAlex export is not recorded; a key was not required for any definitive count and does not alter the query definition. During full-text retrieval, OpenAlex and Semantic Scholar again returned HTTP 429 in some title searches, and Zenodo returned HTTP 403 and CORE returned HTTP 429/500 in the Wave 2 retrieval round; those services were paused without aggressive retries, and retrieval continued through other lawful open access routes and manually supplied copies.

## 4. Deduplication and the screening pool

An initial pool (v1) of 40 mentions identified on 13 December 2026 yielded 34 unique records after deduplication by normalised title. The exportable pool (v2) was built from the four OpenAlex exports. Merging v1 into v2, 13 v1 records matched OpenAlex records and 21 entered only from v1. Deduplication was by DOI and normalised title. The final screening pool contained **3,748 unique records**, of which 3,559 had a title and abstract and **189 had no abstract** and were screened on title and available metadata. The pool file carried title, abstract, DOI, year, and source for each record.

## 5. Title and abstract screening with active learning (ASReview)

### 5.1 Model and configuration

Screening order was prioritised with components of ASReview 3.1, run through its Python API in a dedicated virtual environment (scikit-learn 1.10.0), not in ASReview LAB. The configuration was ELAS u4 throughout: TF-IDF over title and abstract (`ngram_range=(1,2)`, `sublinear_tf=True`, `min_df=1`, `max_df=0.95`) fitted on the whole pool; a support vector machine classifier (`loss="squared_hinge"`, `C=0.11`); and balanced class weighting (`Balanced(ratio=9.8)`) applied as sample weights in training. The ranking score was the classifier decision function. After each labelled batch, the model was retrained on all labels so far and the pool was re-ranked, producing successive ordered pool files (v1 to v48), each containing all 3,748 records with rank, score, and label flags. The model only ordered the pool. No record was excluded because of its position in the ranking, and no final inclusion decision was taken at this stage. The reviewer made every relevant or irrelevant judgement. Record ordering was by ASReview 3.1 alone: it ranked records for title and abstract screening and the author made every relevance and eligibility decision. The generative AI tools named in the AI-use declaration in manuscript v13 provided checking support only and did not order or label records or decide inclusion or exclusion; no automation tool decided inclusion or exclusion.

### 5.2 Seed records

Screening started from 10 seed records labelled by the reviewer on 13 December 2026, five relevant and five irrelevant, each located uniquely in the pool by title.

| Seed | Title (short form) | Label |
|---|---|---|
| 1 | Can Tokens Compete? Token Representations against Supervised CNN Backbones for BirdCLEF+ 2026 | Relevant |
| 2 | Hearing Smarter: A Scoping Review of Artificial Intelligence Implementation in Hearing Devices | Irrelevant |
| 3 | Acoustic Identification of Aedes aegypti (pool title ends in "Techniques") | Relevant |
| 4 | Digital Twins in Future Smart Cities: From Mirroring to Immersion | Irrelevant |
| 5 | Can Masked Autoencoders Also Listen to Birds? | Relevant |
| 6 | Energy Rhetoric in Odum's "Silver Springs Study" | Irrelevant |
| 7 | BirdSet: A Large-Scale Dataset for Audio Classification in Avian Bioacoustics | Relevant |
| 8 | Last Year at Betty and Bob's | Irrelevant |
| 9 | NatureLM-audio: an Audio-Language Foundation Model for Bioacoustics | Relevant |
| 10 | Model Merging: Foundations and Algorithms | Irrelevant |

"Relevant" at this stage meant relevant for stratification and possible full-text assessment. It was deliberately broader than final eligibility: for example, a comparative review labelled relevant in an early batch was retained for narrative context and snowballing, on the explicit understanding that a review without original data does not enter the quantitative strata.

### 5.3 Labelling batches, stopping rule, and tail audit

Labelling proceeded in 48 batches on 13 December 2026, with batch size increasing at the reviewer's request (batches of 10, then 20, 30, 50, 100, and finally 150). In total, **2,220 of 3,748 records (59.2%) were labelled** in the active batches: **699 relevant and 1,521 irrelevant**. The density of relevant records fell from about 90% in the first batches to 2 of 150 (1.3%) in batch 47 and 4 of 150 (2.7%) in batch 48. The reviewer stopped active screening after batch 48.

The formal stopping rule, approved by the reviewer on 13 December 2026, was: stop after screening 59.2% of the corpus (2,220 of 3,748), when the density of relevant records had fallen below 3% in two consecutive blocks of 150 records (batch 47, 1.3%; batch 48, 2.7%). As a safeguard, before any formal exclusion of the unlabelled tail, a simple random sample of **153 records (10% of the 1,528 unlabelled records)** was drawn without replacement for audit. The draw is reproducible: Python 3.12.3, `random.Random(20261213).sample(unlabeled_in_v48_rank_order, 153)`, with the unlabelled records kept in v48 rank order as the sampling frame and fixed seed **20261213**. Sampled records were presented to the reviewer in draw order, not ordered by score.

The resumption criterion, fixed during execution on 13 December 2026 after protocol registration and before the tail audit was examined, was to resume active screening if the audit found 5 or more relevant records (about 3.3%) or any direct Level 1 (Amazonian or Neotropical) head-to-head candidate. The audit found **2 relevant records in 153 (1.3%)**, draw items 28 and 127, and 151 irrelevant records. Item 28 is a 2026 Polish language study of bird species classification with LSTM and attention. Item 127 is WeevilFusionNet (2026), on early weevil detection. Neither is, by title, a direct Level 1 CNN versus Transformer head-to-head candidate. The resumption criterion was therefore **not met**, active screening was not resumed, and the remaining **1,375 unlabelled tail records were formally excluded by saturation** under the documented stopping rule. This is exclusion by a documented stopping rule, not exclusion by rank position alone. The 2 relevant audit records joined the relevant set, and audit labels were appended to the label file without generating a new active ranking.

Final title and abstract stage totals: pool 3,748; labelled 2,373 (2,220 in active batches plus 153 in the audit); relevant 701 (699 plus 2 from the audit); labelled irrelevant 1,672; excluded by saturation without labelling 1,375. In PRISMA flow terms, 3,047 records were excluded at title and abstract screening (1,672 labelled irrelevant plus 1,375 excluded by saturation), leaving 701 relevant records. A further 6 records were then removed in post-screening cleaning (2 duplicates and 4 earlier versions, Section 6), leaving 695 active records.

The audit result must be reported with its uncertainty. The point estimate for potentially relevant records among the 1,375 unscreened tail records is about 18 (2/153 × 1,375), with a 95% Wilson interval of approximately **5 to 64** records. This estimate assumes a representative random sample and a consistent broad relevance criterion. These would be potentially relevant screening records, not necessarily eligible head-to-head studies. The tail should not be described as definitively irrelevant on the basis of the resumption threshold alone. The low conversion of the prioritised full-text waves into eligible head-to-head studies is contextual information only, because prioritisation was not random, and it does not demonstrate that the impact on k is small.

## 6. Stratification of the 701 relevant records

The 701 relevant records were pre-classified automatically by rules over title and abstract, for reviewer confirmation. This was not final inclusion, no record was excluded at pre-classification, and no effect size was extracted. Initial probable levels were: Level 1, 51; Level 2, 484; Level 3, 129; uncertain, 37. Probable head-to-head status under a conservative criterion (both families with a comparison and a metric, or an explicit comparison in the title) was: Level 1, 1 yes and 15 uncertain; Level 2, 15 yes and 142 uncertain; Level 3, 10 yes and 57 uncertain; level uncertain, 0 yes and 3 uncertain. "Uncertain" meant both families were mentioned without confirmation of the same dataset and split in title or abstract. Probable types were: primary study 578, review 51, dataset 33, benchmark 29, method 6, other 4. Sixteen records were flagged as duplicates or versions and retained at that stage.

Reviewer approved boundary decisions were then applied, producing stratification v2 with an audit trail (original level, working set status, full-text wave, decision, reason, and date). All 701 records remain in the file; 6 left the working set with a recorded removal status and reason, leaving **695 active records**.

**Competition boundary (BirdCLEF to Level 3).** Studies based on the BirdCLEF or BirdCLEF+ competitions (Kaggle platform, runtime and CPU restrictions, ensembles optimised for a leaderboard metric, and organiser standardised preprocessing) behave methodologically as standardised benchmarks (Level 3), even when the data are Neotropical. They are not autonomous field PAM deployments (Level 1). Assigning them to Level 3 avoids inflating Level 1 with the same test base and importing competition bias into the ecological synthesis. Field studies of Neotropical natural soundscapes outside a competition remain in Level 1. Ten records moved from Level 1 to Level 3 on this rule: pool indices 40, 43, 51, 62, 91, 95, 125, 152, 201, and 1630. Most are BirdCLEF+ 2026 (Pantanal data; in some records the competition is visible only in the abstract); index 95 is BirdCLEF+ 2025 (Middle Magdalena, Colombia); index 125 is a probable BirdCLEF+ 2026 record identified by the task signature (234 target classes in the Pantanal), flagged for confirmation at full text. Index 47 (BirdNET and Xeno-Canto in the Pantanal, no BirdCLEF or Kaggle) was kept in Level 1.

**Curated dataset boundary (Level 3).** A curated benchmark dataset defines Level 3 even when the taxa or recordings are regional. This rule was applied again at the final Wave 2 and Wave 3 decision (Section 7), when three Wave 3 studies on curated datasets (SSW60, ChiroSetEurope, and WMMSD/MobySound; pool indices 1572, 1099, and 1659) were reclassified from Level 2 to the Level 3 macro-F1 stratum, consistent with the Watkins marine mammal study (index 1504) already in Level 3.

**Field PAM boundary (Level 2).** Autonomous field PAM and wildlife studies outside the Level 1 geography and outside a competition or curated benchmark remain in Level 2. In stratification v2, index 177 (Northern Gulf of Mexico) was reclassified from Level 1 to Level 2, and three uncertain records were allocated to Level 2: index 1540 (the LSTM and attention bird study from the tail audit), index 1764 (Pelobates fuscus), and index 34 (hierarchical CNN for birds). Indices 1104 and 16 were kept in Level 1 with flags for full-text checking (fauna and ecoacoustics versus pure urban noise; general method versus Neotropical base, respectively).

**Duplicates and versions.** Two true duplicates were removed from the working set: index 3730 (keeping index 13, White-lored Spinetail) and index 3732 (keeping index 7, DeepForestSound). Four earlier versions were consolidated under the most recent or most complete version rule: index 3744 (keeping 1150, animal2vec), index 3745 (keeping 111, MetaPerch), index 3747 (keeping 1120, SongMAE), and index 3733 (keeping 228, BirdSet). Index 70 (BioDCASE 2026 Task 4, BirdSet) was kept as a distinct record, not a duplicate. False duplicate flags were cleared for indices 1587, 1906, and 2252 without removal. In total, 701 − 2 duplicates − 4 earlier versions = 695 active records.

Active records by probable level in v2 were: Level 1, 39 (head-to-head probable: 1 yes, 11 uncertain, 27 no); Level 2, 487 (15 yes, 142 uncertain, 330 no); Level 3, 135 (10 yes, 60 uncertain, 65 no); level uncertain, 34 (0 yes, 3 uncertain, 31 no). Known stratification uncertainties were recorded: geography mentioned only in an abstract may be incidental; Portuguese language titles were treated as probable Brazil, to be confirmed; and level and head-to-head eligibility were only closed at full text.

## 7. Full-text waves and eligibility outcomes

Full texts were sought in three prioritised waves, selected by level and by probability of a direct comparison. The waves are a prioritised subset of the 695 active records, not the whole active set. Only lawful open access copies were retrieved, supplemented by copies supplied manually by the reviewer and checked by title, authors, and DOI on the first page. Related but distinct papers supplied manually were not substituted for missing records.

| Wave | Selection rule | Sought | Retrieved and assessed | Not retrieved |
|---|---|---|---|---|
| Wave 1 | All 39 Level 1 records | 39 | 38 | 1 (index 53, doctoral thesis without DOI, no open copy located) |
| Wave 2 | Level 3 head-to-head probable: 10 yes + 60 uncertain | 70 | 68 | 2 (indices 1142 and 78, no DOI, no open copy located) |
| Wave 3 | Level 2 head-to-head probable: 15 yes | 15 | 15 | 0 |
| **Total** | Prioritised waves | **124** | **121** | **3** |

Of the 121 retrieved and assessed reports, **53 were excluded at full text and 68 were included** in the synthesis as conducted. The remaining **571 active records** (695 − 124) were not selected for full-text assessment in the prioritised waves and were not classified as ineligible at full text. They must appear in the flow table and diagram as not selected and not assessed; they do not disappear and they are not full-text exclusions. The narrative synthesis is therefore restricted to the prioritised and assessed subset and is not an exhaustive map of all identified literature. Regional scarcity conclusions refer to evidence found and assessed by the process described here, not to proof of absence in the whole literature.

Included studies by level: Level 1, 23 (1 strict head-to-head study, Ferreira et al. 2025, pool index 1, plus 22 narrative studies, one of which is a paired case without an eligible metric); Level 2, 7 narrative studies, k = 0 for any Level 2 quantitative stratum; Level 3, 38 (13 direct contrast studies after the adjudications in Section 8, plus 25 narrative studies). Total included, 68. With Ferreira et al. (2025) in Level 1, there are 14 paired studies overall.

### 7.1 Wave 1 outcomes and exclusion reasons (n = 39)

Wave 1 final disposition was approved after index by index verification against the eligibility table. Two harmonisation adjustments were made to the preliminary verdicts: index 69 joined index 65 in exclusion for classifying vegetation physiognomy or habitat rather than taxon, and index 39 joined indices 67 and 114 in exclusion as dataset or infrastructure without classifier evaluation.

| Disposition | n | Pool indices |
|---|---|---|
| Level 1 strict head-to-head, structured narrative without pooling (k = 1) | 1 | 1 |
| Level 1 narrative, paired case without eligible metric | 1 | 21 |
| Level 1 narrative, other empirical studies in scope | 21 | 2, 8, 13, 16, 46, 47, 73, 75, 87, 141, 153, 159, 230, 241, 273, 282, 357, 359, 384, 2296, 3680 |
| Reclassified to Level 2 narrative | 2 | 72, 187 |
| Excluded at full text: outside geographic or wildlife scope | 2 | 250, 671 |
| Excluded at full text: not taxon or species classification | 3 | 65, 69, 1104 |
| Excluded at full text: not acoustic PAM, or no auditable split | 2 | 186, 1369 |
| Excluded at full text: no original experiment or metric | 3 | 30, 108, 124 |
| Excluded at full text: dataset or infrastructure without model evaluation | 3 | 39, 67, 114 |
| Full text not retrieved | 1 | 53 |
| **Total** | **39** | |

The single Level 1 strict head-to-head study (index 1, Ferreira et al. 2025) compared CNNs (EfficientNet V2 Small, PANNs CNN14, PSLA) with Transformers (AST, SSAST, MAE-AST) on the same field dataset and splits for buzz-pollinating bee species recognition in southern Chile, with macro-F1 reported by architecture. Recorded caveats include non-identical augmentation and pretraining regimes between families, a species stratified split without declared grouping by original recording, individual, orchard, or date, and a focal flower visitation task rather than passive soundscape PAM. The paired case without an eligible metric (index 21, Quindío) had a CNN versus Vision Transformer pair but only paired accuracy and precision, with per species F1 for the initial CNN only, no paired macro-F1 or mAP, and no documented split. Mentions of BirdNET, Perch, or AST in introductions and reviews did not count as experimental arms, and hybrid models (for example a CNN plus LSTM plus attention model, or a CNN with self-attention) did not count as a pure CNN versus Transformer pair.

### 7.2 Wave 2 and Wave 3 outcomes and exclusion reasons (n = 85)

The final Wave 2 and Wave 3 decision table (85 records) was approved in full by the reviewer on 13 December 2026, with the boundary decisions recorded in Section 6. Counts below reflect the approved decision as corrected by the post-extraction adjudications of 15 December 2026 (Section 8); the original 13 December decision is preserved in the decision file for audit.

| Wave and disposition | n |
|---|---|
| Wave 2 (Level 3, n = 70): direct contrast, mAP/cmAP stratum, after adjudication | 7 |
| Wave 2: direct contrast, macro-F1 stratum | 3 |
| Wave 2: Level 3 narrative, outside the quantitative strata, after adjudication | 25 |
| Wave 2: excluded at full text | 33 |
| Wave 2: full text not retrieved (indices 1142, 78) | 2 |
| Wave 3 (Level 2 probable, n = 15): reclassified to Level 3 macro-F1 stratum (curated datasets: indices 1572, 1099, 1659) | 3 |
| Wave 3: Level 2 narrative, outside the quantitative strata (including index 1147, adjudicated as narrative) | 5 |
| Wave 3: excluded at full text | 7 |
| Wave 3: full text not retrieved | 0 |
| **Total Waves 2 and 3** | **85** |

Wave 2 and Wave 3 full-text exclusions (40 in total) applied the same eligibility rules: only one architecture or no Transformer arm; CNN versus CNN comparisons; state space models (SSM) without a Transformer arm in the eligible pair; binary F1, accuracy only, balanced accuracy only, macro-AUC only, or AUROC only, without paired macro-F1 or mAP/cmAP; no paired comparison on the same dataset and split; and comparator values taken from the literature without re-execution. Index 1147 was kept as Level 2 narrative outside the quantitative strata because macro aggregation was not declared, the arms were hybrid, and the material was focal Xeno-Canto clips. The strict rule against literature comparators was applied consistently: indices 3689, 1120, 1072, 1150, 111, and 1088 were kept outside the quantitative strata on that ground, before the same rule was applied to indices 1114 and 3690 in Section 8. Accuracy was not converted to F1 in any wave.

Retrieval detail, for reproducibility: Wave 1 retrieved 34 of 39 through open access routes and 4 more from manually supplied copies (indices 1, 69, 159, 230), leaving index 53 not retrieved. Wave 2 retrieved 58 of 70 in the automated and targeted open access rounds, 8 more from manually supplied copies (indices 1358, 19, 1055, 276, 1109, 1596, 1071, 3689), and 2 more in a second manual batch (indices 1321, 1036), leaving indices 1142 and 78 not retrieved. Wave 3 retrieved 12 of 15 through open access routes and 3 more from manually supplied copies (indices 1147, 1116, 1437), completing the wave. Version identity is recorded per study in the extraction and characteristics files, distinguishing the version read from the current published version where one was identified; extracted values come from the version read. Where metric definition or aggregation is not reported by the primary study, this is recorded as NR and equivalence was not assumed.

## 8. Citation chasing (other methods) and post-extraction adjudications

### 8.1 Silva et al. (2025), lateral box

Two Wave 1 review records (indices 30 and 124) were separated as sources for citation chasing. Citation chasing identified one candidate outside the database search pool: Silva, L. D. A. et al. (2025), "Impacts of anthropogenic noise on the house wren's song: An XAI approach to bioacoustic insights", CITREx 2025, DOI 10.1109/CITREx64975.2025.10974931, pointed to in record 124 as the only entirely Brazilian study among 18 mapped. The study was absent from the 695 active records and from the full 3,748 record pool by title, author, and topic. It was therefore handled only in the lateral "other methods" box, never mixed into the database search counts. On 15 December 2026 the reviewer supplied the PDF manually and approved exclusion at full text. Lateral box totals: **1 identified, 1 retrieved and assessed, 1 excluded, 0 included**. Reasons: no Transformer arm and no head-to-head comparator; the task was classification of environment (impacted versus not impacted) within a species, outside the target of biophony classification or detection; and no field PAM (curated complete vocalisations, Bauru, São Paulo). Internal inconsistencies noted during assessment (803 vocalisations described versus a support of 889 in the table; 92.99% accuracy in an indexed snippet versus 98% in the full-text table) were recorded as assessment observations, not as the main exclusion grounds, and did not need resolution for the eligibility decision. Database search counts were unchanged (68 included; Level 1, 23; Level 1 k = 1), the selection waves were not reopened, and selection closed on 15 December 2026.

### 8.2 Adjudications after extraction (15 December 2026)

Extraction of the 15 studies originally eligible for the Level 3 quantitative strata (9 mAP/cmAP and 6 macro-F1) was completed on 15 December 2026. Four adjudications followed. The 13 December 2026 decision history is preserved in the decision file; the corrections below supersede it.

| Pool index | Study (short form) | Adjudication | Rationale and consequence |
|---|---|---|---|
| 1114 | AVES: Animal Vocalization Encoder Based on Self-Supervision | Reclassified from mAP/cmAP direct contrast to Level 3 narrative, outside the quantitative stratum | CNN baselines were imported from the results originally reported in BEANS and were not re-executed in the article. Same strict rule as indices 3689, 1120, 1072, 1150, 111, and 1088. mAP/cmAP eligible k fell from 9 to 8 at this step. |
| 3690 | BioME: A Resource-Efficient Bioacoustic Foundational Model for IoT Applications | Reclassified to Level 3 narrative, outside the quantitative stratum | CNN baselines were identical task by task to those of index 1114 and BEANS, imported and not re-executed. The descriptive difference of +0.1348 is retained as narrative only. mAP/cmAP eligible k fell from 8 to 7. |
| 1190 | NatureLM-audio | Kept in the macro-F1 stratum, with a sensitivity analysis fixed before synthesis | Primary contrast against BirdNET, difference −0.176. The Perch contrast, difference +0.150, reverses the sign and is a sensitivity analysis fixed before synthesis, during extraction and adjudication rather than in the registered protocol. Risk of bias failures were recorded for reproducibility, comparability, and contamination: BEANS-Zero was created in the article for the original evaluation, and baselines are reported without version or threshold. |
| 1336 | State Space Models for Bioacoustics (BioMamba) | Kept in the mAP/cmAP stratum with a BEANS dependence caveat; sensitivity analysis excluding index 1336 was fixed before synthesis | Predefined BEANS splits and fine-tuning are reported, and mAP was recalculated by the conventional formula, with detection values differing from index 1114 (for example AVES hiceas 0.683 versus 0.629), so the values are not a copy. The CNN arm protocol is nevertheless sparsely detailed, and provenance of re-execution or recalculation is inferred. Excluding index 1336 reduces mAP/cmAP eligible k from 7 to 6. |

After adjudication: Level 3 direct contrast studies fell from 14 to 13 (7 mAP/cmAP and 6 macro-F1); Level 3 narrative studies rose from 24 to 25; Level 3 total remained 38; total included remained 68 (Level 1, 23; Level 2, 7). Extraction was completed for the 15 original studies, with 13 direct contrast studies remaining in Level 3.

## 9. Eligible, extractable, variance estimable, and independent clusters; no pooling

Eligible k is not variance-estimable k. The four quantities are reported separately for each Level 3 stratum. One primary contrast per study was extracted, chosen by an objective hierarchy fixed before synthesis and applied without regard to sign or magnitude: same dataset, task, split, and metric; same pretraining condition where available; most similar adaptation regime; same evaluation protocol and experimental configuration; and a documented tie-break rule. Secondary contrasts were recorded for sensitivity or description and do not enter as independent studies.

| Stratum | k eligible | k with extractable effect | k with estimable variance | Independent benchmark or source clusters |
|---|---|---|---|---|
| Level 3 mAP/cmAP | 7 | 7 | 0 | 4 |
| Level 3 macro-F1 | 6 | 6 | 1 (index 1383 only, dispersion across seeds) | 5 (approximate; Watkins and WMMSD material overlaps between indices 1504 and 1659) |

No variance was invented. Where a study reported no defensible dispersion for both arms of the primary contrast, the effect is retained in the narrative synthesis and in the table of effects, without inverse variance weight. In the mAP/cmAP stratum, none of the 7 eligible studies has a defensible standard deviation for both arms of the primary contrast, so k with estimable variance is 0. Equivalence of mAP and cmAP definitions and aggregation was not assumed: definitions, class aggregation, absent classes, and thresholds vary or are NR across studies and must be verified study by study before any future pooling. In the macro-F1 stratum, only index 1383 provides an estimable variance, from dispersion across 20 seeds on a fixed grouped split; dispersion across seeds or runs is not sampling uncertainty over new recordings, sites, individuals, or species. Macro-F1 definition and aggregation (including multilabel handling, absent classes, thresholds, and the unit of averaging) likewise require study level verification.

**There is no pooling in either stratum.** Because k with estimable variance is below 5 in both strata (0 in mAP/cmAP and 1 in macro-F1), both strata close as structured narrative synthesis with descriptive forest plots, without inverse variance pooling and without a combined estimate. The nominal eligible k values (7 and 6) do not promise 7 and 6 effects in a combined estimate, and they do not guarantee enough independent clusters for robust variance estimation or crossed structures; any such analysis would at most be a cautious sensitivity description, and an unweighted cluster sensitivity analysis would require explicit further approval. Sensitivity readings, fixed before synthesis (the study-specific readings were set during extraction and adjudication, not in the registered protocol), are: attentive probing for index 84, substituting Perch for BirdNET in index 1190, and the SSL regime for index 1383 (these three are plotted as open points in Figure 2); excluding index 1336 (BioMamba), which takes the mAP/cmAP eligible k from 7 to 6 with clusters still 4; excluding preprints, read both by version read and by current status; and excluding contrasts at high risk of bias in key domains D1, D4 and D5. These readings change the study-level pattern only; none produces a pooled estimate. Level 1 (k = 1) and Level 2 (k = 0) are likewise narrative only.

## 10. Records, reproducibility, and gaps

This supplement was compiled from the following primary records. They are internal project records and are not deposited in this package; the table describes each record by type and date, without internal file names or paths.

| Record | Deposit status |
|---|---|
| Search strings and pilot results, 11 Dec 2026 | Internal record, not deposited |
| Search, screening, stratification, waves, audit and adjudication log, 13 to 15 Dec 2026 | Internal record, not deposited |
| Project document, updated 15 Dec 2026 | Internal record, not deposited |
| Definitive search attempts, Semantic Scholar API metadata, SciELO/LILACS attempt, OpenAlex export metadata | Internal records, not deposited |
| Seed labels (10 records) | Internal record, not deposited |
| All screening labels, including tail audit | Internal record, not deposited |
| Tail audit sample (153 records, seed 20261213) | Internal record, not deposited |
| Stratification v1 and v2 (701 records) | Internal records, not deposited |
| Wave eligibility tables (Waves 1-3 and manual records) | Internal records, not deposited |
| Final Wave 2 and Wave 3 decision, with 15 Dec 2026 corrections (proposal preserved separately) | Internal records, not deposited |
| Citation chasing record, including Silva et al. (2025) | Internal record, not deposited |
| Full-text retrieval registers (Waves 1-3) | Internal records, not deposited |

Recorded gaps: exact clock times of the web interface searches (not recorded); whether an OpenAlex API key was used in the definitive 13 December 2026 export (not recorded, and immaterial to the query definition; no document-type filter was applied, as shown by the exported record types); complete Semantic Scholar and Google Scholar result lists, which were not exported in bulk and cannot be reconstructed record by record from the records; and mAP/cmAP and macro-F1 definition and aggregation details where the primary studies do not report them (NR). Version identity for the 68 included studies is recorded in the characteristics and references table, with six partial bibliographic gaps explicitly flagged. Screening was performed by a single reviewer, with active learning used only to order the pool; no second independent screener is recorded. These gaps are stated here rather than filled by estimation.

Author confirmations recorded on 15 December 2026: no amendment was submitted to the OSF registration, and no author contact for dispersion or other missing data was made outside the project logs; no author contact was attempted before extraction closed.
