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
    "D8": {
        "url": "https://archive.ics.uci.edu/static/public/529/early+stage+diabetes+risk+prediction+dataset.zip",
        "type": "zip_csv",
        "zip_member": "diabetes_data_upload.csv",
    },
    "D9": {
        "url": "https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv",
        "type": "csv",
    },
    "D10": {
        "url": "https://raw.githubusercontent.com/bernardtse/diabetes-prediction/master/resources/diabetes_dataset__2019.csv",
        "type": "csv",
    },
    "D11": {
        "url": "https://archive.ics.uci.edu/static/public/329/diabetic+retinopathy+debrecen.zip",
        "type": "arff_zip",
        "zip_member": "messidor_features.arff",
    },
    # Foie : fichiers UCI sans en-tête (noms de colonnes dans convert_liver_raw.py)
    "D5": {
        "url": "https://archive.ics.uci.edu/ml/machine-learning-databases/liver-disorders/bupa.data",
        "type": "headerless", "columns": "D5_COLS",
    },
    "D6": {
        "url": "https://archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+dataset.zip",
        "type": "headerless", "columns": "D6_COLS",
        "zip_member": "Indian Liver Patient Dataset (ILPD).csv",
    },
    "D7": {  # fichier Kaggle en Windows-1252, réécrit en UTF-8
        "url": "https://www.kaggle.com/api/v1/datasets/download/fedesoriano/covid19-effect-on-liver-cancer-prediction-dataset",
        "type": "zip_csv_cp1252", "zip_member": "covid-liver.csv",
    },
    # Peau : un seul fichier de l'archive Kaggle (les images ne sont pas nécessaires)
    "D15": {
        "url": "https://www.kaggle.com/api/v1/datasets/download/kmader/skin-cancer-mnist-ham10000/HAM10000_metadata.csv",
        "type": "csv_maybe_zip",
    },
    "D16": {
        "url": "https://archive.ics.uci.edu/ml/machine-learning-databases/dermatology/dermatology.data",
        "type": "uci_dermatology",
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
        ds_info = DIRECT_SOURCES[dataset_id]
        req = urllib.request.Request(ds_info["url"], headers=req_headers)
        with urllib.request.urlopen(req) as r:
            raw_data = r.read()

        if ds_info["type"] == "zip_csv":
            z = zipfile.ZipFile(io.BytesIO(raw_data))
            out.write_bytes(z.read(ds_info["zip_member"]))
        elif ds_info["type"] == "csv":
            out.write_bytes(raw_data)
        elif ds_info["type"] == "headerless":
            if "zip_member" in ds_info:
                raw_data = zipfile.ZipFile(io.BytesIO(raw_data)).read(ds_info["zip_member"])
            cols = {"D5_COLS": ["mcv", "alkphos", "sgpt", "sgot", "gammagt", "drinks", "selector"],
                    "D6_COLS": ["Age", "Gender", "Total_Bilirubin", "Direct_Bilirubin",
                                "Alkaline_Phosphotase", "Alamine_Aminotransferase",
                                "Aspartate_Aminotransferase", "Total_Protiens", "Albumin",
                                "Albumin_and_Globulin_Ratio", "Dataset"]}[ds_info["columns"]]
            pd.read_csv(io.BytesIO(raw_data), header=None, names=cols).to_csv(out, index=False)
        elif ds_info["type"] == "zip_csv_cp1252":
            raw_data = zipfile.ZipFile(io.BytesIO(raw_data)).read(ds_info["zip_member"])
            out.write_text(raw_data.decode("cp1252"), encoding="utf-8")
        elif ds_info["type"] == "csv_maybe_zip":
            if raw_data[:2] == b"PK":
                z = zipfile.ZipFile(io.BytesIO(raw_data))
                raw_data = z.read(z.namelist()[0])
            out.write_bytes(raw_data)
        elif ds_info["type"] == "uci_dermatology":
            from src.datasets.skin import DERM_COLS
            df_d = pd.read_csv(io.BytesIO(raw_data), header=None, names=DERM_COLS)
            df_d.to_csv(out, index=False)
        elif ds_info["type"] == "arff_zip":
            z = zipfile.ZipFile(io.BytesIO(raw_data))
            content = z.read(ds_info["zip_member"]).decode("utf-8", errors="ignore")
            lines = [l for l in content.splitlines() if l.strip() and not l.startswith("%")]
            data_idx = next(i for i, l in enumerate(lines) if l.strip().lower() == "@data")
            cols = [f"feat_{i}" for i in range(19)] + ["Class"]
            df_arff = pd.read_csv(io.StringIO("\n".join(lines[data_idx + 1:])), header=None, names=cols)
            df_arff.to_csv(out, index=False)
        print(f"[{dataset_id}] téléchargé -> {out}")
    elif "kaggle.com/datasets/" in spec["url"]:
        api = f"https://www.kaggle.com/api/v1/datasets/download/{kaggle_slug(spec['url'])}"
        req = urllib.request.Request(api, headers=req_headers)
        with urllib.request.urlopen(req) as r:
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
