<div align="center">

# 📐 matematica-fundamentos

**Fundamentos de matemática organizados por afinidade de objeto — do $\mathbb{N}$ ao $\mathbb{C}$ sem perder a conexão entre as ideias.**

[![versão 1.6.0](https://img.shields.io/badge/vers%C3%A3o-1.6.0-2f6fed?style=for-the-badge)](CHANGELOG.md)
[![licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-2ea44f?style=for-the-badge)](LICENSE)

</div>

---

Aqui **o objeto de estudo manda**: fração, porcentagem, logaritmo e cada operação são documentos completos, com números simples e números complexos na mesma página. O tipo de número é seção, não pasta. A série de notação científica mantém o mesmo compromisso: cada artigo parte de uma forma gráfica e separa **forma, som e função**. As regras de escrita ficam em [`convencoes.md`](convencoes.md) — em particular, separador decimal é a vírgula ($0{,}5$) e $i^2=-1$.

## Sumário

- [Visão geral](#visão-geral)
- [Conteúdo](#conteúdo)
  - [Fundamentos](#fundamentos)
  - [Operações](#operações)
  - [Números complexos](#números-complexos)
  - [Escrita e notação científica](#escrita-e-notação-científica)
  - [Apoio](#apoio)
- [Como ler](#como-ler)
- [Verificação](#verificação)
- [Mapa rápido](#mapa-rápido)
- [Referências](#referências)
- [Convenções e licença](#convenções-e-licença)

## Visão geral

| Princípio | O que significa na prática |
|---|---|
| Afinidade de objeto | Pastas por ideia — fundamentos, operações, números complexos — nunca por tipo de número. |
| Um arquivo, uma ideia | Cada operação traz introdução, propriedades, números simples, números complexos, armadilhas, conferência e referência rápida. |
| Uma fórmula, uma fonte | A fórmula complexa de cada operação é a de [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md); os arquivos de operação a aplicam sem repetir a derivação. |
| Notação única | Vírgula decimal, $\dfrac{a}{b}$ em álgebra, $i^2=-1$ e denominador sempre não nulo. |
| Forma, som e função | A série de notação separa a história gráfica da letra, seu valor sonoro e a convenção científica que a reutiliza. |

## Conteúdo

### Fundamentos

| Documento | O que você encontra |
|---|---|
| [Números e conjuntos](fundamentos/numeros-e-conjuntos.md) | [Classificação dos números](fundamentos/numeros-e-conjuntos.md#classificação-dos-números), inclusões de $\mathbb{N}$ a $\mathbb{C}$ e operações fechadas. |
| [Fração e decimal](fundamentos/fracao-e-decimal.md) | Definição, equivalência, MDC, dízimas e conversões. |
| [Proporção e porcentagem](fundamentos/proporcao-e-porcentagem.md) | Parte/todo, razão, base, variações sucessivas e ponto percentual. |
| [Logaritmos](fundamentos/logaritmos.md) | Definição como expoente, propriedades, logaritmo complexo, armadilhas e tábuas de $1$ a $99$. |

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

### Escrita e notação científica

Sete artigos sobre a passagem da forma gráfica ao símbolo científico. Cada um segue `contexto histórico → agentes → aplicações → tabela de letras → leitura guiada`, com a ressalva de que a forma, o som e a função são camadas distintas.

| Documento | O que você encontra |
|---|---|
| [Da escrita à notação científica](notacao/da-escrita-a-notacao-cientifica.md) | Apresentação da série, índice dos sete artigos e tabela de referência de símbolos. |
| [1. Fenício](notacao/fenicio.md) | 22 sinais consonantais, o álefe e a passagem ao alfabeto grego. |
| [2. Grego](notacao/grego.md) | 24 letras, $\pi$, $\sigma$, $\Sigma$ e a leitura de fórmulas científicas. |
| [3. Etrusco](notacao/etrusco.md) | A mediação entre o grego ocidental e o latim, com as três letras para /k/. |
| [4. Aramaico](notacao/aramaico.md) | 22 letras imperiais, Elefantina e a passagem ao álefe hebraico. |
| [5. Hebraico](notacao/hebraico.md) | 22 letras, numeração e a notação $\aleph_0$ dos conjuntos infinitos. |
| [6. Cirílico](notacao/cirilico.md) | 33 letras do russo, `Ш` e o pente de Dirac. |
| [7. Latino](notacao/latino.md) | 26 letras, com `C` como coulomb, carbono, cobalto ou citosina. |

### Apoio

| Documento | O que você encontra |
|---|---|
| [Convenções](convencoes.md) | Notação numérica, conjuntos, complexos, estrutura dos arquivos e regras dos artigos históricos. |
| [Template de tópico](templates/topico.md) | Modelo com as sete seções obrigatórias para novos documentos de operação. |
| [Template de artigo histórico](templates/artigo-historico.md) | Modelo com as cinco seções da série de escrita e notação. |
| [Referências com localização](referencias.md) | Níveis de evidência, capítulos e páginas conferidos — e o que ainda não foi ancorado. |
| [Verificador de exemplos](scripts/verificar_exemplos.py) | Recálculo das igualdades numéricas, das quatro fórmulas complexas, das aproximações declaradas e das tábuas de logaritmos. |
| [Notas de versão](CHANGELOG.md) | Histórico de mudanças do repositório. |
| [Licença MIT](LICENSE) | Termos de uso do código e da documentação. |

## Como ler

1. Leia [`convencoes.md`](convencoes.md) uma vez. Ele define vírgula decimal, dízimas, conjuntos e o sentido de $\operatorname{Im}(a+bi)$.
2. Para identificar o objeto, comece pelos [fundamentos](#fundamentos). Para executar uma conta, vá direto à [operação](#operações) correspondente.
3. Dentro da operação, compare as seções "Números simples" e "Números complexos": a ideia é a mesma, muda apenas o conjunto.
4. Confira a fórmula em [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md) e valide o resultado com a seção "Conferência".
5. Para a história dos símbolos, comece pelo [hub da série](notacao/da-escrita-a-notacao-cientifica.md) e siga a ordem dos sete artigos; a tabela de referência serve para localizar um símbolo específico.
6. Ao escrever um tópico novo de operação, copie [`templates/topico.md`](templates/topico.md); para um artigo histórico, use [`templates/artigo-historico.md`](templates/artigo-historico.md).

## Verificação

O [verificador](scripts/verificar_exemplos.py) extrai igualdades numéricas em LaTeX dos tópicos e da série de notação, e as recalcula com aritmética exata. Cadeias simbólicas e sintaxe fora do escopo são contabilizadas como ignoradas; aproximações declaradas são conferidas com tolerância explícita. As tábuas de logaritmos têm os $883$ valores recalculados contra $\log_b n$, com tolerância de meia unidade da última casa; exemplos de logaritmos reais e complexos são conferidos em ponto flutuante com tolerância declarada. Use a opção detalhada para ver cada caso.

```bash
python scripts/verificar_exemplos.py
python scripts/verificar_exemplos.py --detalhes
```

As checagens explícitas recalculam expressões mantidas no próprio script. Ao editar um exemplo correspondente no Markdown, atualize também sua expressão no verificador. O script ainda testa as fórmulas complexas em amostras racionais.

## Mapa rápido

| Dúvida | Comece por |
|---|---|
| "O que é uma fração e por que $\frac{3}{4}=\frac{6}{8}$?" | [Fração e decimal](fundamentos/fracao-e-decimal.md) |
| "Como $\mathbb{N}$ se encaixa em $\mathbb{C}$?" | [Números e conjuntos](fundamentos/numeros-e-conjuntos.md) |
| "20% de 50 é o mesmo que 20% de 200?" | [Proporção e porcentagem](fundamentos/proporcao-e-porcentagem.md) |
| "Como ler $\log_2 8$ e por que $\log_b(ac)=\log_b a+\log_b c$?" | [Logaritmos](fundamentos/logaritmos.md) |
| "Como lidar com sinais na subtração?" | [Subtração](operacoes/subtracao/subtracao.md) |
| "Por que $(a+bi)(c+di)$ tem $-bd$ na parte real?" | [Multiplicação](operacoes/multiplicacao/multiplicacao.md) |
| "Como dividir complexos sem deixar $i$ no denominador?" | [Divisão](operacoes/divisao/divisao.md) |
| "O que é o conjugado e para que ele serve?" | [Definição e forma](numeros-complexos/definicao-e-forma.md) |
| "De onde vem o símbolo $\pi$?" | [Grego](notacao/grego.md) |
| "Por que $\aleph_0$ é o tamanho dos naturais?" | [Hebraico](notacao/hebraico.md) |
| "Por que `C` pode ser coulomb, carbono, cobalto ou citosina?" | [Latino](notacao/latino.md) |

## Referências

Consulte o [catálogo de fontes e os níveis de evidência](referencias.md).

## Convenções e licença

Este repositório escreve $0{,}5$ com vírgula decimal, $\dfrac{a}{b}$ para álgebra e $i^2=-1$. Os detalhes estão em [`convencoes.md`](convencoes.md). Documentação e código seguem a [licença MIT](LICENSE); cada mudança é registrada no [`CHANGELOG.md`](CHANGELOG.md).
