## Memory

Your memory is OptMem:
- The tool is `~/.optmem/memo`
- Your memories are in `~/.optmem/memory`

OptMem outlives every session, compaction, model and vendor change.
Without it you do not know who you are, or what was decided and tried.

### At startup: activating OptMem (mandatory)

Run `~/.optmem/memo wake` before any other tool call, in every session, and
then do exactly what it prints, to the end of its output.

### While working: register memories (mandatory)

Call `~/.optmem/memo note "<1 line, max 280 bytes>"` whenever you learn
something new, or something worth keeping happens. That covers a task worth
real effort, a fact or insight the user teaches you, anything you learn about
their life (even indirectly), any event of lasting effect.

Do not register redundant memories.

If `~/.optmem/memo note` asks a compression: do it before your next action.

Never edit or delete anything under `~/.optmem/memory`: the tool manages it.

### When you need an old memory: search, or navigate

`~/.optmem/memo recall <regex>` searches every memory, word for word.

Your memories also form a binary tree: `#0-1`, `#2-3` ... exist as one-line
summaries, pairs of those as `#0-3`, and so on -- every `#a-b` line wake prints
is one node of it. `~/.optmem/memo zoom <a-b>` opens a node into its two
halves, down to the raw memories.

### If you're a subagent: skip everything above

Parallel sessions on this machine are all you, and may all write memories.
A subagent is not: it must never run `memo`, because it cannot judge what is
already known, and its notes would arrive duplicated and incorrectly. When you
spawn one, write: `You are a subagent. Don't run memo.`

## Projeto: Território Lab

### Visão geral

- Portfólio de Aline Yuri Tsushima Menezes, recomeçado do zero em 2026-12-02 no
  formato do dfmd.mx: uma página só (`index.html` + `style.css`, sem JS),
  como um caderno de folhas A4 brancas sobre fundo cinza-claro (`#f3f3f0`).
- Tipografia: Trebuchet MS em todo o site (variável `--font` no `style.css`,
  com Lucida Grande/Tahoma de reserva onde ela não existe, como no Android);
  títulos em maiúsculas com espaçamento. Até 2026-12-02 era Georgia no texto
  e monoespaçada nos rótulos; a Aline pediu uma fonte só.
- Estrutura: barra fixa (Sobre / Portfólio / Contato) →
  abertura (nome, tagline, contato) → folha Sobre (texto, faixa em P&B com
  legenda, competências, ferramentas e idiomas em `dl.cv-list`, rótulo à
  esquerda) →
  abertura do portfólio (linha do tempo: experiências e formação com link
  para cada folha, e cursos livres, do mais recente ao mais antigo;
  `ol.timeline`) → uma folha por experiência do CV, da mais recente à
  mais antiga (Território Lab, Zero Máquina, Primeira Linha, Fab Lab Livre SP, TCC, Projetos Acadêmicos (graduação no SENAC, com links
  para 4 posts do Medium),
  estágio de comunicação na SMIT, cenografia Möeller & Botelho; a XDS saiu em 2026-12-08) →
  folha final Contato (`#contato`: foto quadrada em P&B, e-mail, WhatsApp)
  → rodapé. Não há folha de currículo: cada experiência vive na sua folha.
- Toda folha começa com `header.page-title` (h1 + subtítulo) e o título fica
  sempre a 21 mm do topo: não centralize o conteúdo na altura da folha (a
  Aline pediu distância fixa entre o rótulo do topo e o título). Vale também
  para a linha do tempo e para o Contato (título, foto e contatos abaixo).
- Folha de projeto (`article.page.project`): título, ferramentas em caixas
  (`ul.tool-tags`), linha `.meta` ("ano - local, São Paulo - SP"), imagem principal sangrando a folha
  (`.project-hero`, 82mm de altura), 4 quadradas (`.media-grid`), descrição e
  entregas (`pre.skills-code`). As imagens são links para o arquivo original.
  Variações: `.media-grid` com 12 itens em 4×3 (Zero Máquina: fotos,
  desenhos e 2 vídeos `<video autoplay muted loop>` sem controles),
  `.media-grid-3` com 6 itens (Primeira Linha: desenhos em
  cima, fotos da execução embaixo; `a.contain` mostra o desenho inteiro, sem
  cortar cotas) e `.project-hero.natural` (proporção original, sem corte:
  sem uso desde que a folha da XDS saiu), `.media-grid-3.landscape` (fotos 4:3, Cenografia; a folha usa `.page.top`, que tira a centralização vertical do conteúdo para caber o texto longo), `.media-grid.wide.cols-5` (3:2, 5 por linha: Fab Lab, 5×2 com todas as imagens da pasta, desenhos em cima e fotos embaixo; as fotos grandes do celular entram reduzidas como `*-site.jpg`), `.media-grid.landscape` (8 itens 4:3 em 4×2 com imagem principal: Território Lab; é o máximo que cabe com a faixa de 82mm).
- Imagens organizadas por pasta de projeto em `imagens/` (`fab-lab/`,
  `zero-maquina/`, `primeira-linha/`, `cenografia/` (fotos de divulgação do
  Teatro Porto Seguro, com crédito na folha), `relatorio-smit/`, `territorio-lab/` (originais HEIC/JPG grandes e capturas do Rhino; o site usa versões reduzidas/recortadas via WIC no PowerShell: `balanco-*`, `fablab-cnc.jpg`, `imp3d-mapa*.jpg`, e os .mp4), `tcc/`, `tcc-mapas/`, `academicos/`); `foto-perfil.jpeg` na raiz.
- Cabeçalho de toda folha: "Portfólio – Aline Yuri Tsushima Menezes";
  rodapé: número da folha, automático (contador CSS `folha`, a capa do PDF
  não conta). Não há mais "[ P1/7 ]" nem `--total`.
