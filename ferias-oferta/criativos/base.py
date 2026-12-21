"""Peças visuais em comum dos criativos (imagens e vídeos) do Férias de Papel.
Usa só páginas reais dos PDFs, renderizadas em alta resolução por gerar-criativos.sh."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
HD = os.environ.get("HD", os.path.join(AQUI, "hd"))
FONTES = os.environ.get("FONTES", os.path.join(AQUI, "fontes"))

AM, VM, PT, BR, AZ, VD = (255, 210, 63), (235, 45, 45), (20, 20, 20), (255, 255, 255), (40, 110, 220), (30, 170, 90)
CINZA = (205, 205, 205)

TIPOS = [("01-Labirintos", "Labirintos", 600), ("02-Caca-palavras", "Caça-palavras", 400),
         ("03-Matematica", "Matemática", 520), ("04-Caligrafia", "Caligrafia", 300),
         ("05-Logica-sequencias", "Lógica e sequências", 300), ("06-Ligue-os-pontos", "Ligue os pontos", 180),
         ("07-Sudoku-infantil", "Sudoku infantil", 300), ("08-Conte-e-escreva", "Conte e escreva", 200),
         ("09-Desenho-espelho", "Desenho espelho", 160), ("10-Jogos-em-familia", "Jogos em família", 60)]
assert sum(t[2] for t in TIPOS) == 3020


def f(nome, tam):
    arq = {"anton": "Anton.woff", "m": "Poppins-500.woff", "b": "Poppins-700.woff", "xb": "Poppins-800.woff"}[nome]
    return ImageFont.truetype(os.path.join(FONTES, arq), tam)


def pagina(chave, larg):
    """Página real com borda fina, cortada no topo para caber na proporção A4."""
    caminho = os.path.join(HD, chave + ".png")
    if not os.path.exists(caminho):
        return None
    im = Image.open(caminho).convert("RGB")
    alt = round(larg * 297 / 210)
    im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS).crop((0, 0, larg, alt))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, larg - 1, alt - 1], outline=(200, 200, 200), width=2)
    return im


def colar(base, im, x, y, giro=0, sombra=28):
    """Cola a página com sombra suave e giro opcional; (x, y) é o centro."""
    if giro:
        im = im.convert("RGBA").rotate(giro, expand=True, resample=Image.BICUBIC)
    else:
        im = im.convert("RGBA")
    sh = Image.new("RGBA", (im.width + sombra * 4, im.height + sombra * 4), (0, 0, 0, 0))
    alfa = im.split()[3].point(lambda a: 140 if a else 0)
    sh.paste((0, 0, 0, 255), (sombra * 2, sombra * 2 + sombra // 2), alfa)
    sh = sh.filter(ImageFilter.GaussianBlur(sombra // 1.4))
    base.alpha_composite(sh, (int(x - sh.width / 2), int(y - sh.height / 2)))
    base.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


def fundo(w, h, cor=PT, brilho=True):
    im = Image.new("RGBA", (w, h), cor + (255,))
    if brilho:
        g = Image.new("L", (w, h), 0)
        ImageDraw.Draw(g).ellipse([-w * .3, -h * .35, w * 1.3, h * .55], fill=60)
        g = g.filter(ImageFilter.GaussianBlur(w // 5))
        im.paste((60, 60, 60, 255), (0, 0), g)
    return im


def texto(d, xy, s, fonte, cor, ancora="la", larg_max=None, espaco=1.0):
    """Escreve com quebra de linha automática; devolve o y logo abaixo."""
    x, y = xy
    linhas = []
    for par in s.split("\n"):
        atual = ""
        for p in par.split(" "):
            teste = (atual + " " + p).strip()
            if larg_max and d.textlength(teste, font=fonte) > larg_max and atual:
                linhas.append(atual)
                atual = p
            else:
                atual = teste
        linhas.append(atual)
    alt = fonte.size * 1.08 * espaco
    for i, l in enumerate(linhas):
        d.text((x, y + i * alt), l, font=fonte, fill=cor, anchor=ancora)
    return y + len(linhas) * alt


def pilula(d, cx, y, s, fonte, fundo_cor, cor, pad=(34, 16), raio=None):
    w = d.textlength(s, font=fonte)
    h = fonte.size + pad[1] * 2
    x0 = cx - w / 2 - pad[0]
    d.rounded_rectangle([x0, y, cx + w / 2 + pad[0], y + h], radius=raio or h // 2, fill=fundo_cor)
    d.text((cx, y + h / 2), s, font=fonte, fill=cor, anchor="mm")
    return y + h


def botao(base, cx, y, s, sub=None, larg=820, cor=VD):
    d = ImageDraw.Draw(base)
    h = 150 if sub else 118
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([cx - larg / 2, y + 14, cx + larg / 2, y + h + 14], 26, fill=cor + (110,))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    d.rounded_rectangle([cx - larg / 2, y, cx + larg / 2, y + h], 26, fill=cor)
    if sub:
        d.text((cx, y + 56), s, font=f("b", 46), fill=BR, anchor="mm")
        d.text((cx, y + 108), sub, font=f("m", 30), fill=(235, 255, 240), anchor="mm")
    else:
        d.text((cx, y + h / 2), s, font=f("b", 46), fill=BR, anchor="mm")
    return y + h


def rodape(base, h_total, cor=CINZA):
    d = ImageDraw.Draw(base)
    d.text((base.width / 2, h_total - 52), "Produto digital (PDF). Nada é enviado pelo correio.", font=f("m", 27), fill=cor, anchor="mm")
