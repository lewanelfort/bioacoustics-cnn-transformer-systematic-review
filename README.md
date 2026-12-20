# CNNs versus Audio Transformers for Biophony in Passive Acoustic Monitoring

Supplementary code and source data for a PRISMA 2020 systematic review comparing CNN based systems with Audio Transformer based systems for classification and detection of biophony in passive acoustic monitoring (PAM) in Amazonian, Neotropical and benchmark settings.

**Author:** Lewan Reymond de Morais Elfort, Independent Researcher, Macapá, AP, Brazil
**ORCID:** [0009-0006-9445-9024](https://orcid.org/0009-0006-9445-9024)

**Preprint:** EcoEvoRxiv, DOI [10.32942/X2VX12](https://doi.org/10.32942/X2VX12)

## Status and citable versions

- **Protocol:** registered on OSF, DOI [10.17605/OSF.IO/FC52A](https://doi.org/10.17605/OSF.IO/FC52A)
- **Supplementary package v1.1 (citable version):** Zenodo, DOI [10.5281/zenodo.25395197](https://doi.org/10.5281/zenodo.25395197), CC BY 4.0. Concept DOI for all versions: [10.5281/zenodo.25259705](https://doi.org/10.5281/zenodo.25259705). Version 1.1 (18 December 2026) is an editorial update aligned to the revised manuscript; data, counts and conclusions are unchanged from version 1.0.
- **OSF project:** [osf.io/vbrx4](https://osf.io/vbrx4), mirrored with the v1.1 package
- **Preprint:** submitted to EcoEvoRxiv on 15 December 2026, submission #16726. A revised version with full references in the main manuscript was uploaded on 18 December 2026 and is pending moderation approval. The preprint DOI will be added here when it is issued.
- **This repository:** a readable mirror of the code and text source data. It is not the version of record. Cite the Zenodo DOI above.

## What the review found

- 3,748 records after deduplication; 68 studies included (23 Amazonian or Neotropical field PAM, 7 global field PAM, 38 public benchmarks or curated datasets).
- 14 paired contrasts received a formal risk of bias assessment across 7 domains, with no summed score.
- mAP or cmAP stratum: eligible k = 7, estimable variance k = 0.
- Macro F1 stratum: eligible k = 6, estimable variance k = 1, from 20 seeds on a fixed split.
- Both strata close as a structured narrative synthesis with descriptive forest plots **without pooling**. No pooled estimate and no diamond are reported, because estimable variance is too sparse and metric equivalence across studies is not assumed.
- In symmetric or from scratch paired contrasts, Transformers do not systematically outperform CNNs. Positive gaps concentrate where heavy self supervised pretraining or full fine tuning is compared with a frozen or lighter CNN baseline. Most contrasts therefore compare pipelines, not architecture in isolation.

## What is in this repository

| File | Contents |
| --- | --- |
| `Plot_Figure1_PRISMA_Flow_Diagram_2026-12-15_EN.py` | Regenerates Figure 1, the PRISMA 2020 flow diagram, from its source CSV and asserts the flow arithmetic. |
| `PRISMA_Flow_Diagram_Source_Data_2026-12-15_EN.csv` | Source data for Figure 1. |
| `Plot_Figure2_Descriptive_Forest_Plots_2026-12-15_EN.py` | Regenerates Figure 2, the descriptive forest plots without pooling, and asserts every plotted delta, the sensitivity deltas and the study 1383 confidence interval. |
| `Descriptive_Forest_Plots_Source_Data_2026-12-15_EN.csv` | Source data for Figure 2. Delta is Transformer minus CNN, in proportion units. |
| `Supplementary_Search_Selection_2026-12-15_EN.md` | Search strategies, selection process and counts. |
| `Dictionary_PT_EN_2026-12-15.md` | Auditable Portuguese to English dictionary used to align the English package. |
| `README_EN.md` | Full package README with counts, verification record and the 18 file deposit manifest with SHA 256 checksums. |
| `CITATION.cff` | Machine readable citation metadata. |

The full 18 file package, including the extraction, risk of bias and characteristics workbooks, the PRISMA checklist and the figure PNG and PDF files, is in the Zenodo deposit linked above and mirrored on OSF. Those binary files are intentionally not duplicated here.

## Reproduce the figures

Requires Python 3 and matplotlib. From the repository root:

```bash
python Plot_Figure1_PRISMA_Flow_Diagram_2026-12-15_EN.py
python Plot_Figure2_Descriptive_Forest_Plots_2026-12-15_EN.py
```

Each script reads the CSV beside it, checks its arithmetic with assertions, and writes the figure PNG at 300 dpi and the figure PDF.

## Methods notes that matter for reuse

- Single reviewer, declared throughout, including risk of bias. ASReview 3.1 was used only to rank title and abstract screening.
- 571 active records were not assessed in full text and are not classified as ineligible. Coverage is the prioritised subset actually assessed, not an exhaustive map of all 695 active records.
- Accuracy and AUC were never converted to F1. A literature comparator that was not re-run on the same split does not count as a paired contrast.
- Eligible k, extractable effect k, estimable variance k and independent cluster k are reported separately.

## AI use declaration

Muse (Meta), Gemini (Google) and ChatGPT (OpenAI) were used for screening support, data extraction checks, risk of bias assessment, figure preparation, manuscript drafting and external audit of methodological decisions. The author reviewed and edited the content, made all eligibility decisions and adjudications, and takes full responsibility for the work. No AI system is an author or co-author.

## Licence

CC BY 4.0, as in the Zenodo deposit: https://creativecommons.org/licenses/by/4.0/
