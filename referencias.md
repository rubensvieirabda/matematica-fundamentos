# Referências com localização

Este arquivo complementa a seção [`Referências`](README.md#referências) do `README.md`. Ele registra **onde**, em cada fonte, encontrar o material que sustenta os tópicos do repositório — e, com a mesma importância, **onde a localização não foi conferida**.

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

- [Página da obra na IMPA Editora](https://impa.br/page-livros/calculo-em-uma-variavel-complexa). Sumário oficial conferido; a editora não oferece PDF gratuito nesta página.
- Localizações: capítulo 1, **Números Complexos** — §1.1 Introdução, §1.2 O corpo $\mathbb{C}$, §1.3 Representação Polar, §1.4 Exercícios. Na sequência: capítulo 2, Cálculo no Plano; capítulo 3, Funções Holomorfas; capítulo 5, Teoria de Cauchy.
- Usado aqui para: forma $a+bi$, conjugado, módulo e argumento em [`numeros-complexos/definicao-e-forma.md`](numeros-complexos/definicao-e-forma.md); quatro operações em [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md); racionalização pelo conjugado em [`operacoes/divisao/divisao.md`](operacoes/divisao/divisao.md). Sem paginação verificada.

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
| [`numeros-complexos/definicao-e-forma.md`](numeros-complexos/definicao-e-forma.md) | Soares, §§1.1–1.3; MML, caps. 2–3; Ahlfors (catálogo) | 1 e 2 |
| [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md) | Soares, cap. 1; MML, caps. 2–3 | 1 |

## O que ainda não está ancorado

- Nenhuma afirmação dos nove documentos foi confrontada **linha a linha** com uma edição específica. As fontes apoiam os tópicos, não cada frase.
- Não há paginação verificada para Rudin, Ahlfors, Apostol, Hoffman & Kunze, Brown & Churchill nem para os livros da USP listados como nível 2.
- O PDF de *Mathematics for Machine Learning* e os PDFs da USP não tiveram o texto integral percorrido nesta revisão; apenas sumários/metadados oficiais.
- Exemplos numéricos das quatro operações são verificados por [`scripts/verificar_exemplos.py`](scripts/verificar_exemplos.py), com aritmética exata: cadeias extraídas dos `.md`, checagens explícitas das contas com comentário e amostragem das quatro fórmulas. Isso cobre cálculo, não provas gerais.
- A cópia do Paiva em site de terceiros permanece sinalizada como nível 3.
