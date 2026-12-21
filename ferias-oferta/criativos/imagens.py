"""Gera os criativos de imagem: 6 modelos x 2 formatos (feed 1080x1350 e stories 1080x1920)."""
import os, sys
from PIL import ImageDraw
from base import *

SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "saida", "imagens")
os.makedirs(SAIDA, exist_ok=True)
W = 1080


def titulo_numero(d, y, numero, resto, tam=150, cor_num=AM):
    d.text((W / 2, y), numero, font=f("anton", int(tam * 1.35)), fill=cor_num, anchor="ma")
    return texto(d, (W / 2, y + tam * 1.42), resto, f("anton", int(tam * .62)), BR, "ma", W - 140)


def c1_gancho(H):
    im = fundo(W, H); d = ImageDraw.Draw(im)
    y = 70 if H < 1500 else 150
    y = pilula(d, W / 2, y, "Antes de entregar o celular de novo…", f("b", 34), AM, PT) + 36
    y = titulo_numero(d, y, "+3.000", "atividades para\nimprimir nas férias", 130 if H > 1500 else 112)
    cy = y + (215 if H < 1500 else 470)
    larg = 270 if H < 1500 else 400
    for chave, dx, g in [("03-Matematica-p2", -250, 9), ("07-Sudoku-infantil-p2", 250, -9), ("01-Labirintos-p2", 0, 0)]:
        colar(im, pagina(chave, larg), W / 2 + dx, cy + (0 if dx == 0 else 40), g)
    d = ImageDraw.Draw(im)
    yb = H - (330 if H < 1500 else 470)
    pilula(d, W / 2, yb - 90, "a partir de R$ 15,90   |   pagamento único", f("b", 34), PT, AM, (30, 12))
    botao(im, W / 2, yb, "Quero as atividades", "PDF no seu e-mail logo após a compra")
    rodape(im, H); return im


def c2_centavo(H):
    im = fundo(W, H); d = ImageDraw.Draw(im)
    y = 80 if H < 1500 else 170
    y = texto(d, (W / 2, y), "Menos de 1 centavo\npor atividade", f("anton", 108), BR, "ma") + 30
    d.text((W / 2, y), "Faça a conta do Plano Completo:", font=f("m", 36), fill=CINZA, anchor="ma")
    y += 90
    caixa_h = 430 if H < 1500 else 470
    d.rounded_rectangle([90, y, W - 90, y + caixa_h], 34, fill=BR)
    linhas = [("R$ 22,90", PT, 100), ("÷ 3.020 atividades", (90, 90, 90), 56), ("= R$ 0,0076 cada", VM, 84)]
    yy = y + 40
    for s, cor, t in linhas:
        fonte = f("anton", t)
        d.text((W / 2, yy), s, font=fonte, fill=cor, anchor="ma")
        yy += t * 1.35 + (14 if t < 80 else 24)
    y += caixa_h + 50
    if H > 1500:
        for i, (chave, *_ ) in enumerate(TIPOS[:4]):
            colar(im, pagina(chave + "-p2", 200), 170 + i * 247, y + 150, [-5, 3, -3, 5][i], 16)
        d = ImageDraw.Draw(im)
    if H < 1500: texto(d, (W / 2, H - 330 - 90), "10 tipos de atividade. Preto e branco.\nImprime quantas vezes quiser.", f("m", 34), CINZA, "ma", espaco=1.15)
    botao(im, W / 2, H - (330 if H < 1500 else 470), "Ver os planos", "Completo R$ 22,90  |  Básico R$ 15,90")
    rodape(im, H); return im


