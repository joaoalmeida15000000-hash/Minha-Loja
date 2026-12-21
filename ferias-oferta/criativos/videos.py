"""Gera 3 vídeos verticais (1080x1920, 30 fps, sem áudio) com páginas reais do produto.
Cada quadro é desenhado com PIL e enviado direto para o ffmpeg."""
import os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFilter
from base import *

SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "saida", "videos")
os.makedirs(SAIDA, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FUNDO = fundo(W, H)


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def janela(t, a, b):
    """0..1 dentro do intervalo [a, b]."""
    return max(0.0, min(1.0, (t - a) / (b - a)))


def sprite(chave, larg, giro=0, sombra=26):
    """Página com sombra já aplicada, pronta para colar rápido."""
    pg = pagina(chave, larg)
    if pg is None:
        return None
    base = Image.new("RGBA", (pg.width + sombra * 6, round(pg.height * 1.05) + sombra * 6), (0, 0, 0, 0))
    colar(base, pg, base.width / 2, base.height / 2, giro, sombra)
    return base


def por(base, sp, cx, cy, alfa=1.0, escala=1.0):
    if sp is None:
        return
    if escala != 1.0:
        sp = sp.resize((max(1, round(sp.width * escala)), max(1, round(sp.height * escala))), Image.BILINEAR)
    if alfa < 1.0:
        sp = sp.copy()
        sp.putalpha(sp.split()[3].point(lambda a: int(a * alfa)))
    base.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))


def txt(base, cx, y, s, fonte, cor, alfa=1.0, larg_max=W - 140, sobe=0):
    if alfa <= 0:
        return y
    camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    fim = texto(d, (cx, y + sobe * (1 - alfa)), s, fonte, cor, "ma", larg_max)
    if alfa < 1:
        camada.putalpha(camada.split()[3].point(lambda a: int(a * alfa)))
    base.alpha_composite(camada)
    return fim


def cta(base, t0, t, titulo="Quero as atividades", sub="Toque em Saiba mais"):
    a = ease(janela(t, t0, t0 + .5))
    if a <= 0:
        return
    pulso = 1 + 0.025 * math.sin((t - t0) * 6) if t > t0 + .5 else 1
    camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
    botao(camada, W / 2, 1500, titulo, sub, larg=round(820 * pulso))
    camada.putalpha(camada.split()[3].point(lambda v: int(v * a)))
    base.alpha_composite(camada)


def rodape_v(base):
    ImageDraw.Draw(base).text((W / 2, H - 120), "Produto digital (PDF). Nada é enviado pelo correio.", font=f("m", 30), fill=CINZA, anchor="mm")


