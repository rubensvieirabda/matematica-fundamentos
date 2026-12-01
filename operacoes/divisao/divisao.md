# Divisão — método da chave e números complexos

**Foco:** dividir é procurar o fator que reconstrói o dividendo. Para números simples, use o método da chave com resto controlado; para complexos, racionalize pelo conjugado.

## 1. Introdução

A divisão é a operação inversa da multiplicação. Escrever $a:b=q$ significa procurar $q$ tal que:

$$ a=b\,q,\qquad b\ne 0 $$

- Em $\mathbb{N}$ e $\mathbb{Z}$, nem sempre existe quociente exato; aparece um resto.
- Em $\mathbb{Q}$ e $\mathbb{R}$, todo $a$ tem quociente por qualquer $b\ne 0$.
- Em $\mathbb{C}$, o quociente também existe para todo divisor não nulo e é escrito na forma $x+yi$.

## 2. Estrutura e propriedades

| Propriedade | Vale? | Observação |
|---|---|---|
| Fechamento | $\mathbb{N}$ e $\mathbb{Z}$: não sempre; $\mathbb{Q},\mathbb{R},\mathbb{C}$: sim | $1:2\notin\mathbb{Z}$, mas $\frac12\in\mathbb{Q}$ |
| Neutro à direita | $a:1=a$ | mas $1:a=\frac1a\ne a$ em geral |
| Comutatividade | não | $12:3=4$, mas $3:12=\frac14$ |
| Associatividade | não | $(12:6):2=1$, mas $12:(6:2)=4$ |
| Zero no numerador | $0:b=0$ para $b\ne 0$ | o quociente é zero |
| Zero no denominador | indefinido | não existe $q$ com $0\cdot q=a$ quando $a\ne 0$; $0:0$ não determina valor único |

Em $\mathbb{N}$ e $\mathbb{Z}$, a divisão com resto satisfaz:

$$ a=b\,q+r,\qquad 0\le r<|b| $$

Em $\mathbb{Q}$, $\mathbb{R}$ e $\mathbb{C}$, o quociente é exato: $r=0$.

## 3. Números simples — método da chave

Use a vírgula como separador decimal. Para obter o quociente exato ou sua expansão decimal, aplique os passos a seguir aos valores absolutos do dividendo e do divisor. Se o dividendo for zero, o quociente é zero. Para os demais casos, o quociente é positivo quando os sinais são iguais e negativo quando são opostos. Em cada etapa da chave, o resto é não negativo e menor que o divisor positivo usado no cálculo.

1. **Elimine as vírgulas antes de calcular.** Multiplique dividendo e divisor pela mesma potência de $10$ até o divisor ficar inteiro; ande o mesmo número de casas nos dois lados e complete com zero onde faltar casa:

   $$ \frac{a}{b}=\frac{a\cdot 10^k}{b\cdot 10^k} $$

2. **Monte a chave.** Dividendo dentro, divisor fora, quociente acima; cada algarismo do quociente corresponde a uma casa do dividendo.

3. **Escolha o maior algarismo possível.** Tome o menor grupo inicial de algarismos maior ou igual ao divisor e determine o maior algarismo $q$ com $\text{divisor}\times q\le\text{grupo}$. Subtraia; o resto fica menor que o divisor.

4. **Baixe o próximo algarismo.** Se, após baixar, o número continuar menor que o divisor, escreva `0` naquela casa do quociente e baixe o algarismo seguinte. Isso vale para a parte inteira.

5. **Começo menor que o divisor.** Se o dividendo inteiro já for menor que o divisor, inicie o quociente com `0,` e multiplique o resto por $10$. O resultado será menor que $1$.

6. **Abra as casas decimais.** Esgotados os algarismos com resto diferente de zero: escreva a vírgula no quociente, se ainda não houver, e multiplique o resto por $10$. O algarismo **não** é automaticamente zero; aplique a regra 3. Se mesmo assim o número continuar menor que o divisor, registre `0` naquela casa, multiplique o resto por $10$ novamente e repita. Não se escreve uma segunda vírgula.

7. **Pare e confira.** Encerre quando $r=0$ ou ao atingir o número de casas pedido. Verifique:

   $$ \text{dividendo}=\text{divisor}\times\text{quociente}+\text{resto},\qquad 0\le\text{resto}<\text{divisor} $$

**Exemplos mínimos**

