# Divisão pelo método da chave — regras essenciais

Versão corrigida e reduzida ao necessário. Usa-se a vírgula como separador decimal. Em toda etapa, o resto satisfaz `0 ≤ r < divisor`.

## Regras

1. **Elimine as vírgulas antes de calcular.** Multiplique dividendo e divisor pela mesma potência de 10 até o divisor ficar inteiro; ande o mesmo número de casas nos dois lados e complete com zero onde faltar casa. O valor não muda:
   $$ \frac{a}{b} = \frac{a \cdot 10^k}{b \cdot 10^k} $$

2. **Monte a chave.** Dividendo dentro, divisor fora, quociente acima; cada algarismo do quociente corresponde a uma casa do dividendo.

3. **Escolha o maior algarismo possível.** Em cada etapa, tome o menor grupo inicial de algarismos que seja maior ou igual ao divisor e determine o maior algarismo `q` tal que `divisor × q ≤ grupo`. Subtraia; o resto deve ficar menor que o divisor.

4. **Baixe o próximo algarismo.** Se, após baixar, o número continuar menor que o divisor, escreva `0` naquela casa do quociente e baixe o algarismo seguinte. Isso vale para a parte inteira.

5. **Começo menor que o divisor.** Se o dividendo inteiro já for menor que o divisor, inicie o quociente com `0,` e multiplique o resto por 10 (acrescente um zero). O resultado será menor que 1.

6. **Abra as casas decimais.** Esgotados os algarismos do dividendo com resto diferente de zero: escreva a vírgula no quociente, se ainda não houver, e multiplique o resto por 10. A cada casa decimal, aplique a regra 3; o algarismo **não** é automaticamente zero. Se mesmo assim o número continuar menor que o divisor, registre `0` naquela casa, multiplique o resto por 10 novamente e repita. Não se escreve uma segunda vírgula.

7. **Pare e confira.** Encerre quando `r = 0` (divisão exata) ou ao atingir o número de casas decimais pedido. Verifique sempre:
   $$ dividendo = divisor \times quociente + resto, \qquad 0 \le resto < divisor $$

## Exemplos mínimos

- Vírgulas eliminadas: `18 : 0,9 = 180 : 9 = 20` e `8,5 : 1,25 = 850 : 125 = 6,8`.
- Dividendo menor no início: `2 : 5 = 0,4` (resto 2 vira 20; `5 × 4 = 20`).
- Zero na parte inteira: `428 : 4 = 107` (após baixar o `2`, temos `2 < 4`).
- Abertura da vírgula: `25 : 4 = 6,25` (resto 1 vira 10 → algarismo 2; resto 2 vira 20 → algarismo 5).
- Zero na casa decimal: `1 : 200 = 0,005` (`10 < 200` → `0`; `100 < 200` → `0`; `1000 : 200 = 5`).

## Referências

- Brasil Escola — Divisão e Divisão com vírgula: https://brasilescola.uol.com.br/matematica/divisao.htm
- Mundo Educação — Divisão com resultado decimal: https://mundoeducacao.uol.com.br/matematica/divisao-com-resultado-decimal.htm
- J-Kit — Conta de dividir passo a passo: https://jkit.tools/pt/ferramentas/tabuada/conta-de-dividir-passo-a-passo
