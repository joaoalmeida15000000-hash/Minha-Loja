#!/usr/bin/env bash
# Gera as prévias REAIS (WebP) e os mockups (PNG) a partir dos PDFs.
# Uso: coloque os PDFs em produto/ e produto/bumps/ e rode:  bash gerar-previas.sh
# Precisa de: pdftoppm (poppler) e ImageMagick (convert).
set -euo pipefail
cd "$(dirname "$0")"
PREV=pagina/img/previas; MOCK=mockups
mkdir -p "$PREV" "$MOCK" pagina/img/mockups
TMP=$(mktemp -d)

shopt -s nullglob
pdfs=(produto/*.pdf produto/bumps/*.pdf)
[ ${#pdfs[@]} -eq 0 ] && { echo "Nenhum PDF em produto/. Coloque os arquivos e rode de novo."; exit 1; }

for pdf in "${pdfs[@]}"; do
  nome=$(basename "$pdf" .pdf)
  echo "-> $nome"
  # páginas 1 (capa) a 4 e uma página do meio (mostra a dificuldade maior)
  total=$(pdfinfo "$pdf" | awk '/^Pages/{print $2}')
  meio=$(( total / 2 ))
  for n in 1 2 3 4 $meio; do
    pdftoppm -f $n -l $n -r 90 -png -singlefile "$pdf" "$TMP/$nome-$(printf %03d $n)"
    alvo="$PREV/$nome-p$n.webp"; [ "$n" = "$meio" ] && alvo="$PREV/$nome-meio.webp"
    convert "$TMP/$nome-$(printf %03d $n).png" -resize 520x -quality 74 "$alvo"
  done
done

# Mockups (PNG 1080x1080): pilha das capas reais dos PDFs
python3 -I - "$TMP" "$MOCK" <<'PY'
import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
tmp,mock=sys.argv[1],sys.argv[2]
def capa(n):
    f=sorted(glob.glob(f"{tmp}/{n}-*.png")); return (f[1] if len(f)>1 else f[0]) if f else None
def fonte(t):
    c="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(c,t) if os.path.exists(c) else ImageFont.load_default()
def mk(out,tit,nomes):
    fs=[c for c in map(capa,nomes) if c]
    if not fs: print("  (sem PDF para",out,")"); return
    bg=Image.new("RGB",(1080,1080),"#FFD23F"); d=ImageDraw.Draw(bg)
    d.text((540,70),tit,font=fonte(72),fill="#141414",anchor="mm")
    n=len(fs); w=420 if n>1 else 560
    for i,f in enumerate(fs):
        im=Image.open(f).convert("RGB"); im=im.resize((w,int(w*im.height/im.width)))
        card=Image.new("RGBA",(im.width+28,im.height+28),(0,0,0,0))
        cd=ImageDraw.Draw(card); cd.rectangle([14,14,im.width+27,im.height+27],fill="#141414")
        cd.rectangle([0,0,im.width+7,im.height+7],fill="#141414"); card.paste(im,(4,4))
        ang=(-7+i*14/(n-1)) if n>1 else -3
        card=card.rotate(ang,expand=True,resample=Image.BICUBIC)
        x=int(540-card.width/2+(i-(n-1)/2)*(480/max(n,2))); y=int(150+abs(i-(n-1)/2)*20)
        bg.paste(card,(x,y),card)
    bg.save(out); print("  mockup:",out)
mk(f"{mock}/capa-basico.png","BÁSICO +1.500",["01-Labirintos","02-Caca-palavras","04-Caligrafia","08-Conte-e-escreva"])
mk(f"{mock}/capa-completo.png","COMPLETO +3.000",["01-Labirintos","03-Matematica","05-Logica-sequencias","07-Sudoku-infantil","09-Desenho-espelho"])
mk(f"{mock}/bump-colorir.png","PACK DE COLORIR",["BONUS-A-Pack-de-Colorir"])
mk(f"{mock}/bump-recortar.png","RECORTAR E MONTAR",["BONUS-B-Pack-Recortar-e-Montar"])
PY
cp "$MOCK"/*.png pagina/img/mockups/ 2>/dev/null || true

rm -rf "$TMP"
echo "Pronto: prévias em $PREV e mockups em $MOCK"
