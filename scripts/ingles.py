"""Gera en/index.html (a versão em inglês) a partir do index.html em português.

A página em inglês é a mesma página, com os textos da interface traduzidos; os dados dos discos
(títulos, poemas, autores, intérpretes) ficam como estão. Rode de novo sempre que mudar o index.html:
    python3 scripts/ingles.py
Se um texto da lista abaixo não for mais encontrado no index.html, o script para e diz qual;
ajuste a lista (o texto em português e a tradução) e rode de novo.
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://hrafael2023.github.io/music-literature/"
FUT = "https://hrafael2023.github.io/music-football/"
DESC_PT = "Discos com poemas, contos e peças em português, na voz dos próprios autores e de outros intérpretes."
DESC_EN = "Records of poems, short stories and plays in Portuguese, in the voices of the authors themselves and of other performers."

# (português, inglês): trocados em todas as ocorrências, nesta ordem
T = [
    # cabeçalho do documento
    ('<html lang="pt-BR">', '<html lang="en">'),
    ("<title>Discografia da Literatura Brasileira</title>", "<title>Brazilian Literature Discography</title>"),
    (DESC_PT, DESC_EN),
    ('<meta property="og:site_name" content="Discografia da Literatura Brasileira">', '<meta property="og:site_name" content="Brazilian Literature Discography">'),
    ('<meta property="og:title" content="Discografia da Literatura Brasileira">', '<meta property="og:title" content="Brazilian Literature Discography">'),
    (f'<meta property="og:url" content="{SITE}">', f'<meta property="og:url" content="{SITE}en/">'),
    (f'{SITE}og/site.jpg', f'{SITE}og/site-en.jpg'),
    ('<meta property="og:locale" content="pt_BR">', '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="pt_BR">'),
    # caminhos: a página fica em en/
    ('"capas/', '"../capas/'),
    ('src="discos.js', 'src="../discos.js'),
    ('src="livro.webp"', 'src="../livro.webp"'),
    # topo
    ('aria-label="Alternar modo claro e escuro" title="Modo claro/escuro (C)"', 'aria-label="Toggle light and dark mode" title="Light/dark mode (C)"'),
    ('tabindex="-1">Discografia da Literatura Brasileira</a>', 'tabindex="-1">Brazilian Literature Discography</a>'),
    ('<summary aria-label="Abrir menu">', '<summary aria-label="Open menu">'),
    ('<nav aria-label="Principal">', '<nav aria-label="Main">'),
    (f'<a href="{FUT}">Discografia do Futebol Brasileiro</a>', f'<a href="{FUT}en/">Brazilian Football Discography</a>'),
    ('aria-current="page">Discografia da Literatura Brasileira</a>', 'aria-current="page">Brazilian Literature Discography</a>'),
    ('aria-label="Idioma: Português">PT</button>', 'aria-label="Language: English">EN</button>'),
    ('role="group" aria-label="Idioma" hidden><a lang="pt" hreflang="pt-BR" href="./" aria-current="true">Português</a><a lang="en" hreflang="en" href="en/">English</a>',
     'role="group" aria-label="Language" hidden><a lang="pt" hreflang="pt-BR" href="../">Português</a><a lang="en" hreflang="en" href="./" aria-current="true">English</a>'),
    # abertura
    ('<p class="rotulo">Discos de 7”, 10” e 12”</p>', '<p class="rotulo">7”, 10” and 12” records</p>'),
    ("<h1>Discografia da<br>Literatura Brasileira</h1>", "<h1>Brazilian Literature<br>Discography</h1>"),
    ('aria-haspopup="dialog">Sobre</button>', 'aria-haspopup="dialog">About</button>'),
    ('<span id="total-rot">discos</span>', '<span id="total-rot">records</span>'),
    ('n === 1 ? "disco" : "discos"', 'n === 1 ? "record" : "records"'),
    # busca e filtros
    ("Busque por título, poema, autor, intérprete ou código", "Search by title, poem, author, performer or catalog number"),
    ('aria-label="Buscar" autocomplete', 'aria-label="Search" autocomplete'),
    ('mq.matches ? "Buscar"', 'mq.matches ? "Search"'),
    ('<nav class="filtros" aria-label="Filtros">', '<nav class="filtros" aria-label="Filters">'),
    ('<span class="rot">Ano</span>', '<span class="rot">Year</span>'),
    ('<span class="rot">Formato</span>', '<span class="rot">Format</span>'),
    ('<span class="rot">Autor</span>', '<span class="rot">Author</span>'),
    ('<span class="rot">Gravadora</span>', '<span class="rot">Label</span>'),
    ('<option value="all">Todos</option>', '<option value="all">All</option>'),
    ('<option value="all">Todas</option>', '<option value="all">All</option>'),
    ('<span class="rot">Ordenar</span>', '<span class="rot">Sort</span>'),
    ("hidden>Selecione</option>", "hidden>Select</option>"),
    (">Mais antigo</option>", ">Oldest</option>"),
    (">Mais recente</option>", ">Newest</option>"),
    (">Ordem alfabética</option>", ">Alphabetical</option>"),
    ('const VARIOS = "Vários autores"', 'const VARIOS = "Various authors"'),
    ('a === "sem" ? "Sem data"', 'a === "sem" ? "Undated"'),
    ("`Limpar ${nome.toLowerCase()}`", "`Clear ${nome.toLowerCase()}`"),
    ('placeholder="Filtrar…" aria-label="Filtrar ${nome.toLowerCase()}"', 'placeholder="Filter…" aria-label="Filter ${nome.toLowerCase()}"'),
    ('"Nenhum resultado"', '"No results"'),
    # cartões
    ('aria-label="Discos dos autores"', 'aria-label="Records by authors"'),
    ("Nenhum disco com essa busca e esses filtros.", "No records match this search and these filters."),
    ('<span class="ver" title="Versão">', '<span class="ver" title="Version">'),
    ('aria-label="Abrir a ficha de ${esc(d.titulo)}, ${esc(d.nome)}"', 'aria-label="Open the details of ${esc(d.titulo)}, ${esc(d.nome)}"'),
    ('${d.ano || "sem data"}</span>', '${d.ano || "undated"}</span>'),
    ('d.ano || "sem data"].filter', 'd.ano || "undated"].filter'),
    ('+ ${d.lista.length - 2} autores</button>', '+ ${d.lista.length - 2} authors</button>'),
    ("<dt>Intérprete</dt>", "<dt>Performer</dt>"),
    ('"Não indicado"', '"Not listed"'),
    ('+ ${l.length - k} intérprete${l.length - k > 1 ? "s" : ""}', '+ ${l.length - k} performer${l.length - k > 1 ? "s" : ""}'),
    ('aria-label="Mostrar menos"', 'aria-label="Show less"'),
    # sobre
    ('<dialog class="sobre" id="sobre" aria-label="Sobre">', '<dialog class="sobre" id="sobre" aria-label="About">'),
    ('<p class="rotulo">Sobre</p>', '<p class="rotulo">About</p>'),
    ('alt="Capa do livro Discografia da Literatura Brasileira, de Sebastião de Souza (Editora Cátedra / MEC, 1977)"',
     'alt="Cover of the book Discografia da Literatura Brasileira, by Sebastião de Souza (Editora Cátedra / MEC, 1977)"'),
    ("<p>Este projeto leva o nome e a ideia do livro <i>Discografia da Literatura Brasileira</i>, de Sebastião de Souza, publicado em 1977 pela Editora Cátedra em convênio com o MEC, com prefácio de Edson Nery da Fonseca.</p>",
     "<p>This project takes its name and its idea from the book <i>Discografia da Literatura Brasileira</i> (Discography of Brazilian Literature), by Sebastião de Souza, published in 1977 by Editora Cátedra in partnership with Brazil’s Ministry of Education (MEC), with a preface by Edson Nery da Fonseca.</p>"),
    ("<p>O livro catalogou 66 discos literários: escritores como Jorge de Lima, Ascenso Ferreira e Manuel Bandeira dizendo os próprios poemas e trechos de prosa, e atores e declamadores dando voz a Machado de Assis, Olavo Bilac, João Cabral de Melo Neto, Vinicius de Moraes e muitos outros. Cada disco ganhou uma ficha com autor, título, gravadora, número, data, lados, tamanho e rotação; a literatura infantil, a popular e a folclórica ficaram de fora.</p>",
     "<p>The book catalogued 66 literary records: writers such as Jorge de Lima, Ascenso Ferreira and Manuel Bandeira reading their own poems and prose, and actors and reciters giving voice to Machado de Assis, Olavo Bilac, João Cabral de Melo Neto, Vinicius de Moraes and many others. Each record got an entry with author, title, label, number, date, sides, size and speed; children’s, popular and folk literature were left out.</p>"),
    ("<p>Quase cinquenta anos depois, este site continua o trabalho: reúne os discos do livro, acrescenta os que vieram depois ou escaparam ao catálogo, mostra a capa e a contracapa de cada um e segue sendo atualizado.</p>",
     "<p>Almost fifty years later, this site carries on the work: it gathers the records from the book, adds those that came later or escaped the catalog, shows the front and back cover of each one, and keeps being updated.</p>"),
    ("<p>Conhece um disco que deveria estar aqui? Escreva para ", "<p>Know a record that should be here? Write to "),
    # ficha
    ('title="Compartilhar"', 'title="Share"'),
    ("<span>Compartilhar</span>", "<span>Share</span>"),
    (">Copiar link</button>", ">Copy link</button>"),
    ('<a data-rede="email">E-mail</a>', '<a data-rede="email">Email</a>'),
    ('"Link copiado"', '"Link copied"'),
    ('aria-label="Fechar">', 'aria-label="Close">'),
    ('aria-label="Ver a capa"', 'aria-label="Show the front cover"'),
    ('aria-label="Ver a contracapa"', 'aria-label="Show the back cover"'),
    ('aria-label="Ver a capa em tela cheia" title="Tela cheia"', 'aria-label="View the cover full screen" title="Full screen"'),
    ('aria-label="Disco anterior"><span aria-hidden="true">←</span> Anterior', 'aria-label="Previous record"><span aria-hidden="true">←</span> Previous'),
    ('aria-label="Próximo disco">Próximo <span', 'aria-label="Next record">Next <span'),
    ('aria-label="Capa em tela cheia"', 'aria-label="Cover in full screen"'),
    ('aria-label="Fechar tela cheia"', 'aria-label="Close full screen"'),
    ('`${parseInt(f)} polegadas`', '`${parseInt(f)} inches`'),
    ('blocos.push({t: "Lado " + "AB"[i], f: []})', 'blocos.push({t: "Side " + "AB"[i], f: []})'),
    ("blocos.push({t: l, f: []})", 'blocos.push({t: l.replace(/^Lado /, "Side "), f: []})'),
    ('`<h3>Faixas</h3><p class="sem">Faixas não informadas.</p>`', '`<h3>Tracks</h3><p class="sem">Tracks not listed.</p>`'),
    ('virado ? "Mostrar a capa" : "Mostrar a contracapa"', 'virado ? "Show the front cover" : "Show the back cover"'),
    ("`Capa de ${d.titulo}`", "`Front cover of ${d.titulo}`"),
    ("`Contracapa de ${d.titulo}`", "`Back cover of ${d.titulo}`"),
    ('[d.autores.length > 1 ? "Autores" : "Autor", juntaNomes(d.lista)]', '[d.autores.length > 1 ? "Authors" : "Author", juntaNomes(d.lista)]'),
    ('? "Intérpretes" : "Intérprete"', '? "Performers" : "Performer"'),
    ('["Gravadora", d.gravadora], ["Código", d.codigo], ["Ano", d.ano || "Sem data"]', '["Label", d.gravadora], ["Catalog no.", d.codigo], ["Year", d.ano || "Undated"]'),
    ('["Formato", pol(d.fmt)], ["Rotação", d.rpm', '["Format", pol(d.fmt)], ["Speed", d.rpm'),
    ('k === "Código"', 'k === "Catalog no."'),
    ("`${pos + 1} de ${o.length}`", "`${pos + 1} of ${o.length}`"),
    ('`${verso ? "Contracapa" : "Capa"} de ${fichaAtual.titulo}`', '`${verso ? "Back cover" : "Front cover"} of ${fichaAtual.titulo}`'),
    ("· Discografia da Literatura Brasileira`", "· Brazilian Literature Discography`"),
]

src = (RAIZ / "index.html").read_text(encoding="utf-8")
faltam = [pt for pt, _ in T if pt not in src]
if faltam:
    raise SystemExit("Não achei no index.html (ajuste a lista em scripts/ingles.py):\n  " + "\n  ".join(faltam))
for pt, en in T:
    src = src.replace(pt, en)
(RAIZ / "en").mkdir(exist_ok=True)
(RAIZ / "en" / "index.html").write_text(src, encoding="utf-8")
print(f"en/index.html: {len(T)} textos traduzidos")
