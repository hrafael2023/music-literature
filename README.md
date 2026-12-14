# Discografia da Literatura Brasileira

Discos com poemas, contos e peças em português, na voz dos próprios autores e de
outros intérpretes — site irmão do
[Música & Futebol](https://hrafael2023.github.io/music-football/), com a mesma estrutura
(o autor no lugar do jogador).

- `index.html` — página única, sem build.
- `discos.js` e `capas/` — gerados por `scripts/gerar_site.py` (projeto *Discografia da
  Literatura Brasileira*) a partir da planilha do Google. Não edite à mão.
- `og/` — imagens de compartilhamento (1200×630): `og/<código>.jpg` para cada disco e `og/site.jpg` para a home.
  Geradas por `python3 scripts/og.py` (precisa do Pillow), que também aponta o og:image das páginas `disco/` para elas —
  rode de novo depois de atualizar `discos.js`, `capas/` e `disco/`.
- `en/` — a versão em inglês (menu PT/EN no topo, como no brstamps): `en/index.html` é gerado a partir do `index.html` por
  `python3 scripts/ingles.py` (rode de novo a cada mudança no `index.html`; os textos traduzidos ficam no próprio script) e
  `en/disco/<código>/` sai do `og.py`, com a prévia em inglês.
- `.githooks/pre-commit`: a cada commit, gera de novo o `en/index.html` (se o `index.html` mudou) e as imagens OG e páginas `en/disco/` (se `discos.js`, `capas/` ou `disco/` mudaram); ative num clone novo com `git config core.hooksPath .githooks`. As regras para quem edita estão no `CLAUDE.md`.

## Versões

| Versão | Data | Mudança |
|---|---|---|
| v1.40 | 14/12/2026 | Título com gradiente cobrindo a última letra (o “o” final não fica mais cortado); azul do título mais claro no modo escuro. Versão em inglês automática: o commit gera o en/ a partir do português |
| v1.39 | 14/12/2026 | Versão em inglês (en/) e menu PT/EN no topo, como no brstamps; ao trocar de idioma, a busca, os filtros e o disco aberto continuam. Páginas de compartilhamento em inglês (en/disco/) e imagem OG da home em inglês |
| v1.38 | 14/12/2026 | Imagens de compartilhamento (OG, 1200×630) para cada disco e para a home, como no Música & Futebol; a home ganhou as tags og:/twitter: |
| v1.37 | 13/12/2026 | Capa de 7" com 200px no computador (76,3% do 12"), 10" proporcional (90,5%); 12" igual |
| v1.36 | 13/12/2026 | Capas de 7" maiores (80% do 12", antes 70%) e de 10" proporcionais (92%, antes 88%); 12" igual |
| v1.35 | 13/12/2026 | Ficha: ao abrir, o foco fica na própria caixa e não marca mais o botão Compartilhar ao navegar com as setas |
| v1.34 | 10/12/2026 | Menu: "Discografia do Futebol Brasileiro" |
| v1.33 | 08/12/2026 | Computador também com menu hamburger à esquerda e título no topo ao rolar (como no celular); o menu comporta mais itens |
| v1.32 | 08/12/2026 | Filtros contextuais (como no brstamps): cada filtro só oferece o que existe com a busca e os outros filtros, com a contagem refeita |
| v1.31 | 08/12/2026 | Celular: título do topo numa linha só; filtros deixam de ficar presos no topo ao rolar (só o cabeçalho fica) |
| v1.30 | 08/12/2026 | Celular: menu hamburger à esquerda; ao rolar, com os filtros presos no topo, o título aparece no cabeçalho em gradiente azul |
| v1.29 | 07/12/2026 | No celular, os itens do cabeçalho ficam num menu hamburger à direita (como no brstamps) |
| v1.28 | 07/12/2026 | Busca também pelo código do disco (com ou sem hífen, ponto e espaço) |
| v1.27 | 07/12/2026 | Contorno de foco do teclado mais fino (1px) |
| v1.26 | 07/12/2026 | Tela cheia mantém a escala dos formatos (7", 10" e 12") |
| v1.25 | 07/12/2026 | Sai o título "Um livro de 1977" do box Sobre |
| v1.24 | 07/12/2026 | Na ficha, miniaturas de capa e contracapa embaixo da capa (clique na miniatura ou na capa troca o lado); sai o texto de instrução |
| v1.23 | 07/12/2026 | Ficha de cada disco num box, como no brstamps: dados, faixas por lado, contracapa no clique da capa, navegação Anterior/Próximo (setas e deslizar no celular), tela cheia e compartilhar; link próprio #código e página disco/<código>/ com a prévia da capa; a contracapa sai da home |
| v1.22 | 07/12/2026 | Busca por texto (título, poema, autor e intérprete) acima dos filtros, como no brstamps; capas e livro em WebP (12 MB → 8 MB) |
| v1.21 | 07/12/2026 | A capa vira para a contracapa no clique (não mais no mouse over); no Sobre, o livro fica de frente e volta de frente quando o mouse sai do box |
| v1.20 | 07/12/2026 | Menu: "Música & Futebol Brasileiro" |
| v1.19 | 07/12/2026 | Botão "Sobre": o livro de Sebastião de Souza (1977) que inspirou o projeto, com a capa em 3D |
| v1.18 | 07/12/2026 | Novo nome: Discografia da Literatura Brasileira (no lugar de Música & Literatura) |
| v1.17 | 07/12/2026 | Texto de apresentação: "em português, na voz dos próprios autores e de outros intérpretes" |
| v1.16 | 07/12/2026 | Texto de apresentação sem nacionalidade: "na voz dos próprios autores e de seus intérpretes" |
| v1.15 | 07/12/2026 | Texto de apresentação: os autores não são todos brasileiros; os intérpretes, sim |
| v1.14 | 07/12/2026 | Ordem padrão fixa: sorteada uma vez (dados/ordem.json), discos novos no fim |
| v1.13 | 07/12/2026 | Ordem padrão aleatória (Modern Brazilian Poetry em primeiro); "Ordenar" abre com "Selecione" e as 3 opções |
| v1.12 | 07/12/2026 | Em "Mais antigo", Modern Brazilian Poetry e Poemas de Natal trocam de posição |
| v1.11 | 07/12/2026 | Código sem link para o Discogs |
| v1.10 | 07/12/2026 | Gravadora e código numa linha sem rótulos, como no Música & Futebol; o código leva ao Discogs |
| v1.9 | 07/12/2026 | Rodapé só com a versão e a data |
| v1.8 | 07/12/2026 | O número de discos no alto à direita acompanha os filtros |
| v1.7 | 07/12/2026 | Depois do "+", um "−" no fim da lista volta ao resumo (autores e intérpretes) |
| v1.6 | 07/12/2026 | Intérpretes em no máximo 2 linhas; o que não cabe vira "+ N intérpretes" |
| v1.5 | 07/12/2026 | Escala das capas: 7" a 70% e 10" a 88% do tamanho do 12" |
| v1.4 | 07/12/2026 | Capas em escala: 12" no tamanho cheio, 10" e 7" proporcionalmente menores |
| v1.3 | 07/12/2026 | Dados atualizados da planilha (sai o disco 66); discos com muitos autores mostram "+ N autores" |
| v1.2 | 07/12/2026 | Filtro Gravadora |
| v1.1 | 07/12/2026 | Capa gira no mouse over e mostra a contracapa (no celular, com um toque) |
| v1.0 | 07/12/2026 | Primeira versão: 49 discos com capa, filtros Ano, Formato e Autor |
