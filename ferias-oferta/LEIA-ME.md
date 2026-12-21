# Férias de Papel: como usar
1. Coloque os 10 PDFs em `produto/` e os 2 bônus em `produto/bumps/` (com os nomes da tabela: `01-Labirintos.pdf` etc.).
2. Rode `bash gerar-previas.sh`. Ele cria as prévias reais (`pagina/img/previas/*.webp`) e os mockups (`mockups/*.png`).
3. Abra `pagina/index.html` para ver a página.
4. Troque os preços e os links no topo do `index.html` (objetos `PRECOS` e `LINKS`), além do CNPJ/contato no rodapé.

## Criativos (anúncios)
- Prontos em `criativos/saida/`: 12 imagens (6 modelos, feed 4:5 e stories 9:16) e 3 vídeos 9:16 sem áudio.
- Para refazer: renderize as páginas dos PDFs em PNG (`pdftoppm -r 130`, páginas 2 a 4) numa pasta `hd/`, baixe as fontes Anton e Poppins (500/700/800, .woff) numa pasta `fontes/` e rode `python3 imagens.py` e `python3 videos.py` dentro de `criativos/`.
