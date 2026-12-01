# Operações com números complexos — fórmulas consolidadas

**Foco:** reunir as quatro operações em um só lugar. A derivação de cada uma e as armadilhas estão nos arquivos de [adição](../operacoes/adicao/adicao.md), [subtração](../operacoes/subtracao/subtracao.md), [multiplicação](../operacoes/multiplicacao/multiplicacao.md) e [divisão](../operacoes/divisao/divisao.md).

Sejam $z=a+bi$ e $w=c+di$, com $a,b,c,d\in\mathbb{R}$ e $i^2=-1$.

## 1. As quatro fórmulas

| Operação | Fórmula | Leitura |
|---|---|---|
| Adição | $z+w=(a+c)+(b+d)i$ | soma vetorial: Some as partes reais e some as partes imaginárias. |
| Subtração | $z-w=(a-c)+(b-d)i$ | vetor de $w$ até $z$; $|z-w|$ é a distância entre os dois pontos. |
| Multiplicação | $zw=(ac-bd)+(ad+bc)i$ | use $i^2=-1$. Os módulos se multiplicam. Com ambos os fatores não nulos, os argumentos se somam módulo $2\pi$. |
| Divisão | $\dfrac{z}{w}=\dfrac{z\overline{w}}{w\overline{w}}=\dfrac{ac+bd}{c^2+d^2}+\dfrac{bc-ad}{c^2+d^2}i$ | racionalize pelo conjugado; exija $c^2+d^2\ne 0$. |

A divisão é a única que exige condição extra: $c$ e $d$ não podem ser ambos zero. Nas demais, $w=0$ é permitido.

## 2. Exemplo encadeado

Tome $z=3+2i$ e $w=1-4i$.

**Adição:**

$$ z+w=(3+1)+(2-4)i=4-2i $$

**Subtração:**

$$ z-w=(3-1)+(2-(-4))i=2+6i $$

**Multiplicação:**

$$ zw=(3\cdot1-2\cdot(-4))+(3\cdot(-4)+2\cdot1)i=11-10i $$

Conferência direta: $(3+2i)(1-4i)=3-12i+2i-8i^2=3-10i+8=11-10i$, pois $-8i^2=8$.

**Divisão:**

$$ \frac{z}{w}=\frac{(3+2i)(1+4i)}{1^2+(-4)^2}=\frac{3+12i+2i+8i^2}{17}=\frac{-5+14i}{17}=-\frac{5}{17}+\frac{14}{17}i $$

Conferência multiplicando de volta:

$$ \left(-\frac{5}{17}+\frac{14}{17}i\right)(1-4i)=\frac{-5+56}{17}+\frac{20+14}{17}i=3+2i=z $$

## 3. Propriedades que valem para $z,w,u\in\mathbb{C}$

| Propriedade | Vale? | Observação |
|---|---|---|
| $z+w=w+z$ | sim | adição comutativa |
| $(z+w)+u=z+(w+u)$ | sim | adição associativa |
| $zw=wz$ | sim | multiplicação comutativa |
| $(zw)u=z(wu)$ | sim | multiplicação associativa |
| $z(w+u)=zw+zu$ | sim | distributividade |
| $z-w=w-z$ | não | a menos que $z=w$; a subtração troca o sinal |
| $z/w=w/z$ | em alguns casos | para $z,w\ne 0$, a igualdade equivale a $z^2=w^2$, ou seja, $z=w$ ou $z=-w$ |
| $z+0=z$ e $z\cdot 1=z$ | sim | neutros da adição e da multiplicação |
| $z/0$ | indefinido | nunca existe quociente com divisor zero |

Elemento neutro aditivo: $0=0+0i$. Inverso aditivo: $-z=-a-bi$. Inverso multiplicativo de $z\ne 0$: $\dfrac{1}{z}=\dfrac{\overline{z}}{|z|^2}$.

## 4. Referência rápida

| Precisa de | Use |
|---|---|
| Soma | $(a+c)+(b+d)i$ |
| Diferença | $(a-c)+(b-d)i$ |
| Produto | $(ac-bd)+(ad+bc)i$ |
| Quociente | $\dfrac{ac+bd}{c^2+d^2}+\dfrac{bc-ad}{c^2+d^2}i$ |
| Inverso | $\dfrac{a-bi}{a^2+b^2}$, com $z\ne 0$ |
| Conferência | compare partes reais e imaginárias ou aplique $|zw|=|z||w|$ |

## Referências

- OpenStax. *Precalculus 2e*, [§3.1](https://openstax.org/books/precalculus-2e/pages/3-1-complex-numbers) e [§8.5](https://openstax.org/books/precalculus-2e/pages/8-5-polar-form-of-complex-numbers). Quatro operações, divisão pelo conjugado e produto em forma polar.

- Ahlfors, L. V. *Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable*. 3ª ed. McGraw-Hill, 1979.
- Brown, J. W., & Churchill, R. V. *Complex Variables and Applications*. 9ª ed. McGraw-Hill, 2013.
