"""Télécharge les datasets publics Kaggle déclarés dans src/datasets/*.py.

    python download_data.py D1 D2 D3 D4
    python download_data.py --all

Les CSV ne sont pas versionnés (licences Kaggle) : chacun les retélécharge avec ce script.
Le premier fichier de "files" est le nom local attendu (D1.csv...).
"""
import argparse
import io
import urllib.request
import zipfile

from src import config
from src.datasets import REGISTRY, check_against_article

import pandas as pd


DIRECT_SOURCES = {
    "D15": {
        "url": "https://raw.githubusercontent.com/uyxela/Skin-Lesion-Classifier/master/HAM10000_metadata.csv",
        "type": "csv",
    },
    "D16": {
        "url": "https://archive.ics.uci.edu/ml/machine-learning-databases/dermatology/dermatology.data",
        "type": "dermatology_data",
    },
}


def kaggle_slug(url: str) -> str:
    return url.split("kaggle.com/datasets/")[1].strip("/")


def download(dataset_id: str):
    spec = REGISTRY[dataset_id]
    out = config.DATA_DIR / spec["disease"] / spec["files"][0]
    if out.exists():
        print(f"[{dataset_id}] déjà présent : {out}")
        df = pd.read_csv(out)
        df.columns = [c.strip() for c in df.columns]
        if "transform" in spec:
            df = spec["transform"](df)
        check_against_article(dataset_id, df, spec["target"])
        return

    out.parent.mkdir(parents=True, exist_ok=True)
    req_headers = {"User-Agent": "Mozilla/5.0"}

    if dataset_id in DIRECT_SOURCES:
        src_info = DIRECT_SOURCES[dataset_id]
        req = urllib.request.Request(src_info["url"], headers=req_headers)
        with urllib.request.urlopen(req) as r:
            raw_data = r.read()
        if src_info["type"] == "csv":
            out.write_bytes(raw_data)
        elif src_info["type"] == "dermatology_data":
            from src.datasets.skin import D16_COLUMNS
            df_raw = pd.read_csv(io.BytesIO(raw_data), header=None, names=D16_COLUMNS)
            df_raw.to_csv(out, index=False)
        print(f"[{dataset_id}] téléchargé -> {out}")
    elif "kaggle.com/datasets/" in spec["url"]:
        api = f"https://www.kaggle.com/api/v1/datasets/download/{kaggle_slug(spec['url'])}"
        with urllib.request.urlopen(api) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
        csvs = [n for n in z.namelist() if n.lower().endswith(".csv")]
        member = spec.get("zip_member", csvs[0])
        out.write_bytes(z.read(member))
        print(f"[{dataset_id}] {member} -> {out}")
    else:
        print(f"[{dataset_id}] source non Kaggle, télécharger à la main : {spec['url']}")
        return

    df = pd.read_csv(out)
    df.columns = [c.strip() for c in df.columns]
    if "transform" in spec:
        df = spec["transform"](df)
    check_against_article(dataset_id, df, spec["target"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("datasets", nargs="*")
    p.add_argument("--all", action="store_true")
    a = p.parse_args()
    for ds in (REGISTRY if a.all else a.datasets):
        download(ds)
