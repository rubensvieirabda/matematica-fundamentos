# Números complexos — definição e forma

**Foco:** entender $a+bi$ como um número e como um ponto no plano. As quatro operações estão em [Operações](operacoes.md); aqui ficam as definições que elas usam.

## 1. Introdução

O número $i$ foi introduzido para dar solução a $x^2=-1$, equação sem solução em $\mathbb{R}$. Define-se:

$$ i^2 = -1 $$

Todo complexo pode ser escrito de forma única como:

$$ z = a+bi,\qquad a,b\in\mathbb{R} $$

- $\operatorname{Re}(z)=a$ é a **parte real**.
- $\operatorname{Im}(z)=b$ é a **parte imaginária** — um número real, coeficiente de $i$. Assim, $\operatorname{Im}(3-2i)=-2$.
- Se $b=0$, temos o real $a$. Se $a=0$ e $b\ne 0$, dizemos que $z$ é puramente imaginário.
- $0=0+0i$ é o único número que é simultaneamente real e puramente imaginário.

## 2. Forma algébrica e plano complexo

A escrita $a+bi$ também é chamada de forma algébrica ou binomial. Ela corresponde ao ponto $(a,b)$ do plano:

- eixo horizontal: parte real;
- eixo vertical: parte imaginária.

$$ z=3-2i \longleftrightarrow (3,-2) $$

Essa identificação é uma representação, não uma definição nova: o número é $z$, o par $(a,b)$ é sua coordenada.

## 3. Conjugado e módulo

O **conjugado** de $z=a+bi$ é:

$$ \overline{z}=a-bi $$

Propriedades imediatas:

$$ \overline{\overline{z}}=z,\qquad z\overline{z}=a^2+b^2,\qquad \operatorname{Re}(z)=\frac{z+\overline{z}}{2},\qquad \operatorname{Im}(z)=\frac{z-\overline{z}}{2i} $$

O **módulo** é a distância do ponto $z$ à origem:

$$ |z|=\sqrt{a^2+b^2},\qquad |z|^2=z\overline{z} $$

Exemplo: para $z=3-2i$, $\overline{z}=3+2i$ e $|z|=\sqrt{3^2+(-2)^2}=\sqrt{13}$.

Geometricamente, $\overline{z}$ é a reflexão de $z$ em relação ao eixo real.

## 4. Forma polar

Para $z\ne 0$, escreva $r=|z|$ e escolha $\theta$ tal que:

$$ \cos\theta=\frac{a}{r},\qquad \operatorname{sen}\theta=\frac{b}{r} $$

Então:

$$ z = r(\cos\theta+i\operatorname{sen}\theta)=re^{i\theta} $$

O ângulo $\theta$ é um **argumento** de $z$; é definido a menos de múltiplos de $2\pi$. O argumento de $0$ não existe, pois não há direção definida para a origem.

A forma polar torna visível o que a forma algébrica esconde:

$$ |z_1z_2|=|z_1|\,|z_2| $$

Se $z_1$ e $z_2$ forem ambos não nulos, também vale:

$$ \arg(z_1z_2)=\arg z_1+\arg z_2 \pmod{2\pi} $$

$$ \left|\frac{z_1}{z_2}\right|=\frac{|z_1|}{|z_2|},\qquad \arg\!\left(\frac{z_1}{z_2}\right)=\arg z_1-\arg z_2 \pmod{2\pi},\quad z_2\ne 0 $$

## 5. O que não existe em $\mathbb{C}$

Não há uma ordem total $\le$ em $\mathbb{C}$ que seja compatível com adição e multiplicação da forma usual (um "corpo ordenado"). Em termos práticos:

- não faz sentido escrever $3+2i>1+i$;
- "aumento de 20%" de um complexo não é definido, porque falta uma relação de maior/menor; veja [Proporção e porcentagem](../fundamentos/proporcao-e-porcentagem.md);
- o que se compara é igualdade, módulo ou partes: $z=w\iff \operatorname{Re}(z)=\operatorname{Re}(w)$ **e** $\operatorname{Im}(z)=\operatorname{Im}(w)$.

## 6. Conferência

Para conferir uma conversão entre formas:

1. De algébrica para polar: calcule $r=\sqrt{a^2+b^2}$ e confira $\cos\theta=a/r$, $\operatorname{sen}\theta=b/r$.
2. De polar para algébrica: expanda $r\cos\theta + (r\operatorname{sen}\theta)i$ e verifique se os coeficientes recuperam $a$ e $b$.
3. Conjugado: confira se $\overline{z}$ mudou apenas o sinal da parte imaginária.

## 7. Referência rápida

| Objeto | Definição |
|---|---|
| Complexo | $z=a+bi$, $i^2=-1$ |
| Parte real | $\operatorname{Re}(z)=a$ |
| Parte imaginária | $\operatorname{Im}(z)=b\in\mathbb{R}$ |
| Conjugado | $\overline{z}=a-bi$ |
| Módulo | $|z|=\sqrt{a^2+b^2}$ |
| Forma polar | $z=r(\cos\theta+i\operatorname{sen}\theta)=re^{i\theta}$, $z\ne 0$ |
| Igualdade | partes reais e imaginárias iguais |

## Referências

- Ahlfors, L. V. *Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable*. 3ª ed. McGraw-Hill, 1979.
- Brown, J. W., & Churchill, R. V. *Complex Variables and Applications*. 9ª ed. McGraw-Hill, 2013.
