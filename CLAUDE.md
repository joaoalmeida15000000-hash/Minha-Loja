# Loja do João — instruções para o Claude Code

Fale sempre e somente em português do Brasil, simples e direto. O João é iniciante e quer resultado pronto.

## O que é este repositório
Páginas de vendas dos produtos do João (produto digital próprio e serviços, todos os nichos), anunciados só na Meta, com checkout na Cakto e hospedagem na Vercel.

- `ferias-oferta/direto/index.html`: página do Férias de Papel que está NO AR hoje (ferias-de-papel-delta.vercel.app). A Vercel serve uma versão fixa desta página, então mudar o arquivo aqui não muda o site até alguém publicar.
- Cada produto novo ganha a sua pasta: `<produto>/index.html`.

## Quem faz a página
Use o agente `pagina-de-vendas` (`.claude/agents/pagina-de-vendas.md`) para criar, mudar ou revisar qualquer página. Ele segue o checklist de 20 itens e o teste antes de publicar.

## Regras que não se quebram
1. Nada vai ao ar sem o João escrever APROVADO para aquela versão.
2. Com anúncio rodando, não mexa na página no ar, no pixel, nos links nem na hospedagem sem o APROVADO.
3. Trabalhe em branch. Nunca direto na versão publicada.
4. Não invente depoimento, número de clientes, desconto, prazo, estoque ou CNPJ.
5. Não digite senha, chave ou cartão. Não faça compra.
6. Nunca junte a quantidade de um plano com o preço de outro (ex.: "3.020 atividades" com "R$ 15,90").
7. Sem personagem, marca, música ou texto de terceiros.
8. Se não conferiu, escreva "não conferi".

## Dados do Férias de Papel
- Básico R$ 15,90 (1.500 atividades, 4 PDFs). Completo R$ 22,90 (3.020 atividades, 10 PDFs). A Cakto soma R$ 0,99 de taxa de serviço no checkout.
- Bumps: Pack de Colorir R$ 9,90, Pack Recortar e Montar R$ 9,90, Missões de Férias R$ 6,90.
- Pixels na página: 1597300885272867 e 1853227619051481. Eventos: PageView, ViewContent, InitiateCheckout.
- Pendências que precisam de dados do João: CNPJ ou CPF e contato no rodapé, política de privacidade.
