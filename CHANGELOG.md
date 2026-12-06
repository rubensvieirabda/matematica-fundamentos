# Notas de versão

## Em desenvolvimento

- Classificação dos números na introdução de Números e conjuntos, com exemplos e acesso pelo README.
- Revisão dos capítulos de complexos com referências às seções consultadas da OpenStax e ao sumário da 6ª edição de Soares.
- Correções nas condições para argumentos de produtos e quocientes, na igualdade entre quocientes invertidos e na classificação do zero.

## [1.6.0] — 2026-12-06

Logaritmos como tópico completo: definição, propriedades, caso complexo, armadilhas e três tábuas numéricas conferidas.

### Adicionado

- `fundamentos/logaritmos.md` — definição de $\log_b a$ como expoente, condições de base e logaritmando, propriedades operatórias, mudança de base, monotonicidade, exemplos com sinais, vírgula e frações, logaritmo complexo multivaluado com valor principal em $(-\pi,\pi]$, armadilhas, conferência e referência rápida.
- `fundamentos/logaritmos.md` — três tábuas: $\log_{10}(n)$ para $1\le n\le99$ com seis casas; $\log_2$ a $\log_5$ para $2\le n\le99$ com quatro casas; $\log_6$ a $\log_9$ para $2\le n\le99$ com quatro casas.
- `referencias.md` — seção de logaritmos com OpenStax §§6.3, 6.5 e 6.6, DLMF §4.2, biografias do MacTutor e a fonte de nível 3 das tábuas; cobertura por documento e mapa por tópico atualizados.
- `convencoes.md` — regra do logaritmo complexo: multivalência, valor principal em $(-\pi,\pi]$, corte de ramo no eixo real negativo e validade da regra do produto apenas módulo $2\pi i$.
- `scripts/verificar_exemplos.py` — recálculo dos $883$ valores das tábuas com tolerância de meia unidade da última casa e $28$ checagens de logaritmos reais e complexos, incluindo a identidade $b^{\log_b a}=a$, mudança de base e o desvio de $2\pi i$ entre $\operatorname{Log}(-1)+\operatorname{Log}(-1)$ e $\operatorname{Log}(1)$.

### Alterado

- `README.md` — linha de Logaritmos em Fundamentos, entrada no mapa rápido, descrição do verificador, menção às tábuas e badge para `1.6.0`.
- `referencias.md` — contagem dos documentos de matemática atualizada para dez e ressalva explícita sobre a fonte de nível 3 das tábuas.

### Validação

- `python scripts/verificar_exemplos.py`: 18 arquivos, 126 cadeias automáticas, 290 cadeias ignoradas (simbólicas ou com comentário), 16 checagens explícitas, 1 aproximação conferida, 13 fórmulas textuais, 5 normas ao quadrado, 883 valores de tabela, 28 checagens de logaritmos, 34 fórmulas e propriedades, **0 falhas**.
- Os 883 valores das tábuas foram conferidos contra $\log_b n$ com tolerância de $0{,}5\times10^{-6}$ para a tábua decimal e $0{,}5\times10^{-4}$ para as demais; nenhuma divergência.
- O enunciado inicial de `remover-ao-terminar.md` dizia haver **5 tabelas**, mas o arquivo continha apenas **3 tábuas** de logaritmos mais as referências. O fragmento "No artigo acima..." e a lista de cinco tabelas foram descartados; o conteúdo útil foi reorganizado no artigo.
- Links internos e âncoras do README, `convencoes.md`, `referencias.md` e do novo artigo conferidos; `git diff --check` sem erros.
- O código-fonte `remover-ao-terminar.md` foi removido após a conferência final.

### Arquivos afetados

- `README.md`
- `CHANGELOG.md`
- `convencoes.md`
- `referencias.md`
- `scripts/verificar_exemplos.py`
- `fundamentos/logaritmos.md`

## [1.5.0] — 2026-12-05

Série de escrita e notação científica: oito documentos novos, template próprio e verificação ampliada para fórmulas simbólicas.

### Adicionado

