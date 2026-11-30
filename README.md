<div align="center">

# 📐 matematica-fundamentos

**Fundamentos de matemática organizados por afinidade de objeto — do $\mathbb{N}$ ao $\mathbb{C}$ sem perder a conexão entre as ideias.**

[![versão 1.4.0](https://img.shields.io/badge/vers%C3%A3o-1.4.0-2f6fed?style=for-the-badge)](CHANGELOG.md)
[![licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-2ea44f?style=for-the-badge)](LICENSE)
[![9 tópicos](https://img.shields.io/badge/t%C3%B3picos-9-f59e0b?style=for-the-badge)](#conteúdo)
[![atualizado em 30/11/2026](https://img.shields.io/badge/atualizado-30%2F11%2F2026-8250df?style=for-the-badge)](CHANGELOG.md)
[![notação pt-BR](https://img.shields.io/badge/nota%C3%A7%C3%A3o-pt--BR-0e7490?style=for-the-badge)](convencoes.md)
[![Markdown + LaTeX](https://img.shields.io/badge/Markdown%20%2B%20LaTeX-4b5563?style=for-the-badge)](convencoes.md)
[![exemplos verificados](https://img.shields.io/badge/exemplos-verificados-2ea44f?style=for-the-badge)](scripts/verificar_exemplos.py)

</div>

---

Aqui **o objeto de estudo manda**: fração, porcentagem e cada operação são documentos completos, com números simples e números complexos na mesma página. O tipo de número é seção, não pasta. As regras de escrita ficam em [`convencoes.md`](convencoes.md) — em particular, separador decimal é a vírgula ($0{,}5$) e $i^2=-1$.

## Sumário

- [Visão geral](#visão-geral)
- [Conteúdo](#conteúdo)
  - [Fundamentos](#fundamentos)
  - [Operações](#operações)
  - [Números complexos](#números-complexos)
  - [Apoio](#apoio)
- [Como ler](#como-ler)
- [Verificação](#verificação)
- [Mapa rápido](#mapa-rápido)
- [Referências](#referências)
  - [Acesso aberto e PDF gratuito](#acesso-aberto-e-pdf-gratuito)
  - [Acervos e catálogos](#acervos-e-catálogos)
  - [Referências por tópico](#referências-por-tópico)
- [Convenções e licença](#convenções-e-licença)

## Visão geral

| Princípio | O que significa na prática |
|---|---|
| Afinidade de objeto | Pastas por ideia — fundamentos, operações, números complexos — nunca por tipo de número. |
| Um arquivo, uma ideia | Cada operação traz introdução, propriedades, números simples, números complexos, armadilhas, conferência e referência rápida. |
| Uma fórmula, uma fonte | A fórmula complexa de cada operação é a de [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md); os arquivos de operação a aplicam sem repetir a derivação. |
| Notação única | Vírgula decimal, $\dfrac{a}{b}$ em álgebra, $i^2=-1$ e denominador sempre não nulo. |

## Conteúdo

### Fundamentos

| Documento | O que você encontra |
|---|---|
| [Números e conjuntos](fundamentos/numeros-e-conjuntos.md) | De $\mathbb{N}$ a $\mathbb{C}$: inclusões, operações fechadas e a cadeia $\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\subset\mathbb{C}$. |
| [Fração e decimal](fundamentos/fracao-e-decimal.md) | Definição, equivalência, MDC, dízimas e conversões. |
| [Proporção e porcentagem](fundamentos/proporcao-e-porcentagem.md) | Parte/todo, razão, base, variações sucessivas e ponto percentual. |

### Operações

Roteiro de cada arquivo: `introdução → estrutura e propriedades → números simples → números complexos → armadilhas → conferência → referência rápida`.

| Documento | O que você encontra |
|---|---|
| [Adição (soma)](operacoes/adicao/adicao.md) | Soma com transporte, sinais, vírgulas, MMC e soma vetorial em $\mathbb{C}$. |
| [Subtração](operacoes/subtracao/subtracao.md) | Empréstimo, $a-b=a+(-b)$, não comutatividade e distância entre complexos. |
| [Multiplicação](operacoes/multiplicacao/multiplicacao.md) | Produtos parciais, regra de sinais, casas decimais e a origem do termo $-bd$. |
| [Divisão — método da chave](operacoes/divisao/divisao.md) | As 7 regras do método da chave, $\dfrac{a}{b}$ e divisão pelo conjugado. |

`adicao` é o nome canônico da pasta; `soma` permanece como sinônimo no título e no texto.

### Números complexos

| Documento | O que você encontra |
|---|---|
| [Definição e forma](numeros-complexos/definicao-e-forma.md) | $a+bi$, parte real e imaginária, conjugado, módulo, argumento e plano complexo. |
| [Operações](numeros-complexos/operacoes.md) | As quatro fórmulas consolidadas, um exemplo encadeado e a tabela de propriedades. |

### Apoio

| Documento | O que você encontra |
|---|---|
| [Convenções](convencoes.md) | Notação numérica, conjuntos, complexos e estrutura dos arquivos. |
| [Template de tópico](templates/topico.md) | Modelo com as sete seções obrigatórias para novos documentos. |
| [Referências com localização](referencias.md) | Níveis de evidência, capítulos e páginas conferidos — e o que ainda não foi ancorado. |
| [Verificador de exemplos](scripts/verificar_exemplos.py) | Recálculo exato das igualdades numéricas e das quatro fórmulas complexas. |
| [Notas de versão](CHANGELOG.md) | Histórico de mudanças do repositório. |
| [Licença MIT](LICENSE) | Termos de uso do código e da documentação. |

## Como ler

1. Leia [`convencoes.md`](convencoes.md) uma vez. Ele define vírgula decimal, dízimas, conjuntos e o sentido de $\operatorname{Im}(a+bi)$.
2. Para identificar o objeto, comece pelos [fundamentos](#fundamentos). Para executar uma conta, vá direto à [operação](#operações) correspondente.
3. Dentro da operação, compare as seções "Números simples" e "Números complexos": a ideia é a mesma, muda apenas o conjunto.
4. Confira a fórmula em [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md) e valide o resultado com a seção "Conferência".
5. Ao escrever um tópico novo, copie [`templates/topico.md`](templates/topico.md) e mantenha as sete seções.

## Verificação

As contas não ficam só no papel: [`scripts/verificar_exemplos.py`](scripts/verificar_exemplos.py) percorre os nove documentos, extrai cadeias de igualdade em LaTeX e as recalcula com `fractions.Fraction` — sem ponto flutuante. Cadeias simbólicas são ignoradas e contabilizadas, nunca tratadas como falha; contas com comentário ou $i^2$ escrito como potência têm checagem explícita. As quatro fórmulas complexas e algumas propriedades são ainda testadas em amostras racionais.

```bash
python scripts/verificar_exemplos.py
python scripts/verificar_exemplos.py --detalhes
```

Na última execução: **116 cadeias automáticas**, **13 checagens explícitas**, **5 normas ao quadrado**, **34 verificações de fórmulas/propriedades** e **0 falhas**. Isso cobre aritmética e consistência interna; não substitui prova nem revisão externa. Os limites da evidência externa estão em [`referencias.md`](referencias.md).

## Mapa rápido

| Dúvida | Comece por |
|---|---|
| "O que é uma fração e por que $\frac{3}{4}=\frac{6}{8}$?" | [Fração e decimal](fundamentos/fracao-e-decimal.md) |
| "Como $\mathbb{N}$ se encaixa em $\mathbb{C}$?" | [Números e conjuntos](fundamentos/numeros-e-conjuntos.md) |
| "20% de 50 é o mesmo que 20% de 200?" | [Proporção e porcentagem](fundamentos/proporcao-e-porcentagem.md) |
| "Como lidar com sinais na subtração?" | [Subtração](operacoes/subtracao/subtracao.md) |
| "Por que $(a+bi)(c+di)$ tem $-bd$ na parte real?" | [Multiplicação](operacoes/multiplicacao/multiplicacao.md) |
| "Como dividir complexos sem deixar $i$ no denominador?" | [Divisão](operacoes/divisao/divisao.md) |
| "O que é o conjugado e para que ele serve?" | [Definição e forma](numeros-complexos/definicao-e-forma.md) |

## Referências

Critérios adotados em 30/11/2026: priorizar PDFs livremente disponíveis e portais institucionais abertos; na sequência, catálogos de obras usadas em graduação e pós-graduação. Todos os links foram consultados nessa data. A disponibilidade de leitura no Internet Archive pode variar por item. O detalhamento com capítulos, páginas e níveis de evidência está em [`referencias.md`](referencias.md).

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

## Convenções e licença

Este repositório escreve $0{,}5$ com vírgula decimal, $\dfrac{a}{b}$ para álgebra e $i^2=-1$. Os detalhes estão em [`convencoes.md`](convencoes.md). Documentação e código seguem a [licença MIT](LICENSE); cada mudança é registrada no [`CHANGELOG.md`](CHANGELOG.md).
