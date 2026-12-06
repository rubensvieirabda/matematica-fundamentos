# Logaritmos — expoente, base e escala

**Foco:** ler $\log_b a$ como o expoente que produz $a$ a partir de $b$, aplicar as propriedades sem inventar regras e usar as tábuas com a precisão que elas oferecem.  
**Convenção:** no caso real, $b>0$, $b\ne1$ e $a>0$; separador decimal é a vírgula.

## 1. Introdução

O logaritmo responde a uma pergunta de expoente: **qual potência de $b$ dá $a$?** A resposta é o número $x$ tal que $b^x=a$. Em vez de tratar isso como uma regra mecanizada, a definição abaixo fixa o significado e as condições de existência:

$$ \log_b a=x \iff b^x=a \qquad (b>0,\ b\ne1,\ a>0). $$

O número $b$ é a **base**, $a$ é o **logaritmando** e $x$ é o **logaritmo**. Lê-se "logaritmo de $a$ na base $b$".

A definição só funciona porque a exponencial $x\mapsto b^x$ é estritamente monótona em $\mathbb R$: crescente se $b>1$, decrescente se $0<b<1$. Em ambos os casos, sua imagem é $(0,\infty)$, então ela é uma bijeção entre $\mathbb R$ e $(0,\infty)$. O logaritmo é exatamente a sua inversa:

$$ \log_b:(0,\infty)\to\mathbb R. $$

Três bases aparecem com nomes próprios:

| Base | Nome | Notação usual |
|---|---|---|
| $10$ | logaritmo decimal | $\log_{10}a$ ou, em muitos textos, $\log a$ |
| $e$ | logaritmo natural ou neperiano | $\ln a$ |
| $2$ | logaritmo binário | $\log_2 a$ |

Neste repositório, a base é sempre escrita. Quando uma fonte usa $\log a$ sem base, confira a convenção adotada por ela antes de comparar valores.

A utilidade histórica do logaritmo vem de uma troca de operações: produtos viram somas, quocientes viram diferenças e potências viram produtos. John Napier publicou a ideia em 1614; Henry Briggs construiu as tábuas decimais que tornaram o cálculo prático. Jost Bürgi chegou a uma construção semelhante de forma independente, com publicação posterior. Com as tábuas, multiplicar dois números grandes podia ser reduzido a somar dois logaritmos e consultar o antilogaritmo.

## 2. Estrutura e propriedades

Para $a,c>0$, $b>0$, $b\ne1$ e $r\in\mathbb R$, valem as identidades básicas:

$$ \log_b 1=0,\qquad \log_b b=1,\qquad \log_b b^x=x,\qquad b^{\log_b a}=a. $$

As três propriedades operatórias decorrem da definição e das leis de potência:

$$ \log_b(ac)=\log_b a+\log_b c, $$

$$ \log_b\left(\frac{a}{c}\right)=\log_b a-\log_b c, $$

$$ \log_b(a^r)=r\log_b a. $$

Em linguagem de grupos, $\log_b$ é um isomorfismo entre o grupo multiplicativo $(0,\infty)$ e o grupo aditivo $(\mathbb R,+)$: o neutro $1$ vai para $0$, e o inverso $1/a$ vai para $-\log_b a$:

$$ \log_b\left(\frac{1}{a}\right)=-\log_b a. $$

A mudança de base permite converter qualquer logaritmo para uma base disponível na calculadora ou na tábua:

$$ \log_b a=\frac{\log_c a}{\log_c b}\qquad(c>0,\ c\ne1). $$

Dela segue a relação recíproca, para $a\ne1$:

$$ \log_b a=\frac{1}{\log_a b}. $$

A monotonicidade é parte da estrutura, não um detalhe:

- se $b>1$, então $a<c\iff \log_b a<\log_b c$;
- se $0<b<1$, então $a<c\iff \log_b a>\log_b c$.

Em particular, $\log_b$ é injetora: $\log_b a=\log_b c$ se, e somente se, $a=c$.

**O que não vale.** O logaritmo não é linear, não distribui sobre soma e não se comporta como potência. As expressões abaixo **não são identidades**; elas podem coincidir em casos isolados, mas não valem em geral:

$$ \log_b(a+c)\not\equiv\log_b a+\log_b c, $$

$$ \log_b(ac)\not\equiv\log_b a\cdot\log_b c, $$

$$ \log_b(a^r)\not\equiv(\log_b a)^r. $$

Também não existem, em $\mathbb R$, $\log_b 0$ nem $\log_b(-a)$ com $a>0$. A base $1$ é excluída porque $1^x=1$ para todo $x$: ela nunca produz um logaritmando diferente de $1$ e não é injetora. Bases nulas ou negativas são excluídas porque as potências reais deixam de estar definidas para todos os expoentes reais.

## 3. Números simples

Comece pelos casos que se resolvem por inspeção, sem calculadora:

