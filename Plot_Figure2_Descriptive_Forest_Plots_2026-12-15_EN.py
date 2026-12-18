#!/usr/bin/env python3
"""Figure 2: descriptive forest plots (structured narrative synthesis,
without pooling), English version. Created 15 December 2026; revised
18 December 2026 (study 84 separated from the symmetric contrasts in the
figure notes; notes wrap widened to 228 chars / y=0.150 to produce 11 balanced
lines with no orphan and safe bottom/right margins; no plotted values or wording changed).

Reproducibility: run this script from the supplementary-package folder (or
anywhere; paths are resolved relative to this file). It reads
Descriptive_Forest_Plots_Source_Data_2026-12-15_EN.csv in the same folder,
asserts every plotted delta (Transformer minus CNN), the sensitivity deltas
and the study-1383 confidence interval against that source data, and writes
Descriptive_Forest_Plots_Without_Pooling_2026-12-15_EN.png (300 dpi) and
.pdf in the same folder. Requires Python 3 and matplotlib.

No pooled estimate or diamond is drawn: estimable-variance k is 0 of 7
(mAP/cmAP) and 1 of 6 (macro-F1), below the pooling threshold registered in the protocol.
"""
import csv, math, textwrap
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import matplotlib.transforms as mtransforms

HERE = Path(__file__).resolve().parent
SRC = HERE / "Descriptive_Forest_Plots_Source_Data_2026-12-15_EN.csv"
with open(SRC, newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
prim = {int(r["pool_index"]): r for r in rows if r["type"] == "primary"}
sens_src = {int(r["pool_index"]): r for r in rows if r["type"] == "sensitivity"}
assert len(prim) == 13 and set(sens_src) == {84, 1190, 1383}

def fmt(v, dec=4):
    return f"{v:+.{dec}f}".replace("-", "−")

# (pool, study label, cluster, arms, regime): EN labels; arm values checked against CSV below
PANEL_A = [
    (84,   "84 · Schwinger et al. (2026)", "BirdSet",
     "BirdMAE ViT-L linear 0.2052  vs  ConvNeXtBS linear 0.3907",
     "linear probing, frozen encoders · SSL MAE vs supervised"),
    (1090, "1090 · Schwinger et al. (2026)", "BirdSet",
     "BirdMAE-XCL ViT-B 0.3557  vs  ConvNeXtBS 0.3220",
     "XCL fine-tuning (linear head) vs supervised XCL training"),
    (295,  "295 · Rauch et al. (2025)", "BirdSet",
     "BirdMAE ViT-L/16 FT 0.4211  vs  BirdNeXt masked inf. 0.3426",
     "full fine-tuning + proto. pooling vs masked inference (asymmetric)"),
    (1251, "1251 · Miron et al. (2026)", "BEANS Detection",
     "EAT Linear All 0.3800  vs  EfficientNet Linear All 0.2800",
     "linear probe, frozen backbones · shared Bio+AudioSet post-training"),
    (1336, "1336 · Tang & Baskiyar (2025) †", "BEANS Detection",
     "AVES-bio 0.4136  vs  VGGish 0.3314  (means over 5 tasks)",
     "adaptation/provenance poorly specified †: sensitivity: exclude 1336"),
    (1039, "1039 · Ghani et al. (2025)", "Xeno-canto Europe",
     "PaSST 0.6400  vs  PSLA EfficientNet 0.6400",
     "deep fine-tuning in both arms · AudioSet in both (most closely matched)"),
    (1577, "1577 · Geldenhuys & Niesler (2026)", "Elephants LDC",
     "HuBERT base (layer 2) 0.2492  vs  Perch v1 0.3017",
     "frozen centroid k=5, identical · speech SSL vs supervised birds"),
]
PANEL_B = [
    (1383, "1383 · Chareyre et al. (2026)", "Voix du Cachalot",
     "ViT-12 from scratch 0.6060  vs  6-block CNN from scratch 0.6690",
     "from scratch vs from scratch, same split · 20 seeds (only CI: see note)"),
    (1099, "1099 · Eversteijn et al. (2026)", "ChiroSetEurope",
     "PaSST 0.6800  vs  EfficientNet-B0 0.4300",
     "full fine-tuning in both arms · AudioSet vs ImageNet"),
    (1572, "1572 · Xu et al. (2026)", "SSW60",
     "AST 0.6302  vs  ResNet-50 0.6806",
     "30-epoch fine-tuning in both arms · AudioSet vs ImageNet"),
    (1659, "1659 · Liu et al. (2024)", "WMMSD/MobySound ‡",
     "DeiT III 0.7323  vs  ResNet50 0.7858  (means over 4 tasks)",
     "fine-tuning in both arms · pretraining NR ‡ Watkins source overlaps 1504"),
    (1504, "1504 · Frey (2026)", "Watkins ‡",
     "small ViT from scratch 0.3500  vs  frozen BirdNET + LR 0.5100",
     "from scratch vs frozen probe (severe pretraining/window asymmetry)"),
    (1190, "1190 · Robinson et al. (2025) †", "BEANS-Zero enabirds",
     "NatureLM-audio 0.3140  vs  BirdNET off-the-shelf 0.4900",
     "zero-shot vs off-the-shelf † provenance/contamination: see sensitivity"),
]
SENS = {
    84:   (-0.0090, "sens.: BirdMAE attentive 0.3817 vs ConvNeXtBS linear → −0.0090"),
    1190: (+0.1500, "sens.: NatureLM vs Perch (0.1640 implied) → +0.1500 (sign reverses)"),
    1383: (+0.0490, "sens. SSL: frozen LeAudioJEPA vs CNN from scratch → +0.0490"),
}

def build(panel):
    out = []
    for pool, label, cluster, arms, regime in panel:
        r = prim[pool]
        vc, vt, delta = float(r["CNN_value"]), float(r["Transformer_value"]), float(r["delta_Transformer_minus_CNN"])
        assert abs((vt - vc) - delta) < 5e-4, (pool, vc, vt, delta)
        ci = None
        if pool == 1383:
            assert float(r["var_delta_r05"]) == 0.00012255
            ci = (float(r["CI95_lower"]), float(r["CI95_upper"]))
            se = math.sqrt(0.00012255)
            assert abs(ci[0] - (delta - 1.96 * se)) < 1e-6 and abs(ci[1] - (delta + 1.96 * se)) < 1e-6
        if pool in SENS:
            assert abs(float(sens_src[pool]["delta_Transformer_minus_CNN"]) - SENS[pool][0]) < 1e-9
        out.append(dict(pool=pool, label=label, cluster=cluster, arms=arms, regime=regime,
                        vc=vc, vt=vt, delta=delta, ci=ci))
    return out

A, B = build(PANEL_A), build(PANEL_B)
print("A deltas:", [(r["pool"], round(r["delta"], 4)) for r in A])
print("B deltas:", [(r["pool"], round(r["delta"], 4)) for r in B])
print("1383 CI:", [round(x, 4) for x in B[0]["ci"]])

plt.rcParams.update({"font.family": "DejaVu Sans", "axes.unicode_minus": True})
INK, MUT, ACC, SENS_C = "#1a1a2e", "#555566", "#1f6f8b", "#b3541e"
fig = plt.figure(figsize=(16, 13.2))
fig.patch.set_facecolor("white")
fig.text(0.035, 0.980, "Transformer − CNN differences by study: descriptive forest plots, narrative synthesis without pooling",
         fontsize=17.5, fontweight="bold", color=INK, va="top")
fig.text(0.035, 0.956,
         "One primary contrast per study · Δ = Transformer minus CNN (proportion, 0 to 1) · no pooled estimate/diamond · "
         "metric equivalence NOT assumed · studies sharing a benchmark are not independent",
         fontsize=10.2, color=MUT, va="top")
XLIM = (-0.275, 0.375)

def draw(ax, data, title, subtitle):
    n = len(data)
    ax.set_xlim(*XLIM); ax.set_ylim(-0.85, n - 0.15)
    ax.axvline(0, color=INK, lw=1.2, zorder=1)
    ax.axvspan(XLIM[0], 0, color="#f3e9e4", zorder=0)
    ax.axvspan(0, 0.315, color="#e8f1f4", zorder=0)
    ax.text(-0.262, n - 0.32, "← favours CNN", fontsize=9, color=MUT, style="italic")
    ax.text(0.012, n - 0.32, "favours Transformer →", fontsize=9, color=MUT, style="italic")
    ax.set_yticks([])
    ax.set_xticks([-0.2, -0.1, 0, 0.1, 0.2, 0.3])
    ax.set_xticklabels(["−0.20", "−0.10", "0", "+0.10", "+0.20", "+0.30"], fontsize=9.5)
    ax.tick_params(length=0)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#999999")
    ax.grid(axis="x", color="#cccccc", lw=0.5, linestyle=":", zorder=0)
    ax.set_axisbelow(True)
    ax.text(-0.565, 1.055, title, transform=ax.transAxes, fontsize=13,
            fontweight="bold", color=INK, va="bottom")
    ax.text(-0.565, 1.012, subtitle, transform=ax.transAxes, fontsize=9.8,
            color=MUT, va="bottom")
    ax.text(0.322, n - 0.32, "Δ", fontsize=10, fontweight="bold", color=INK, ha="left")
    i = 0
    while i < n:
        j = i
        while j + 1 < n and data[j + 1]["cluster"].split(" ‡")[0] in (
                data[i]["cluster"].split(" ‡")[0],) or (
                j + 1 < n and {data[i]["pool"], data[j+1]["pool"]} <= {1659, 1504}):
            j += 1
        if j > i:
            ytop, ybot = (n - 1 - i) + 0.46, (n - 1 - j) - 0.46
            ax.axhspan(ybot, ytop, xmin=0, xmax=0.905, color="#000000", alpha=0.045, zorder=0)
            ax.plot([XLIM[0], 0.315], [ytop, ytop], color="#bbbbbb", lw=0.7, zorder=1)
            ax.plot([XLIM[0], 0.315], [ybot, ybot], color="#bbbbbb", lw=0.7, zorder=1)
        i = j + 1
    blend = mtransforms.blended_transform_factory(ax.transAxes, ax.transData)
    for idx, r in enumerate(data):
        y = n - 1 - idx
        ax.text(-0.018, y + 0.21, f'{r["label"]}: {r["cluster"]}', transform=blend,
                ha="right", va="center", fontsize=10.3, fontweight="bold", color=INK)
        ax.text(-0.018, y - 0.05, r["arms"], transform=blend,
                ha="right", va="center", fontsize=9.3, color="#333344")
        ax.text(-0.018, y - 0.29, r["regime"], transform=blend,
                ha="right", va="center", fontsize=8.6, color=MUT, style="italic")
        if r["ci"]:
            ax.errorbar(r["delta"], y, xerr=[[r["delta"] - r["ci"][0]], [r["ci"][1] - r["delta"]]],
                        fmt="o", ms=8, color=ACC, ecolor=ACC, elinewidth=2.2,
                        capsize=5, capthick=2.2, zorder=5)
            ax.text(r["delta"], y + 0.36,
                    f'95% CI [{fmt(r["ci"][0])}; {fmt(r["ci"][1])}]: across seeds, fixed split',
                    fontsize=8.6, color=ACC, ha="center", va="center", style="italic")
        else:
            ax.plot(r["delta"], y, "o", ms=8, color=ACC, zorder=5)
        ax.text(0.322, y, fmt(r["delta"]), fontsize=10.3, fontweight="bold",
                color=INK, va="center", ha="left")
        if r["pool"] in SENS:
            sd, slab = SENS[r["pool"]]
            ys = y - 0.52
            ax.plot([r["delta"], sd], [y - 0.10, ys + 0.06], color=SENS_C,
                    lw=0.9, linestyle=(0, (3, 3)), zorder=2)
            ax.plot(sd, ys, "o", ms=7.5, mfc="white", mec=SENS_C, mew=1.8, zorder=5)
            ha = "left" if sd < 0.05 else "right"
            xo = 0.012 if ha == "left" else -0.012
            ax.text(sd + xo, ys, slab, fontsize=8.1, color=SENS_C, ha=ha, va="center",
                    bbox=dict(boxstyle="square,pad=0.18", facecolor="white", edgecolor="none", alpha=0.9))
    ax.set_xlabel("Δ = Transformer minus CNN  (same scale in both panels)", fontsize=10, color=MUT)

axA = fig.add_axes([0.415, 0.575, 0.545, 0.315])
draw(axA, A,
     "A: mAP / cmAP  ·  eligible k (final stratum) = 7 · extractable-effect k = 7 · estimable-variance k = 0 · benchmark clusters = 4",
     "No error bars: no study reports defensible dispersion for both arms (NR: not invented).  Order: cluster → regime.")
axB = fig.add_axes([0.415, 0.240, 0.545, 0.270])
draw(axB, B,
     "B: macro-F1  ·  eligible k = 6 · extractable-effect k = 6 · estimable-variance k = 1 (1383) · clusters ≈ 5",
     "Only 1383 has a CI (across seeds, fixed split: not generalisation).  Other points have no CI: dispersion NR.  Order: regime → cluster.")

legend = [
    Line2D([], [], marker="o", ls="", ms=8, color=ACC, label="primary contrast (1 per study)"),
    Line2D([], [], marker="o", ls="", ms=7.5, mfc="white", mec=SENS_C, mew=1.8,
           label="sensitivity (open point; not counted in k)"),
    Line2D([], [], color=ACC, lw=2.2, label="95% CI: 1383 only (seeds, fixed split)"),
]
fig.legend(handles=legend, loc="lower left", bbox_to_anchor=(0.035, 0.168),
           fontsize=9.3, frameon=False, ncols=3, handletextpad=0.3, columnspacing=1.4)

notes = (
    "Notes.  Δ = Transformer value minus CNN value for the primary contrast chosen by the hierarchy fixed before synthesis ( same dataset/task/split/metric > pretraining > adaptation); values checked against "
    "Full_Extraction_Bioacoustics_Review_2026-12-15_EN.xlsx.  Operational definitions of mAP/cmAP and macro-F1, aggregation across "
    "classes/tasks and thresholds vary across studies: metric equivalence is not assumed; hence no pooling (inverse-variance or otherwise) and no diamond: this is a narrative synthesis without pooling.  "
    "Benchmark dependence: BirdSet (84/295/1090), BEANS Detection (1251/1336) and the Watkins source (1659/1504 ‡) share data/tasks: k studies ≠ k independent pieces of evidence.  † 1336: provenance/adaptation "
    "poorly specified; sensitivity excluding 1336 → k = 6, still 4 clusters (BEANS remains +0.1000 via 1251).  1114 (+0.0734) and 3690 (+0.1348) were reclassified to narrative N3 (adjudication "
    "15 Dec 2026) because their CNN baselines were imported from BEANS and not re-run: outside the stratum, not plotted.  1039: Δ = 0.0000 from values reported to 2 decimal places (compatible with ≈ −0.01 to "
    "+0.01).  1190 †: BirdNET provenance undocumented and declared overlap/contamination; switching the CNN arm to Perch reverses the sign (+0.1500).  1383: approx. normal 95% CI from Var(Δ) = 0.00012255 "
    "(r = 0.5; SD 0.050/0.049, 20 seeds, fixed split): it measures seed-to-seed variation only, not generalisation to new data/individuals; SSL sensitivity (+0.0490) plotted without a CI.  Descriptive reading: "
    "on BirdSet the sign changes with regime (−0.1855 frozen linear; +0.0337/+0.0784 with Transformer fine-tuning); BEANS is positive in both dependent studies; for macro-F1, 5 of 6 Δ values are negative.  In the "
    "contrasts closest to matched, from-scratch or identical frozen conditions (1039, 1383, 1572, 1577) the Transformer does not beat the CNN, although none isolates architecture from pretraining source, scale, sample size or split reporting.  Study 84 is separate from that set: its −0.1855 primary contrast used frozen "
    "linear probing (D4 comparability of arms: high risk) and fell to \u22120.0090 under attentive probing, so it should not be read as a matched comparison.  Positive gains came with unequal packages of different kinds: full fine-tuning against masked inference (295), both arms fine-tuned with AudioSet against ImageNet pretraining (1099), "
    "frozen probes with a much larger audio-pretrained Transformer system (1251), an undocumented CNN arm (1336), and closer scales with shared XCL training but ImageNet plus supervised XCL for the CNN against masked autoencoding plus supervised XCL with a linear head for the Transformer (1090). The pattern describes pretraining and adaptation packages, not a pure architecture effect."
)
fig.text(0.035, 0.150, "\n".join(textwrap.wrap(notes, width=228)), fontsize=8.7,
         color="#333344", va="top", linespacing=1.40)

for ext, kw in [("png", dict(dpi=300)), ("pdf", {})]:
    fig.savefig(HERE / f"Descriptive_Forest_Plots_Without_Pooling_2026-12-15_EN.{ext}",
                facecolor="white", **kw)
print("OK: Figure 2 written from", SRC.name)
