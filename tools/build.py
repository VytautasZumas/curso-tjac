#!/usr/bin/env python3
"""Monta dia-0N/index.html a partir de src/dia-0N (deck.json, deck.css, slides/*.html).

Uso:  python3 tools/build.py            (monta os dois dias)

As imagens e vídeos ficam em dia-0N/assets/<id>.<ext>; nos slides o endereço
/_blob/<id> é trocado por assets/<id>.<ext>. O link do slide "troco-lab" é
apontado para o laboratório hospedado no próprio site.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAB_URL = "../laboratorio-troco/"
PDF_PATH = "pdf/criptoativos-tjac-dias-1-e-2.pdf"  # gerado por tools/pdf/ (ver README)
ASIDE = re.compile(r"\s*<aside\b.*?</aside>", re.S | re.I)
OLD_LAB = re.compile(r"https://claude\.ai/artifact/Ro4SXcd1AB1qTZv49hWW1E")


def build(day):
    src = os.path.join(ROOT, "src", day)
    out = os.path.join(ROOT, day)
    deck = json.load(open(os.path.join(src, "deck.json"), encoding="utf-8"))
    css = open(os.path.join(src, "deck.css"), encoding="utf-8").read()
    assets = {}
    adir = os.path.join(out, "assets")
    for f in os.listdir(adir):
        assets[f.split(".")[0]] = "assets/" + f

    def blob(m):
        bid = m.group(1)
        if bid not in assets:
            sys.exit(f"{day}: falta o arquivo de /_blob/{bid} em {adir}")
        return assets[bid]

    slides = []
    for sid in deck["order"]:
        path = os.path.join(src, "slides", sid + ".html")
        s = open(path, encoding="utf-8").read()
        # As notas do professor não vão para o site (nem para o fonte público)
        clean = ASIDE.sub("", s)
        if clean != s:
            open(path, "w", encoding="utf-8").write(clean)
            s = clean
        s = re.sub(r"/_blob/([0-9a-f]+)", blob, s)
        if sid == "troco-lab" or "Ro4SXcd1AB1qTZv49hWW1E" in s:
            s = OLD_LAB.sub(LAB_URL, s)
            s = s.replace("claude.ai/artifact/Ro4SXcd1AB1qTZv49hWW1E", "Laboratório do troco (clique para abrir)")
        slides.append(s.strip())
    css = re.sub(r"/_blob/([0-9a-f]+)", blob, css)

    fonts = "\n".join(
        f'<link rel="stylesheet" href="{html.escape(f["href"])}">'
        for f in deck.get("faces", {}).values() if f.get("href")
    )
    title = deck.get("title", day)
    page = TEMPLATE.replace("%%TITLE%%", html.escape(title)) \
        .replace("%%FONTS%%", fonts) \
        .replace("%%DECKCSS%%", css) \
        .replace("%%SLIDES%%", "\n".join(slides))
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
    print(f"{day}: {len(slides)} slides")


TEMPLATE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "viewer.html"), encoding="utf-8").read()

def build_home():
    page = open(os.path.join(ROOT, "tools", "home.html"), encoding="utf-8").read()
    for n, day in (("1", "dia-01"), ("2", "dia-02")):
        deck = json.load(open(os.path.join(ROOT, "src", day, "deck.json"), encoding="utf-8"))
        order = deck["order"]
        secs = sorted((order.index(v["start"]) + 1, v["description"]) for v in deck["sections"].values()
                      if v["start"] in order and v["start"] != "capa")
        if day == "dia-02":  # na abertura, o Dia 2 segue o padrão "Bloco N" do Dia 1
            secs = [(i, d.replace("Módulo 3:", "Bloco 1:").replace("Módulo 4:", "Bloco 2:")) for i, d in secs]
        items = "".join(f'<li><a href="{day}/#{i}"><span>slide {i}</span>{html.escape(d)}</a></li>' for i, d in secs)
        page = page.replace("%%N" + n + "%%", str(len(order))).replace("%%S" + n + "%%", items)
    total = 0
    for day in ("dia-01", "dia-02"):
        total += len(json.load(open(os.path.join(ROOT, "src", day, "deck.json"), encoding="utf-8"))["order"])
    pdf = os.path.join(ROOT, PDF_PATH)
    mb = f"{os.path.getsize(pdf) / 1e6:.0f} MB".replace(".", ",") if os.path.exists(pdf) else ""
    page = page.replace("%%PDF%%", PDF_PATH).replace("%%NT%%", str(total)).replace("%%PDFMB%%", mb)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
    print("index.html")


if __name__ == "__main__":
    for d in sys.argv[1:] or ["dia-01", "dia-02"]:
        build(d)
    build_home()
