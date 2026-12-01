<div align="center">

# 📐 matematica-fundamentos

**Fundamentos de matemática organizados por afinidade de objeto — do $\mathbb{N}$ ao $\mathbb{C}$ sem perder a conexão entre as ideias.**

[![versão 1.4.0](https://img.shields.io/badge/vers%C3%A3o-1.4.0-2f6fed?style=for-the-badge)](CHANGELOG.md)
[![licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-2ea44f?style=for-the-badge)](LICENSE)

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

O [verificador](scripts/verificar_exemplos.py) extrai igualdades numéricas em LaTeX dos tópicos e as recalcula com aritmética exata. Cadeias simbólicas e sintaxe fora do escopo são contabilizadas como ignoradas. Use a opção detalhada para ver cada caso.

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
| "Como lidar com sinais na subtração?" | [Subtração](operacoes/subtracao/subtracao.md) |
| "Por que $(a+bi)(c+di)$ tem $-bd$ na parte real?" | [Multiplicação](operacoes/multiplicacao/multiplicacao.md) |
| "Como dividir complexos sem deixar $i$ no denominador?" | [Divisão](operacoes/divisao/divisao.md) |
| "O que é o conjugado e para que ele serve?" | [Definição e forma](numeros-complexos/definicao-e-forma.md) |

## Referências

Consulte o [catálogo de fontes e os níveis de evidência](referencias.md).



Este repositório escreve $0{,}5$ com vírgula decimal, $\dfrac{a}{b}$ para álgebra e $i^2=-1$. Os detalhes estão em [`convencoes.md`](convencoes.md). Documentação e código seguem a [licença MIT](LICENSE); cada mudança é registrada no [`CHANGELOG.md`](CHANGELOG.md).
