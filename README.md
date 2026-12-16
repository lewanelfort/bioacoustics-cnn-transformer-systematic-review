# Supplementary package: CNNs versus Audio Transformers for the Classification and Detection of Biophony in Passive Acoustic Monitoring in the Amazon and Neotropical Ecosystems: A Systematic Review with Structured Narrative Synthesis and Descriptive Forest Plots without Pooling

Supplementary package (English) for the systematic review of the same title without the "Supplementary package:" prefix, as in the manuscript. Deposit metadata title (OSF/Zenodo) is the heading above.

Protocol registered on the Open Science Framework (OSF), DOI 10.17605/OSF.IO/FC52A (11 December 2026). This English package was aligned on **15 December 2026** from the Portuguese originals of the same date. It is a translation/alignment layer only: **no number, count, `pool_index`, row order or conclusion was changed**.

## Files

| File | Contents |
|---|---|
| `Full_Extraction_Bioacoustics_Review_2026-12-15_EN.xlsx` | Full extraction of the quantitative strata (batches 1–2) + secondary contrasts + decision log + k summary. EN of `Extracao_Completa_Revisao_Bioacustica_2026-12-15.xlsx`. |
| `Risk_of_Bias_14_Contrasts_2026-12-15_EN.xlsx` | Formal risk of bias (7 domains D1–D7) for the 14 paired contrasts. EN of `Risco_Vies_14_Contrastes_2026-12-15.xlsx`. Judgements: Low / Some concerns / High; no summed score. |
| `Characteristics_68_Included_2026-12-15_EN.xlsx` | Descriptive characteristics of the 68 included studies + summary + NR dictionary. EN of `Caracteristicas_68_Incluidos_2026-12-15.xlsx`. |
| `Dictionary_PT_EN_2026-12-15.xlsx` / `.md` | Auditable PT→EN dictionary: sheet names, column headers, categorical values, term/phrase substitutions, and every fully translated instruction/summary cell. Generated from the same maps used to build the EN workbooks. |
| `Supplementary_Search_Selection_2026-12-15_EN.docx` / `.md` | Search and selection supplement. This document was already written in English; copied unchanged (renamed with `_EN`). |
| `Descriptive_Forest_Plots_Without_Pooling_2026-12-15_EN.png` / `.pdf` (legacy copies retained as `forest_plots_descritivos_sem_pooling_2026-12-15_EN.png` / `.pdf`) | Descriptive forest plots (narrative synthesis **without pooling**, no diamond). Δ = Transformer minus CNN. |
| `Descriptive_Forest_Plots_Source_Data_2026-12-15_EN.csv` (legacy copy retained as `forest_plots_descritivos_dados_fonte_2026-12-15_EN.csv`) | Source data for the forest plots (same rows/numbers as the PT CSV; headers and controlled values in English). |
| `PRISMA_Flow_Diagram_2026-12-15_EN.png` / `.pdf` | PRISMA 2020 flow diagram (English), including the 571 records not assessed in full text and the other-methods lateral box. Copy of `figuras/fluxograma_prisma_2026-12-15.png/.pdf`, produced in parallel on 15 Dec 2026 and integrated into this package the same day. |
| `PRISMA_Flow_Diagram_Source_Data_2026-12-15_EN.csv` | Source data for the flow diagram (counts, exclusion reasons by wave, synthesis and lateral-box rows). Copy of `figuras/fluxograma_prisma_2026-12-15_dados_fonte.csv`; the `detail` column retains the original Portuguese exclusion-reason strings verbatim for auditability, with the English reason in `item`. |
| `PRISMA_2020_Checklist_2026-12-15_EN.docx` / `.xlsx` | PRISMA 2020 checklist (27 items, sub-items listed separately) and PRISMA 2020 for Abstracts checklist (12 items), completed 15 Dec 2026, with section/approximate page locations and honest Met/Partially met status per item. **Summary: main checklist 27/38 sub-items Met and 11/38 Partially met, equivalent to 17/27 main items Met and 10/27 Partially met (sub-items 20b and 20c belong to the single Item 20; item 25 became Met on 15 Dec 2026); PRISMA 2020 for Abstracts 10/12 Met and 2/12 Partially met.** |
| `Plot_Figure1_PRISMA_Flow_Diagram_2026-12-15_EN.py` | Plotting code for Figure 1. Reads `PRISMA_Flow_Diagram_Source_Data_2026-12-15_EN.csv` in the same folder, asserts the flow arithmetic and exclusion reasons by wave, and regenerates the flow-diagram PNG (300 dpi) and PDF. Python 3 + matplotlib. |
| `Plot_Figure2_Descriptive_Forest_Plots_2026-12-15_EN.py` | Plotting code for Figure 2. Reads `Descriptive_Forest_Plots_Source_Data_2026-12-15_EN.csv` in the same folder, asserts every plotted Δ, the sensitivity deltas and the study-1383 CI, and regenerates the forest-plot PNG (300 dpi) and PDF. Python 3 + matplotlib. |
| `README_EN.md` | This file. |