| Expressão | Por quê | Resultado |
|---|---|---|
| $\log_2 8$ | $2^3=8$ | $3$ |
| $\log_{10}1000$ | $10^3=1000$ | $3$ |
| $\log_3\left(\dfrac{1}{9}\right)$ | $3^{-2}=\dfrac{1}{9}$ | $-2$ |
| $\log_{10}0{,}01$ | $10^{-2}=0{,}01$ | $-2$ |
| $\log_2\sqrt{2}$ | $2^{1/2}=\sqrt{2}$ | $\dfrac{1}{2}$ |
| $\log_5 1$ | $5^0=1$ | $0$ |
| $\log_7 7$ | $7^1=7$ | $1$ |
| $\ln e^3$ | $3\ln e=3$ | $3$ |

Note que o logaritmo pode ser negativo, nulo ou positivo. Ele não mede o "tamanho" de $a$; mede o expoente necessário para chegar a $a$ a partir de $b$.

Com a tábua decimal, os valores aproximados aparecem com seis casas:

$$ \log_{10}2\approx0{,}301030,\qquad \log_{10}3\approx0{,}477121. $$

Esses dois valores já permitem obter outros por soma e subtração:

$$ \log_{10}6=\log_{10}(2\cdot3)\approx0{,}301030+0{,}477121=0{,}778151, $$

$$ \log_{10}1{,}5=\log_{10}\left(\frac{3}{2}\right)\approx0{,}477121-0{,}301030=0{,}176091. $$

O segundo resultado confere com a tábua: $\log_{10}15\approx1{,}176091$, portanto $\log_{10}1{,}5\approx0{,}176091$.

A mudança de base produz aproximações úteis quando a base não está disponível:

$$ \log_2 10=\frac{1}{\log_{10}2}\approx\frac{1}{0{,}301030}\approx3{,}321928, $$

$$ \log_3 20=\frac{\log_{10}20}{\log_{10}3}\approx\frac{1{,}301030}{0{,}477121}\approx2{,}726833. $$

A tábua das bases $2$ a $5$ registra $\log_3 20\approx2{,}7268$, coerente com o cálculo.

As relações entre bases quadradas e cúbicas também servem de conferência:

$$ \log_4 8=\frac{\log_2 8}{\log_2 4}=\frac{3}{2}=1{,}5,\qquad \log_8 4=\frac{\log_2 4}{\log_2 8}=\frac{2}{3}\approx0{,}6667,\qquad \log_9 3=\frac{1}{2}=0{,}5. $$

## 4. Logaritmos complexos

Em $\mathbb C$, a exponencial é periódica:

$$ e^{z+2\pi i}=e^z. $$

Por isso a inversa não é única: o logaritmo complexo é **multivaluado**. Se $z=re^{i\theta}\ne0$, então

$$ \log z=\ln r+i(\theta+2\pi k),\qquad k\in\mathbb Z. $$

Para obter uma função, escolhe-se um **ramo**. Neste artigo, o argumento principal é tomado em $(-\pi,\pi]$ e o **valor principal** é

$$ \operatorname{Log}z=\ln|z|+i\operatorname{Arg}z. $$

Assim, $\log z=\operatorname{Log}z+2\pi i k$ para algum $k\in\mathbb Z$. Exemplos:

$$ \operatorname{Log}(1+i)=\ln\sqrt{2}+i\frac{\pi}{4}=\frac{1}{2}\ln2+i\frac{\pi}{4}, $$

$$ \operatorname{Log}(-1)=i\pi,\qquad \operatorname{Log}(i)=i\frac{\pi}{2}. $$

O zero não tem logaritmo, nem real nem complexo, porque $e^w\ne0$ para todo $w\in\mathbb C$. Já os números negativos têm logaritmo complexo, mas não real.

O ramo principal é descontínuo no **corte de ramo** dado pelo eixo real negativo, onde $\operatorname{Arg}$ salta de $\pi$ para $-\pi$. Fora desse corte, $\operatorname{Log}$ é contínuo.

A regra do produto vale apenas **módulo** $2\pi i$:

$$ \log(zw)=\log z+\log w\pmod{2\pi i}. $$

Com valores principais, o desvio pode ser um múltiplo inteiro de $2\pi i$:

$$ \operatorname{Log}(-1)+\operatorname{Log}(-1)=2\pi i,\qquad \operatorname{Log}((-1)(-1))=\operatorname{Log}1=0. $$

A diferença é $2\pi i$, não zero. Por isso não se aplica a regra real de $\operatorname{Log}(zw)=\operatorname{Log}z+\operatorname{Log}w$ sem verificar o ramo.

Geometricamente, $\operatorname{Log}$ transforma o plano perfurado na faixa horizontal $-\pi<\operatorname{Im}w\le\pi$. A multiplicação de complexos, que soma argumentos e multiplica módulos, corresponde à soma dos logaritmos. Como $\mathbb C$ não tem ordem total compatível com as operações, desigualdades entre logaritmos de complexos não fazem sentido; para logaritmandos reais positivos, os logaritmos são reais e ordenáveis.

