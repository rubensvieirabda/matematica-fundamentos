# Subtração — conceito e regras

**Foco:** subtrair é acrescentar o inverso: $a-b=a+(-b)$. Em $\mathbb{C}$, é a diferença entre dois vetores e seu módulo é a distância entre os dois pontos.

## 1. Introdução

Na subtração $a-b$, $a$ é o **minuendo**, $b$ é o **subtraendo** e o resultado é a **diferença**.

- Em $\mathbb{N}$, $5-3$ responde "quanto falta de $3$ para chegar a $5$?"; $3-5$ não tem resposta natural.
- Em $\mathbb{Z}$, $3-5=-2$: o resultado é o deslocamento necessário para voltar de $5$ a $3$.
- Em $\mathbb{R}$, $a-b$ é a distância orientada de $b$ até $a$.
- Em $\mathbb{C}$, $z-w$ é o vetor que vai de $w$ até $z$; $|z-w|$ é a distância geométrica entre eles.

## 2. Estrutura e propriedades

| Propriedade | Vale? | Observação |
|---|---|---|
| Fechamento | $\mathbb{N}$: não sempre; $\mathbb{Z},\mathbb{Q},\mathbb{R},\mathbb{C}$: sim | $3-5\notin\mathbb{N}$, mas $-2\in\mathbb{Z}$ |
| Neutro à direita | $a-0=a$ | mas $0-a=-a$: zero **não** é neutro à esquerda |
| Comutatividade | não | $5-3=2$, mas $3-5=-2$ |
| Associatividade | não | $(10-5)-2=3$, mas $10-(5-2)=7$ |

A identidade $a-b=a+(-b)$ é a ferramenta principal: ela transforma subtração em adição de um inverso. Por isso a subtração não forma grupo — não há elemento neutro bilateral.

## 3. Números simples

**Naturais:** só é possível quando o minuendo é maior ou igual ao subtraendo. Quando uma casa não alcança, "peque" uma unidade da casa superior.

$$503-278=225$$

Passo a passo: $503$ vira $4$ centenas, $10$ dezenas; a dezena emprestada vira $9$ dezenas e $13$ unidades. Então $13-8=5$, $9-7=2$, $4-2=2$.

**Inteiros:** aplique $a-b=a+(-b)$.

$$-4-6=-4+(-6)=-10,\qquad -4-(-6)=-4+6=2$$

**Decimais:** alinhe as vírgulas antes de subtrair.

$$5{,}2-1{,}75=5{,}20-1{,}75=3{,}45$$

**Frações:** use o MMC e subtraia os numeradores.

$$\frac{3}{4}-\frac{1}{2}=\frac{3}{4}-\frac{2}{4}=\frac{1}{4}$$

## 4. Números complexos

Sejam $z=a+bi$ e $w=c+di$. Então:

$$ z-w=(a-c)+(b-d)i $$

Exemplo:

$$(2-3i)-(-1+4i)=(2-(-1))+(-3-4)i=3-7i$$

Atenção ao distribuir o sinal negativo: $-w=-c-di$. Portanto $-(-1+4i)=1-4i$, não $1+4i$.

Interpretação geométrica: $z-w$ é o vetor com origem em $w$ e ponta em $z$. Consequentemente:

$$ |z-w|=|w-z| \quad \text{(distância é simétrica)},\qquad z-w=0 \iff z=w $$

## 5. Casos especiais e armadilhas

- **Resultado negativo em $\mathbb{N}$:** $3-5$ não existe em $\mathbb{N}$; para continuar, amplie para $\mathbb{Z}$.
- **Empréstimo atravessando zero:** em $503-278$, a centena empresta para a dezena antes de a dezena emprestar para a unidade.
- **Trocar a ordem:** $5-3\ne 3-5$. A subtração é anticomutativa no sentido $a-b=-(b-a)$.
- **Sinal do subtraendo:** $-4-(-6)=2$; subtrair um negativo é somar.
- **Desigualdade triangular:** vale $|z-w|\ge \big||z|-|w|\big|$. Usar $|z-w|=|z|-|w|$ sem verificar a direção é erro comum.
- **Parte imaginária:** em complexos, subtraia também os coeficientes de $i$; não trate $b$ e $d$ como se fossem o mesmo número.

## 6. Conferência

A subtração é invertida pela adição:

$$ (a-b)+b=a $$

No exemplo complexo:

$$ (3-7i)+(-1+4i)=2-3i=z $$

Como conferência adicional, compare $|z-w|$ com a distância entre os pontos $(a,b)$ e $(c,d)$:

$$ |z-w|=\sqrt{(a-c)^2+(b-d)^2} $$

## 7. Referência rápida

| Caso | Regra | Exemplo |
|---|---|---|
| Natural | exige minuendo $\ge$ subtraendo; empréstimo | $503-278=225$ |
| Inteiro | $a-b=a+(-b)$ | $-4-(-6)=2$ |
| Decimal | alinhe vírgulas | $5{,}20-1{,}75=3{,}45$ |
| Fração | MMC e subtraia numeradores | $\frac34-\frac12=\frac14$ |
| Complexo | $(a-c)+(b-d)i$ | $(2-3i)-(-1+4i)=3-7i$ |
| Distância | $|z-w|=\sqrt{(a-c)^2+(b-d)^2}$ | $z=2-3i,\ w=-1+4i \Rightarrow \sqrt{58}$ |

## Referências

- Brasil, Ministério da Educação. [BNCC — Matemática](https://basenacionalcomum.mec.gov.br/abase/#fundamental/matematica).
- National Research Council. [*Adding It Up: Helping Children Learn Mathematics*](https://doi.org/10.17226/9822). National Academies Press, 2001.
