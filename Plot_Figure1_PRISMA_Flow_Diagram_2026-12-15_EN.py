#!/usr/bin/env python3
"""Figure 1: PRISMA 2020 flow diagram (English), locked state of
15 December 2026; subtitle harmonised to the manuscript scope in
package v1.1 (18 December 2026), counts unchanged.

Reproducibility: run this script from the supplementary-package folder (or
anywhere; paths are resolved relative to this file). It reads
PRISMA_Flow_Diagram_Source_Data_2026-12-15_EN.csv in the same folder,
asserts the flow arithmetic and the full-text exclusion reasons by wave
(13 + 33 + 7 = 53) against that source data, and writes
PRISMA_Flow_Diagram_2026-12-15_EN.png (300 dpi) and .pdf in the same
folder. Requires Python 3 and matplotlib.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
SRC = HERE / "PRISMA_Flow_Diagram_Source_Data_2026-12-15_EN.csv"
with open(SRC, newline="", encoding="utf-8-sig") as fh:
    source_rows = list(csv.DictReader(fh))

def n_of(item):
    hits = [int(r["n"]) for r in source_rows if r["item"].strip() == item]
    assert len(hits) == 1, (item, hits)
    return hits[0]

# locked flow arithmetic, asserted against the source data
assert n_of("Records after deduplication") == 3748
assert n_of("Records excluded at title/abstract stage") == 3047
assert n_of("labelled irrelevant") + n_of(
    "excluded by saturation stopping rule without labelling") == 3047
assert n_of("Records judged relevant at title/abstract") == 701
assert n_of("Duplicates removed in cleaning") + n_of(
    "Alternate versions removed in cleaning") == 6
assert n_of("Active records after cleaning") == 695
assert n_of("Active records not selected for full-text assessment") == 571
assert n_of("Reports selected/sought for full-text assessment (prioritised waves)") == 124
assert 124 + 571 == 695 and 39 + 70 + 15 == 124
assert n_of("Reports not retrieved") == 3
assert n_of("Reports assessed for eligibility") == 121
assert n_of("Reports excluded after full-text assessment") == 53
assert n_of("Studies included in the review") == 68
assert 121 - 53 == 68 and 23 + 7 + 38 == 68
assert n_of("Citation chasing records identified (Silva et al. 2025)") == 1
assert n_of("Studies included via other methods") == 0

def wave_reasons(section, expected_total):
    pairs = [(r["item"], int(r["n"])) for r in source_rows
             if r["section"] == section]
    assert sum(v for _, v in pairs) == expected_total, (section, pairs)
    return "; ".join(f"{k} ({v})" for k, v in
                     sorted(pairs, key=lambda kv: -kv[1]))

WAVE_REASONS = {
    1: wave_reasons("exclusion_reasons_wave1", 13),
    2: wave_reasons("exclusion_reasons_wave2", 33),
    3: wave_reasons("exclusion_reasons_wave3", 7),
}

# ------------------------------------------------------------------- drawing
plt.rcParams["font.family"] = "DejaVu Sans"
fig, ax = plt.subplots(figsize=(13, 16.4))
ax.set_xlim(0, 100)
ax.set_ylim(-9.5, 113.5)
ax.axis("off")

NAVY, PURPLE = "#1b4f72", "#6c3483"
MAIN_X, MAIN_W = 11, 42          # database flow column
SIDE_X, SIDE_W = 57, 42          # exclusion / other-methods column

# phase bands
for y0, y1, colour in [(94.9, 108, "#eef3f8"), (47.4, 94.9, "#f4f6f7"),
                       (12.5, 47.4, "#eef7f0")]:
    ax.add_patch(plt.Rectangle((0.5, y0), 99, y1 - y0, facecolor=colour,
                               edgecolor="none", zorder=0))
for y, label in [(101.5, "IDENTIFICATION"), (72, "SCREENING"), (33, "INCLUDED")]:
    ax.text(4.2, y, label, rotation=90, va="center", ha="center",
            fontsize=10.5, fontweight="bold", color="#5d6d7e")

ax.text(50, 111.8, "PRISMA 2020 flow diagram", ha="center", va="center",
        fontsize=18, fontweight="bold", color=NAVY)
ax.text(50, 109.4, "CNNs versus audio Transformers for biophony in Amazonian and "
                   "Neotropical PAM: flow locked 15 December 2026 (package v1.1)",
        ha="center", va="center", fontsize=11.5, color="#2c3e50")

def box(x, y, w, h, title, body="", face="white", edge=NAVY, style="-",
        title_size=10.8, body_size=9.6, title_colour="#1a1a1a",
        body_align="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.25,rounding_size=0.9",
                                facecolor=face, edgecolor=edge, linewidth=1.4,
                                linestyle=style, zorder=3))
    if body:
        ax.text(x + w / 2, y + h - 1.55, title, ha="center", va="top",
                fontsize=title_size, fontweight="bold", color=title_colour,
                zorder=4, linespacing=1.25)
        bx = x + w / 2 if body_align == "center" else x + 1.7
        ax.text(bx, y + h - 1.55 - 1.55 * (title.count("\n") + 1) - 0.55,
                body, ha=body_align, va="top", fontsize=body_size,
                color="#2c3e50", zorder=4, linespacing=1.32)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_colour,
                zorder=4, linespacing=1.3)

def arrow(x1, y1, x2, y2, colour="#2c3e50", style="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=15, linewidth=1.4,
                                 color=colour, linestyle=style, zorder=2,
                                 shrinkA=1, shrinkB=1))

def header(x, w, text, colour):
    ax.add_patch(FancyBboxPatch((x, 104.5), w, 3.1,
                                boxstyle="round,pad=0.2,rounding_size=0.7",
                                facecolor=colour, edgecolor=colour, zorder=3))
    ax.text(x + w / 2, 106.05, text, ha="center", va="center", fontsize=11.5,
            fontweight="bold", color="white", zorder=4)

header(MAIN_X, MAIN_W, "Identification of studies via databases", NAVY)
header(SIDE_X, SIDE_W, "Identification via other methods", PURPLE)

MX = MAIN_X + MAIN_W / 2
SX = SIDE_X + SIDE_W / 2

box(MAIN_X, 95.7, MAIN_W, 7.0,
    "Records after deduplication (n = 3,748)",
    "database search pool entering screening\n(starting point of this flow; see Note 1)",
    face="#eaf2f8")
box(MAIN_X, 85.5, MAIN_W, 8.8,
    "Records entering title/abstract\nscreening (n = 3,748)",
    "active-learning prioritisation (ASReview)\nplus random tail audit (see Note 3)",
    face="#eaf2f8")
box(MAIN_X, 75.7, MAIN_W, 8.8,
    "Records judged relevant at\ntitle/abstract (n = 701)",
    "broad screening relevance,\nnot final eligibility")
box(MAIN_X, 67.3, MAIN_W, 7.0,
    "Active records after cleaning (n = 695)",
    "6 removed from the 701: 2 duplicates\n+ 4 alternate versions")
box(MAIN_X, 56.0, MAIN_W, 9.5,
    "Reports selected and sought for full-text\nassessment in prioritised waves (n = 124)",
    "Wave 1: 39  ·  Wave 2: 70  ·  Wave 3: 15\n"
    "prioritised by level / likelihood of direct comparison",
    face="#eaf2f8", body_size=9.3)
box(MAIN_X, 48.2, MAIN_W, 6.0,
    "Reports assessed for eligibility (n = 121)",
    "full texts retrieved and read")
box(MAIN_X, 39.4, MAIN_W, 7.0,
    "Studies included in the review (n = 68)",
    "all via databases;\nother methods added 0",
    face="#d5f5e3", edge="#1e8449")
box(MAIN_X, 13.3, MAIN_W, 24.3,
    "Included studies by evidence level\nand synthesis route (n = 68)",
    "Level 1: Neotropical field PAM: 23\n"
    "   1 direct paired contrast (Ferreira et al., k = 1);\n"
    "   1 paired, no eligible metric;\n"
    "   21 other narrative studies\n"
    "Level 2: global wildlife PAM: 7, all narrative\n"
    "Level 3: benchmarks / datasets /\n"
    "   foundation models: 38\n"
    "   13 direct contrasts: mAP/cmAP eligible k = 7\n"
    "   (variance-estimable k = 0); macro-F1 k = 6\n"
    "   (variance-estimable k = 1); 25 narrative\n"
    "Total direct paired contrasts: 14\n"
    "(Ferreira + 13 Level-3). No pooling.",
    face="#eafaf1", edge="#1e8449", body_size=9.1, body_align="left")

for y_top, y_bot in [(95.7, 94.3), (85.5, 84.5), (75.7, 74.3),
                     (67.3, 65.5), (56.0, 54.2), (48.2, 46.4), (39.4, 37.6)]:
    arrow(MX, y_top, MX, y_bot)

# other methods panel (visually separate, purple, dashed)
box(SIDE_X, 85.9, SIDE_W, 16.8,
    "Citation chasing: Silva et al. (2025)",
    "Records identified (n = 1)\n"
    "Reports retrieved and assessed (n = 1)\n"
    "Reports excluded (n = 1):\n"
    "   no Transformer / head-to-head comparator;\n"
    "   within-species environment classification\n"
    "   outside the target; no field PAM\n"
    "Studies included via other methods (n = 0)",
    face="#f4ecf7", edge=PURPLE, style=(0, (5, 3)), body_size=9.6,
    body_align="left")

# screening exclusions
box(SIDE_X, 69.3, SIDE_W, 12.8,
    "Records excluded at title/abstract\nstage (n = 3,047)",
    "labelled irrelevant: 1,672\n"
    "excluded by the saturation stopping rule\n"
    "without labelling: 1,375\n"
    "(see tail-audit estimate, Note 3)",
    face="#fdedec", edge="#922b21")
arrow(MAIN_X + MAIN_W, 89.9, SIDE_X, 80.5, colour="#922b21")

# the 571: prominent, amber, dashed: not assessed, not ineligible
box(SIDE_X, 56.0, SIDE_W, 9.5,
    "Active records NOT selected for\nfull-text assessment (n = 571)",
    "not assessed at full text; NOT ineligible\n"
    "partial-coverage remainder of 695 (Note 2)",
    face="#fef9e7", edge="#b7950b", style=(0, (5, 3)), body_size=9.4)
arrow(MAIN_X + MAIN_W, 70.8, SIDE_X, 62.5, colour="#b7950b")

# reports not retrieved
box(SIDE_X, 48.2, SIDE_W, 6.0,
    "Reports not retrieved (n = 3)",
    "Wave 1: 1  ·  Wave 2: 2",
    face="#fdedec", edge="#922b21")
arrow(MAIN_X + MAIN_W, 60.7, SIDE_X, 52.5, colour="#922b21")

# full-text exclusions with reasons by wave, from the source data
import textwrap
def wrapped(prefix, reasons, width=50):
    return "\n".join(textwrap.wrap(prefix + reasons, width=width,
                                   subsequent_indent="   "))
excl_body = (
    wrapped("Wave 1 (n = 13): ", WAVE_REASONS[1]) + "\n"
    + wrapped("Wave 2 (n = 33): ", WAVE_REASONS[2]) + "\n"
    + wrapped("Wave 3 (n = 7): ", WAVE_REASONS[3])
)
box(SIDE_X, 13.3, SIDE_W, 33.1,
    "Reports excluded after full-text\nassessment (n = 53)",
    excl_body, face="#fdedec", edge="#922b21", body_size=9.2,
    body_align="left")
arrow(MAIN_X + MAIN_W, 51.2, SIDE_X, 44.5, colour="#922b21")

# notes
import textwrap as _tw
_note_items = [
    "1. Identification counts before deduplication are not reconstructed here; "
    "the flow starts from the deduplicated pool (n = 3,748).",
    "2. Partial full-text coverage: of the 695 active records, 124 were selected "
    "in prioritised waves (by evidence level and likelihood of a direct comparison) "
    "and 121 were assessed; the remaining 571 were not assessed at full text and "
    "were not classified as ineligible. The synthesis therefore describes the "
    "prioritised, assessed subset, not an exhaustive mapping of all identified literature.",
    "3. Screening tail: the random tail audit found 2 relevant records among 153; "
    "applying that proportion to the 1,375 unlabelled records gives \u2248 18 potentially "
    "relevant records (approximate 95% Wilson interval: 5 to 64). Potentially relevant "
    "at screening does not mean necessarily eligible as head-to-head studies.",
    "4. No pooling: variance-estimable k was 0 for mAP/cmAP and 1 for macro-F1, so "
    "both strata were synthesised narratively (structured narrative synthesis, "
    "descriptive forest plots) instead of inverse-variance pooling.",
]
notes = "Notes\n" + "\n".join(
    _tw.fill(t, width=126, subsequent_indent="    ") for t in _note_items)
ax.add_patch(FancyBboxPatch((MAIN_X, -8.6), MAIN_W + SIDE_W + 4, 21.4,
                            boxstyle="round,pad=0.25,rounding_size=0.9",
                            facecolor="white", edgecolor="#5d6d7e",
                            linewidth=1.1, zorder=3))
ax.text(MAIN_X + 1.6, 12.1, notes, ha="left", va="top", fontsize=9.3,
        color="#2c3e50", zorder=4, linespacing=1.45)

fig.savefig(HERE / "PRISMA_Flow_Diagram_2026-12-15_EN.png", dpi=300,
            bbox_inches="tight", facecolor="white")
fig.savefig(HERE / "PRISMA_Flow_Diagram_2026-12-15_EN.pdf",
            bbox_inches="tight", facecolor="white")
plt.close(fig)
print("OK: Figure 1 written from", SRC.name,
      "(sums verified: 53 = 13+33+7; 68 = 23+7+38; 695 = 124+571)")