## 5. Casos especiais e armadilhas

- **Base inválida.** $b=1$ não define logaritmo; $b\le0$ também não, no caso real. A base precisa ser positiva e diferente de $1$.
- **Logaritmando inválido em $\mathbb R$.** $\log_b0$ não existe; $\log_b(-a)$, com $a>0$, só existe em $\mathbb C$.
- **Constantes úteis.** $\log_b1=0$ e $\log_b b=1$ para toda base válida.
- **Soma não vira soma de logs.** $\log_{10}(2+3)=\log_{10}5\approx0{,}698970$, enquanto $\log_{10}2+\log_{10}3\approx0{,}778151$. Os valores são diferentes.
- **Potência par com base negativa.** $\log_b(a^2)=2\log_b|a|$ para $a\ne0$. Exemplo: $\log_{10}((-3)^2)=\log_{10}9\approx0{,}954243$, mas $2\log_{10}(-3)$ não existe em $\mathbb R$; a forma correta é $2\log_{10}3\approx0{,}954243$.
- **Domínios diferentes.** $f(x)=\log_b(x^2)$ tem domínio $x\ne0$; $g(x)=2\log_b x$ tem domínio $x>0$. As duas expressões coincidem em $x>0$, mas não definem a mesma função em $\mathbb R$.
- **Mudança de base inválida.** Na fórmula $\log_b a=\dfrac{\log_c a}{\log_c b}$, a nova base também precisa satisfazer $c>0$ e $c\ne1$.
- **Arredondamento.** As tábuas são arredondadas. Encadear valores arredondados acumula erro; para precisão maior, use mais casas ou a expressão exata.
- **Notação de calculadora.** Em alguns aparelhos e linguagens, `log` significa base $10$; em outros, logaritmo natural. `ln` é sempre natural. Neste repositório, escreva a base.
- **Desigualdades.** Se $0<b<1$, a desigualdade inverte. Como $2<4$, tem-se $\log_{1/2}2=-1$ e $\log_{1/2}4=-2$, logo $-1>-2$.
- **Ramo complexo.** $\operatorname{Log}(-1)=i\pi$ depende do ramo escolhido. Outro ramo pode dar $-i\pi$ ou $3\pi i$; não trate $\operatorname{Log}$ como uma função contínua em $\mathbb C\setminus\{0\}$.
- **Nome histórico.** "Logaritmo neperiano" designa o logaritmo natural, mas os logaritmos originais de Napier não eram exatamente de base $e$. O nome é uma homenagem, não uma definição histórica precisa.

## 6. Conferência

A identidade que valida qualquer valor é

$$ b^{\log_b a}=a. $$

Exemplos:

$$ 10^{0{,}301030}\approx2,\qquad 2^{3{,}321928}\approx10,\qquad 3^{2{,}726833}\approx20. $$

A mudança de base fornece outra conferência:

$$ \log_b a\cdot\log_a b=1. $$

Com $a=10$ e $b=2$:

$$ \log_2 10\cdot\log_{10}2\approx3{,}321928\times0{,}301030\approx1. $$

As propriedades operatórias também podem ser conferidas nos dois sentidos:

$$ \log_{10}6=\log_{10}2+\log_{10}3\approx0{,}301030+0{,}477121=0{,}778151, $$

$$ \log_{10}5=\log_{10}10-\log_{10}2\approx1-0{,}301030=0{,}698970. $$

A monotonicidade é uma conferência de coerência: como $2<3<4$ e a base $10$ é maior que $1$, deve valer

$$ \log_{10}2<\log_{10}3<\log_{10}4, $$

e as tábuas confirmam $0{,}301030<0{,}477121<0{,}602060$.

No caso complexo, a conferência é refazer a exponencial:

$$ e^{\operatorname{Log}z}=z. $$

Para $z=1+i$:

$$ e^{\frac{1}{2}\ln2+i\frac{\pi}{4}}=e^{\ln\sqrt{2}}\left(\cos\frac{\pi}{4}+i\operatorname{sen}\frac{\pi}{4}\right)=\sqrt{2}\left(\frac{\sqrt{2}}{2}+i\frac{\sqrt{2}}{2}\right)=1+i. $$

Por fim, cada valor das tábuas é conferido contra $\log_b n$ com tolerância de meia unidade da última casa: $0{,}5\times10^{-6}$ para a tábua decimal e $0{,}5\times10^{-4}$ para as demais.

## 7. Referência rápida

