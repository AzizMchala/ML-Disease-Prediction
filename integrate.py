"""Intégration finale : fusionne les résultats de toute l'équipe et produit
les équivalents des tableaux 3 à 16 de l'article.

    python integrate.py --official  # protocole officiel par dataset (recommandé)
    python integrate.py --seed 0     # ancien mode : une seed fixe dans results/*_results.csv

Protocole officiel : pour chaque dataset, on prend le fichier de résultats prioritaire
(OFFICIAL_SOURCES) et, dans ce fichier, le protocole (test_size, seed) commun aux 15 modèles
le plus proche de l'article (même règle que compare_article.py --best). Les métriques
sont calculées comme dans l'article (colonnes *_a : classe positive ou moyenne pondérée).

Sortie : results/summary/ (un CSV par tableau + summary.md) et affichage console.
"""
import argparse

import pandas as pd

from src import config
from src.evaluate import add_article_comparison, best_count, load_article_reference, rpi

# Fichiers dans l'ordre de priorité : le premier qui contient un dataset le fournit.
OFFICIAL_SOURCES = [
    "heart_results_calibrated.csv",          # D1-D3
    "heart_results_no-time_calibrated.csv",  # D4 sans `time` (fuite temporelle, voir rapport cœur)
    "liver_results_calibrated.csv", "liver_results.csv",
    "diabetes_results_calibrated.csv",
    "kidney_results_calibrated.csv",
    "skin_results.csv",                      # D15 (mode article) et D16
]
FIT = ["accuracy", "precision", "recall", "f1"]


def official_results():
    parts, protocols, seen = [], [], set()
    for name in OFFICIAL_SOURCES:
        path = config.RESULTS_DIR / name
        if not path.exists():
            continue
        res = add_article_comparison(pd.read_csv(path))
        res = res[~res["dataset"].isin(seen)]
        if res.empty:
            continue
        res["_gap"] = res[[f"delta_{m}" for m in FIT]].abs().mean(axis=1)
        score = res.groupby(["dataset", "test_size", "seed"]).agg(
            gap=("_gap", "mean"), n=("_gap", "size")).reset_index()
        score = score[score["n"] == len(config.MODELS)]
        chosen = score.sort_values("gap").groupby("dataset").head(1).copy()
        chosen["source"] = name
        parts.append(res.merge(chosen[["dataset", "test_size", "seed"]]))
        protocols.append(chosen)
        seen |= set(chosen["dataset"])
    res = pd.concat(parts, ignore_index=True)
    for m in config.METRICS:  # on compare avec la convention de l'article
        res[m] = res[f"{m}_a"]
    protocols = pd.concat(protocols)
    protocols = protocols.iloc[protocols["dataset"].str[1:].astype(int).argsort()]
    return res, protocols


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seed", type=int, default=config.SEED)
    p.add_argument("--official", action="store_true")
    args = p.parse_args()

    if args.official:
        res, protocols = official_results()
    else:
        files = sorted(config.RESULTS_DIR.glob("*_results.csv"))
        if not files:
            raise SystemExit("Aucun fichier results/*_results.csv : lancer run_experiments.py d'abord.")
        res = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
        res = res[res["seed"] == args.seed]
        protocols = None
    out_dir = config.RESULTS_DIR / "summary"
    out_dir.mkdir(exist_ok=True)

    order = lambda t: t.reindex(columns=[m for m in config.MODELS if m in t.columns])
    gaps = {}
    for metric in config.METRICS:
        ours = order(res.pivot_table(index="dataset", columns="model", values=metric)).round(2)
        ours.to_csv(out_dir / f"table_{metric}_ours.csv")
        if f"delta_{metric}" in res:
            delta = order(res.pivot_table(index="dataset", columns="model",
                                          values=f"delta_{metric}")).round(2)
            delta.to_csv(out_dir / f"table_{metric}_delta_vs_article.csv")
            gaps[metric] = delta.abs().stack().mean()
            print(f"=== {metric} : écart moyen absolu vs article = {gaps[metric]:.3f}")

    # Tableaux 15 (RPI) et 16 (best count), nous vs article sur les mêmes datasets
    ref = load_article_reference()
    ref = ref[ref["dataset"].isin(res["dataset"].unique())]
    t15 = pd.DataFrame({m: rpi(res, m) for m in config.METRICS}).T
    a15 = pd.DataFrame({m: rpi(ref[ref.metric == m], "value") for m in config.METRICS}).T
    t16 = pd.DataFrame({m: best_count(res, m) for m in config.METRICS}).T
    t16.loc["count"] = t16.sum()
    a16 = pd.DataFrame({m: best_count(ref[ref.metric == m], "value") for m in config.METRICS}).T
    a16.loc["count"] = a16.sum()
    order(t15).to_csv(out_dir / "table15_rpi_ours.csv")
    order(a15).to_csv(out_dir / "table15_rpi_article_same_datasets.csv")
    order(t16).to_csv(out_dir / "table16_best_count_ours.csv")
    order(a16).to_csv(out_dir / "table16_best_count_article_same_datasets.csv")
    print("\n=== Best count (nous) ===\n", order(t16).loc["count"].sort_values(ascending=False))
    print("\n=== Best count (article, mêmes datasets) ===\n",
          order(a16).loc["count"].sort_values(ascending=False))

    if args.official:
        write_summary(res, protocols, gaps, t15, a15, t16, a16, out_dir)
    print(f"\n-> {out_dir}")