## Author confirmations (15 Dec 2026)

No amendment was submitted to the OSF registration (DOI 10.17605/OSF.IO/FC52A), and no author contact for dispersion or other missing data was made outside the project logs; none was attempted before extraction closed.

## Counts and synthesis (unchanged from the PT originals)

- **Flow (databases)**: 3,748 records after deduplication; 3,047 excluded at title/abstract (1,672 labelled irrelevant + 1,375 excluded by saturation without labelling); 701 judged relevant; 695 active after cleaning (2 duplicates + 4 alternate versions removed); 124 selected/sought for full-text assessment in prioritised waves; 571 active records not assessed in full text (not classified ineligible); 3 not retrieved; 121 assessed; 53 excluded at full text; **68 included**.
- **68 included studies**: N1 (Amazonian/Neotropical field PAM) = 23, N2 (global field PAM/wildlife bioacoustics) = 7, N3 (public benchmarks/curated datasets) = 38.
- **14 paired contrasts** with formal risk-of-bias assessment: Ferreira et al. (pool 1, the single N1 head-to-head, k = 1) + 13 N3 direct contrasts.
- **mAP/cmAP stratum**: eligible k = 7, extractable-effect k = 7, **estimable-variance k = 0**, benchmark clusters = 4 (BirdSet; BEANS Detection; Xeno-canto Europe; Elephants LDC). **No pooling.**
- **macro-F1 stratum**: eligible k = 6, extractable-effect k = 6, **estimable-variance k = 1** (pool 1383 only, across 20 seeds on a fixed split, not generalisation uncertainty), clusters ≈ 5. **No pooling.**
- Both strata therefore close as a **structured narrative synthesis with descriptive forest plots, without pooling** (no inverse-variance or other pooled estimate, no diamond), because the estimable-variance k is below 5 in both strata and metric equivalence across studies is not assumed. Studies sharing a benchmark are not independent.
- **Sensitivities plotted as open points** (not counted in k): pool 84 attentive probing (Δ −0.0090 vs primary −0.1855); pool 1190 against Perch (Δ +0.1500, sign reverses vs the BirdNET primary −0.1760); pool 1383 SSL regime, frozen LeAudioJEPA (Δ +0.0490 vs primary −0.0630). Pool 1336 is retained with a BEANS-dependence caveat; the pre-specified sensitivity **excluding 1336** takes the mAP/cmAP eligible k from 7 to 6 (clusters still 4).
- Pools 1114 and 3690 were reclassified to narrative N3 on 15 Dec 2026 (CNN baselines imported from BEANS, not re-run) and are outside the quantitative strata.
- **Silva et al. (2025)** was excluded at full text via the approved lateral (citation-chasing) route on 15 Dec 2026 (1 identified, 1 retrieved/assessed, 1 excluded, 0 included; no Transformer/comparator, within-species ambient task outside the target, no field PAM). The counts 68 / N1 23 / k = 1 are intact and selection is closed.

## Translation scope and limits: read before citing cell text

Translated in full: sheet names, column headers, categorical/controlled values (e.g. risk-of-bias judgements, strata, final destinations, statuses), and the instruction, summary and NR-dictionary sheets. Short descriptive cells (≤220 characters, designated columns only) received auditable term/phrase substitutions from the dictionary; word order may still follow the Portuguese, so read them as aligned descriptors, not polished prose.

Kept **verbatim in Portuguese by design** (full free-text translation was judged too risky for auditability): long free-text cells (extraction uncertainties/alerts, the one-sentence risk-of-bias justifications and overall descriptive notes, and decision-log records), plus article titles, author names, DOIs and source file names. Use `Dictionary_PT_EN_2026-12-15.xlsx/.md` to read those cells; the Portuguese originals remain the authoritative record.

Other conventions: NR = not reported (NR ≠ absence in the article). Δ = Transformer minus CNN, in proportion units (0–1). Decimal commas inside verbatim Portuguese text were retained; fully translated text and the forest plots use decimal points, with identical values. Risk-of-bias `COUNTIF` formulas and data-validation lists were updated to the English judgement labels (Low / Some concerns / High), preserving all counts.