| Situação | Regra | Exemplo |
|---|---|---|
| Definição | $\log_b a=x\iff b^x=a$ | $\log_2 8=3$ |
| Produto | $\log_b(ac)=\log_b a+\log_b c$ | $\log_{10}6=\log_{10}2+\log_{10}3$ |
| Quociente | $\log_b\left(\dfrac{a}{c}\right)=\log_b a-\log_b c$ | $\log_{10}5=\log_{10}10-\log_{10}2$ |
| Potência | $\log_b(a^r)=r\log_b a$ | $\log_2(8^2)=2\log_2 8=6$ |
| Mudança de base | $\log_b a=\dfrac{\log_c a}{\log_c b}$ | $\log_3 20=\dfrac{\log_{10}20}{\log_{10}3}$ |
| Recíproco | $\log_b a=\dfrac{1}{\log_a b}$ | $\log_2 10=\dfrac{1}{\log_{10}2}$ |
| Logaritmo de $1$ | $\log_b 1=0$ | $\log_7 1=0$ |
| Logaritmo da base | $\log_b b=1$ | $\log_5 5=1$ |
| Domínio real | $b>0$, $b\ne1$, $a>0$ | $\log_{10}(-2)$ não existe em $\mathbb R$ |
| Logaritmo complexo | $\log z=\ln\lvert z\rvert+i(\operatorname{Arg}z+2\pi k)$ | $\operatorname{Log}(i)=i\dfrac{\pi}{2}$ |

## 8. Tábuas de logaritmos

Cada célula indica o expoente ao qual se eleva a base para obter o número da linha. Por exemplo, como $2^5=32$, a linha de $32$ na coluna $\log_2(n)$ apresenta $5{,}0000$. A tábua decimal tem seis casas; as demais têm quatro. Todos os valores foram arredondados e são recalculados pelo verificador do repositório.

Para números fora do intervalo $1\le n\le99$, use a notação científica: $\log_{10}(m\cdot10^k)=k+\log_{10}m$, com $1\le m<10$. Para outra base, aplique a mudança de base depois dessa decomposição. O assunto é desenvolvido em [Da escrita à notação científica](../notacao/da-escrita-a-notacao-cientifica.md).

### Tabela 1 — Logaritmos decimais

Valores de $\log_{10}(n)$ para os inteiros de $1$ a $99$, arredondados a seis casas decimais. Em muitos textos escolares, $\log$ sem indicação de base representa o logaritmo decimal; aqui, a base aparece no cabeçalho.

| $n$ | $\log_{10}(n)$ |
| ---: | ---: |
| 1 | 0,000000 |
| 2 | 0,301030 |
| 3 | 0,477121 |
| 4 | 0,602060 |
| 5 | 0,698970 |
| 6 | 0,778151 |
| 7 | 0,845098 |
| 8 | 0,903090 |
| 9 | 0,954243 |
| 10 | 1,000000 |
| 11 | 1,041393 |
| 12 | 1,079181 |
| 13 | 1,113943 |
| 14 | 1,146128 |
| 15 | 1,176091 |
| 16 | 1,204120 |
| 17 | 1,230449 |
| 18 | 1,255273 |
| 19 | 1,278754 |
| 20 | 1,301030 |
| 21 | 1,322219 |
| 22 | 1,342423 |
| 23 | 1,361728 |
| 24 | 1,380211 |
| 25 | 1,397940 |
| 26 | 1,414973 |
| 27 | 1,431364 |
| 28 | 1,447158 |
| 29 | 1,462398 |
| 30 | 1,477121 |
| 31 | 1,491362 |
| 32 | 1,505150 |
| 33 | 1,518514 |
| 34 | 1,531479 |
| 35 | 1,544068 |
| 36 | 1,556303 |
| 37 | 1,568202 |
| 38 | 1,579784 |
| 39 | 1,591065 |
| 40 | 1,602060 |
| 41 | 1,612784 |
| 42 | 1,623249 |
| 43 | 1,633468 |
| 44 | 1,643453 |
| 45 | 1,653213 |
| 46 | 1,662758 |
| 47 | 1,672098 |
| 48 | 1,681241 |
| 49 | 1,690196 |
| 50 | 1,698970 |
| 51 | 1,707570 |
| 52 | 1,716003 |
| 53 | 1,724276 |
| 54 | 1,732394 |
| 55 | 1,740363 |
| 56 | 1,748188 |
| 57 | 1,755875 |
| 58 | 1,763428 |
| 59 | 1,770852 |
| 60 | 1,778151 |
| 61 | 1,785330 |
| 62 | 1,792392 |
| 63 | 1,799341 |
| 64 | 1,806180 |
| 65 | 1,812913 |
| 66 | 1,819544 |
| 67 | 1,826075 |
| 68 | 1,832509 |
| 69 | 1,838849 |
| 70 | 1,845098 |
| 71 | 1,851258 |
| 72 | 1,857332 |
| 73 | 1,863323 |
| 74 | 1,869232 |
| 75 | 1,875061 |
| 76 | 1,880814 |
| 77 | 1,886491 |
| 78 | 1,892095 |
| 79 | 1,897627 |
| 80 | 1,903090 |
| 81 | 1,908485 |
| 82 | 1,913814 |
| 83 | 1,919078 |
| 84 | 1,924279 |
| 85 | 1,929419 |
| 86 | 1,934498 |
| 87 | 1,939519 |
| 88 | 1,944483 |
| 89 | 1,949390 |
| 90 | 1,954243 |
| 91 | 1,959041 |
| 92 | 1,963788 |
| 93 | 1,968483 |
| 94 | 1,973128 |
| 95 | 1,977724 |
| 96 | 1,982271 |
| 97 | 1,986772 |
| 98 | 1,991226 |
| 99 | 1,995635 |