- `notacao/` — hub [`da-escrita-a-notacao-cientifica.md`](notacao/da-escrita-a-notacao-cientifica.md) e sete artigos: fenício, grego, etrusco, aramaico, hebraico, cirílico e latino. Cada artigo segue `contexto histórico → agentes → aplicações → tabela de letras → leitura guiada`, com `## Referências` e navegação entre a série.
- `notacao/` — distinção explícita entre **forma gráfica**, **valor sonoro** e **função científica**; tabelas de letras com pronúncia em português brasileiro, AFI, aplicação e período; leituras guiadas com cálculo ou escrita da direita para a esquerda.
- `templates/artigo-historico.md` — modelo com as cinco seções da série, foco, convenção, navegação e referências.
- `referencias.md` — seção da série de notação, com fontes oficiais, institucionais e acadêmicas classificadas por nível; inclusão de MathWorld, Bracewell/SLAC e das fontes secundárias de nível 3.
- `scripts/verificar_exemplos.py` — cobertura de `notacao/`, checagens explícitas das contas da série, conferência de aproximações declaradas e verificação textual de fórmulas simbólicas que o avaliador aritmético não recalcula.

### Alterado

- `README.md` — nova seção `Escrita e notação científica`, com os oito documentos; atualização do sumário, do mapa rápido, do guia de leitura, da seção de verificação e do badge para `1.5.0`.
- `convencoes.md` — subseção `Artigos históricos`, declarando a exceção ao modelo de operações e as regras de glifos, transliterações, AFI, símbolos matemáticos, escrita da direita para a esquerda e fontes de nível 3.
- `referencias.md` — critério de nível 3 ampliado para incluir cópias e sítios de terceiros; cobertura por documento atualizada para os oito arquivos novos.
- `scripts/verificar_exemplos.py` — escopo documentado, pasta `notacao/` incluída e resumo da execução com `Fórmulas textuais conferidas`.

### Validação

- `python scripts/verificar_exemplos.py`: 17 arquivos, 124 cadeias automáticas, 209 cadeias ignoradas (simbólicas ou com comentário), 16 checagens explícitas, 1 aproximação conferida, 6 fórmulas textuais, 5 normas ao quadrado, 34 fórmulas e propriedades, **0 falhas**.
- Fórmula do desvio-padrão em `notacao/grego.md` restaurada com os três sinais de igual; conferência textual impede regressão.
- Links internos e âncoras do README, `convencoes.md`, `referencias.md` e da série conferidos; nenhum parâmetro de campanha permaneceu nos novos documentos; `git diff --check` sem erros.
- O código-fonte `remover-ao-terminar.md` foi removido após a conferência final.

### Arquivos afetados

- `README.md`
- `CHANGELOG.md`
- `convencoes.md`
- `referencias.md`
- `scripts/verificar_exemplos.py`
- `templates/artigo-historico.md`
- `notacao/da-escrita-a-notacao-cientifica.md`
- `notacao/fenicio.md`
- `notacao/grego.md`
- `notacao/etrusco.md`
- `notacao/aramaico.md`
- `notacao/hebraico.md`
- `notacao/cirilico.md`
- `notacao/latino.md`

## [1.4.0] — 2026-11-30

Elevação do rigor documental: localização externa com níveis de evidência e conferência automatizada de todos os exemplos numéricos.

### Adicionado

- `referencias.md` — complemento da bibliografia do README com três níveis de evidência (1, localizado; 2, catalogado; 3, terceiros). Registra localizações reais lidas nas fontes: sumário impresso na p. 3 do PDF de *Função Afim* (taxa de variação pp. 9, 11 e 16; função afim pp. 18, 19 e 24; domínios discretos pp. 28, 30 e 33; exercícios p. 39), sumário oficial de *Cálculo em uma Variável Complexa* (cap. 1, §§1.1–1.4) e sumário do site do *Mathematics for Machine Learning* (caps. 2, 3, 4, 5 e 7). Inclui tabela de cobertura por documento e lista explícita do que não foi ancorado.
- `scripts/verificar_exemplos.py` — verificador sem dependências externas que percorre os nove documentos, extrai cadeias de igualdade em LaTeX e as recalcula com `fractions.Fraction`. Cadeias simbólicas ou com comentário são ignoradas e contabilizadas, nunca confundidas com falha. Há checagens explícitas para contas com `i²`, expansões, módulos ao quadrado, conjugado e uma amostragem das quatro fórmulas e das propriedades algébricas. A opção `--detalhes` lista o que foi verificado e o que foi ignorado.
- `README.md` — nova seção `Verificação`, com o comando de execução e os limites do resultado; sétimo shield apontando para o verificador; linhas para `referencias.md` e para o script na tabela `Apoio`; ligação direta entre a seção `Referências` e o detalhamento de localização.