## Verification performed (15 Dec 2026)

- Each EN workbook opens and has the **same number of sheets, same dimensions (rows × columns) per sheet** as its PT original.
- **Every numeric cell is identical** (value and type) to the original; every `pool_index` is identical and in the same order.
- Counts re-checked in the EN files: 68 characteristic rows with unique `pool_index` (N1 23 / N2 7 / N3 38; strata 1+1+21 / 7 / 7+6+25); 14 risk-of-bias rows, each domain summing to 14; extraction batches 6 + 3 + 6 rows and 21 secondary contrasts.
- PRISMA flow-diagram counts were cross-checked against the supplement, the manuscript and this README on integration (15 Dec 2026): 3,748 / 3,047 / 701 / 695 / 124 / 571 / 121 / 3 not retrieved / 53 / 68, mAP/cmAP k = 7 with variance-estimable k = 0, macro-F1 k = 6 with variance-estimable k = 1, 14 paired contrasts, Silva et al. 1 identified / 1 assessed / 1 excluded / 0 included. The PNG/PDF/CSV copies in this package are byte-identical to the `figuras/` originals.
- Forest-plot Δ values, arm values, sensitivities and the pool-1383 95% CI (−0.0847 to −0.0413) were asserted programmatically against the PT source CSV before plotting; the PNG was visually inspected for legibility and label clipping.
- Plotting code synchronised 15 Dec 2026: both `Plot_Figure*_2026-12-15_EN.py` scripts were run in a clean folder containing only the scripts and their EN source-data CSVs, and regenerated Figure 1 and Figure 2 PNGs and PDFs **byte-identical** to the copies in this package (300 dpi).

## Provenance

Portuguese originals (project folder `revisao-sistematica/`, 15 Dec 2026): `Extracao_Completa_Revisao_Bioacustica_2026-12-15.xlsx`, `Risco_Vies_14_Contrastes_2026-12-15.xlsx`, `Caracteristicas_68_Incluidos_2026-12-15.xlsx`, `suplemento_busca_selecao_2026-12-15.docx/.md`, `figuras/forest_plots_descritivos_sem_pooling_2026-12-15.png/.pdf` and `figuras/forest_plots_descritivos_dados_fonte_2026-12-15.csv`, `figuras/fluxograma_prisma_2026-12-15.png/.pdf` and `figuras/fluxograma_prisma_2026-12-15_dados_fonte.csv`. Build scripts: `gerar_pacote_osf_en.py` in the project folder; clean, self-contained plotting scripts for Figures 1 and 2 are included in this package (`Plot_Figure1_PRISMA_Flow_Diagram_2026-12-15_EN.py`, `Plot_Figure2_Descriptive_Forest_Plots_2026-12-15_EN.py`), adapted from `figuras/gerar_fluxograma_prisma.py` and `figuras/gerar_forest_plots_EN.py` to read the EN source-data CSVs in the same folder.

## Deposit manifest (package version 1.0)

This is supplementary package version 1.0. Zenodo version DOI: **10.5281/zenodo.25259706**. Licence: **CC BY 4.0**. Visibility: Public.

18 files: this README plus the 17 files below. The 3 legacy duplicate copies retained in the working folder (`forest_plots_descritivos_sem_pooling_2026-12-15_EN.png/.pdf`, `forest_plots_descritivos_dados_fonte_2026-12-15_EN.csv`, byte-identical to the canonical files) are excluded from the deposit. SHA-256 checksums computed 15 December 2026. This README's own checksum is recorded outside the package, because a file cannot contain its own hash.

