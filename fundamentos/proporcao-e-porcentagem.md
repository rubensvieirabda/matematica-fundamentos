# Proporção e porcentagem — bases, razões e variações

**Foco:** usar frações para ler dados sem confundir parte/todo com parte/parte, nem percentual com ponto percentual. A ferramenta é a mesma de [Fração e decimal](fracao-e-decimal.md); aqui ela é aplicada a comparações.

## 1. Introdução

Uma **proporção** descreve uma parte em relação ao todo. Uma **porcentagem** é uma proporção escrita com denominador $100$. Ambas dependem da base: dizer "20%" sem dizer "de quê" não determina magnitude.

## 2. Proporção vs. razão

| Ideia | Forma | Exemplo com 5 respostas, 3 positivas e 2 negativas |
|---|---|---|
| Proporção (parte/todo) | $\dfrac{\text{parte}}{\text{todo}}$ | $\dfrac{3}{5}=0{,}6=60\%$ positivas |
| Razão (parte/parte) | $a:b$ ou $\dfrac{a}{b}$ | $3:2$ ou $\dfrac{3}{2}=1{,}5$ positivas por negativa |

A razão $3:2$ não é "60%": ela compara positivas com negativas, não com o total. Se o total for necessário, some as partes: $3+2=5$.

## 3. Porcentagem como operação

A frase "$x\%$ de $B$" significa:

$$ x\% \text{ de } B = \frac{x}{100}\cdot B $$

| Frase | Cálculo | Resultado |
|---|---|---|
| $20\%$ de $50$ | $0{,}20\times 50$ | $10$ |
| $20\%$ de $200$ | $0{,}20\times 200$ | $40$ |
| $15\%$ a mais que $80$ | $80\times(1+0{,}15)=80\times 1{,}15$ | $92$ |
| $10\%$ de desconto em $200$ | $200\times(1-0{,}10)=200\times 0{,}90$ | $180$ |

O fator multiplicativo é a ideia central: acréscimo de $x\%$ → $1+\dfrac{x}{100}$; desconto de $x\%$ → $1-\dfrac{x}{100}$.

## 4. Variações sucessivas

Variações sucessivas **multiplicam-se**, não somam-se:

$$ +20\% \text{ e depois } -20\%:\qquad 1{,}20\times 0{,}80 = 0{,}96 $$

O resultado é uma queda líquida de $4\%$, não zero. Da mesma forma, dois aumentos de $20\%$ dão $1{,}20^2=1{,}44$, isto é, $+44\%$ — não $+40\%$.

A ordem dos fatores não altera o produto, mas altera o significado de cada etapa; por isso registre a base de cada uma.

## 5. Reverter e comparar porcentagens

Se um valor final já incluiu um aumento, a base é obtida dividindo pelo fator:

$$ \text{base} = \frac{\text{final}}{1+\frac{x}{100}} $$

Exemplo: após $+20\%$, um produto custa $60$. Então a base era $60\div 1{,}20=50$.

Compare também:

- **Ponto percentual (p.p.):** diferença aritmética entre porcentagens. De $10\%$ para $12\%$ houve $+2$ p.p.
- **Percentual relativo:** diferença dividida pela base. De $10\%$ para $12\%$ houve $\dfrac{2}{10}=20\%$ de aumento relativo.

## 6. Números complexos

Como $\mathbb{C}$ não tem ordem total compatível com as operações, "20% a mais que $z$" não é uma afirmação bem definida: não há como comparar $z$ com outro complexo para falar em "mais".

O que permanece é o **fator escalar real**. Para $z=a+bi$:

$$ 1{,}20\,z = 1{,}20a + 1{,}20b\,i,\qquad |1{,}20\,z| = 1{,}20\,|z| $$

Geometricamente, isso é uma dilatação em relação à origem, sem rotação. Já multiplicar por um complexo arbitrário $w$ gera dilatação **e** rotação; por isso uma "variação complexa" não deve ser chamada de porcentagem. A definição e as fórmulas estão em [Definição e forma](../numeros-complexos/definicao-e-forma.md) e [Operações](../numeros-complexos/operacoes.md).

## 7. Armadilhas comuns

- Trocar parte/todo por parte/parte: $\dfrac{3}{5}$ e $3:2$ descrevem situações diferentes.
- Aplicar $20\%$ a bases diferentes e esperar o mesmo valor absoluto.
- Somar variações percentuais em vez de multiplicar fatores.
- Confundir $+2$ p.p. com $+2\%$.
- Arredondar dízimas no meio da conta. Escreva $\dfrac{1}{3}\approx 0{,}333$, mas mantenha $0{,}\overline{3}$ quando precisar de exatidão; arredonde só no fim.

## 8. Referência rápida

| Situação | Regra curta |
|---|---|
| $x\%$ de $B$ | $\dfrac{x}{100}B$ |
| Aumento de $x\%$ | multiplicar por $1+\dfrac{x}{100}$ |
| Desconto de $x\%$ | multiplicar por $1-\dfrac{x}{100}$ |
| Variações em sequência | multiplicar os fatores |
| Recuperar base após aumento | dividir o final por $1+\dfrac{x}{100}$ |
| Diferença entre porcentagens | p.p.; diferença relativa = diferença/base |

## Referências

- Brasil, Ministério da Educação. [Base Nacional Comum Curricular (BNCC) — Matemática](https://basenacionalcomum.mec.gov.br/abase/#fundamental/matematica).
- National Research Council. [*Adding It Up: Helping Children Learn Mathematics*](https://doi.org/10.17226/9822). National Academies Press, 2001.
