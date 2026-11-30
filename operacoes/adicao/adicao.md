# Adição (soma) — conceito e regras

**Foco:** somar é compor quantidades. Em $\mathbb{C}$, é soma vetorial: partes reais com partes reais, partes imaginárias com partes imaginárias.

## 1. Introdução

A adição de $a$ e $b$ produz $a+b$. Os números são chamados de **parcelas** e o resultado é a **soma**.

- Em $\mathbb{N}$, $3+2$ é a quantidade de objetos obtida ao juntar um grupo de $3$ a um grupo de $2$.
- Em $\mathbb{Z}$, $-3+2$ é um deslocamento: ande $3$ para a esquerda e depois $2$ para a direita.
- Em $\mathbb{R}$, $a+b$ é uma posição na reta numérica.
- Em $\mathbb{C}$, $z+w$ é o vetor resultante da soma dos vetores $z$ e $w$ (regra do paralelogramo).

## 2. Estrutura e propriedades

| Propriedade | Vale? | Observação |
|---|---|---|
| Fechamento | sim em $\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R},\mathbb{C}$ | a soma permanece no conjunto |
| Neutro | $a+0=a$ | $0=0+0i$ em $\mathbb{C}$ |
| Inverso aditivo | $a+(-a)=0$ | não existe em $\mathbb{N}$ para $a>0$; em $\mathbb{C}$, $-z=-a-bi$ |
| Comutatividade | $a+b=b+a$ | a ordem das parcelas não altera a soma |
| Associatividade | $(a+b)+c=a+(b+c)$ | permite escrever $a+b+c$ sem parênteses |

A soma de várias parcelas é escrita com $\sum$: $\sum_{k=1}^{n} a_k = a_1+a_2+\cdots+a_n$.

## 3. Números simples

**Naturais:** some da direita para a esquerda, agrupando em dezenas, centenas etc. Quando a soma de uma casa passa de $9$, transporte a dezena para a casa seguinte.

$$247+138=385 \qquad (7+8=15 \Rightarrow 5 \text{ e transporte } 1)$$

**Inteiros:** se os sinais são iguais, some os módulos e mantenha o sinal. Se são diferentes, subtraia o menor módulo do maior e mantenha o sinal do maior.

$$-7+12=5,\qquad -7+(-12)=-19$$

**Decimais:** alinhe as vírgulas, completando com zeros à direita onde faltar casa.

$$2{,}75+0{,}4=2{,}75+0{,}40=3{,}15$$

**Frações:** com denominadores iguais, some os numeradores. Com denominadores diferentes, use o MMC.

$$\frac{1}{4}+\frac{1}{3}=\frac{3}{12}+\frac{4}{12}=\frac{7}{12}$$

## 4. Números complexos

Sejam $z=a+bi$ e $w=c+di$. Então:

$$ z+w=(a+c)+(b+d)i $$

Exemplo:

$$(3+2i)+(-1+5i)=(3-1)+(2+5)i=2+7i$$

Interpretação geométrica: $z$ é o ponto $(3,2)$ e $w$ é $(-1,5)$; a soma $(2,7)$ é a diagonal do paralelogramo formado a partir da origem.

Duas consequências úteis, com $\overline{z}=a-bi$:

$$ z+\overline{z}=2a \quad \text{(real)},\qquad z-\overline{z}=2bi \quad \text{(puramente imaginário)} $$

## 5. Casos especiais e armadilhas

- **Zero é neutro:** $a+0=a$; acrescentar zero não muda a parcela.
- **Transporte/espera:** em contas com números naturais, não esqueça o transporte da casa anterior.
- **Vírgula desalinhada:** $2{,}75+0{,}4$ não é $2{,}79$; alinhe as casas antes de somar.
- **Sinais em inteiros:** $-7+12$ é $5$, não $-19$; o sinal do resultado é o do maior módulo quando os sinais diferem.
- **Módulos não somam:** em geral $|z+w|\ne |z|+|w|$. Vale $|z+w|\le |z|+|w|$, com igualdade apenas quando $z$ e $w$ apontam na mesma direção (um é múltiplo real não negativo do outro).
- **Não some só as partes reais:** em complexos, a parte imaginária também entra.

## 6. Conferência

A soma é invertida pela subtração:

$$ (a+b)-b=a $$

Para complexos, compare separadamente:

$$ (a+bi)+(c+di)=(a+c)+(b+d)i \iff \operatorname{Re}=a+c \ \text{e}\ \operatorname{Im}=b+d $$

No exemplo, $(2+7i)-(-1+5i)=3+2i$, que recupera $z$.

## 7. Referência rápida

| Caso | Regra | Exemplo |
|---|---|---|
| Naturais | Some com transporte | $247+138=385$ |
| Inteiros, mesmo sinal | some módulos, mantenha sinal | $-7+(-12)=-19$ |
| Inteiros, sinais opostos | subtraia módulos, sinal do maior | $-7+12=5$ |
| Decimais | alinhe vírgulas | $2{,}75+0{,}40=3{,}15$ |
| Frações | MMC e some numeradores | $\frac14+\frac13=\frac7{12}$ |
| Complexos | $(a+c)+(b+d)i$ | $(3+2i)+(-1+5i)=2+7i$ |

## Referências

- Brasil, Ministério da Educação. [BNCC — Matemática](https://basenacionalcomum.mec.gov.br/abase/#fundamental/matematica).
- National Research Council. [*Adding It Up: Helping Children Learn Mathematics*](https://doi.org/10.17226/9822). National Academies Press, 2001.
