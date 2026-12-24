"""Construit report/rapport_final.pdf à partir de report/rapport_final.md.

    python scripts/build_report_pdf.py

Mise en forme d'un rapport académique Esprit (même forme que nos rapports de stage) :
Times New Roman 12, texte noir justifié, interligne 1,5, alinéa en début de paragraphe,
titres de chapitre centrés 17 pt gras, en-tête = titre du chapitre (sauf première page du
chapitre), pied de page = filet + numéro de page à droite (romain pour les pages
liminaires), sommaire et listes des figures et des tableaux avec numéros de page,
légendes « Figure c.k : » et « Tableau c.k : » sous chaque figure et chaque tableau.

Étapes : Markdown -> HTML -> PDF par Chrome/Edge headless (2 passes : la 1re repère les
pages, la 2e écrit les numéros dans le sommaire), puis en-têtes et pieds de page ajoutés
avec PyMuPDF.
"""
import re
import shutil
import subprocess
from pathlib import Path

import fitz  # PyMuPDF
import markdown

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report"
SRC = REPORT / "rapport_final.md"
HTML = REPORT / "rapport_final.html"
RAW = REPORT / "rapport_final_raw.pdf"
PDF = REPORT / "rapport_final.pdf"
TIMES = r"C:\Windows\Fonts\times.ttf"
BROWSERS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            "google-chrome", "chromium", "chromium-browser"]
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii"]

CSS = """
@page { size: A4; margin: 25mm 24mm 27mm 25mm; }
@page cover { margin: 0; }
* { color: #000; }
body { font-family: "Times New Roman", Times, serif; font-size: 12pt; line-height: 1.5; margin: 0; }
p { text-align: justify; text-indent: 0.75cm; margin: 0 0 6pt; }
li { text-align: justify; margin-bottom: 2pt; }
li p { text-indent: 0; }
ul { list-style: none; padding-left: 0.75cm; margin: 0 0 6pt; }
ul > li { position: relative; }
ul > li::before { content: "–"; position: absolute; left: -0.5cm; }
ol { padding-left: 1cm; margin: 0 0 6pt; }
em, i { font-style: normal; }
h1.chap { font-size: 17pt; font-weight: bold; text-align: center; margin: 0 0 20pt;
          page-break-before: always; position: relative; line-height: 1.3; }
h1.front { font-size: 17pt; font-weight: bold; text-align: center; margin: 0 0 20pt; }
h2 { font-size: 14pt; font-weight: bold; margin: 16pt 0 8pt; page-break-after: avoid;
     position: relative; }
h3 { font-size: 12pt; font-weight: bold; margin: 12pt 0 6pt; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 10pt 0 2pt; font-size: 10.5pt;
        line-height: 1.25; page-break-inside: avoid; }
th, td { border-top: 0.75pt solid #000; border-bottom: 0.75pt solid #000; padding: 2.5pt 4pt;
         text-align: left; vertical-align: top; font-weight: normal; }
p.cap { text-align: center; text-indent: 0; margin: 4pt 0 14pt; position: relative;
        page-break-before: avoid; }
figure { margin: 12pt 0 14pt; text-align: center; page-break-inside: avoid; position: relative; }
figure img { max-width: 100%; max-height: 190mm; }
figcaption { text-align: center; margin-top: 4pt; }
code { font-family: "Courier New", monospace; font-size: 10.5pt; overflow-wrap: anywhere; }
pre { font-family: "Courier New", monospace; font-size: 9.5pt; line-height: 1.3;
      border-top: 0.75pt solid #000; border-bottom: 0.75pt solid #000; padding: 6pt 0;
      margin: 8pt 0 10pt; page-break-inside: avoid; white-space: pre-wrap; }
pre code { font-size: 9.5pt; }
hr { display: none; }
.page { page-break-after: always; }
.toc-line { display: flex; align-items: baseline; text-indent: 0; text-align: left; margin: 0; }
.toc-line .t { white-space: nowrap; }
.toc-line .t.wrap { white-space: normal; max-width: 88%; }
.toc-line .dots { flex: 1; overflow: hidden; white-space: nowrap; margin: 0 3pt; }
.toc-line .dots::after { content: "........................................................................................................................................................................................................"; }
.toc-line .n { min-width: 14pt; text-align: right; }
.toc-line.l2 { padding-left: 0; }
.refs p { text-indent: 0; }
.refs .ref { display: flex; text-indent: 0; text-align: left; margin: 0 0 4pt; }
.refs .ref .k { min-width: 1.1cm; flex: none; }
.mk { position: absolute; left: 0; top: 0; font-size: 2px; line-height: 1; color: #fff; }
.cover { page: cover; position: relative; width: 210mm; height: 297mm; overflow: hidden;
         page-break-after: always; line-height: 1.3; }
.cover img.bg { position: absolute; left: 0; top: 0; width: 210mm; height: 297mm; }
.cover .band { position: absolute; left: 14mm; right: 8mm; top: 80.5mm; height: 22mm;
               display: flex; flex-direction: column; justify-content: center;
               transform: rotate(0.55deg); }
.cover .band * { color: #fff; }
.cover .band .kicker { font-size: 10pt; letter-spacing: 2px; text-transform: uppercase; }
.cover .band .title { font-size: 19pt; font-weight: bold; margin-top: 2pt; }
.cover .body { position: absolute; left: 72mm; right: 14mm; top: 114mm; font-size: 11.5pt; }
.cover .body p { text-indent: 0; text-align: left; margin: 0 0 3mm; }
.cover .body .lbl { font-weight: bold; margin-top: 6mm; }
.cover .body table { font-size: 11pt; margin: 1mm 0 0; }
"""