def gravar(nome, dur, quadro):
    arq = os.path.join(SAIDA, nome + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium", "-movflags", "+faststart", arq]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(quadro(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print("ok", arq)


# ---------- Vídeo 1: folheando as páginas reais (15 s) ----------
TIPOS_PG = [(k, n, q, sprite(k + "-p2", 620)) for k, n, q in TIPOS]
LEQUE = [sprite("03-Matematica-p2", 360, 8), sprite("07-Sudoku-infantil-p2", 360, -8), sprite("01-Labirintos-p2", 400)]


def v1(t):
    im = FUNDO.copy()
    if t < 2.6:
        a = ease(janela(t, .1, .7))
        txt(im, W / 2, 640, "Antes de entregar\no celular de novo…", f("anton", 120), BR, a, sobe=40)
        txt(im, W / 2, 1000, "olha o que dá para imprimir em casa", f("b", 44), AM, ease(janela(t, .9, 1.4)), sobe=20)
        return im
    # folheando: 10 tipos em 6,5 s
    if t < 9.4:
        passo = .65
        i = min(int((t - 2.6) / passo), len(TIPOS_PG) - 1)
        soma = sum(q for _, _, q, _ in TIPOS_PG[:i + 1])
        d = ImageDraw.Draw(im)
        d.text((W / 2, 200), f"{soma:,}".replace(",", "."), font=f("anton", 170), fill=AM, anchor="ma")
        d.text((W / 2, 410), "atividades", font=f("b", 46), fill=BR, anchor="ma")
        for j in range(max(0, i - 2), i + 1):
            k, n, q, sp = TIPOS_PG[j]
            tl = (t - 2.6 - j * passo) / .35
            x = W / 2 + (1 - ease(tl)) * 900 + (i - j) * -34
            y = 1060 + (i - j) * 14
            if sp is None:
                cartao = Image.new("RGBA", (620, 877), (0, 0, 0, 0))
                dc = ImageDraw.Draw(cartao)
                dc.rounded_rectangle([0, 0, 619, 876], 18, fill=(36, 36, 36), outline=AM, width=5)
                texto(dc, (310, 330), "Jogos\nem família", f("anton", 110), AM, "ma")
                por(im, cartao, x, y)
            else:
                por(im, sp, x, y)
        k, n, q, _ = TIPOS_PG[i]
        d = ImageDraw.Draw(im)
        pilula(d, W / 2, 1560, f"{n}: {q}", f("b", 46), AM, PT)
        rodape_v(im)
        return im
    # fechamento
    a = ease(janela(t, 9.4, 10))
    txt(im, W / 2, 230, "+3.000", f("anton", 230), AM, a, sobe=30)
    txt(im, W / 2, 530, "atividades para\nimprimir nas férias", f("anton", 100), BR, ease(janela(t, 9.6, 10.2)), sobe=30)
    for idx, (dx, dy) in enumerate([(-240, 1090), (240, 1090), (0, 1050)]):
        por(im, LEQUE[idx], W / 2 + dx, dy, ease(janela(t, 9.8 + idx * .15, 10.3 + idx * .15)))
    txt(im, W / 2, 1425, "a partir de R$ 15,90  |  pagamento único", f("b", 40), AM, ease(janela(t, 10.6, 11.1)))
    cta(im, 11.2, t)
    rodape_v(im)
    return im


# ---------- Vídeo 2: a conta do centavo (13 s) ----------
COLUNA = [sprite(k + "-p2", 300, 0, 14) for k, _, _ in TIPOS if os.path.exists(os.path.join(HD, k + "-p2.png"))]


def v2(t):
    im = FUNDO.copy()
    # páginas passando ao fundo, bem apagadas
    for c, x in enumerate([180, 540, 900]):
        for r in range(6):
            sp = COLUNA[(r * 3 + c) % len(COLUNA)]
            y = ((r * 470 + t * (60 + c * 25)) % (6 * 470)) - 470
            por(im, sp, x, y, .16)
    a1 = ease(janela(t, .2, .8))
    if t < 3.2:
        txt(im, W / 2, 700, "Quanto custa\numa atividade?", f("anton", 140), BR, a1, sobe=40)
        return im
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([80, 430, W - 80, 1180], 40, fill=BR)
    txt(im, W / 2, 500, "R$ 22,90", f("anton", 170), PT, ease(janela(t, 3.2, 3.7)), sobe=20)
    txt(im, W / 2, 760, "÷ 3.020 atividades", f("anton", 90), (90, 90, 90), ease(janela(t, 4.4, 4.9)), sobe=20)
    txt(im, W / 2, 920, "= R$ 0,0076 cada", f("anton", 120), VM, ease(janela(t, 5.8, 6.3)), sobe=20)
    txt(im, W / 2, 230, "Plano Completo", f("b", 52), AM, ease(janela(t, 3.2, 3.7)))
    txt(im, W / 2, 1240, "Menos de 1 centavo por atividade.", f("b", 50), BR, ease(janela(t, 7.4, 7.9)), sobe=20)
    txt(im, W / 2, 1320, "10 tipos, preto e branco, em PDF.", f("m", 40), CINZA, ease(janela(t, 8.2, 8.7)), sobe=20)
    cta(im, 9.2, t, "Ver os planos", "Completo R$ 22,90  |  Básico R$ 15,90")
    rodape_v(im)
    return im


# ---------- Vídeo 3: como funciona, com a folha saindo da impressora (14 s) ----------
IMPRESSAS = [sprite(k, 560, 0, 18) for k in ["01-Labirintos-p2", "02-Caca-palavras-p2", "07-Sudoku-infantil-p2", "05-Logica-sequencias-p2"]]


def impressora(im, t, t0):
    d = ImageDraw.Draw(im)
    # folha descendo por baixo da impressora
    k = int(max(0, t - t0) / 1.6) % len(IMPRESSAS)
    fase = ((t - t0) % 1.6) / 1.2
    y = 600 + ease(fase) * 520 - 260
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    por(camada, IMPRESSAS[k], W / 2, y + 120)
    corte = Image.new("L", (W, H), 0)
    ImageDraw.Draw(corte).rectangle([0, 640, W, H], fill=255)
    im.paste(camada, (0, 0), Image.composite(camada.split()[3], Image.new("L", (W, H), 0), corte))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([170, 470, W - 170, 660], 34, fill=(48, 48, 48))
    d.rounded_rectangle([210, 600, W - 210, 622], 10, fill=(10, 10, 10))
    d.text((220, 500), "imprimindo…", font=f("b", 36), fill=CINZA)
    luz = 160 + int(95 * (0.5 + 0.5 * math.sin(t * 8)))
    d.ellipse([W - 250, 505, W - 222, 533], fill=(30, luz, 90))


def v3(t):
    im = FUNDO.copy()
    passos = [(0.3, "1. Escolha o plano", "Pagamento único"), (2.3, "2. Receba no e-mail", "PDF logo após a compra"),
              (4.3, "3. Imprima e entregue", "Em casa ou na gráfica")]
    if t < 6.6:
        for t0, tit, sub in passos:
            if t0 <= t < t0 + 2.0 or (t0 == 4.3 and t >= t0):
                a = ease(janela(t, t0, t0 + .4))
                txt(im, W / 2, 170, tit, f("anton", 96), BR, a, sobe=30)
                txt(im, W / 2, 330, sub, f("b", 48), AM, a, sobe=20)
        if t >= 4.3:
            impressora(im, t, 4.3)
        else:
            camada = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(camada)
            if t < 2.3:
                a = ease(janela(t, .5, 1.0))
                for i, (nome, qtd, preco, cor) in enumerate([("Básico", "1.500 atividades", "R$ 15,90", AZ), ("Completo", "3.020 atividades", "R$ 22,90", VD)]):
                    y0 = 600 + i * 380
                    d.rounded_rectangle([140, y0, W - 140, y0 + 320], 34, fill=BR, outline=cor, width=8)
                    d.text((200, y0 + 50), "Plano " + nome, font=f("b", 50), fill=PT)
                    d.text((200, y0 + 125), qtd, font=f("m", 40), fill=(90, 90, 90))
                    d.text((W - 200, y0 + 200), preco, font=f("anton", 96), fill=cor, anchor="rm")
            else:
                a = ease(janela(t, 2.5, 3.0))
                d.rounded_rectangle([110, 560, W - 110, 1400], 34, fill=BR)
                d.rectangle([110, 640, W - 110, 642], fill=(225, 225, 225))
                d.text((160, 585), "Caixa de entrada", font=f("b", 34), fill=(110, 110, 110))
                d.text((160, 680), "Seus PDFs do Férias de Papel", font=f("b", 44), fill=PT)
                arqs = [k + ".pdf" for k, _, _ in TIPOS[:6]] + ["..."]
                for i, nome in enumerate(arqs):
                    y0 = 780 + i * 84
                    if nome != "...":
                        d.rounded_rectangle([160, y0, 236, y0 + 64], 10, fill=VM)
                        d.text((198, y0 + 32), "PDF", font=f("b", 22), fill=BR, anchor="mm")
                    d.text((260, y0 + 32), nome, font=f("m", 36), fill=PT, anchor="lm")
            camada.putalpha(camada.split()[3].point(lambda v: int(v * a)))
            im.alpha_composite(camada)
        rodape_v(im)
        return im
    impressora(im, t, 4.3)
    camada = Image.new("RGBA", (W, H), (20, 20, 20, int(215 * ease(janela(t, 6.6, 7.1)))))
    im.alpha_composite(camada)
    txt(im, W / 2, 360, "É só imprimir\ne entregar", f("anton", 150), BR, ease(janela(t, 6.8, 7.3)), sobe=30)
    txt(im, W / 2, 780, "+3.000 atividades", f("anton", 110), AM, ease(janela(t, 7.4, 7.9)), sobe=20)
    txt(im, W / 2, 940, "Para crianças de 4 a 9 anos.\nPreto e branco. Imprime quantas vezes quiser.", f("m", 40), CINZA, ease(janela(t, 8.0, 8.5)))
    txt(im, W / 2, 1385, "a partir de R$ 15,90", f("b", 44), AM, ease(janela(t, 8.6, 9.1)))
    cta(im, 9.0, t)
    rodape_v(im)
    return im


if __name__ == "__main__":
    so = sys.argv[2:]  # opcional: nomes dos vídeos a gerar
    for nome, dur, fn in [("video-1-folheando", 15, v1), ("video-2-menos-de-1-centavo", 13, v2), ("video-3-como-funciona", 14, v3)]:
        if not so or nome in so:
            gravar(nome, dur, fn)
