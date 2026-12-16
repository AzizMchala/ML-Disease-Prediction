"""Figures du rapport final (report/figures/), à partir des résultats officiels.

    python scripts/make_report_figures.py

Palette : bleu = nos résultats, orange = article (couleurs catégorielles validées) ;
écarts en divergent bleu (au-dessus de l'article) / rouge (en dessous), gris au centre.
"""
import ast
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import integrate  # noqa: E402
from src import config  # noqa: E402

OUT = ROOT / "report" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
R = config.RESULTS_DIR
OURS, ART = "#257de0", "#f47230"
TEXT, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
DIVERGING = LinearSegmentedColormap.from_list("div", ["#dc3c3d", "#efefef", "#257de0"])
SEQ = LinearSegmentedColormap.from_list("seq", ["#f4f8fd", "#9dc8f7", "#257de0", "#0f4a96"])
SHORT = {"classical_bagging": "CBag", "decision_tree": "DT", "dagging": "Dagg",
         "random_forest": "RF", "extra_trees": "ET", "random_subspace": "RSub",
         "classical_boosting": "CBoost", "adaboost": "Ada", "catboost": "Cat",
         "xgboost": "XGB", "lightgbm": "LGBM", "logitboost": "Logit",
         "classical_stacking": "CStack", "two_level_stacking": "2-Lvl",
         "multi_level_stacking": "Multi"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": GRID,
                     "axes.labelcolor": TEXT, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False})

res, protocols = integrate.official_results()
order = list(protocols["dataset"])


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("->", OUT / name)


def bars_vs_article():
    by = res.groupby("dataset")[["accuracy", "article_accuracy"]].mean().loc[order] * 100
    x = np.arange(len(order))
    fig, ax = plt.subplots(figsize=(10, 3.6))
    ax.bar(x - 0.2, by["accuracy"], 0.38, color=OURS, label="Nous (protocole retenu)")
    ax.bar(x + 0.2, by["article_accuracy"], 0.38, color=ART, label="Article")
    for i, (o, a) in enumerate(by.values):
        ax.text(i, max(o, a) + 0.8, f"{o - a:+.1f}", ha="center", fontsize=7, color=TEXT)
    ax.set_xticks(x, order)
    ax.set_ylim(50, 105)
    ax.set_ylabel("Accuracy moyenne des 15 modèles (%)")
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower left", ncol=2)
    ax.set_title("Accuracy moyenne par dataset : nous vs article (écart en points au-dessus)",
                 loc="left", color=TEXT, fontsize=10)
    save(fig, "fig1_accuracy_vs_article.png")


def delta_heatmap():
    models = config.MODELS
    d = res.pivot_table(index="dataset", columns="model", values="delta_accuracy")
    d = d.loc[order, models] * 100
    fig, ax = plt.subplots(figsize=(10, 6))
    lim = 20
    im = ax.imshow(d.clip(-lim, lim), cmap=DIVERGING, norm=TwoSlopeNorm(0, -lim, lim), aspect="auto")
    for i in range(d.shape[0]):
        for j in range(d.shape[1]):
            v = d.iat[i, j]
            ax.text(j, i, f"{v:+.0f}" if abs(v) >= 0.5 else "0", ha="center", va="center",
                    fontsize=7, color="white" if abs(v) > 12 else TEXT)
    ax.set_xticks(range(len(models)), [SHORT[m] for m in models], rotation=45, ha="right")
    ax.set_yticks(range(len(order)), order)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.01)
    cb.set_label("Écart d'accuracy, nous - article (points)")
    ax.set_title("Écart d'accuracy par case (bleu : au-dessus de l'article, rouge : en dessous)",
                 loc="left", color=TEXT, fontsize=10)
    save(fig, "fig2_delta_heatmap.png")


def rpi_models():
    t = pd.read_csv(R / "summary" / "table15_rpi_ours.csv", index_col=0).loc["accuracy"]
    a = pd.read_csv(R / "summary" / "table15_rpi_article_same_datasets.csv", index_col=0).loc["accuracy"]
    models = t.sort_values().index
    y = np.arange(len(models))
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.barh(y + 0.2, t[models], 0.38, color=OURS, label="Nous")
    ax.barh(y - 0.2, a[models], 0.38, color=ART, label="Article")
    ax.set_yticks(y, [SHORT[m] for m in models])
    ax.xaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.set_xlabel("RPI (accuracy), 16 datasets")
    ax.legend(frameon=False, loc="lower right")
    ax.set_title("Relative Performance Index par modèle", loc="left", color=TEXT, fontsize=10)
    save(fig, "fig3_rpi_models.png")