### Tabela 2 — Logaritmos nas bases 2 a 5

Valores para os inteiros de $2$ a $99$, arredondados a quatro casas decimais.

| $n$ | $\log_2(n)$ | $\log_3(n)$ | $\log_4(n)$ | $\log_5(n)$ |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 1,0000 | 0,6309 | 0,5000 | 0,4307 |
| 3 | 1,5850 | 1,0000 | 0,7925 | 0,6826 |
| 4 | 2,0000 | 1,2619 | 1,0000 | 0,8614 |
| 5 | 2,3219 | 1,4650 | 1,1610 | 1,0000 |
| 6 | 2,5850 | 1,6309 | 1,2925 | 1,1133 |
| 7 | 2,8074 | 1,7712 | 1,4037 | 1,2091 |
| 8 | 3,0000 | 1,8928 | 1,5000 | 1,2920 |
| 9 | 3,1699 | 2,0000 | 1,5850 | 1,3652 |
| 10 | 3,3219 | 2,0959 | 1,6610 | 1,4307 |
| 11 | 3,4594 | 2,1827 | 1,7297 | 1,4899 |
| 12 | 3,5850 | 2,2619 | 1,7925 | 1,5440 |
| 13 | 3,7004 | 2,3347 | 1,8502 | 1,5937 |
| 14 | 3,8074 | 2,4022 | 1,9037 | 1,6397 |
| 15 | 3,9069 | 2,4650 | 1,9534 | 1,6826 |
| 16 | 4,0000 | 2,5237 | 2,0000 | 1,7227 |
| 17 | 4,0875 | 2,5789 | 2,0437 | 1,7604 |
| 18 | 4,1699 | 2,6309 | 2,0850 | 1,7959 |
| 19 | 4,2479 | 2,6801 | 2,1240 | 1,8295 |
| 20 | 4,3219 | 2,7268 | 2,1610 | 1,8614 |
| 21 | 4,3923 | 2,7712 | 2,1962 | 1,8917 |
| 22 | 4,4594 | 2,8136 | 2,2297 | 1,9206 |
| 23 | 4,5236 | 2,8540 | 2,2618 | 1,9482 |
| 24 | 4,5850 | 2,8928 | 2,2925 | 1,9746 |
| 25 | 4,6439 | 2,9299 | 2,3219 | 2,0000 |
| 26 | 4,7004 | 2,9656 | 2,3502 | 2,0244 |
| 27 | 4,7549 | 3,0000 | 2,3774 | 2,0478 |
| 28 | 4,8074 | 3,0331 | 2,4037 | 2,0704 |
| 29 | 4,8580 | 3,0650 | 2,4290 | 2,0922 |
| 30 | 4,9069 | 3,0959 | 2,4534 | 2,1133 |
| 31 | 4,9542 | 3,1257 | 2,4771 | 2,1337 |
| 32 | 5,0000 | 3,1546 | 2,5000 | 2,1534 |
| 33 | 5,0444 | 3,1827 | 2,5222 | 2,1725 |
| 34 | 5,0875 | 3,2098 | 2,5437 | 2,1911 |
| 35 | 5,1293 | 3,2362 | 2,5646 | 2,2091 |
| 36 | 5,1699 | 3,2619 | 2,5850 | 2,2266 |
| 37 | 5,2095 | 3,2868 | 2,6047 | 2,2436 |
| 38 | 5,2479 | 3,3111 | 2,6240 | 2,2602 |
| 39 | 5,2854 | 3,3347 | 2,6427 | 2,2763 |
| 40 | 5,3219 | 3,3578 | 2,6610 | 2,2920 |
| 41 | 5,3576 | 3,3802 | 2,6788 | 2,3074 |
| 42 | 5,3923 | 3,4022 | 2,6962 | 2,3223 |
| 43 | 5,4263 | 3,4236 | 2,7131 | 2,3370 |
| 44 | 5,4594 | 3,4445 | 2,7297 | 2,3512 |
| 45 | 5,4919 | 3,4650 | 2,7459 | 2,3652 |
| 46 | 5,5236 | 3,4850 | 2,7618 | 2,3789 |
| 47 | 5,5546 | 3,5046 | 2,7773 | 2,3922 |
| 48 | 5,5850 | 3,5237 | 2,7925 | 2,4053 |
| 49 | 5,6147 | 3,5425 | 2,8074 | 2,4181 |
| 50 | 5,6439 | 3,5609 | 2,8219 | 2,4307 |
| 51 | 5,6724 | 3,5789 | 2,8362 | 2,4430 |
| 52 | 5,7004 | 3,5966 | 2,8502 | 2,4550 |
| 53 | 5,7279 | 3,6139 | 2,8640 | 2,4669 |
| 54 | 5,7549 | 3,6309 | 2,8774 | 2,4785 |
| 55 | 5,7814 | 3,6476 | 2,8907 | 2,4899 |
| 56 | 5,8074 | 3,6640 | 2,9037 | 2,5011 |
| 57 | 5,8329 | 3,6801 | 2,9164 | 2,5121 |
| 58 | 5,8580 | 3,6960 | 2,9290 | 2,5229 |
| 59 | 5,8826 | 3,7115 | 2,9413 | 2,5335 |
| 60 | 5,9069 | 3,7268 | 2,9534 | 2,5440 |
| 61 | 5,9307 | 3,7419 | 2,9654 | 2,5542 |
| 62 | 5,9542 | 3,7567 | 2,9771 | 2,5643 |
| 63 | 5,9773 | 3,7712 | 2,9886 | 2,5743 |
| 64 | 6,0000 | 3,7856 | 3,0000 | 2,5841 |
| 65 | 6,0224 | 3,7997 | 3,0112 | 2,5937 |
| 66 | 6,0444 | 3,8136 | 3,0222 | 2,6032 |
| 67 | 6,0661 | 3,8273 | 3,0330 | 2,6125 |
| 68 | 6,0875 | 3,8408 | 3,0437 | 2,6217 |
| 69 | 6,1085 | 3,8540 | 3,0543 | 2,6308 |
| 70 | 6,1293 | 3,8671 | 3,0646 | 2,6397 |
| 71 | 6,1497 | 3,8801 | 3,0749 | 2,6486 |
| 72 | 6,1699 | 3,8928 | 3,0850 | 2,6572 |
| 73 | 6,1898 | 3,9053 | 3,0949 | 2,6658 |
| 74 | 6,2095 | 3,9177 | 3,1047 | 2,6743 |
| 75 | 6,2288 | 3,9299 | 3,1144 | 2,6826 |
| 76 | 6,2479 | 3,9420 | 3,1240 | 2,6908 |
| 77 | 6,2668 | 3,9539 | 3,1334 | 2,6990 |
| 78 | 6,2854 | 3,9656 | 3,1427 | 2,7070 |
| 79 | 6,3038 | 3,9772 | 3,1519 | 2,7149 |
| 80 | 6,3219 | 3,9887 | 3,1610 | 2,7227 |
| 81 | 6,3399 | 4,0000 | 3,1699 | 2,7304 |
| 82 | 6,3576 | 4,0112 | 3,1788 | 2,7380 |
| 83 | 6,3750 | 4,0222 | 3,1875 | 2,7456 |
| 84 | 6,3923 | 4,0331 | 3,1962 | 2,7530 |
| 85 | 6,4094 | 4,0439 | 3,2047 | 2,7604 |
| 86 | 6,4263 | 4,0545 | 3,2131 | 2,7676 |
| 87 | 6,4429 | 4,0650 | 3,2215 | 2,7748 |
| 88 | 6,4594 | 4,0754 | 3,2297 | 2,7819 |
| 89 | 6,4757 | 4,0857 | 3,2379 | 2,7889 |
| 90 | 6,4919 | 4,0959 | 3,2459 | 2,7959 |
| 91 | 6,5078 | 4,1060 | 3,2539 | 2,8028 |
| 92 | 6,5236 | 4,1159 | 3,2618 | 2,8095 |
| 93 | 6,5392 | 4,1257 | 3,2696 | 2,8163 |
| 94 | 6,5546 | 4,1355 | 3,2773 | 2,8229 |
| 95 | 6,5699 | 4,1451 | 3,2849 | 2,8295 |
| 96 | 6,5850 | 4,1546 | 3,2925 | 2,8360 |
| 97 | 6,5999 | 4,1641 | 3,3000 | 2,8424 |
| 98 | 6,6147 | 4,1734 | 3,3074 | 2,8488 |
| 99 | 6,6294 | 4,1827 | 3,3147 | 2,8551 |