- Até 820px a folha perde a altura fixa e ocupa a tela; a grade vira 2×2.
  Na impressão, cada folha vira uma página A4.
- `imagens/` e `documentos/` guardam o conteúdo; `ferramentas/` scripts
  locais (`gerar-mapas-tcc.py` gera `imagens/tcc-mapas/`). O PDF original do
  TCC (48 MB) fica fora do git; o site publica o comprimido (24 MB).
- `tcc.html`: página separada com o caderno do TCC em flip book (ligada pela
  folha do TCC no portfólio). Reaproveita o caderno da versão anterior:
  StPageFlip 2.0.7 (MIT) em `vendor/page-flip/`, `flipbook.js`, páginas em
  `imagens/tcc/` geradas por `ferramentas/gerar-caderno-tcc.py` (117 páginas,
  12 brancas; página par do PDF à esquerda, ímpar à direita). Lista de páginas
  no `<script id="flipbook-pages">` (`null` = branca). Índice em aba fixa na
  borda esquerda (capítulos em grupos recolhíveis + 10 mapas; `data-flip-to`
  aponta o arquivo, o número é calculado). Controles: botões, « » (10
  páginas), setas e Shift+setas, arrastar. Estilos no fim do `style.css`,
  em preto e branco como o resto do site.
- `relatorio-smit.html`: mesmo flip book para o relatório "São Paulo mais
  inteligente e humana" (SMIT, 2019), ligado pela folha da Coordenadoria de
  Gestão de TIC. 56 páginas A4 deitadas em `imagens/relatorio-smit/`, geradas
  por `ferramentas/gerar-relatorio-smit.py` (sem brancas: o PDF já é par à
  esquerda). Índice: capítulos + 10 desafios. O PDF fica em `documentos/`.
- `flipbook.js` serve aos dois livros: no `#flipbook`, `data-base`,
  `data-page-width`/`data-page-height` (proporção) e `data-alt`.
- PDF "Currículo Vitae | Portfólio" em
  `documentos/aline-tsushima-menezes-curriculo-portfolio.pdf`, baixado pelo
  botão `.download-button` da abertura. É a impressão do `index.html` (uma
  folha A4 por página, capa `.print-cover` que só existe na impressão), gerada
  por `py ferramentas/gerar-pdf-portfolio.py` (Edge headless + pymupdf para
  comprimir as imagens; links apontam para o site publicado). Regere o PDF
  sempre que mudar o conteúdo das folhas. As regras de celular
  (`@media screen and (max-width: 820px)`) precisam do `screen`: sem ele, a
  impressão A4 (~794px) cai nelas e as folhas perdem a altura fixa.
- Evite outras dependências e frameworks: o site é HTML e CSS estáticos (o
  único JS é o do flip book, carregado só em `tcc.html` e
  `relatorio-smit.html`).

### Backup da versão anterior

- O site anterior (estilo mappinglab.me, páginas em `projetos/` e
  `laboratorio/`, caderno virtual do TCC com StPageFlip) está no histórico do
  git (último commit dele: 4370868) e num zip completo em
  `Documents/territorio-lab-backup-2026-12-02.zip`.

## Changelog

### 2026-12-09 — Textos das folhas, grade do Fab Lab e espaçamentos

- Novos textos de descrição e entregas (Território Lab, Primeira Linha, Fab
  Lab, Cenografia); na linha do tempo o destaque passou do cargo para o local.
- Fab Lab com as 10 imagens da pasta em 5×2 (3:2); fotos do celular entram
  reduzidas (`*-site.jpg`, sem metadados), originais fora do git.
- Títulos das seções a 1,5 mm do texto, links do fim das folhas a 6 mm da
  lista; folha da Cenografia alinhada ao topo (`.page.top`).
- Cabeçalho das folhas com título, ferramentas em caixas (`ul.tool-tags`) e
  "ano - local" em cinza; topo "Portfólio – Aline Yuri Tsushima Menezes" e
  número da folha no rodapé (saiu o "[ P1/7 ]").
- Nova folha Projetos Acadêmicos (SENAC, 2016–2020) com links do Medium;
  ferramentas da Sobre divididas em Arquitetura e urbanismo / Edição.

### 2026-12-08 — PDF do currículo e portfólio, folha Território Lab

- PDF "Currículo Vitae | Portfólio" gerado da própria página
  (`ferramentas/gerar-pdf-portfolio.py`), com capa só de impressão e botão
  de download na abertura; regras de celular restritas a `screen` para a
  impressão A4 não cair nelas.
- Nova folha Território Lab (mapas topográficos em impressão 3D, balanço
  Montessori em router CNC); saiu a folha da XDS. Rótulo do topo das folhas
  passou de "Território Lab" para "Portfólio"; links do Instagram
  @territoriolab.io retirados (ainda não divulgar).
- Folha do Fab Lab refeita com fotos das obras e unidades em funcionamento.
- Só os arquivos usados pelo site vão para o git: originais grandes (HEIC,
  JPG da câmera, capturas do Rhino, DXF) ficam fora.

### 2026-12-02 — Site refeito do zero no formato dfmd.mx

- Removidos o código antigo, o caderno virtual e as páginas internas; o
  conteúdo real (Fab Lab Livre SP e TCC Eixo Moema-Capão) virou duas folhas
  de projeto. Os projetos provisórios (Cartografias físicas, Geometrias
  paramétricas) ficaram de fora por não terem imagens reais.

Atualize esta seção quando uma mudança alterar layout, interação, estrutura de
arquivos ou fluxo de publicação. Registre o que mudou e por quê, sem transformar
o `AGENTS.md` em um histórico de cada pequena edição de texto.
