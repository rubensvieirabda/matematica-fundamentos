# Números e conjuntos — do natural ao complexo

**Foco:** entender cada conjunto pelo que ele permite fazer, não apenas pela lista de elementos. "Números simples" ao longo do repositório significa os números reais usuais (naturais, inteiros, racionais e irracionais); é um rótulo didático, não um termo técnico.

## 1. Introdução

### Classificação dos números

As classes abaixo identificam o conjunto mais específico da cadeia para cada exemplo. Um natural também é inteiro, racional, real e complexo.

| Classe | Pertence a | Exemplos |
|---|---|---|
| Naturais | $\mathbb{N}$ | $0$, $5$ |
| Inteiros que não são naturais | $\mathbb{Z}\setminus\mathbb{N}$ | $-3$ |
| Racionais que não são inteiros | $\mathbb{Q}\setminus\mathbb{Z}$ | $\dfrac{1}{2}$, $0{,}75$ |
| Irracionais | $\mathbb{R}\setminus\mathbb{Q}$ | $\sqrt{2}$, $\pi$ |
| Complexos não reais | $\mathbb{C}\setminus\mathbb{R}$ | $i$, $2+3i$ |

Os reais se dividem em racionais e irracionais. Entre os complexos, a parte imaginária distingue os reais ($b=0$) dos não reais ($b\ne 0$) na forma $a+bi$.

### Por que ampliar os conjuntos

Um conjunto numérico é um domínio com operações e propriedades. Ao ampliar o domínio, ganhamos soluções para problemas antes impossíveis:

- `2 - 5` não tem solução em $\mathbb{N}$, mas tem em $\mathbb{Z}$: $-3$.
- `2 : 4` não tem solução em $\mathbb{Z}$, mas tem em $\mathbb{Q}$: $\dfrac{1}{2}$.
- $x^2 = 2$ não tem solução em $\mathbb{Q}$, mas tem em $\mathbb{R}$: $\sqrt{2}$ (e $-\sqrt{2}$).
- $x^2 = -1$ não tem solução em $\mathbb{R}$, mas tem em $\mathbb{C}$: $i$ (e $-i$).

A cadeia de inclusão é:

$$ \mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\subset\mathbb{C} $$

## 2. Os conjuntos

### Naturais

Adotamos $\mathbb{N}=\{0,1,2,\ldots\}$; quando precisamos excluir o zero, escrevemos $\mathbb{N}^*=\{1,2,3,\ldots\}$. Servem para contar e ordenar. São fechados para adição e multiplicação, mas não para subtração nem para divisão.

### Inteiros

$\mathbb{Z}=\{\ldots,-2,-1,0,1,2,\ldots\}$ acrescenta o inverso aditivo de cada natural. Aqui $a+(-a)=0$ sempre tem solução. A multiplicação ainda é fechada, mas a divisão não: $1:2\notin\mathbb{Z}$.

### Racionais

$$ \mathbb{Q}=\left\{\dfrac{p}{q}\;:\;p,q\in\mathbb{Z},\ q\ne 0\right\} $$

A mesma fração tem muitas escritas; $\dfrac{p}{q}=\dfrac{pk}{qk}$ para $k\ne 0$. A forma irredutível, obtida pelo MDC, é a referência. O decimal de um racional é sempre finito ou periódico; recíproco: todo decimal finito ou periódico é racional. Detalhes em [Fração e decimal](fracao-e-decimal.md).

### Irracionais e reais

Um irracional não pode ser escrito como $\dfrac{p}{q}$ com inteiros. Exemplos: $\sqrt{2}$, $\pi$, $e$. Seus decimais são infinitos e não periódicos.

$$ \mathbb{R}=\mathbb{Q}\cup(\mathbb{R}\setminus\mathbb{Q}) $$

Além de ordenado, $\mathbb{R}$ é **completo**: todo subconjunto não vazio e limitado superiormente possui supremo em $\mathbb{R}$. É essa propriedade que permite falar de limites, continuidade e medidas com segurança. Entre dois reais distintos sempre há outro real; o mesmo vale para racionais (densidade).

### Complexos

$$ \mathbb{C}=\{a+bi\;:\;a,b\in\mathbb{R},\ i^2=-1\} $$

Os reais aparecem como $b=0$, então $\mathbb{R}\subset\mathbb{C}$. Chamamos de puramente imaginários os complexos com $a=0$ e $b\ne 0$. Em $\mathbb{C}$, não há uma ordem total compatível com adição e multiplicação. Veja [Definição e forma](../numeros-complexos/definicao-e-forma.md).

## 3. Operações fechadas em cada conjunto

| Conjunto | $+$ | $-$ | $\times$ | $\div$ (divisor $\ne 0$) |
|:---:|:---:|:---:|:---:|:---:|
| $\mathbb{N}$ | sim | não sempre | sim | não sempre |
| $\mathbb{Z}$ | sim | sim | sim | não sempre |
| $\mathbb{Q}$ | sim | sim | sim | sim |
| $\mathbb{R}$ | sim | sim | sim | sim |
| $\mathbb{C}$ | sim | sim | sim | sim |

A divisão por zero é indefinida em **todos** os conjuntos: não existe $q$ com $0\cdot q=a$ quando $a\ne 0$, e $0:0$ não determina um único valor.

## 4. Conferência

Para verificar se um resultado permaneceu no conjunto desejado, responda a duas perguntas:

1. **Pertinência:** o resultado satisfaz a definição do conjunto? Ex.: $\dfrac{3}{4}\in\mathbb{Q}$ e $-\dfrac{3}{4}\in\mathbb{Q}$; $\sqrt{2}\notin\mathbb{Q}$.
2. **Inverso:** a operação de volta recupera o valor? Ex.: $(2:4)\times 4=2$ em $\mathbb{Q}$, mas $2:4$ não existe em $\mathbb{Z}$.

## 5. Referência rápida

| Ideia | Forma curta |
|---|---|
| Inclusão | $\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\subset\mathbb{C}$ |
| Fração equivalente | $\dfrac{p}{q}=\dfrac{pk}{qk}$, $k\ne 0$ |
| Decimal de racional | finito ou periódico |
| Completude | todo conjunto limitado tem supremo em $\mathbb{R}$ |
| Complexo | $a+bi$, $i^2=-1$ |
| Divisão por zero | sempre indefinida |

## Referências

- Brasil, Ministério da Educação. [Base Nacional Comum Curricular (BNCC) — Matemática](https://basenacionalcomum.mec.gov.br/abase/#fundamental/matematica).
- National Research Council. [*Adding It Up: Helping Children Learn Mathematics*](https://doi.org/10.17226/9822). National Academies Press, 2001.