### Tabela 3 — Logaritmos nas bases 6 a 9

Valores para os inteiros de $2$ a $99$, arredondados a quatro casas decimais.

| $n$ | $\log_6(n)$ | $\log_7(n)$ | $\log_8(n)$ | $\log_9(n)$ |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 0,3869 | 0,3562 | 0,3333 | 0,3155 |
| 3 | 0,6131 | 0,5646 | 0,5283 | 0,5000 |
| 4 | 0,7737 | 0,7124 | 0,6667 | 0,6309 |
| 5 | 0,8982 | 0,8271 | 0,7740 | 0,7325 |
| 6 | 1,0000 | 0,9208 | 0,8617 | 0,8155 |
| 7 | 1,0860 | 1,0000 | 0,9358 | 0,8856 |
| 8 | 1,1606 | 1,0686 | 1,0000 | 0,9464 |
| 9 | 1,2263 | 1,1292 | 1,0566 | 1,0000 |
| 10 | 1,2851 | 1,1833 | 1,1073 | 1,0480 |
| 11 | 1,3383 | 1,2323 | 1,1531 | 1,0913 |
| 12 | 1,3869 | 1,2770 | 1,1950 | 1,1309 |
| 13 | 1,4315 | 1,3181 | 1,2335 | 1,1674 |
| 14 | 1,4729 | 1,3562 | 1,2691 | 1,2011 |
| 15 | 1,5114 | 1,3917 | 1,3023 | 1,2325 |
| 16 | 1,5474 | 1,4248 | 1,3333 | 1,2619 |
| 17 | 1,5812 | 1,4560 | 1,3625 | 1,2895 |
| 18 | 1,6131 | 1,4854 | 1,3900 | 1,3155 |
| 19 | 1,6433 | 1,5131 | 1,4160 | 1,3401 |
| 20 | 1,6720 | 1,5395 | 1,4406 | 1,3634 |
| 21 | 1,6992 | 1,5646 | 1,4641 | 1,3856 |
| 22 | 1,7251 | 1,5885 | 1,4865 | 1,4068 |
| 23 | 1,7500 | 1,6113 | 1,5079 | 1,4270 |
| 24 | 1,7737 | 1,6332 | 1,5283 | 1,4464 |
| 25 | 1,7965 | 1,6542 | 1,5480 | 1,4650 |
| 26 | 1,8184 | 1,6743 | 1,5668 | 1,4828 |
| 27 | 1,8394 | 1,6937 | 1,5850 | 1,5000 |
| 28 | 1,8597 | 1,7124 | 1,6025 | 1,5166 |
| 29 | 1,8793 | 1,7304 | 1,6193 | 1,5325 |
| 30 | 1,8982 | 1,7479 | 1,6356 | 1,5480 |
| 31 | 1,9165 | 1,7647 | 1,6514 | 1,5629 |
| 32 | 1,9343 | 1,7810 | 1,6667 | 1,5773 |
| 33 | 1,9514 | 1,7968 | 1,6815 | 1,5913 |
| 34 | 1,9681 | 1,8122 | 1,6958 | 1,6049 |
| 35 | 1,9843 | 1,8271 | 1,7098 | 1,6181 |
| 36 | 2,0000 | 1,8416 | 1,7233 | 1,6309 |
| 37 | 2,0153 | 1,8556 | 1,7365 | 1,6434 |
| 38 | 2,0302 | 1,8693 | 1,7493 | 1,6555 |
| 39 | 2,0447 | 1,8827 | 1,7618 | 1,6674 |
| 40 | 2,0588 | 1,8957 | 1,7740 | 1,6789 |
| 41 | 2,0726 | 1,9084 | 1,7859 | 1,6901 |
| 42 | 2,0860 | 1,9208 | 1,7974 | 1,7011 |
| 43 | 2,0992 | 1,9329 | 1,8088 | 1,7118 |
| 44 | 2,1120 | 1,9447 | 1,8198 | 1,7223 |
| 45 | 2,1245 | 1,9562 | 1,8306 | 1,7325 |
| 46 | 2,1368 | 1,9675 | 1,8412 | 1,7425 |
| 47 | 2,1488 | 1,9786 | 1,8515 | 1,7523 |
| 48 | 2,1606 | 1,9894 | 1,8617 | 1,7619 |
| 49 | 2,1721 | 2,0000 | 1,8716 | 1,7712 |
| 50 | 2,1833 | 2,0104 | 1,8813 | 1,7804 |
| 51 | 2,1944 | 2,0206 | 1,8908 | 1,7895 |
| 52 | 2,2052 | 2,0305 | 1,9001 | 1,7983 |
| 53 | 2,2159 | 2,0403 | 1,9093 | 1,8070 |
| 54 | 2,2263 | 2,0499 | 1,9183 | 1,8155 |
| 55 | 2,2365 | 2,0594 | 1,9271 | 1,8238 |
| 56 | 2,2466 | 2,0686 | 1,9358 | 1,8320 |
| 57 | 2,2565 | 2,0777 | 1,9443 | 1,8401 |
| 58 | 2,2662 | 2,0867 | 1,9527 | 1,8480 |
| 59 | 2,2757 | 2,0954 | 1,9609 | 1,8558 |
| 60 | 2,2851 | 2,1041 | 1,9690 | 1,8634 |
| 61 | 2,2943 | 2,1126 | 1,9769 | 1,8709 |
| 62 | 2,3034 | 2,1209 | 1,9847 | 1,8783 |
| 63 | 2,3123 | 2,1292 | 1,9924 | 1,8856 |
| 64 | 2,3211 | 2,1372 | 2,0000 | 1,8928 |
| 65 | 2,3298 | 2,1452 | 2,0075 | 1,8998 |
| 66 | 2,3383 | 2,1531 | 2,0148 | 1,9068 |
| 67 | 2,3467 | 2,1608 | 2,0220 | 1,9136 |
| 68 | 2,3550 | 2,1684 | 2,0292 | 1,9204 |
| 69 | 2,3631 | 2,1759 | 2,0362 | 1,9270 |
| 70 | 2,3711 | 2,1833 | 2,0431 | 1,9336 |
| 71 | 2,3790 | 2,1906 | 2,0499 | 1,9400 |
| 72 | 2,3869 | 2,1978 | 2,0566 | 1,9464 |
| 73 | 2,3946 | 2,2049 | 2,0633 | 1,9527 |
| 74 | 2,4021 | 2,2119 | 2,0698 | 1,9589 |
| 75 | 2,4096 | 2,2187 | 2,0763 | 1,9650 |
| 76 | 2,4170 | 2,2256 | 2,0826 | 1,9710 |
| 77 | 2,4243 | 2,2323 | 2,0889 | 1,9770 |
| 78 | 2,4315 | 2,2389 | 2,0951 | 1,9828 |
| 79 | 2,4386 | 2,2455 | 2,1013 | 1,9886 |
| 80 | 2,4457 | 2,2519 | 2,1073 | 1,9943 |
| 81 | 2,4526 | 2,2583 | 2,1133 | 2,0000 |
| 82 | 2,4594 | 2,2646 | 2,1192 | 2,0056 |
| 83 | 2,4662 | 2,2708 | 2,1250 | 2,0111 |
| 84 | 2,4729 | 2,2770 | 2,1308 | 2,0166 |
| 85 | 2,4795 | 2,2831 | 2,1365 | 2,0219 |
| 86 | 2,4860 | 2,2891 | 2,1421 | 2,0273 |
| 87 | 2,4925 | 2,2950 | 2,1476 | 2,0325 |
| 88 | 2,4988 | 2,3009 | 2,1531 | 2,0377 |
| 89 | 2,5052 | 2,3067 | 2,1586 | 2,0429 |
| 90 | 2,5114 | 2,3124 | 2,1640 | 2,0480 |
| 91 | 2,5176 | 2,3181 | 2,1693 | 2,0530 |
| 92 | 2,5237 | 2,3237 | 2,1745 | 2,0580 |
| 93 | 2,5297 | 2,3293 | 2,1797 | 2,0629 |
| 94 | 2,5357 | 2,3348 | 2,1849 | 2,0677 |
| 95 | 2,5416 | 2,3402 | 2,1900 | 2,0726 |
| 96 | 2,5474 | 2,3456 | 2,1950 | 2,0773 |
| 97 | 2,5532 | 2,3509 | 2,2000 | 2,0820 |
| 98 | 2,5589 | 2,3562 | 2,2049 | 2,0867 |
| 99 | 2,5646 | 2,3614 | 2,2098 | 2,0913 |

