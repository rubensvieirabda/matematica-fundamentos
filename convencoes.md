# Convenções do repositório

Aplicam-se a todos os documentos de `matematica-fundamentos`. Quando um tópico precisar de uma exceção, ele deve declará-la explicitamente.

## Notação numérica

- **Separador decimal é a vírgula.** Escreva `0,5`, `12,75`. Em LaTeX, use chaves para evitar espaço: `0{,}5`, `12{,}75`.
- **Não use ponto como separador de milhar.** Escreva `1250` ou `1 250`. O ponto fica reservado para contextos de programação ou quando a fonte citada usar outro padrão.
- **Dízimas periódicas** são indicadas com barra sobre o período: `0{,}\overline{3} = 0{,}333\ldots` e `0{,}1\overline{6} = 0{,}1666\ldots`.
- **Igualdade exata vs. arredondamento:** use `=` para valor exato e `\approx` para aproximação. Arredonde apenas no resultado final.
- **Divisão:** `:` em contas simples (`18 : 0,9`); `\dfrac{a}{b}` em álgebra. Escreva `a/b` somente em código ou quando a largura do documento exigir.
- **Denominador/divisor nunca é zero.** Toda fórmula com divisão deve trazer a condição `b \ne 0` ou `c^2 + d^2 \ne 0`, conforme o caso.

## Conjuntos numéricos

| Notação | Conjunto |
|---|---|
| $\mathbb{N}$ | Naturais: $\{0,1,2,\ldots\}$ |
| $\mathbb{N}^*$ | Naturais sem zero |
| $\mathbb{Z}$ | Inteiros |
| $\mathbb{Q}$ | Racionais: $\dfrac{p}{q}$, com $p,q\in\mathbb{Z}$ e $q\ne 0$ |
| $\mathbb{R}$ | Reais |
| $\mathbb{C}$ | Complexos: $a+bi$, com $a,b\in\mathbb{R}$ |

A cadeia de inclusão é $\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\subset\mathbb{C}$.

## Números complexos

- $i^2 = -1$.
- $z = a+bi$, com $\operatorname{Re}(z)=a$ e $\operatorname{Im}(z)=b$. O valor de $\operatorname{Im}(3-2i)$ é $-2$, não $-2i$.
- Conjugado: $\overline{z}=a-bi$.
- Módulo: $|z|=\sqrt{a^2+b^2}$. Argumento de $z\ne 0$: ângulo $\theta$ tal que $z=|z|(\cos\theta+i\operatorname{sen}\theta)$; o argumento de $0$ não é definido.
- Não há ordem total compatível com as operações de $\mathbb{C}$. Portanto, expressões como "$z_1>z_2$" ou "aumento de 20% de um complexo" não são definidas; compara-se apenas igualdade, módulo ou partes reais/imaginárias.
- **Logaritmo complexo:** $\log z=\ln|z|+i(\arg z+2\pi k)$, com $k\in\mathbb{Z}$, é multivaluado. O valor principal usa $\operatorname{Arg}z\in(-\pi,\pi]$ e corte de ramo no eixo real negativo; $\log(zw)=\log z+\log w$ vale apenas módulo $2\pi i$.

## Estrutura dos documentos

- Um arquivo por **objeto de estudo**. Tipo de número é seção dentro do objeto, não uma pasta separada.
- Toda operação segue o modelo em [`templates/topico.md`](templates/topico.md): introdução, propriedades, números simples, números complexos, armadilhas, conferência e referência rápida.
- A fórmula complexa de cada operação é a mesma usada em [`numeros-complexos/operacoes.md`](numeros-complexos/operacoes.md); os arquivos de operação podem aplicá-la, mas não precisam repetir toda a derivação.
- Referências ficam no fim do arquivo, com links quando disponíveis; a localização externa conferida é registrada em [`referencias.md`](referencias.md).
- Conferências numéricas são reproduzidas por [`scripts/verificar_exemplos.py`](scripts/verificar_exemplos.py), com aritmética exata; as tábuas de logaritmos e os exemplos de logaritmos usam ponto flutuante com tolerância declarada. O script verifica cálculo e fórmulas, não provas gerais.
- `adicao` é o nome canônico da pasta; `soma` aparece como sinônimo no título e no texto.

### Artigos históricos

A série [`notacao/`](notacao/da-escrita-a-notacao-cientifica.md) é uma **exceção declarada** ao modelo de operações. Ela segue [`templates/artigo-historico.md`](templates/artigo-historico.md), com cinco seções — contexto histórico, agentes, aplicações, tabela de letras e leitura guiada — e `## Referências` ao final.

- **Glifos e transliterações** ficam em crase: `𐤀`, `א`, `Ш`, `mlk gbl`. Nomes de letras são escritos em português brasileiro, com AFI entre barras.
- **Símbolos matemáticos** vão em LaTeX: `$\aleph_0$`, `$\beth_1$`, `$\Phi_B$`. O glifo `ℵ` aparece apenas quando a forma gráfica é o objeto da discussão.
- **Escrita da direita para a esquerda:** declare se a sequência está na ordem lógica ou na ordem visual. Não confie na renderização para comunicar a direção.
- **Fontes de nível 3** (cópias e sítios de terceiros) recebem a ressalva no rótulo do link e no catálogo [`referencias.md`](referencias.md). Elas não sustentam sozinhas uma afirmação central.