COVER = """
<div class="cover">
  <img class="bg" src="assets/esprit_cover.jpg" alt="">
  <div class="band">
    <div class="kicker">Rapport de projet · Machine Learning</div>
    <div class="title">Prédiction de maladies par apprentissage d'ensemble</div>
  </div>
  <div class="body">
    <p>Projet 2 : Apprentissage par ensemble (Ensemble Learning), classification.</p>
    <p>Reproduction et analyse critique de Mahajan et al. (2024), « A comparative evaluation of
    machine learning ensemble approaches for disease prediction using multiple datasets »,
    Health and Technology 14, 597-613.</p>
    <p class="lbl">Réalisé par :</p>
    <table>
      <tr><td>Aziz Mchala</td><td>Maladies cardiaques, intégration</td><td>D1-D4</td></tr>
      <tr><td>Fedi Aguerbaoui</td><td>Maladies du foie</td><td>D5-D7</td></tr>
      <tr><td>Omar Jebali</td><td>Diabète</td><td>D8-D11</td></tr>
      <tr><td>Rami Aggoun</td><td>Maladie rénale chronique</td><td>D12-D14</td></tr>
      <tr><td>Khalil Ben Ezzine<br>Elyesse Ben Moussa</td><td>Maladies de la peau (binôme)</td><td>D15-D16</td></tr>
    </table>
    <p class="lbl">Encadré par :</p>
    <p>Mme Rym Ben Smida</p>
    <p class="lbl">Année universitaire :</p>
    <p>2026-2027</p>
  </div>
</div>
"""

THANKS = """
<div class="page">
  <h1 class="front">Remerciements</h1>
  <p>Nous tenons à remercier Mme Rym Ben Smida pour la qualité de son enseignement en Machine
  Learning, pour le sujet qu'elle nous a proposé et pour ses consignes, qui nous ont poussés à
  aller au-delà de la simple reproduction de résultats et à analyser de façon critique un
  article scientifique publié.</p>
  <p>Nous remercions également les auteurs de l'article de référence et les mainteneurs des
  dépôts Kaggle et UCI Machine Learning Repository, dont les jeux de données publics ont rendu
  ce travail possible, ainsi que les communautés open source de scikit-learn, XGBoost,
  LightGBM et CatBoost.</p>
  <p>Enfin, chaque membre de l'équipe remercie les autres pour leur travail sur leur partie et
  pour l'effort commun d'intégration.</p>
</div>
"""


def chapter_number(title):
    m = re.match(r"Chapitre (\d+) :", title)
    return int(m.group(1)) if m else None


def build_body(md_text):
    """Découpe en chapitres, numérote légendes et titres, renvoie (html, entrées)."""
    md_text = re.sub(r"\A---\n.*?\n---\n", "", md_text, flags=re.S)
    md_text = md_text[md_text.index("## Introduction générale"):]
    parts = re.split(r"^## (.+)$", md_text, flags=re.M)[1:]
    html, toc, figs, tabs = [], [], [], []
    key = 0
    for title, content in zip(parts[0::2], parts[1::2]):
        c = chapter_number(title)
        key += 1
        ck = f"C{key}"
        toc.append(("l1", title, ck))
        h = markdown.markdown(content, extensions=["tables", "fenced_code"])

        def sec(m):
            nonlocal key
            key += 1
            toc.append(("l2", m.group(1), f"S{key}"))
            return f'<h2>@MK:S{key}@{m.group(1)}</h2>'
        h = re.sub(r"<h3>(.*?)</h3>", sec, h)

        def fig(m):
            nonlocal key
            key += 1
            assert c, f"figure hors chapitre numéroté : {title}"
            n = f"{c}.{sum(1 for f in figs if f[0].startswith(f'{c}.')) + 1}"
            figs.append((n, m.group(1), f"F{key}"))
            return (f'<figure>@MK:F{key}@<img src="{m.group(2)}" alt=""><figcaption>Figure {n} : '
                    f"{m.group(1)}</figcaption></figure>")
        h = re.sub(r'<p><img alt="(.*?)" src="(.*?)" ?/?></p>', fig, h)

        def tab(m):
            nonlocal key
            key += 1
            assert c, f"tableau hors chapitre numéroté : {title}"
            n = f"{c}.{sum(1 for t in tabs if t[0].startswith(f'{c}.')) + 1}"
            tabs.append((n, m.group(1), f"T{key}"))
            return f'<p class="cap">@MK:T{key}@Tableau {n} : {m.group(1)}</p>'
        h = re.sub(r"<p>Tableau : (.*?)</p>", tab, h)

        if title.startswith("Références"):
            n = 0

            def ref(m):
                nonlocal n
                n += 1
                return f'<p class="ref"><span class="k">[{n}]</span><span>{m.group(1)}</span></p>'
            h = re.sub(r"<li>(.*?)</li>", ref, h, flags=re.S)
            h = re.sub(r"</?ul>", "", h)
            h = f'<div class="refs">{h}</div>'
        html.append(f'<h1 class="chap">@MK:{ck}@{title}</h1>\n{h}')
    return "\n".join(html), toc, figs, tabs