## Referências

- OpenStax. [*College Algebra 2e* — §6.3, Logarithmic Functions](https://openstax.org/books/college-algebra-2e/pages/6-3-logarithmic-functions). Consulta em 06/12/2026.
- OpenStax. [*College Algebra 2e* — §6.5, Logarithmic Properties](https://openstax.org/books/college-algebra-2e/pages/6-5-logarithmic-properties). Consulta em 06/12/2026.
- OpenStax. [*College Algebra 2e* — §6.6, Exponential and Logarithmic Equations](https://openstax.org/books/college-algebra-2e/pages/6-6-exponential-and-logarithmic-equations). Consulta em 06/12/2026.
- NIST. [*Digital Library of Mathematical Functions* — §4.2, Definitions](https://dlmf.nist.gov/4.2). Consulta em 06/12/2026.
- MacTutor History of Mathematics. [John Napier](https://mathshistory.st-andrews.ac.uk/Biographies/Napier/), [Henry Briggs](https://mathshistory.st-andrews.ac.uk/Biographies/Briggs/) e [Jost Bürgi](https://mathshistory.st-andrews.ac.uk/Biographies/Burgi/). Consulta em 06/12/2026.
- *Só Matemática*. [Tabela de logaritmos decimais](https://www.somatematica.com.br/emedio/tablog10.php) e [Tabela de logaritmos](https://www.somatematica.com.br/emedio/tablog.php). Virtuous Tecnologia da Informação, 1998–2026. Consulta em 06/12/2026. **Fonte de nível 3**: os valores foram recalculados pelo verificador do repositório.
