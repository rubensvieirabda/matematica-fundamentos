# Multiplicação — conceito e regras

**Foco:** multiplicar é somar repetidamente quando os fatores são naturais e é escalar/transformar quando os fatores são reais ou complexos. Em $\mathbb{C}$, a regra $i^2=-1$ é o que gera o termo $-bd$.

## 1. Introdução

Na multiplicação $a\times b$, $a$ e $b$ são **fatores** e o resultado é o **produto**.

- Em $\mathbb{N}$, $3\times 4$ é $4+4+4$: três grupos de quatro, ou $3+3+3+3$: quatro grupos de três.
- Em $\mathbb{R}$, $1{,}2\times 0{,}5$ é "metade de $1{,}2$"; a multiplicação pode encolher, manter ou ampliar o valor conforme o fator.
- Em $\mathbb{C}$, $i(a+bi)=-b+ai$: multiplicar por $i$ gira o vetor em $90^\circ$ no sentido anti-horário.

## 2. Estrutura e propriedades

| Propriedade | Vale? | Observação |
|---|---|---|
| Fechamento | sim em $\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R},\mathbb{C}$ | produto permanece no conjunto |
| Neutro | $a\times 1=a$ | $1=1+0i$ em $\mathbb{C}$ |
| Absorvente | $a\times 0=0$ | nenhum fator escapa do zero |
| Comutatividade | $ab=ba$ | vale também em $\mathbb{C}$ |
| Associatividade | $(ab)c=a(bc)$ | vale também em $\mathbb{C}$ |
| Distributividade | $a(b+c)=ab+ac$ | liga multiplicação e adição |
| Inverso multiplicativo | $a\cdot a^{-1}=1$ para $a\ne 0$ | em $\mathbb{Q},\mathbb{R},\mathbb{C}$; em $\mathbb{Z}$, só $1$ e $-1$ têm inverso inteiro |

O zero nunca tem inverso multiplicativo: não existe $q$ com $0\cdot q=1$.

## 3. Números simples

**Naturais:** some parcelas iguais ou use o algoritmo posicional, multiplicando por cada algarismo e somando os produtos parciais deslocados.

$$23\times 14=23\times(10+4)=230+92=322$$

**Inteiros:** sinais iguais dão produto positivo; sinais opostos dão produto negativo. O módulo é o produto dos módulos.

$$(-6)\times(-7)=42,\qquad (-6)\times 7=-42$$

**Decimais:** multiplique como inteiros e coloque a vírgula com o total de casas decimais dos dois fatores.

$$1{,}2\times 0{,}03:\quad 12\times 3=36,\quad 1+2=3\ \text{casas}\Rightarrow 0{,}036$$

**Frações:** multiplicador sobre multiplicador e denominador sobre denominador; simplifique antes quando possível.

$$\frac{2}{3}\times\frac{3}{4}=\frac{6}{12}=\frac{1}{2}$$

## 4. Números complexos

Sejam $z=a+bi$ e $w=c+di$. Então:

$$ zw=(a+bi)(c+di)=ac+adi+bci+bd\,i^2=(ac-bd)+(ad+bc)i $$

O sinal de $-bd$ aparece porque $i^2=-1$.

Exemplo:

$$(2+3i)(1-4i)=(2\cdot1-3\cdot(-4))+(2\cdot(-4)+3\cdot1)i=14-5i$$

Conferência direta: $(2+3i)(1-4i)=2-8i+3i-12i^2=2-5i+12=14-5i$.

Interpretação geométrica: $|zw|=|z|\,|w|$ e $\arg(zw)=\arg z+\arg w\pmod{2\pi}$. Em particular, multiplicar por $i$ não muda o módulo e soma $90^\circ$ ao argumento:

$$ i(a+bi)=ai+bi^2=-b+ai $$

## 5. Casos especiais e armadilhas

- **$i^2=-1$, não $+1$:** esquecer isso troca $-bd$ por $+bd$ e invalida o resultado.
- **Casas decimais:** some as casas dos dois fatores; em $1{,}2\times0{,}03$ são $3$ casas, não $2$.
- **Sinais:** $(-6)\times(-7)=+42$; um número negativo de fatores gera produto negativo.
- **Zero absorve:** $0\times z=0$ até quando $z$ é complexo.
- **Distribuir todos os termos:** $(a+bi)(c+di)$ tem quatro produtos; não multiplique apenas as partes reais.
- **Comutatividade vale, ordem não:** $zw=wz$, mas escrever os fatores em ordem diferente não autoriza trocar sinais de partes.

## 6. Conferência

Para $w\ne 0$, a divisão recupera o fator:

$$ \frac{zw}{w}=z $$

No exemplo:

$$ \frac{14-5i}{1-4i}=2+3i $$

como se verifica em [Divisão](../divisao/divisao.md). Para complexos, confira também partes:

$$ \operatorname{Re}(zw)=ac-bd,\qquad \operatorname{Im}(zw)=ad+bc $$

e, como checagem de módulo, $|14-5i|^2=196+25=221$ e $|2+3i|^2|1-4i|^2=13\times17=221$.

## 7. Referência rápida

| Caso | Regra | Exemplo |
|---|---|---|
| Naturais | produtos parciais deslocados | $23\times14=322$ |
| Inteiros | módulos multiplicados, sinal por paridade | $(-6)(-7)=42$ |
| Decimais | total de casas decimais dos fatores | $1{,}2\times0{,}03=0{,}036$ |
| Frações | $\dfrac{ac}{bd}$ | $\frac23\times\frac34=\frac12$ |
| Complexos | $(ac-bd)+(ad+bc)i$ | $(2+3i)(1-4i)=14-5i$ |
| Módulo | $|zw|=|z||w|$ | $|14-5i|=\sqrt{221}$ |

## Referências

- Brasil, Ministério da Educação. [BNCC — Matemática](https://basenacionalcomum.mec.gov.br/abase/#fundamental/matematica).
- Brown, J. W., & Churchill, R. V. *Complex Variables and Applications*. 9ª ed. McGraw-Hill, 2013.
