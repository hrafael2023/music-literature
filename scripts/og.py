"""Gera as imagens de compartilhamento (1200x630): og/<slug>.jpg para cada disco de discos.js e
og/site.jpg e og/site-en.jpg para a home, aponta o og:image de disco/<slug>/index.html para elas
e gera as páginas de compartilhamento em inglês (en/disco/<slug>/), que levam à ficha na home em inglês.

Rode de novo depois de atualizar discos.js, capas/ e disco/ (gerados por scripts/gerar_site.py):
    python3 scripts/og.py
Precisa do Pillow (pip install pillow); usa a Avenir Next do macOS e, sem ela, a Helvetica.
"""
import html, json, re, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://hrafael2023.github.io/music-literature/"
W, H = 1200, 630
TILE, INK, INK2, MUTED, ACCENT, LINE = "#f3f4f1", "#16201e", "#3a4542", "#6d7673", "#0e6b4f", "#e2e5e1"
AVENIR = "/System/Library/Fonts/Avenir Next.ttc"

def fonte(peso, tam):
    try: return ImageFont.truetype(AVENIR, tam, index={"bold": 2, "medium": 5, "regular": 7}[peso])
    except OSError: return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", tam, index=1 if peso == "bold" else 0)

def quebra(dr, txt, f, larg, maxl):
    linhas, atual = [], ""
    for p in txt.split():
        t = (atual + " " + p).strip()
        if dr.textlength(t, font=f) <= larg or not atual: atual = t
        else: linhas.append(atual); atual = p
    linhas.append(atual)
    if len(linhas) > maxl:
        linhas = linhas[:maxl]
        while " " in linhas[-1] and dr.textlength(linhas[-1] + "…", font=f) > larg: linhas[-1] = linhas[-1].rsplit(" ", 1)[0]
        linhas[-1] = linhas[-1].rstrip(",;:-–— ") + "…"
    return linhas

def abre(arq):
    return Image.open(RAIZ / "capas" / arq).convert("RGB")

def capa_com_sombra(fundo, arq, x, y, lado):
    im = abre(arq); im.thumbnail((lado, lado), Image.LANCZOS)
    px, py = x + (lado - im.width) // 2, y + (lado - im.height) // 2
    sombra = Image.new("L", fundo.size, 0)
    ImageDraw.Draw(sombra).rectangle((px, py + 14, px + im.width, py + im.height + 14), fill=70)
    fundo.paste(Image.new("RGB", fundo.size, "#000000"), (0, 0), sombra.filter(ImageFilter.GaussianBlur(18)))
    fundo.paste(im, (px, py))

def junta(l):
    return l[0] if len(l) == 1 else ", ".join(l[:-1]) + " & " + l[-1]

def og_disco(d, destino):
    img = Image.new("RGB", (W, H), TILE); dr = ImageDraw.Draw(img)
    capa_com_sombra(img, d["img"], 60, 60, 510)
    x, larg = 630, W - 630 - 60
    dr.text((x, 78), "DISCOGRAFIA DA LITERATURA BRASILEIRA", font=fonte("bold", 19), fill=ACCENT)
    a = d["autores"] or ["Vários autores"]
    opcoes = ([junta(a)] if len(a) <= 3 else []) + ([f"{', '.join(a[:2])} & mais {len(a) - 2} autores"] if len(a) > 2 else []) \
        + ([f"{a[0]} & mais {len(a) - 1} autor{'es' if len(a) > 2 else ''}"] if len(a) > 1 else [])
    cabe = lambda t, f: len(quebra(dr, t, f, larg, 9)) <= 2
    quem, fj = next(((t, fonte("bold", tam)) for t in opcoes for tam in ((54, 44, 40, 36, 34) if t == opcoes[0] else (44, 40)) if len(t) > 22 or tam == 54 if cabe(t, fonte("bold", tam))),
                    (opcoes[-1], fonte("bold", 40)))
    y = 128
    for l in quebra(dr, quem, fj, larg, 2):
        dr.text((x, y), l, font=fj, fill=INK); y += int(fj.size * 1.18)
    y += 14
    ft = fonte("medium", 30)
    for l in quebra(dr, d["titulo"], ft, larg, 5 if y < 260 else 4):
        dr.text((x, y), l, font=ft, fill=INK2); y += 42
    meta = " · ".join(v for v in (d["gravadora"], d["codigo"], str(d["ano"] or "sem data"), (d["fmt"] or "").replace('"', "”")) if v)
    dr.line((x, 512, W - 60, 512), fill=LINE, width=2)
    fm = fonte("regular", 22)
    dr.text((x, 530), quebra(dr, meta, fm, larg, 1)[0], font=fm, fill=MUTED)
    img.save(destino, quality=86, optimize=True)

