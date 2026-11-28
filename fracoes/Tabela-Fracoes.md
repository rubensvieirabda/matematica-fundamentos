# Tabela prática de frações

Guia de referência rápida para relacionar **frações**, **números decimais** e **porcentagens** em cálculos cotidianos, receitas, finanças e leitura de dados.

> **Definição e convenções:** Uma fração `a/b` representa a divisão do **numerador** (`a`) pelo **denominador** (`b`), com `b ≠ 0` (a divisão por zero é indefinida). Este documento utiliza o padrão brasileiro de separador decimal (vírgula) e indica **dízimas periódicas** colocando o bloco que se repete entre parênteses — por exemplo, `0,08(3)` significa `0,08333...` com repetição infinita apenas do `3`.

---

## Sumário

- [Conceitos essenciais](#conceitos-essenciais)
- [Equivalências principais (0 a 1)](#equivalências-principais-0-a-1)
- [Escalas pequenas e valores acima de 100%](#escalas-pequenas-e-valores-acima-de-100)
- [Guia completo de conversões](#guia-completo-de-conversões)
- [Cálculos úteis no dia a dia](#cálculos-úteis-no-dia-a-dia)
- [Boas práticas e armadilhas comuns](#boas-práticas-e-armadilhas-comuns)
- [Referências](#referências)

---

## Conceitos essenciais

- **Fração própria (`a < b`):** representa menos de um inteiro. Exemplo: `3/4 = 0,75`.
- **Fração imprópria (`a >= b`):** representa um inteiro ou mais. Exemplo: `5/4 = 1,25`.
- **Número misto:** combina parte inteira e fração própria. Exemplo: `1 1/4 = 1 + 1/4 = 5/4`.
- **Fração aparente:** o numerador é múltiplo exato do denominador, resultando em número inteiro. Exemplo: `6/3 = 2`.
- **Fração irredutível:** numerador e denominador não têm divisores comuns além de `1` (simplificada pelo Máximo Divisor Comum — MDC).
- **Decimal finito ou dízima periódica:** quando a fração está na forma irredutível, ela gera um **decimal finito** se, e somente se, os únicos fatores primos do denominador forem `2` e/ou `5` (ex.: `4`, `5`, `8`, `10`, `20`, `25`). Qualquer outro fator primo (`3`, `7`, `11`...) produz uma **dízima periódica**.

---

## Equivalências principais (0 a 1)

Tabela ordenada em **ordem crescente de magnitude** para facilitar estimativas e comparações visuais. Valores com parênteses são exatos; evite arredondá-los em etapas intermediárias.

| Fração irredutível | Equivalentes comuns | Decimal exato | Porcentagem | Referência rápida |
| :---: | :--- | :---: | :---: | :--- |
| `0` (`0/1`) | `0/2`, `0/4`, `0/10` | `0` | `0%` | Nulo; ausência |
| `1/100` | `2/200`, `10/1000` | `0,01` | `1%` | Um centésimo (1 por cento) |
| `1/50` | `2/100` | `0,02` | `2%` | Um cinquenta avos |
| `1/25` | `4/100` | `0,04` | `4%` | Um vinte e cinco avos |
| `1/20` | `5/100` | `0,05` | `5%` | Um vigésimo |
| `1/12` | `2/24`, `3/36` | `0,08(3)` | `8,(3)%` | Um doze avos (1 mês do ano) |
| `1/10` | `2/20`, `10/100` | `0,1` | `10%` | Um décimo |
| `1/9` | `2/18`, `3/27` | `0,(1)` | `11,(1)%` | Um nono |
| `1/8` | `2/16`, `12,5/100` | `0,125` | `12,5%` | Um oitavo (metade de 1/4) |
| `1/7` | `2/14`, `3/21` | `0,(142857)` | `14,(285714)%` | Um sétimo (aprox. `14,29%`) |
| `1/6` | `2/12`, `3/18` | `0,1(6)` | `16,(6)%` | Um sexto (metade de 1/3) |
| `1/5` | `2/10`, `4/20`, `20/100` | `0,2` | `20%` | Um quinto |
| `1/4` | `2/8`, `3/12`, `25/100` | `0,25` | `25%` | Um quarto |
| `3/10` | `6/20`, `30/100` | `0,3` | `30%` | Três décimos |
| `1/3` | `2/6`, `3/9`, `4/12` | `0,(3)` | `33,(3)%` | Um terço |
| `3/8` | `6/16`, `9/24` | `0,375` | `37,5%` | Três oitavos |
| `2/5` | `4/10`, `8/20`, `40/100` | `0,4` | `40%` | Dois quintos |
| `5/12` | `10/24` | `0,41(6)` | `41,(6)%` | Cinco doze avos |
| `1/2` | `2/4`, `3/6`, `4/8`, `5/10`, `6/12` | `0,5` | `50%` | Metade |
| `7/12` | `14/24` | `0,58(3)` | `58,(3)%` | Sete doze avos |
| `3/5` | `6/10`, `12/20`, `60/100` | `0,6` | `60%` | Três quintos |
| `5/8` | `10/16`, `15/24` | `0,625` | `62,5%` | Cinco oitavos |
| `2/3` | `4/6`, `6/9`, `8/12` | `0,(6)` | `66,(6)%` | Dois terços |
| `7/10` | `14/20`, `70/100` | `0,7` | `70%` | Sete décimos |
| `3/4` | `6/8`, `9/12`, `75/100` | `0,75` | `75%` | Três quartos |
| `4/5` | `8/10`, `16/20`, `80/100` | `0,8` | `80%` | Quatro quintos |
| `5/6` | `10/12`, `15/18` | `0,8(3)` | `83,(3)%` | Cinco sextos |
| `7/8` | `14/16`, `21/24` | `0,875` | `87,5%` | Sete oitavos |
| `9/10` | `18/20`, `90/100` | `0,9` | `90%` | Nove décimos |
| `11/12` | `22/24` | `0,91(6)` | `91,(6)%` | Onze doze avos |
| `1` (`1/1`) | `2/2`, `3/3`, `4/4`, `100/100` | `1` | `100%` | Um inteiro; total |

---

## Escalas pequenas e valores acima de 100%

Frequentes em taxas financeiras, indicadores estatísticos, reajustes e escalonamento de receitas.

| Fração | Forma mista / símbolo | Decimal | Porcentagem | Uso típico |
| :---: | :---: | :---: | :---: | :--- |
| `1/10000` | `1 bps` (ponto-base) | `0,0001` | `0,01%` | Variações em taxas de juros |
| `1/1000` | `1‰` (por mil) | `0,001` | `0,1%` | Taxas demográficas e controle de qualidade |
| `5/4` | `1 1/4` | `1,25` | `125%` | Aumento de 25% sobre o total |
| `3/2` | `1 1/2` | `1,5` | `150%` | Aumento de 50% (uma vez e meia) |
| `2/1` | `2` | `2` | `200%` | O dobro (aumento de 100%) |
| `3/1` | `3` | `3` | `300%` | O triplo (aumento de 200%) |

---

## Guia completo de conversões

| Conversão | Regra prática | Exemplo passo a passo |
| :--- | :--- | :--- |
| **Fração para decimal** | Divida o numerador pelo denominador. | `3/8 = 3 ÷ 8 = 0,375` |
| **Decimal finito para fração** | Escreva sem vírgula sobre a potência de `10` correspondente às casas decimais e simplifique. | `0,375 = 375/1000 = 3/8` |
| **Dízima simples para fração** | Coloque o período sobre tantos algarismos `9` quantos forem os dígitos do período e simplifique. | `0,(3) = 3/9 = 1/3` |
| **Dízima composta para fração** | Subtraia a parte não periódica do número completo até o primeiro período; divida por um `9` por dígito periódico seguido de um `0` por dígito não periódico após a vírgula. | `0,1(6) = (16 − 1)/90 = 15/90 = 1/6` |
| **Decimal para porcentagem** | Multiplique por `100` (desloque a vírgula duas casas à direita). | `0,375 × 100 = 37,5%` |
| **Porcentagem para decimal** | Divida por `100` (desloque a vírgula duas casas à esquerda). | `15% = 15 ÷ 100 = 0,15` |
| **Porcentagem para fração** | Escreva o valor sobre `100` e simplifique pelo MDC. | `35% = 35/100 = 7/20` |
| **Fração para porcentagem** | Converta para decimal e multiplique por `100`. | `3/4 = 0,75 = 75%` |
| **Simplificação (forma irredutível)** | Divida numerador e denominador pelo Máximo Divisor Comum (MDC). | `18/24 = (18 ÷ 6)/(24 ÷ 6) = 3/4` |

---

## Cálculos úteis no dia a dia

### Porcentagem, desconto e acréscimo

Converta a porcentagem em decimal e multiplique pelo valor de referência:


15% de R$ 80 = 0,15 × 80 = R$ 12


**Nota técnica sobre portabilidade:** o documento foi escrito em Markdown padrão (GFM — GitHub Flavored Markdown), renderizando de forma idêntica no GitHub, VS Code, Notion e Obsidian sem depender de plugins. Se o arquivo for publicado exclusivamente em um ambiente com suporte a KaTeX/MathJax (como Obsidian, Jupyter ou portais acadêmicos), as expressões em crases podem ser convertidas para blocos LaTeX com vinculum (`\overline{3}`) no lugar dos parênteses.

<ElicitationsGroup message="Para evoluir este documento de referência:">
  <Elicitation label="Converter o arquivo para versão acadêmica em LaTeX" query="Converta a Tabela prática de frações corrigida para uma versão com fórmulas matemáticas em LaTeX (compatível com Obsidian e KaTeX) usando vinculum nas dízimas periódicas."/>
  <Elicitation label="Gerar versão interativa em HTML e CSS com calculadora" query="Transforme a Tabela prática de frações em uma página HTML/CSS responsiva e acessível com busca rápida e conversor interativo de fração, decimal e porcentagem."/>
  <Elicitation label="Adicionar seção de frações aplicadas à estatística e probabilidade" query="Expanda a Tabela prática de frações com uma seção dedicada à estatística: probabilidade, odds, risco relativo e conversão entre razões e proporções."/>
</ElicitationsGroup>

<FollowUp label="Quer que eu gere uma versão em arquivo pronto para impressão (A4) ou PDF estruturado?" query="Gere uma versão da Tabela prática de frações otimizada para impressão em página A4 em formato de folha de consulta rápida."/>