| File | Bytes | SHA-256 |
|---|---:|---|
| `Supplementary_Search_Selection_2026-12-15_EN.docx` | 54,226 | `59e825974cb25ec2aabd2fab7d737153b341eb17f97fc07d6d7e1b9472c05ed8` |
| `Supplementary_Search_Selection_2026-12-15_EN.md` | 43,246 | `c3590d82a068770ac3b18c12292e0a38b4c26190da565db1e0e85196c0203838` |
| `Full_Extraction_Bioacoustics_Review_2026-12-15_EN.xlsx` | 27,827 | `e762b2c25293197575b081b9e9ca60352211decc7df71aca65645ae8d398f6a9` |
| `Risk_of_Bias_14_Contrasts_2026-12-15_EN.xlsx` | 20,144 | `74c0b8f4e53b6db30e84758c3103afe2f50acb1044ae305d99677cea437280de` |
| `Characteristics_68_Included_2026-12-15_EN.xlsx` | 57,677 | `d8d0b8df5f94c69979e91da818e614bb36b4098a1e1a69dacf8fd7461dc851a2` |
| `Dictionary_PT_EN_2026-12-15.xlsx` | 38,345 | `aa1dcff8fb4ab4e8efe71631b3767672d8e04a7857f072806af484e61249ed23` |
| `Dictionary_PT_EN_2026-12-15.md` | 58,335 | `e4c482048b291b4446517bb643354b74bb133994cca13f7aa384eb7d1bd00a63` |
| `PRISMA_2020_Checklist_2026-12-15_EN.docx` | 44,692 | `22f564c08cd49b06fdb2ba556e013b25e264298eae2f4f2458255bc305c6c87d` |
| `PRISMA_2020_Checklist_2026-12-15_EN.xlsx` | 15,621 | `0c5c34f7db0ef5a0e13b6d812235ab090a9bffcf119495be8319456c30af73f5` |
| `PRISMA_Flow_Diagram_2026-12-15_EN.png` | 1,588,269 | `5f2db8c09fdb7cbbd5262af535f0919ed432762698cc517353b45ffdf4948a14` |
| `PRISMA_Flow_Diagram_2026-12-15_EN.pdf` | 45,293 | `ee27cb0280a266a3ce509e4e6794028b0a19cb41ce0380c1f08712a7188aaf50` |
| `PRISMA_Flow_Diagram_Source_Data_2026-12-15_EN.csv` | 5,916 | `33d0103ebd9f80b8eaf4d9ed0fa752cbbce845cd5f61ad8d93b069655b54a1c2` |
| `Plot_Figure1_PRISMA_Flow_Diagram_2026-12-15_EN.py` | 12,250 | `4c86d7cff423306a133e1550e51a19201141adaaed1aa0c1af376551a4eeaff6` |
| `Descriptive_Forest_Plots_Without_Pooling_2026-12-15_EN.png` | 2,084,055 | `1a17ab4d05fddebb3f7d0aca6a3f4348d9cafe4098d07cb9b1c7f2525b98460c` |
| `Descriptive_Forest_Plots_Without_Pooling_2026-12-15_EN.pdf` | 78,606 | `f0a4caae091b3041fc1e9421cc035bbe2a6c03b0554fd711ee9d4cb64e4fda90` |
| `Descriptive_Forest_Plots_Source_Data_2026-12-15_EN.csv` | 5,438 | `126afbb76df5b575169b96c7b9f6979291634c93703e8fcdb1803fa49968a03f` |
| `Plot_Figure2_Descriptive_Forest_Plots_2026-12-15_EN.py` | 13,832 | `e08d9d09f4787403200ef3600f081f6a1ad56881e7d6fc77e2c999e274c78ba0` |

## Repository decision approved on 15 December 2026

The author approved an OSF + Zenodo scheme for the supplementary package. OSF hosts the project package linked to the protocol registration (DOI 10.17605/OSF.IO/FC52A). Zenodo holds the immutable versioned copy of supplementary package version 1.0, DOI 10.5281/zenodo.25259706, cited in the manuscript. Licence CC BY 4.0. Author Zenodo username `lewanreymond`, affiliation Independent Researcher.

## Acknowledgements and AI-use declaration (15 December 2026)

The author decided not to include an acknowledgements section. The manuscript (v8) section "Use of artificial intelligence" names the AI-assisted tools used, without invented model versions: Muse (Meta), Gemini (Google) and ChatGPT (OpenAI), for screening support, data extraction checks, risk-of-bias assessment, figure preparation, manuscript drafting and external audit of methodological decisions. ASReview 3.1 was used only to rank records for title and abstract screening. The author reviewed and edited the content as needed, made all eligibility decisions and adjudications, and takes full responsibility for the content of the publication; no AI system is an author or co-author. This wording is aligned with the Elsevier/Ecological Informatics AI-declaration policy (named tool, purpose and author oversight). PRISMA 2020 item 25 is met.

## Preprint server and target journal (approved 15 December 2026)

The approved preprint server is EcoEvoRxiv, not bioRxiv: bioRxiv does not post review articles, which are out of scope in its screening, whereas EcoEvoRxiv (OSF/SORTEE infrastructure) accepts PRISMA systematic reviews in ecology and bioacoustics and links directly to the OSF protocol registration (DOI 10.17605/OSF.IO/FC52A). The target journal for preparation purposes is Ecological Informatics (Elsevier), and the AI-use declaration above is already aligned with its policy. Manuscript v8 cites the Zenodo DOI 10.5281/zenodo.25259706 and the CC BY 4.0 licence.
