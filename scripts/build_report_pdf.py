"""Construit report/rapport_final.pdf à partir de report/rapport_final.md.

    python scripts/build_report_pdf.py

Markdown -> HTML (paquet `markdown`) -> PDF par Chrome/Edge headless (aucune dépendance LaTeX).
"""
import re
import shutil
import subprocess
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "report" / "rapport_final.md"
HTML = ROOT / "report" / "rapport_final.html"
PDF = ROOT / "report" / "rapport_final.pdf"
BROWSERS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            "google-chrome", "chromium", "chromium-browser"]

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "Segoe UI", "DejaVu Sans", Arial, sans-serif; font-size: 10.2pt;
       line-height: 1.45; color: #191919; }
h1 { font-size: 20pt; margin: 0 0 6pt; line-height: 1.2; }
h2 { font-size: 14pt; margin-top: 18pt; padding-bottom: 3pt; border-bottom: 1.5px solid #257de0;
     page-break-after: avoid; }
h2.break { page-break-before: always; }
h3 { font-size: 11.5pt; margin-top: 12pt; page-break-after: avoid; }
p, li { text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 8.6pt;
        page-break-inside: avoid; }
th, td { border: 1px solid #d9d9d9; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #eef4fc; }
code { font-family: Consolas, "DejaVu Sans Mono", monospace; font-size: 8.8pt;
       background: #f3f3f3; padding: 0 2px; border-radius: 2px; }
pre { background: #f6f6f6; padding: 6pt 8pt; font-size: 8.4pt; line-height: 1.3;
      border-radius: 3px; page-break-inside: avoid; }
pre code { background: none; padding: 0; }
img { display: block; max-width: 100%; margin: 8pt auto; page-break-inside: avoid; }
img[src*="fig5"] { max-height: 225mm; }
hr { border: none; border-top: 1px solid #d9d9d9; margin: 12pt 0; }
@page cover { size: A4; margin: 0; }
.cover { page: cover; position: relative; width: 210mm; height: 297mm; overflow: hidden;
         page-break-after: always; }
.cover img.bg { position: absolute; left: 0; top: 0; width: 210mm; height: 297mm; margin: 0;
                max-width: none; }
.cover .band { position: absolute; left: 14mm; right: 8mm; top: 80.5mm; height: 22mm;
               display: flex; flex-direction: column; justify-content: center;
               color: #fff; transform: rotate(0.55deg); }
.cover .band .kicker { font-size: 8.5pt; letter-spacing: 2.5px; text-transform: uppercase;
                       opacity: .85; }
.cover .band h1 { font-size: 17pt; margin: 2pt 0 0; color: #fff; line-height: 1.15; }
.cover .body { position: absolute; left: 72mm; right: 14mm; top: 116mm; color: #1f1f1f; }
.cover .body .sub { font-size: 10.5pt; color: #333; text-align: left; margin: 0 0 9mm; }
.cover .body h3 { font-size: 9pt; letter-spacing: 1.5px; text-transform: uppercase; color: #8e1b14;
                  margin: 0 0 2mm; }
.cover .body table { width: 100%; font-size: 9.5pt; margin: 0 0 8mm; background: rgba(255,255,255,.75); }
.cover .body th { background: #f3e3e1; }
.cover .body .meta { font-size: 9.5pt; line-height: 1.7; }
.toc ol { line-height: 1.9; font-size: 11pt; }
"""

COVER = """
<div class="cover">
  <img class="bg" src="assets/esprit_cover.jpg" alt="">
  <div class="band">
    <div class="kicker">Rapport de projet · Machine Learning</div>
    <h1>Prédiction de maladies par apprentissage d'ensemble</h1>
  </div>
  <div class="body">
    <p class="sub">Projet 2 : Apprentissage par ensemble (Ensemble Learning), classification.<br>
    Reproduction et analyse critique de Mahajan et al. (2024), <i>A comparative evaluation of
    machine learning ensemble approaches for disease prediction using multiple datasets</i>,
    Health and Technology 14, 597-613.</p>
    <h3>Réalisé par</h3>
    <table>
      <tr><th>Membre</th><th>Partie</th><th>Datasets</th></tr>
      <tr><td>Aziz Mchala</td><td>Maladies cardiaques, intégration</td><td>D1-D4</td></tr>
      <tr><td>Fedi</td><td>Maladies du foie</td><td>D5-D7</td></tr>
      <tr><td>Omar Jebali</td><td>Diabète</td><td>D8-D11</td></tr>
      <tr><td>Rami Aggoun</td><td>Maladie rénale chronique</td><td>D12-D14</td></tr>
      <tr><td>Khalil, Elyesse</td><td>Maladies de la peau (binôme)</td><td>D15-D16</td></tr>
    </table>
    <h3>Encadré par</h3>
    <div class="meta">Mme Rym Ben Smida</div>
    <div class="meta" style="margin-top:6mm">Méthodologie : CRISP-DM<br>
    Code : github.com/AzizMchala/ML-Disease-Prediction (branche main)<br>
    Année universitaire 2026-2027</div>
  </div>
</div>
<div class="toc" style="page-break-after: always">
  <h2>Sommaire</h2>
  <ol>
    <li>Introduction</li><li>État de l'art</li><li>Description des jeux de données</li>
    <li>Méthodologie</li><li>Implémentation</li><li>Expérimentations</li>
    <li>Résultats et discussion</li><li>Conclusion</li><li>Références bibliographiques</li>
  </ol>
</div>
"""


def main():
    text = SRC.read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)   # front matter
    text = text.split("\n## 1. Introduction", 1)[1]               # la couverture remplace l'en-tête
    body = markdown.markdown("## 1. Introduction" + text, extensions=["tables", "fenced_code"])
    for n in ():                                                   # sauts de page forcés : aucun (texte continu)
        body = body.replace(f"<h2>{n}. ", f'<h2 class="break">{n}. ', 1)
    HTML.write_text(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
                    f"<style>{CSS}</style></head><body>{COVER}{body}</body></html>", encoding="utf-8")
    exe = next((b for b in BROWSERS if Path(b).exists() or shutil.which(b)), None)
    if exe is None:
        raise SystemExit("Chrome/Edge introuvable : ouvrir report/rapport_final.html et imprimer en PDF.")
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={PDF}", HTML.resolve().as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("->", PDF)


if __name__ == "__main__":
    main()
