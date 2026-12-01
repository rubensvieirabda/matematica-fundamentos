# Referências com localização

Este arquivo reúne as fontes do projeto e indica os capítulos, seções e páginas cuja localização foi conferida.

Consultas feitas em 30/11/2026. As paginações abaixo são as **internas da obra** (as impressas no PDF), não a posição do arquivo.

## Critério de evidência

| Nível | Significado | Como usar |
|---|---|---|
| **1 — localizado** | Sumário, índice ou página da fonte foi lido; há capítulo, seção ou página identificável | Pode citar a seção com segurança |
| **2 — catalogado** | Metadado, descrição ou catálogo da editora/acervo foi conferido, sem localização interna | Cite a obra, não uma página |
| **3 — terceiros** | Cópia hospedada fora do portal oficial, sem garantia de integridade ou licença clara | Consulta apenas; não use como fonte primária |

O nível descreve **o que foi verificado sobre a fonte**, não o grau de dificuldade do livro.

## Fontes com localização conferida — nível 1

### Um Livro Aberto de Matemática — *Função Afim* (versão do professor)

- PDF: [Função Afim — professor](https://umlivroaberto.impa.br/wp-content/uploads/2026/09/Funcao_Afim_livro_professor.pdf) · [página do módulo](https://umlivroaberto.impa.br/producao/funcao-afim/) · [versão do aluno](https://umlivroaberto.impa.br/wp-content/uploads/2026/09/Funcao_Afim_livro_estudante.pdf).
- O PDF tem 74 páginas; o sumário foi lido na página 3 do arquivo. Localizações internas:
  - **Taxa de variação:** "Explorando: Taxa de Variação", p. 9; "Organizando: Taxa de variação de uma função linear", p. 11; "Praticando: Taxa de Variação", p. 16.
  - **Função afim e proporcionalidade direta:** "Explorando: Função Afim", p. 18; "Organizando: Função Afim", p. 19; "Praticando: Função Afim", p. 24.
  - **Domínios discretos e progressões:** "Explorando: Funções afins de domínios discretos", p. 28; "Organizando", p. 30; "Praticando", p. 33.
  - **Fechamento:** "Exercícios", p. 39; "Soluções dos exercícios", p. A.1; "Referências", p. 45.
- Licença declarada no próprio PDF (p. i): Creative Commons com **mesma licença e sem fins comerciais**.
- Usado aqui para: taxa de variação, proporcionalidade direta e variações sucessivas em [`fundamentos/proporcao-e-porcentagem.md`](fundamentos/proporcao-e-porcentagem.md).

### Márcio Gomes Soares — *Cálculo em uma Variável Complexa*

- [Página da obra na IMPA Editora](https://impa.br/books/calculo-em-uma-variavel-complexa/). Sumário oficial da 6ª edição (2025, ISBN 978-85-244-0579-2) consultado. A conferência do texto e da paginação dessa edição segue pendente.
- Localizações: capítulo 1, **Números Complexos** — §1.1 Introdução, §1.2 O corpo $\mathbb{C}$, §1.3 Representação Polar, §1.4 Exercícios. Na sequência: capítulo 2, Cálculo no Plano; capítulo 3, Funções Holomorfas; capítulo 5, Teoria de Cauchy.
- Usado aqui para: forma $a+bi$, conjugado, módulo e argumento em [`numeros-complexos/definicao-e-forma.md`](numeros-complexos/definicao-e-forma.md); quatro operações em [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md); racionalização pelo conjugado em [`operacoes/divisao/divisao.md`](operacoes/divisao/divisao.md). Sem paginação verificada.

### OpenStax — *Precalculus 2e*

Seções da edição digital consultadas em 01/12/2026.

| Trecho conferido | Onde se aplica neste projeto |
|---|---|
| [§3.1, Complex Numbers](https://openstax.org/books/precalculus-2e/pages/3-1-complex-numbers) | Forma algébrica e plano complexo na [definição](numeros-complexos/definicao-e-forma.md). Adição, subtração, multiplicação e divisão pelo conjugado no capítulo de [operações](numeros-complexos/operacoes.md). |
| [§8.5, Polar Form of Complex Numbers](https://openstax.org/books/precalculus-2e/pages/8-5-polar-form-of-complex-numbers) | Módulo, conversão para a forma trigonométrica e regras de produto e quociente em [forma polar](numeros-complexos/definicao-e-forma.md#4-forma-polar). |

### *Mathematics for Machine Learning*

- [Site oficial](https://mml-book.com/) · [PDF direto](https://mml-book.com/book/mml-book.pdf). Sumário conferido no site; o PDF integral não foi lido nesta revisão.
- Localizações: capítulo 2, **Linear Algebra**; capítulo 3, **Analytic Geometry**; capítulo 4, Matrix Decompositions; capítulo 5, Vector Calculus; capítulo 7, Continuous Optimization.
- Usado aqui para: interpretação vetorial da adição e da multiplicação por $i$ em [`operacoes/adicao/adicao.md`](operacoes/adicao/adicao.md) e [`operacoes/multiplicacao/multiplicacao.md`](operacoes/multiplicacao/multiplicacao.md); noção de módulo/argumento em [`numeros-complexos/definicao-e-forma.md`](numeros-complexos/definicao-e-forma.md).

## Fontes catalogadas — nível 2

| Fonte | O que foi verificado | Uso sugerido |
|---|---|---|
| [Portal de Livros Abertos da USP — Matemática](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/category/matematica) | 36 títulos na categoria. A página de [*Controle da variação de quantidades*](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/957) traz sinopse, DOI `10.11606/9786587047447` e licença CC BY-NC-SA 4.0. O link de download entrou em redirecionamento circular, então o PDF não foi inspecionado. | Linguagem numérica em [`numeros-e-conjuntos.md`](fundamentos/numeros-e-conjuntos.md). |
| [USP — *Introdução elementar às técnicas do cálculo diferencial e integral*](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/221) e [*Cálculo é fácil*](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/496) | Registro no catálogo, com PDF disponível na página da obra; páginas não conferidas. | Apoio em [`fracao-e-decimal.md`](fundamentos/fracao-e-decimal.md). |
| [Um Livro Aberto — *Educação Financeira*](https://umlivroaberto.impa.br/producao/educacao-financeira/) | Descrição e habilidades BNCC listadas na página (EM13MAT104, EM13MAT203, EM13MAT303); PDFs indicados, texto não percorrido. | Porcentagem, juros e base em [`proporcao-e-porcentagem.md`](fundamentos/proporcao-e-porcentagem.md). |
| [LibreTexts Mathematics](https://math.libretexts.org/) e [OpenStax — Math](https://openstax.org/subjects/math) | Portais abertos de livros de álgebra, cálculo e estatística; sumário específico não conferido. | Exercícios das quatro operações. |
| [MIT OpenCourseWare — Mathematics](https://ocw.mit.edu/courses/mathematics/) | Catálogo de cursos com notas e provas em PDF. | Aprofundamento em análise e álgebra linear. |
| [Internet Archive](https://archive.org/): [Rudin](https://archive.org/details/principlesofmath00rudi), [Ahlfors](https://archive.org/details/complexanalysisi00ahlf), [Apostol](https://archive.org/details/calculus0000apos), [Hoffman & Kunze](https://archive.org/details/linearalgebra00hoff_0), [*Adding It Up*](https://archive.org/details/adding-it-up) | Identificadores e metadados dos itens conferidos pela API pública. Texto e paginação não verificados; alguns itens exigem empréstimo. | Referências clássicas de graduação e pesquisa sobre ensino. |
| [IMPA — Coleção Matemática Universitária](https://impa.br/editora/colecao-matematica-universitaria/) e [Coleção Projeto Euclides](https://impa.br/editora/projeto-euclides/) | Catálogos oficiais com títulos, autores e sumários de algumas obras; aquisição pela loja da editora. | Graduação e pós-graduação em português. |
| [OBMEP — provas e soluções](http://www.obmep.org.br/provas.htm) | Portal oficial com provas e soluções. | Banco de problemas de raciocínio. |
| [BNCC — Matemática](https://basenacionalcomum.mec.gov.br/abase/#fundamental/matematica) | Referência curricular citada nos arquivos de operações; trecho específico não localizado. | Contexto de ensino básico. |

## Fontes de terceiros — nível 3

| Fonte | Ressalva |
|---|---|
| Manoel Paiva, *Matemática Volume Único* — [cópia no PDF Coffee](https://pdfcoffee.com/matematica-volume-unico-manoel-paiva-ocr-pdf-free.html) | Reprodução hospedada fora da editora, com licença não confirmada. Útil como referência de ensino médio, mas não deve servir como fonte primária de uma citação. |

## Cobertura por documento do repositório

| Documento | Fontes de apoio | Nível |
|---|---|---|
| [`fundamentos/numeros-e-conjuntos.md`](fundamentos/numeros-e-conjuntos.md) | USP, *Controle da variação de quantidades* (sinopse); Rudin, cap. 1 (catálogo) | 2 |
| [`fundamentos/fracao-e-decimal.md`](fundamentos/fracao-e-decimal.md) | USP, *Cálculo é fácil* e *Introdução elementar ao cálculo* (catálogo); LibreTexts/OpenStax (portal) | 2 |
| [`fundamentos/proporcao-e-porcentagem.md`](fundamentos/proporcao-e-porcentagem.md) | *Função Afim*, pp. 9, 11, 18, 19, 28–33; *Educação Financeira* (página) | 1 e 2 |
| [`operacoes/adicao/adicao.md`](operacoes/adicao/adicao.md) | MML, cap. 2; *Adding It Up* (catálogo) | 1 e 2 |
| [`operacoes/subtracao/subtracao.md`](operacoes/subtracao/subtracao.md) | MML, cap. 2; *Adding It Up* (catálogo) | 1 e 2 |
| [`operacoes/multiplicacao/multiplicacao.md`](operacoes/multiplicacao/multiplicacao.md) | MML, caps. 2–3; Brown & Churchill (referência citada no arquivo, sem paginação conferida) | 1 e 2 |
| [`operacoes/divisao/divisao.md`](operacoes/divisao/divisao.md) | Soares, cap. 1; Brasil Escola e Mundo Educação (páginas indicadas no arquivo, não revisitadas nesta auditoria) | 1 e 2 |
| [`numeros-complexos/definicao-e-forma.md`](numeros-complexos/definicao-e-forma.md) | OpenStax, §§3.1 e 8.5 (texto); Soares, §§1.1–1.3 (sumário); Ahlfors (catálogo) | 1 e 2 |
| [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md) | OpenStax, §§3.1 e 8.5 (texto); Soares, cap. 1 (sumário) | 1 |

## O que ainda não está ancorado

- A conferência direta dos capítulos de números complexos abrange os trechos da OpenStax indicados acima. A revisão linha a linha dos nove documentos segue pendente.
- Não há paginação verificada para Rudin, Ahlfors, Apostol, Hoffman & Kunze, Brown & Churchill nem para os livros da USP listados como nível 2.
- O PDF de *Mathematics for Machine Learning* e os PDFs da USP não tiveram o texto integral percorrido nesta revisão; apenas sumários/metadados oficiais.
- Exemplos numéricos das quatro operações são verificados por [`scripts/verificar_exemplos.py`](scripts/verificar_exemplos.py), com aritmética exata: cadeias extraídas dos `.md`, checagens explícitas das contas com comentário e amostragem das quatro fórmulas. Isso cobre cálculo, não provas gerais.
- A cópia do Paiva em site de terceiros permanece sinalizada como nível 3.

## Catálogo de consulta

Critérios adotados em 30/11/2026: priorizar PDFs livremente disponíveis e portais institucionais abertos; na sequência, catálogos de obras usadas em graduação e pós-graduação. Todos os links foram consultados nessa data. A disponibilidade de leitura no Internet Archive pode variar por item.

### Acesso aberto e PDF gratuito

| Fonte | O que consultar | Acesso |
|---|---|---|
| [Um Livro Aberto de Matemática](https://umlivroaberto.impa.br/) (IMPA/OBMEP/Itaú Social) | [Função Afim](https://umlivroaberto.impa.br/producao/funcao-afim/) — proporcionalidade direta e taxa de variação; [PDF do professor](https://umlivroaberto.impa.br/wp-content/uploads/2026/09/Funcao_Afim_livro_professor.pdf) e [PDF do aluno](https://umlivroaberto.impa.br/wp-content/uploads/2026/09/Funcao_Afim_livro_estudante.pdf). [Educação Financeira](https://umlivroaberto.impa.br/producao/educacao-financeira/) — porcentagem e juros. | PDF gratuito |
| [Portal de Livros Abertos da USP](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/category/matematica) | [Controle da variação de quantidades](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/957) — iniciação à linguagem numérica; [Introdução elementar às técnicas do cálculo diferencial e integral](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/221); [Trigonometria](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/1158). | PDF gratuito · licença Creative Commons (varia por obra) |
| [Mathematics for Machine Learning](https://mml-book.com/) | [PDF do livro](https://mml-book.com/book/mml-book.pdf) — álgebra linear, geometria analítica, cálculo vetorial e otimização (nível de graduação avançado). | PDF gratuito |
| [LibreTexts Mathematics](https://math.libretexts.org/) | Coleções abertas de álgebra, cálculo, estatística e análise. | HTML e PDF gratuitos |
| [MIT OpenCourseWare — Mathematics](https://ocw.mit.edu/courses/mathematics/) | Notas de aula, listas de exercícios e provas de cursos de graduação e pós-graduação. | PDF gratuito |
| [OpenStax — Math](https://openstax.org/subjects/math) | Livros de álgebra, pré-cálculo e cálculo com exercícios e soluções selecionadas. | PDF gratuito e leitura online |

### Acervos e catálogos

| Obra ou catálogo | Por que serve | Onde encontrar |
|---|---|---|
| Walter Rudin — *Principles of Mathematical Analysis* | Referência clássica de análise real em nível de graduação avançado. | [Internet Archive](https://archive.org/details/principlesofmath00rudi) |
| Lars Ahlfors — *Complex Analysis* | Introdução rigorosa a funções de uma variável complexa; o capítulo 1 cobre $\mathbb{C}$, representação polar e funções analíticas. | [Internet Archive](https://archive.org/details/complexanalysisi00ahlf) |
| Tom Apostol — *Calculus* | Cálculo com tratamento analítico, útil para conferir limites e séries. | [Internet Archive](https://archive.org/details/calculus0000apos) |
| Hoffman e Kunze — *Linear Algebra* | Álgebra linear de nível superior, base para soma vetorial e transformações. | [Internet Archive](https://archive.org/details/linearalgebra00hoff_0) |
| National Research Council — *Adding It Up* | Pesquisa sobre ensino e aprendizagem dos fundamentos — ajuda a explicar por que equivalência e magnitude merecem mais espaço que decorar regras. | [Internet Archive](https://archive.org/details/adding-it-up) |
| Márcio Gomes Soares — *Cálculo em uma Variável Complexa* | O capítulo 1 trata do corpo $\mathbb{C}$ e da representação polar; o restante leva aos teoremas de Cauchy. | [IMPA Editora](https://impa.br/page-livros/calculo-em-uma-variavel-complexa) |
| Elon Lages Lima — *Álgebra Linear* e *Análise Real, vol. 1* | Textos brasileiros de graduação, com exercícios selecionados. | [Coleção Matemática Universitária — IMPA](https://impa.br/editora/colecao-matematica-universitaria/) |
| *Curso de Análise, vol. 1* e *Introdução à Álgebra* | Séries do IMPA voltadas à formação de pesquisadores e professores. | [Coleção Projeto Euclides — IMPA](https://impa.br/editora/projeto-euclides/) |
| Olimpíada Brasileira de Matemática das Escolas Públicas | Provas e soluções: banco de problemas para conferência de raciocínio. | [OBMEP — provas e soluções](http://www.obmep.org.br/provas.htm) |
| Manoel Paiva — *Matemática Volume Único* | Referência de ensino médio indicada. | [PDF hospedado por terceiros](https://pdfcoffee.com/matematica-volume-unico-manoel-paiva-ocr-pdf-free.html); verifique a licença da edição antes de reproduzir ou citar. |

As coleções da IMPA Editora são catálogos de publicação, com aquisição pela loja da editora; os itens do Internet Archive podem exigir empréstimo. Para download direto e irrestrito, use as fontes da seção anterior.

### Referências por tópico

| Tópico daqui | Primeira leitura sugerida |
|---|---|
| [Números e conjuntos](fundamentos/numeros-e-conjuntos.md) | USP, [Controle da variação de quantidades](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/957); Rudin, capítulo 1. |
| [Fração e decimal](fundamentos/fracao-e-decimal.md) | Um Livro Aberto, [Função Afim](https://umlivroaberto.impa.br/producao/funcao-afim/); USP, [Cálculo é fácil](https://livrosabertos.abcd.usp.br/portaldelivrosUSP/en/catalog/book/496). |
| [Proporção e porcentagem](fundamentos/proporcao-e-porcentagem.md) | Um Livro Aberto, [Educação Financeira](https://umlivroaberto.impa.br/producao/educacao-financeira/) e [Função Afim](https://umlivroaberto.impa.br/producao/funcao-afim/). |
| [Quatro operações](operacoes/adicao/adicao.md) | [LibreTexts](https://math.libretexts.org/) e [OpenStax](https://openstax.org/subjects/math) para exercícios; Hoffman e Kunze para a estrutura algébrica. |
| [Números complexos](numeros-complexos/definicao-e-forma.md) | *Mathematics for Machine Learning*, capítulos 2 e 3; Ahlfors, capítulo 1; Soares, capítulo 1. |