def c3_tipos(H):
    im = fundo(W, H); d = ImageDraw.Draw(im)
    y = 60 if H < 1500 else 150
    y = texto(d, (W / 2, y), "10 tipos de atividade\nem um só pacote", f("anton", 92), BR, "ma") + 30
    col = 5 if H < 1500 else 3
    larg = 176 if H < 1500 else 228
    alt = round(larg * 297 / 210)
    gx = (W - col * larg) / (col + 1)
    leg = 74
    for i, (chave, nome, q) in enumerate(TIPOS):
        cx = gx + larg / 2 + (i % col) * (larg + gx)
        cy = y + alt / 2 + (i // col) * (alt + leg + 16)
        pg = pagina(chave + "-p2", larg)
        if pg is None:
            if H > 1500: continue
            d.rounded_rectangle([cx - larg / 2, cy - alt / 2, cx + larg / 2, cy + alt / 2], 10, outline=AM, width=3)
            texto(d, (cx, cy - 50), "Jogos\nem família", f("anton", 38), AM, "ma")
        else:
            colar(im, pg, cx, cy, 0, 10)
        d = ImageDraw.Draw(im)
        fn = f("b", 22 if H < 1500 else 25)
        texto(d, (cx, cy + alt / 2 + 10), nome, fn, BR, "ma", larg + gx - 6, .95)
        d.text((cx, cy + alt / 2 + 10 + (fn.size * 2.1 if d.textlength(nome, font=fn) > larg + gx - 6 else fn.size * 1.15)), f"{q}", font=f("b", 22), fill=AM, anchor="ma")
    rows = (len(TIPOS) + col - 1) // col if H < 1500 else 3
    y = y + rows * (alt + leg + 16) + 10
    msg = "Total: 3.020 atividades" if H < 1500 else "+ Jogos em família (60)  =  3.020 atividades"
    d.text((W / 2, y), msg, font=f("b", 36), fill=AM, anchor="ma")
    botao(im, W / 2, H - (290 if H < 1500 else 250), "Quero as 3.020 atividades", "Plano Completo por R$ 22,90")
    if H > 1500: d.text((W / 2, H - 52), "Produto digital (PDF). Nada é enviado pelo correio.", font=f("m", 27), fill=CINZA, anchor="mm"); return im
    rodape(im, H); return im


def c4_como(H):
    im = fundo(W, H); d = ImageDraw.Draw(im)
    y = 80 if H < 1500 else 170
    y = texto(d, (W / 2, y), "É só imprimir\ne entregar", f("anton", 120), BR, "ma") + 50
    passos = [("1", "Escolha o plano", "Básico ou Completo, pagamento único."),
              ("2", "Receba no e-mail", "Os PDFs chegam logo após a compra."),
              ("3", "Imprima e entregue", "Em casa ou na gráfica, só as folhas do dia.")]
    esp = 175 if H < 1500 else 210
    for n, t, s in passos:
        d.ellipse([110, y, 210, y + 100], fill=AM)
        d.text((160, y + 50), n, font=f("anton", 60), fill=PT, anchor="mm")
        d.text((250, y + 6), t, font=f("b", 46), fill=BR)
        d.text((250, y + 66), s, font=f("m", 31), fill=CINZA)
        y += esp
    if H > 1500:
        colar(im, pagina("02-Caca-palavras-p2", 360), W / 2 - 170, y + 250, -6)
        colar(im, pagina("05-Logica-sequencias-p2", 360), W / 2 + 170, y + 270, 6)
    botao(im, W / 2, H - (310 if H < 1500 else 450), "Quero as atividades", "A partir de R$ 15,90")
    rodape(im, H); return im


def c5_planos(H):
    im = fundo(W, H); d = ImageDraw.Draw(im)
    y = 70 if H < 1500 else 160
    y = texto(d, (W / 2, y), "Por R$ 7 a mais,\no dobro de atividades", f("anton", 96), BR, "ma") + 70
    ch = 640 if H < 1500 else 900
    cards = [("Básico", "1.500", "4 tipos de atividade", "15,90", AZ, False), ("Completo", "3.020", "Os 10 tipos", "22,90", VD, True)]
    for i, (nome, q, tipos, preco, cor, top) in enumerate(cards):
        x0 = 70 + i * 480; x1 = x0 + 460
        d.rounded_rectangle([x0, y, x1, y + ch], 30, fill=BR, outline=cor if top else None, width=8 if top else 0)
        cx = (x0 + x1) / 2
        if top:
            pilula(d, cx, y - 28, "Melhor custo por atividade", f("b", 24), VD, BR, (20, 10))
        d.text((cx, y + 60), "Plano " + nome, font=f("b", 42), fill=PT, anchor="ma")
        d.text((cx, y + 140), q, font=f("anton", 130), fill=cor, anchor="ma")
        d.text((cx, y + 330), "atividades", font=f("b", 34), fill=PT, anchor="ma")
        d.text((cx, y + 380), tipos, font=f("m", 30), fill=(90, 90, 90), anchor="ma")
        if H > 1500:
            colar(im, pagina(("04-Caligrafia" if not top else "06-Ligue-os-pontos") + "-p2", 170), cx, y + 560, [-4, 4][i], 12)
            d = ImageDraw.Draw(im)
        d.text((cx, y + ch - 190), "R$", font=f("b", 34), fill=PT, anchor="ma")
        d.text((cx, y + ch - 150), preco, font=f("anton", 90), fill=PT, anchor="ma")
    d.text((W / 2, y + ch + 26), "Pagamento único. PDF no e-mail na hora.", font=f("m", 32), fill=CINZA, anchor="ma")
    botao(im, W / 2, H - (250 if H < 1500 else 420), "Escolher meu plano")
    rodape(im, H); return im


def c6_pb(H):
    im = fundo(W, H, (250, 247, 238), False); d = ImageDraw.Draw(im)
    y = 80 if H < 1500 else 170
    y = texto(d, (W / 2, y), "Tudo em preto e branco.\nFeito para imprimir em casa.", f("anton", 80), PT, "ma", W - 120) + 30
    larg = 340 if H < 1500 else 470
    cy = y + (260 if H < 1500 else 420)
    colar(im, pagina("02-Caca-palavras-p3", larg), W / 2 - 200, cy, -5, 22)
    colar(im, pagina("07-Sudoku-infantil-p3", larg), W / 2 + 200, cy + 30, 5, 22)
    d = ImageDraw.Draw(im)
    yc = cy + larg * 0.77 + (20 if H < 1500 else 40)
    for s in (["Imprime quantas vezes quiser", "Para crianças de 4 a 9 anos"]):
        yc = pilula(d, W / 2, yc, s, f("b", 34), PT, AM) + 16
    botao(im, W / 2, H - (290 if H < 1500 else 420), "Quero as +3.000 atividades", "A partir de R$ 15,90")
    rodape(im, H, (110, 110, 110)); return im


MODELOS = [("01-gancho", c1_gancho), ("02-menos-de-1-centavo", c2_centavo), ("03-10-tipos", c3_tipos),
           ("04-como-funciona", c4_como), ("05-planos", c5_planos), ("06-preto-e-branco", c6_pb)]
for nome, fn in MODELOS:
    for fmt, H in [("feed", 1350), ("stories", 1920)]:
        fn(H).convert("RGB").save(os.path.join(SAIDA, f"{nome}-{fmt}.png"), optimize=True)
        print("ok", nome, fmt)