### Alterado

- `fundamentos/fracao-e-decimal.md` — correção de rigor na tabela de conversões: a notação `0,375 × 100 = 37,5%` foi substituída por `0,375 = 37,5%`, com a regra escrita como "multiplique por 100 e acrescente `%`". A forma antiga misturava a operação de conversão com uma igualdade literal falsa; o verificador apontou a divergência.
- `convencoes.md` — referência ao arquivo de localização e ao verificador automático nas regras de estrutura dos documentos.
- `README.md` — badge de versão atualizado para `1.4.0`.

### Validação

- `python scripts/verificar_exemplos.py`: 116 cadeias automáticas, 185 cadeias ignoradas (simbólicas/comentário), 13 checagens explícitas, 5 normas ao quadrado, 34 verificações de fórmulas e propriedades, **0 falhas**.
- O verificador usa aritmética exata; nenhum exemplo numérico depende de ponto flutuante.
- A licença do PDF de *Função Afim* foi conferida na p. i do arquivo: Creative Commons com mesma licença e sem fins comerciais.
- Links internos do README, `referencias.md` e `convencoes.md` conferidos; `git diff --check` sem erros.

### Arquivos afetados

- `README.md`
- `CHANGELOG.md`
- `convencoes.md`
- `referencias.md`
- `scripts/verificar_exemplos.py`
- `fundamentos/fracao-e-decimal.md`

## [1.3.0] — 2026-11-30

Atualização da vitrine do repositório: identidade visual no `README.md`, sumário completo e bibliografia pública com critérios explícitos de acesso.

### Adicionado

- `README.md` — cabeçalho centralizado com seis shields (versão, licença, quantidade de tópicos, data de atualização, notação e formato), sumário com links para todas as seções e tabelas de navegação para os nove documentos de conteúdo e os quatro arquivos de apoio.
- `README.md` — seção `Referências`, dividida em acesso aberto com PDF gratuito (Um Livro Aberto/IMPA, Portal de Livros Abertos da USP, *Mathematics for Machine Learning*, LibreTexts, MIT OCW e OpenStax), acervos e catálogos (Internet Archive, IMPA Editora, OBMEP e a referência indicada de Manoel Paiva) e um mapa que liga cada tópico do repositório a uma fonte externa.
- `README.md` — seção `Como ler`, com cinco passos da leitura das convenções até a conferência da fórmula complexa.

### Alterado

- `README.md` — abertura e seções `Visão geral` e `Mapa rápido` reescritas para destacar a organização por afinidade de objeto; o mapa rápido ganhou linhas para conjuntos numéricos e conjugado.
- `README.md` — prioridade explícita entre download direto, empréstimo de acervo e catálogo pago, para não confundir "referência recomendada" com "PDF gratuito".

### Validação

- Os nove documentos de conteúdo (`fundamentos/`, `operacoes/`, `numeros-complexos/`) e os quatro arquivos de apoio aparecem como links no README.
- Badges usam apenas shields.io estáticos, sem dependência de workflow ou estado remoto.
- A cópia de *Matemática Volume Único* em site de terceiros foi identificada como tal, com aviso sobre a licença da edição.
- `git diff --check` sem erros; links internos e externos conferidos.

### Arquivos afetados

- `README.md`
- `CHANGELOG.md`

## [1.2.0] — 2026-11-30

Reorganização por **afinidade de objeto**: cada operação passa a ser um documento completo, com números simples e números complexos no mesmo lugar. O tipo de número deixa de ser critério de pasta e vira seção obrigatória.

### Adicionado