def front_lists(toc, figs, tabs, pages):
    def line(cls, text, k, wrap=False):
        n = pages.get(k, "")
        return (f'<p class="toc-line {cls}"><span class="t{" wrap" if wrap else ""}">{text}</span>'
                f'<span class="dots"></span><span class="n">{n}</span></p>')
    som = "".join(line(c, t, k) for c, t, k in toc)
    lf = "".join(line("l2", f"Figure {n} : {t}", k, wrap=True) for n, t, k in figs)
    lt = "".join(line("l2", f"Tableau {n} : {t}", k, wrap=True) for n, t, k in tabs)
    return (f'<div class="page"><h1 class="front">Sommaire</h1>{som}</div>'
            f'<div class="page"><h1 class="front">Liste des figures</h1>{lf}</div>'
            f'<div class="page"><h1 class="front">Liste des tableaux</h1>{lt}</div>')


def render(body, toc, figs, tabs, pages, markers):
    b = re.sub(r"@MK:(\w+)@", (lambda m: f'<span class="mk">@@{m.group(1)}@@</span>') if markers
               else "", body)
    HTML.write_text(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{CSS}'
                    f"</style></head><body>{COVER}{THANKS}{front_lists(toc, figs, tabs, pages)}"
                    f"{b}</body></html>", encoding="utf-8")
    exe = next((x for x in BROWSERS if Path(x).exists() or shutil.which(x)), None)
    if exe is None:
        raise SystemExit("Chrome/Edge introuvable.")
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={RAW}", HTML.resolve().as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def locate(keys):
    doc = fitz.open(RAW)
    where = {}
    for i, pg in enumerate(doc):
        for k in re.findall(r"@@(\w+)@@", pg.get_text()):
            where.setdefault(k, i)
    n = len(doc)
    doc.close()
    missing = [k for k in keys if k not in where]
    assert not missing, f"marqueurs introuvables : {missing}"
    return where, n


def main():
    body, toc, figs, tabs = build_body(SRC.read_text(encoding="utf-8"))
    keys = [k for _, _, k in toc] + [k for *_, k in figs] + [k for *_, k in tabs]
    render(body, toc, figs, tabs, {k: "00" for k in keys}, markers=True)
    where, n_pages = locate(keys)
    first = where[toc[0][2]]                       # page de l'introduction générale = 1
    pages = {k: where[k] - first + 1 for k in keys}
    render(body, toc, figs, tabs, pages, markers=False)

    doc = fitz.open(RAW)
    assert len(doc) == n_pages, "la 2e passe a changé la pagination"
    chap_start = {where[k]: t for c, t, k in toc if c == "l1"}
    font = fitz.Font(fontfile=TIMES)
    current = None
    for i, pg in enumerate(doc):
        if i == 0:
            continue                                # page de garde
        w, h = pg.rect.width, pg.rect.height
        num = ROMAN[i - 1] if i < first else str(i - first + 1)
        if i in chap_start:
            current = chap_start[i]
        elif i >= first and current:
            pg.insert_text((71, 50), current, fontsize=11, fontname="tnr", fontfile=TIMES)
            pg.draw_line((70, 56), (w - 69, 56), width=0.6)
        pg.draw_line((70, h - 57), (w - 69, h - 57), width=0.6)
        pg.insert_text((w - 67 - font.text_length(num, 11), h - 42), num, fontsize=11,
                       fontname="tnr", fontfile=TIMES)
    doc.save(PDF, garbage=3, deflate=True)
    doc.close()
    RAW.unlink()
    print(f"-> {PDF} ({n_pages} pages, {len(figs)} figures, {len(tabs)} tableaux)")


if __name__ == "__main__":
    main()