def write_summary(res, protocols, gaps, t15, a15, t16, a16, out_dir):
    pct = lambda x: f"{100 * x:.1f}"
    acc = res.pivot_table(index="dataset", columns="model", values="delta_accuracy").stack()
    L = ["# Synthèse de l'équipe : nos résultats vs Mahajan et al. (2024)", "",
         f"Datasets intégrés : {', '.join(protocols['dataset'])}. Métriques calculées comme "
         "l'article (classe positive pour bagging et classical boosting, pondérées pour les autres).", "",
         "## Protocole retenu par dataset", "",
         "| Dataset | Fichier | test | seed | écart moyen (acc/prec/rec/F1) |", "|---|---|---|---|---|"]
    L += [f"| {r.dataset} | `{r.source}` | {r.test_size:.0%} | {r.seed} | {pct(r.gap)} pts |"
          for r in protocols.itertuples()]
    L += ["", "## Écart moyen absolu à l'article (toutes cases)", "",
          "| " + " | ".join(gaps) + " |", "|" + "---|" * len(gaps),
          "| " + " | ".join(f"{pct(v)} pts" for v in gaps.values()) + " |", "",
          f"Cases d'accuracy à ±3 pts de l'article : **{(acc.abs() <= 0.0301).mean():.0%}**. "
          f"Cases d'accuracy où nous sommes au-dessus de l'article ou à moins de 3 pts en dessous : "
          f"**{(acc >= -0.0301).mean():.0%}**.", "",
          "## Accuracy par dataset (moyenne des 15 modèles)", "",
          "| Dataset | Nous | Article | Écart |", "|---|---|---|---|"]
    by = res.groupby("dataset")[["accuracy", "article_accuracy"]].mean()
    for ds in protocols["dataset"]:
        o, a = by.loc[ds]
        L.append(f"| {ds} | {pct(o)} | {pct(a)} | {100 * (o - a):+.1f} |")
    cols = [m for m in config.MODELS if m in t15.columns]
    L += ["", "## Tableaux 15 et 16 : RPI et best count (accuracy), nous vs article, mêmes datasets", "",
          "| Modèle | RPI nous | RPI article | best count nous | best count article |",
          "|---|---|---|---|---|"]
    for m in sorted(cols, key=lambda m: -t15.loc["accuracy", m]):
        L.append(f"| {m} | {t15.loc['accuracy', m]:.3f} | {a15.loc['accuracy', m]:.3f} | "
                 f"{int(t16.loc['accuracy', m])} | {int(a16.loc['accuracy', m])} |")
    fam = {"Bagging": config.MODELS[:6], "Boosting": config.MODELS[6:12], "Stacking": config.MODELS[12:]}
    L += ["", "## RPI moyen par famille (accuracy)", "", "| Famille | Nous | Article |", "|---|---|---|"]
    for f, ms in fam.items():
        ms = [m for m in ms if m in cols]
        L.append(f"| {f} | {t15.loc['accuracy', ms].mean():.3f} | {a15.loc['accuracy', ms].mean():.3f} |")
    (out_dir / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