- `convencoes.md` — vírgula decimal, notação de dízima, conjuntos numéricos, $i^2=-1$, conjugado, módulo, argumento e regras de estrutura dos arquivos.
- `fundamentos/numeros-e-conjuntos.md` — cadeia $\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\subset\mathbb{C}$, completude de $\mathbb{R}$, ausência de ordem em $\mathbb{C}$ e tabela de fechamento das quatro operações.
- `fundamentos/proporcao-e-porcentagem.md` — parte/todo vs. parte/parte, base da porcentagem, variações sucessivas, reversão de aumento, ponto percentual e o porquê de "porcentagem de complexo" não ser definida.
- `operacoes/adicao/adicao.md` — soma com transporte, sinais, vírgulas, MMC e soma vetorial em $\mathbb{C}$.
- `operacoes/subtracao/subtracao.md` — empréstimo, $a-b=a+(-b)$, não comutatividade e distância $|z-w|$.
- `operacoes/multiplicacao/multiplicacao.md` — produtos parciais, regra de sinais, casas decimais e origem do termo $-bd$ em $(a+bi)(c+di)$.
- `numeros-complexos/definicao-e-forma.md` — $a+bi$, parte real/imaginária, conjugado, módulo, forma polar e a não ordenação de $\mathbb{C}$.
- `numeros-complexos/operacoes.md` — quatro fórmulas consolidadas, exemplo encadeado com $z=3+2i$ e $w=1-4i$ e tabela de propriedades.
- `templates/topico.md` — modelo único para novos tópicos, com as sete seções obrigatórias.

### Alterado

- `README.md` — reescrito como índice navegável por Fundamentos, Operações, Números complexos e Apoio, com mapa rápido de dúvidas.
- `fracoes/Tabela-Fracoes.md` → `fundamentos/fracao-e-decimal.md` — título e introdução ajustados; seção de leitura de dados extraída para `proporcao-e-porcentagem.md`; acrescentado o quociente complexo $\dfrac{1+i}{2-i}=\dfrac{1+3i}{5}$ com link para a divisão.
- `divisao/regras-metodo-da-chave-divisao.md` → `operacoes/divisao/divisao.md` — as 7 regras do método da chave preservadas e reorganizadas na seção "Números simples"; acrescentadas estrutura da operação, divisão de complexos pelo conjugado e conferência por partes reais/imaginárias.
- `adicao` definido como nome canônico da pasta; `soma` mantido como sinônimo no título e no texto, sem duplicar diretórios.

### Movido

| Caminho anterior | Caminho atual |
|---|---|
| `fracoes/Tabela-Fracoes.md` | `fundamentos/fracao-e-decimal.md` |
| `divisao/regras-metodo-da-chave-divisao.md` | `operacoes/divisao/divisao.md` |

Os dois movimentos foram feitos com `git mv`. O Git reconheceu a renomeação de `fracoes/Tabela-Fracoes.md`; `divisao/regras-metodo-da-chave-divisao.md` foi reescrito o bastante para aparecer como exclusão+criação no diff, mas o caminho anterior permanece registrado no histórico do commit.

### Removido

- Diretórios `fracoes/` e `divisao/`, esvaziados pelos movimentos.

### Validação

- As quatro operações passaram a ter explicitamente: introdução, estrutura e propriedades, números simples, números complexos, casos especiais, conferência e referência rápida.
- Fórmulas complexas conferidas entre os arquivos de operação e `numeros-complexos/operacoes.md`:
  - adição: $(a+c)+(b+d)i$;
  - subtração: $(a-c)+(b-d)i$;
  - multiplicação: $(ac-bd)+(ad+bc)i$;
  - divisão: $\dfrac{ac+bd}{c^2+d^2}+\dfrac{bc-ad}{c^2+d^2}i$.
- Exemplos verificados por operação inversa: $(2+7i)-(-1+5i)=3+2i$, $(3-7i)+(-1+4i)=2-3i$, $\dfrac{14-5i}{1-4i}=2+3i$ e $(-1+2i)(1-2i)=3+4i$.
- Convenções aplicadas em todos os arquivos: vírgula decimal, $i^2=-1$, denominador não nulo e igualdade exata vs. $\approx$.

