# Notas de versão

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
  - Critério do decimal finito (denominador irredutível com apenas $2$ e/ou $5) e conversão de dízima composta mantidos com rigor.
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