def leak_effects():
    def mean(f, ds, **flt):
        r = pd.read_csv(R / f)
        r = r[r["dataset"] == ds]
        for k, v in flt.items():
            r = r[r[k] == v]
        return 100 * r["accuracy"].mean()
    off = res.groupby("dataset")["accuracy"].mean() * 100
    rows = [
        ("D3 doublons", mean("heart_results.csv", "D3", seed=42), mean("heart_results_dedup.csv", "D3")),
        ("D4 variable time", mean("heart_results.csv", "D4"), mean("heart_results_no-time.csv", "D4")),
        ("D7 colonnes HCC/ICC", mean("liver_results.csv", "D7"), mean("liver_results_no-19cols_strict.csv", "D7")),
        ("D8 doublons", mean("diabetes_results.csv", "D8", seed=42), mean("diabetes_results_dedup.csv", "D8")),
        ("D10 doublons", mean("diabetes_results.csv", "D10", seed=42), mean("diabetes_results_dedup.csv", "D10")),
        ("D14 index trié", off["D14"], mean("kidney_results_no-row_id.csv", "D14")),
        ("D15 ordre des lignes", off["D15"], mean("skin_results_no-row_id_no-lesion_id.csv", "D15")),
    ]
    lab = [r[0] for r in rows]
    y = np.arange(len(rows))[::-1]
    fig, ax = plt.subplots(figsize=(7, 3.6))
    for yi, (_, w, wo) in zip(y, rows):
        ax.plot([wo, w], [yi, yi], color=GRID, lw=2, zorder=1)
    ax.scatter([r[1] for r in rows], y, s=60, color=ART, label="Avec la fuite (comme l'article)", zorder=2)
    ax.scatter([r[2] for r in rows], y, s=60, color=OURS, label="Sans la fuite", zorder=2)
    for yi, (_, w, wo) in zip(y, rows):
        ax.text(max(w, wo) + 1, yi, f"{wo - w:+.1f}", va="center", fontsize=8, color=TEXT)
    ax.set_yticks(y, lab)
    ax.set_xlim(55, 108)
    ax.xaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.set_xlabel("Accuracy moyenne des 15 modèles (%)")
    ax.legend(frameon=False, loc="lower left", fontsize=8)
    ax.set_title("Effet des fuites de données découvertes", loc="left", color=TEXT, fontsize=10)
    save(fig, "fig4_leak_effects.png")


def confusion_grid():
    fig, axes = plt.subplots(4, 4, figsize=(11, 11))
    for ax, ds in zip(axes.flat, order):
        g = res[res["dataset"] == ds]
        best = g.loc[g["accuracy"].idxmax()]
        cm = best["confusion_matrix"]
        cm = np.array(ast.literal_eval(cm) if isinstance(cm, str) else cm)
        ax.imshow(cm, cmap=SEQ)
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                ax.text(j, i, int(cm[i, j]), ha="center", va="center", fontsize=8 if cm.shape[0] <= 2 else 6,
                        color="white" if cm[i, j] > cm.max() * 0.6 else TEXT)
        ax.set_title(f"{ds} : {SHORT[best['model']]} ({100 * best['accuracy']:.1f} %)",
                     fontsize=9, color=TEXT)
        ax.set_xticks(range(cm.shape[1]))
        ax.set_yticks(range(cm.shape[0]))
        ax.tick_params(labelsize=6)
        for s in ax.spines.values():
            s.set_visible(False)
    fig.supxlabel("Classe prédite")
    fig.supylabel("Classe réelle")
    fig.suptitle("Matrices de confusion du meilleur modèle par dataset (protocole retenu, jeu de test)",
                 x=0.02, ha="left", fontsize=11, color=TEXT)
    fig.tight_layout()
    save(fig, "fig5_confusion_matrices.png")


def family_bars():
    fam = {m: "Bagging" for m in config.MODELS[:6]}
    fam.update({m: "Boosting" for m in config.MODELS[6:12]})
    fam.update({m: "Stacking" for m in config.MODELS[12:]})
    t = pd.read_csv(R / "summary" / "table15_rpi_ours.csv", index_col=0).loc["accuracy"]
    a = pd.read_csv(R / "summary" / "table15_rpi_article_same_datasets.csv", index_col=0).loc["accuracy"]
    fams = ["Bagging", "Boosting", "Stacking"]
    ours = [t[[m for m in t.index if fam[m] == f]].mean() for f in fams]
    art = [a[[m for m in a.index if fam[m] == f]].mean() for f in fams]
    x = np.arange(3)
    fig, ax = plt.subplots(figsize=(5, 3))
    ax.bar(x - 0.2, ours, 0.38, color=OURS, label="Nous")
    ax.bar(x + 0.2, art, 0.38, color=ART, label="Article")
    for i, (o, ar) in enumerate(zip(ours, art)):
        ax.text(i - 0.2, o + 0.002, f"{o:.3f}", ha="center", fontsize=7, color=TEXT)
        ax.text(i + 0.2, ar + 0.002, f"{ar:.3f}", ha="center", fontsize=7, color=TEXT)
    ax.set_xticks(x, fams)
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("RPI moyen (accuracy)")
    ax.legend(frameon=False)
    ax.set_title("RPI moyen par famille d'ensemble", loc="left", color=TEXT, fontsize=10)
    save(fig, "fig6_rpi_families.png")


if __name__ == "__main__":
    bars_vs_article()
    delta_heatmap()
    rpi_models()
    leak_effects()
    confusion_grid()
    family_bars()