### Arquivos afetados

- `README.md`
- `CHANGELOG.md`
- `convencoes.md`
- `fundamentos/numeros-e-conjuntos.md`
- `fundamentos/fracao-e-decimal.md`
- `fundamentos/proporcao-e-porcentagem.md`
- `operacoes/adicao/adicao.md`
- `operacoes/subtracao/subtracao.md`
- `operacoes/multiplicacao/multiplicacao.md`
- `operacoes/divisao/divisao.md`
- `numeros-complexos/definicao-e-forma.md`
- `numeros-complexos/operacoes.md`
- `templates/topico.md`

## [1.1.0] — 2026-11-30

Revisão dos materiais de fundamentos e da skill de apoio usada na revisão. O foco foi trocar volume por precisão: menos transcrição e repetição, mais conceito, regra corrigida e conferência explícita.

### Alterado

- `divisao/regras-metodo-da-chave-divisao.md`
  - Reescrito como 7 regras essenciais, na ordem em que se usa a conta.
  - Corrigidas as imprecisões dos slides: zero no resto não implica zero no quociente; vírgulas são eliminadas multiplicando dividendo e divisor pela mesma potência de 10; a vírgula do quociente é escrita uma única vez.
  - Invariantes explicitados: `0 ≤ resto < divisor` e `dividendo = divisor × quociente + resto`.
  - Exemplos reduzidos aos cinco casos não triviais.

- `fracoes/Tabela-Fracoes.md`
  - Reestruturado em torno de três ideias: magnitude, equivalência e operações.
  - Aprofundada a definição de fração como número, com atenção ao denominador não nulo e à comparação com âncoras (`0`, `1/2`, `1`).
  - Equivalência justificada por $\frac{a}{b}=\frac{a\cdot k}{b\cdot k}$, com contraste explícito em relação à soma indevida acima e abaixo da barra.
  - Operações derivadas da definição: MMC para soma, parte de parte para multiplicação, inverso para divisão e produto cruzado para comparação.
  - Critério do decimal finito (denominador irredutível com apenas $2$ e/ou $5$) e conversão de dízima composta mantidos com rigor.
  - Tabela longa de 31 equivalências substituída por 12 âncoras de referência rápida.
  - Seção final de leitura de dados: proporção vs. razão, base da porcentagem, variações sucessivas, ponto percentual e arredondamento.

- Skill `especialista-matematica-vance` (fora do repositório, em `C:\Users\rlyra\.config\opencode\skills\`)
  - Versão promovida de `1.0.0` para `1.1.0`.
  - Corpo do protocolo e das diretrizes reduzido ao necessário.
  - Descrição de frontmatter otimizada para acionamento correto: inclusões explícitas (prova, modelagem, EDOs/EDPs, SIR/SEIR, Itô/Black-Scholes) e exclusões (definições elementares, consultas factuais, cotações, extração de arquivos, e-mails, decisões de UI).

### Removido

- Transcrição literal dos slides e tabela de revisão ponto a ponto em `divisao/regras-metodo-da-chave-divisao.md`.
- Sumário extenso, tabela de escalas pequenas e seção de cálculos financeiros dispersa em `fracoes/Tabela-Fracoes.md`.

### Validação

- 3 casos de teste da skill, 6 execuções gradadas: `100%` com skill e `80,7%` sem skill, delta `+0,19`.
- Falhas do baseline restritas à ausência dos rótulos `[CONTEXTO TEÓRICO]`, `[MODELAGEM E RESOLUÇÃO]` e `[CONEXÃO PRÁTICA]`; conteúdo matemático aprovado nas seis execuções.
- Otimização de descrição: 20 consultas (10 positivas, 10 negativas), `12/12` no treino e `8/8` no teste na versão final.
- Tempo e tokens não registrados: o harness não expôs metadados dos subagentes.

### Arquivos afetados

- `divisao/regras-metodo-da-chave-divisao.md`
- `fracoes/Tabela-Fracoes.md`
- `CHANGELOG.md`
- Skill `especialista-matematica-vance` — `SKILL.md` e `evals/`