def og_site(discos, destino, en=False):
    img = Image.new("RGB", (W, H), TILE); dr = ImageDraw.Draw(img)
    lado, gap, x0, y0 = 160, 18, 640, 54
    quadradas = [d["img"] for d in discos if (lambda im: abs(im.width - im.height) <= 0.03 * im.width)(Image.open(RAIZ / "capas" / d["img"]))]
    passo = max(1, len(quadradas) // 9)
    for i, arq in enumerate(quadradas[::passo][:9]):
        im = abre(arq).resize((lado, lado), Image.LANCZOS)
        img.paste(im, (x0 + (i % 3) * (lado + gap), y0 + (i // 3) * (lado + gap)))
    x = 60
    rot, l1, l2, sub, nd = (("7”, 10” AND 12” RECORDS", "Brazilian Literature", "Discography",
        "Records of poems, short stories and plays in Portuguese, in the voices of the authors themselves and of other performers.", "records") if en else
        ("DISCOS DE 7”, 10” E 12”", "Discografia da", "Literatura Brasileira",
        "Discos com poemas, contos e peças em português, na voz dos próprios autores e de outros intérpretes.", "discos"))
    dr.text((x, 120), rot, font=fonte("bold", 19), fill=ACCENT)
    tam = 62
    while max(dr.textlength(t, font=fonte("bold", tam)) for t in (l1, l2)) > 540: tam -= 2
    fj = fonte("bold", tam)
    dr.text((x, 160), l1, font=fj, fill=INK); dr.text((x, 160 + int(tam * 1.23)), l2, font=fj, fill=INK)
    ft = fonte("medium", 26); y = 342
    for l in quebra(dr, sub, ft, 520, 4):
        dr.text((x, y), l, font=ft, fill=INK2); y += 38
    dr.text((x, 540), f"{len(discos)} {nd}", font=fonte("regular", 22), fill=MUTED)
    img.save(destino, quality=86, optimize=True)

src = (RAIZ / "discos.js").read_text(encoding="utf-8")
ini = src.index("const DISCOS = ") + len("const DISCOS = ")
discos = json.loads(src[ini:src.index("];", ini) + 1])

pasta = RAIZ / "og"
shutil.rmtree(pasta, ignore_errors=True); pasta.mkdir()
NOME_EN = "Brazilian Literature Discography"
e = lambda x: html.escape(x, quote=True)
def pagina_en(d):
    a = d["autores"] or ["Various authors"]
    tit = f'{d["titulo"]} — {", ".join(a) if len(a) <= 3 else a[0] + " and " + str(len(a) - 1) + " other authors"}'
    desc = " · ".join(str(v) for v in (d["gravadora"], d["codigo"], d["ano"] or "undated") if v)
    s = d["slug"]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tit)} · {NOME_EN}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="music.album">
<meta property="og:site_name" content="{NOME_EN}">
<meta property="og:title" content="{e(tit)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}en/disco/{s}/">
<meta property="og:image" content="{SITE}og/{s}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}en/#{s}">
<meta http-equiv="refresh" content="0; url=../../#{s}">
<script>location.replace("../../#{s}");</script>
</head>
<body><p><a href="../../#{s}">{e(tit)}</a></p></body>
</html>
"""
pasta_en = RAIZ / "en" / "disco"
shutil.rmtree(pasta_en, ignore_errors=True)
paginas = 0
for d in discos:
    (pasta_en / d["slug"]).mkdir(parents=True)
    (pasta_en / d["slug"] / "index.html").write_text(pagina_en(d), encoding="utf-8")
    og_disco(d, pasta / f"{d['slug']}.jpg")
    pag = RAIZ / "disco" / d["slug"] / "index.html"
    if pag.exists():
        h = pag.read_text(encoding="utf-8")
        h = re.sub(r'<meta property="og:image(:width|:height)?" content="[^"]*">\n', "", h)
        h = h.replace('<meta name="twitter:card"', f'<meta property="og:image" content="{SITE}og/{d["slug"]}.jpg">\n'
                      '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card"', 1)
        pag.write_text(h, encoding="utf-8"); paginas += 1
og_site(discos, pasta / "site.jpg")
og_site(discos, pasta / "site-en.jpg", en=True)
print(f"{len(discos) + 2} imagens em og/, {paginas} páginas em disco/ apontando para elas, {len(discos)} páginas em en/disco/")