- Vírgulas eliminadas: $18:0{,}9=180:9=20$ e $8{,}5:1{,}25=850:125=6{,}8$.
- Dividendo menor no início: $2:5=0{,}4$ (resto $2$ vira $20$; $5\times4=20$).
- Zero na parte inteira: $428:4=107$ (após baixar o $2$, temos $2<4$).
- Abertura da vírgula: $25:4=6{,}25$ (resto $1$ vira $10$ → algarismo $2$; resto $2$ vira $20$ → algarismo $5$).
- Zero na casa decimal: $1:200=0{,}005$ ($10<200$ → `0`; $100<200$ → `0`; $1000:200=5$).
- Sinais: $(-18):3=-6$, $18:(-3)=-6$, $(-18):(-3)=6$.
- Frações: $\dfrac{a}{b}\div\dfrac{c}{d}=\dfrac{a}{b}\times\dfrac{d}{c}$, com $c\ne 0$; por exemplo $\dfrac34\div\dfrac12=\dfrac32=1{,}5$.

## 4. Números complexos

Sejam $z=a+bi$ e $w=c+di$, com $c$ e $d$ não ambos zero. Multiplicando numerador e denominador pelo conjugado de $w$, obtemos denominador real:

$$ \frac{z}{w}=\frac{(a+bi)(c-di)}{(c+di)(c-di)}=\frac{(ac+bd)+(bc-ad)i}{c^2+d^2} $$

Portanto:

$$ \frac{a+bi}{c+di}=\frac{ac+bd}{c^2+d^2}+\frac{bc-ad}{c^2+d^2}i $$

Exemplo:

$$ \frac{3+4i}{1-2i}=\frac{(3+4i)(1+2i)}{1^2+(-2)^2}=\frac{3+6i+4i+8i^2}{5}=\frac{-5+10i}{5}=-1+2i $$

Conferência: $(-1+2i)(1-2i)=-1+2i+2i-4i^2=3+4i$.

Interpretação geométrica: dividir por $w$ escala o módulo por $1/|w|$ e gira o argumento de $-\arg w$:

$$ \left|\frac{z}{w}\right|=\frac{|z|}{|w|},\qquad \arg\!\left(\frac{z}{w}\right)=\arg z-\arg w \pmod{2\pi} $$

O inverso multiplicativo é o caso $z=1$: $\dfrac{1}{a+bi}=\dfrac{a-bi}{a^2+b^2}$.

## 5. Casos especiais e armadilhas

- **Divisor zero nunca é permitido**, em nenhum conjunto.
- **Zero no quociente:** acrescentar um zero ao resto não garante zero automático na casa decimal; a regra 3 continua valendo.
- **Vírgula única:** a vírgula do quociente é escrita uma vez, no início das casas decimais.
- **Conjugado completa o denominador:** em complexos, multiplique **numerador e denominador** por $\overline{w}$; não multiplique só o denominador.
- **Denominador real:** $(c+di)(c-di)=c^2+d^2$. Se $c=d=0$, esse denominador é zero e a divisão é indefinida.
- **Sem resto em $\mathbb{C}$:** não existe ordem em $\mathbb{C}$, então a condição $0\le r<|b|$ não se aplica a quocientes complexos.
- **Arredondamento:** mantenha dízimas exatas até o fim; use $\approx$ apenas no resultado final.

## 6. Conferência

Para números simples, use a identidade da divisão com resto:

$$ a=b\,q+r,\qquad 0\le r<|b| $$

Para complexos, multiplique o quociente pelo divisor e compare partes:

$$ (x+yi)(c+di)=a+bi \iff \begin{cases} xc-yd=a\\ xd+yc=b\end{cases} $$

No exemplo, $x=-1$, $y=2$, $c=1$, $d=-2$: $xc-yd=-1-2(-2)=3$ e $xd+yc=(-1)(-2)+2(1)=4$, recuperando $3+4i$.

## 7. Referência rápida

| Caso | Regra | Exemplo |
|---|---|---|
| Vírgulas | mesmo fator de $10$ nos dois lados | $8{,}5:1{,}25=850:125$ |
| Dividendo menor | quociente começa com `0,` | $2:5=0{,}4$ |
| Casa decimal zero | registre `0` e continue | $1:200=0{,}005$ |
| Frações | multiplicar pelo inverso | $\frac34\div\frac12=\frac32$ |
| Complexos | $\dfrac{ac+bd}{c^2+d^2}+\dfrac{bc-ad}{c^2+d^2}i$ | $\frac{3+4i}{1-2i}=-1+2i$ |
| Inverso complexo | $\dfrac{\overline z}{|z|^2}$ | $\frac{1}{3+4i}=\frac{3-4i}{25}$ |

## Referências

- Brasil Escola — [Divisão e divisão com vírgula](https://brasilescola.uol.com.br/matematica/divisao.htm).
- Mundo Educação — [Divisão com resultado decimal](https://mundoeducacao.uol.com.br/matematica/divisao-com-resultado-decimal.htm).
- Brown, J. W., & Churchill, R. V. *Complex Variables and Applications*. 9ª ed. McGraw-Hill, 2013.
