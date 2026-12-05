# Artigo 6 — O alfabeto cirílico e a letra `Ш` na análise de Fourier

**Foco:** Reconhecer a letra sha e o pente de Dirac como usos distintos da mesma forma.

**Convenção:** vírgula decimal; nomes de letras em português brasileiro; AFI entre barras; $i^2=-1$.

**Série:** [Da escrita à notação científica](da-escrita-a-notacao-cientifica.md) · [Artigo anterior](hebraico.md) · [Próximo artigo](latino.md)

Em russo, `Ш` é a letra *sha*, presente em `шум`, «ruído». Em análise de Fourier, a mesma forma aparece em outra função: **Ronald Bracewell** empregou `Ш` para representar o **pente de Dirac**, uma sequência idealizada de impulsos igualmente espaçados. A escolha aproveita a semelhança entre os traços verticais da letra e a representação de um trem de impulsos. O caso liga a história de uma escrita à escolha de um símbolo para descrever a amostragem periódica. [Bracewell, The Fourier Transform (SLAC)](https://www.slac.stanford.edu/pubs/slacpubs/3000/slac-pub-3116.pdf#page=66)

## 1. Contexto histórico

O cirílico surgiu no contexto da formação de uma tradição escrita eslava medieval. No século IX, **Cirilo e Metódio** estiveram ligados à tradução de textos cristãos para a língua eslava usada em sua missão. O alfabeto cuja criação se atribui a Cirilo é o **glagolítico**. A escrita cirílica se desenvolveu posteriormente em ambientes letrados da Bulgária medieval, e seus primeiros testemunhos manuscritos em eslavo eclesiástico antigo remontam ao **século X**. [Unicode Consortium](https://www.unicode.org/versions/Unicode12.1.0/ch07.pdf#page=33)

O repertório cirílico incorporou formas da escrita grega e empregou sinais adicionais para sons eslavos. A comparação das letras mostra por que o leitor precisa distinguir **forma visual** e **som**. Para quem lê em português, o `В` cirílico se parece com `B`, mas representa /v/ em russo. O `Р` tem forma semelhante à de `P`, mas representa uma consoante rótica, /r/. Já `С`, parecido com `C`, representa /s/. [Core Specification](https://www.unicode.org/versions/Unicode17.0.0/UnicodeStandard-17.0.pdf#page=397)

O cirílico é usado por várias línguas, com repertórios próprios. **Este artigo toma as 33 letras do russo moderno como referência** para a tabela, porque `Ш` circula na literatura de Fourier como a letra russa *sha*. O desenvolvimento dessa variante inclui a reforma da escrita civil de **Pedro I**, em **1707–1708**, e a reforma ortográfica de **1917–1918**, que eliminou letras históricas como `ѣ`, o *yat*, da ortografia russa comum. [Core Specification](https://www.unicode.org/versions/Unicode17.0.0/UnicodeStandard-17.0.pdf#page=397)

## 2. Principais agentes e estudiosos

| Pessoa ou grupo | Contribuição documentada | Período |
|---|---|---|
| **Cirilo e Metódio** | A missão de tradução e ensino criou condições para a formação de uma tradição escrita eslava. A criação do glagolítico é atribuída a Cirilo. [Unicode Consortium](https://www.unicode.org/versions/Unicode12.1.0/ch07.pdf#page=33) | séc. IX |
| **Escribas e centros letrados da Bulgária medieval** | Participaram da formação e difusão da tradição cirílica. Manuscritos em eslavo eclesiástico antigo testemunham seu uso. [Unicode Consortium](https://www.unicode.org/wg2/docs/n4608.pdf#page=1) | sécs. IX–X |
| **Pedro I e os responsáveis pela reforma tipográfica russa** | Introduziram a escrita civil em impressos seculares, etapa da formação das letras russas modernas. [CiteSeerX](https://citeseerx.ist.psu.edu/document?doi=e528d10c57a92b38f854435ace8ae56cd096dd06&repid=rep1&type=pdf#page=4) | 1707–1708 |
| **Comissões ortográficas russas e autoridades da reforma** | Consolidaram mudanças que simplificaram a ortografia e retiraram letras históricas do repertório corrente. [Reference Grammar Russian (cópia de terceiros)](https://d15ormzb35khq6.cloudfront.net/Reference%20Grammar%20Russian.pdf#page=24) | 1917–1918 |
| **Ronald N. Bracewell** | Empregou `Ш` para indicar o pente de Dirac em *The Fourier Transform and Its Applications*. [Buzug, Computed Tomography (cópia de terceiros)](https://www.nzdr.ru/data/media/biblio/kolxoz/Cs/CsIp/Buzug%20T.M.%20Computed%20tomography..%20From%20photon%20statistics%20to%20modern%20cone-beam%20CT%20%28Springer%2C%202008%29%28ISBN%203540394079%29%28O%29%28526s%29_CsIp_.pdf#page=122) | 1965 |

## 3. Aplicações na escrita e na ciência

**Na leitura de documentos científicos**, o primeiro uso do cirílico é o da própria escrita. Ele registra palavras, nomes e títulos, como `физика` (*fizika*, «física») e `Фурье` (*Furʹe*, «Fourier»). Neste último nome, `ь` é o **sinal brando**. Seu papel é ortográfico e depende da combinação com as letras vizinhas. Essa distinção é importante para quem pesquisa um nome transliterado e quer reconhecê-lo na grafia original. [Languages (MDPI)](https://www.mdpi.com/2226-471x/9/4/126)

**Na análise de Fourier**, `Ш` pode representar o **pente de Dirac**. Cada impulso individual é escrito com `δ`, a letra grega delta, enquanto `Ш` nomeia a sequência periódica inteira. Nesse caso, duas tradições gráficas aparecem na mesma expressão: a letra grega identifica o impulso e a cirílica identifica sua repetição regular. [Buzug, Computed Tomography (cópia de terceiros)](https://www.nzdr.ru/data/media/biblio/kolxoz/Cs/CsIp/Buzug%20T.M.%20Computed%20tomography..%20From%20photon%20statistics%20to%20modern%20cone-beam%20CT%20%28Springer%2C%202008%29%28ISBN%203540394079%29%28O%29%28526s%29_CsIp_.pdf#page=122)

## 4. Tabela das 33 letras do russo moderno

**Pronúncia** oferece uma aproximação em português para o **nome da letra**. **Fonética** indica o valor sonoro de referência em russo. As consoantes podem mudar conforme o contexto, por exemplo por palatalização ou ensurdecimento. As vogais também variam conforme a posição do acento. Nas linhas de `ъ` e `ь`, a coluna descreve uma função ortográfica, pois esses sinais não têm som independente. [Duke University, Leaping into Russian](https://slaviccenters.duke.edu/sites/slaviccenters.duke.edu/files/site-images/LeapingIntoRussian-i.pdf#page=10)

Os exemplos de palavras ilustram a ortografia russa moderna. A referência didática da **Duke University** e o estudo de ortografia publicado em *Languages* fundamentam o repertório e as relações entre letras e sons. A data de **1965** na linha de `Ш` corresponde ao uso científico por Bracewell. [Duke University, Leaping into Russian](https://slaviccenters.duke.edu/sites/slaviccenters.duke.edu/files/site-images/LeapingIntoRussian-i.pdf#page=10)

| Símbolo | Nome russo | Pronúncia aproximada | Fonética de referência | Aplicação ou uso | Estudo, autor ou referência | Período do registro |
|---|---|---|---|---|---|---|
| `А а` | а | **á** | /a/ sob acento | `атом`, «átomo» | Duke, *Leaping into Russian* | Russo moderno |
| `Б б` | бэ | **bé** | /b/, /bʲ/ | `биология`, «biologia» | Duke | Russo moderno |
| `В в` | вэ | **vé** | /v/, /vʲ/ | `вода`, «água» | Duke | Russo moderno |
| `Г г` | гэ | **gué** | /ɡ/, /ɡʲ/ | `газ`, «gás» | Duke | Russo moderno |
| `Д д` | дэ | **dé** | /d/, /dʲ/ | `доза`, «dose» | Duke | Russo moderno |
| `Е е` | е | **iê** | /je/ em certas posições. Após consoante, geralmente /e/ sob acento e indicação de palatalização quando aplicável. | `метр`, «metro» | Duke e *Languages* | Russo moderno |
| `Ё ё` | ё | **iô** | /jo/ em certas posições. Após consoante, geralmente /o/ sob acento e indicação de palatalização quando aplicável. | `лёд`, «gelo» | Duke e *Languages* | Russo moderno |
| `Ж ж` | жэ | **jê**, aproximado | /ʐ/ | `жидкость`, «líquido» | *Languages* | Russo moderno |
| `З з` | зэ | **zé** | /z/, /zʲ/ | `звук`, «som» | Duke | Russo moderno |
| `И и` | и | **i** | /i/, com variação contextual | `ион`, «íon» | Duke | Russo moderno |
| `Й й` | и краткое | **i krát-ka-ie**, «i breve» | /j/, como o início de «iate» | `йод`, «iodo» | Duke e *Languages* | Russo moderno |
| `К к` | ка | **cá** | /k/, /kʲ/ | `клетка`, «célula» em biologia | Duke | Russo moderno |
| `Л л` | эл | **él** | /l/, /lʲ/, com realização velarizada na forma dura | `лазер`, «laser» | Duke | Russo moderno |
| `М м` | эм | **ém** | /m/, /mʲ/ | `масса`, «massa» | Duke | Russo moderno |
| `Н н` | эн | **én** | /n/, /nʲ/ | `нейрон`, «neurônio» | Duke | Russo moderno |
| `О о` | о | **ô** | /o/ sob acento, com redução em sílabas átonas | `оптика`, «óptica» | Duke | Russo moderno |
| `П п` | пэ | **pé** | /p/, /pʲ/ | `протон`, «próton» | Duke | Russo moderno |
| `Р р` | эр | **ér**, com r vibrante | /r/, /rʲ/ | `реакция`, «reação» | Duke | Russo moderno |
| `С с` | эс | **és** | /s/, /sʲ/ | `сигнал`, «sinal» | Duke | Russo moderno |
| `Т т` | тэ | **té** | /t/, /tʲ/ | `температура`, «temperatura» | Duke | Russo moderno |
| `У у` | у | **u** | /u/ | `углерод`, «carbono» | Duke | Russo moderno |
| `Ф ф` | эф | **éf** | /f/, /fʲ/ | `физика`, «física» | Duke | Russo moderno |
| `Х х` | ха | **rrá**, aproximação do som inicial | /x/, com variante palatalizada | `химия`, «química» | Duke | Russo moderno |
| `Ц ц` | цэ | **tsé** | /t͡s/ | `центр`, «centro» | *Languages* | Russo moderno |
| `Ч ч` | чэ | **tchê** | /t͡ɕ/ | `частота`, «frequência» | *Languages* | Russo moderno |
| `Ш ш` | ша | **chá**, aproximado | /ʂ/ | `шум`, «ruído». Em Fourier, `Ш` representa o pente de Dirac. | *Languages* e Bracewell | 1965 para o uso matemático |
| `Щ щ` | ща | **chá** com fricção mais longa e anterior, aproximado | /ɕː/ | `щёлочь`, «álcali» | *Languages* e *Phonology* | Russo moderno |
| `Ъ ъ` | твёрдый знак | **tviór-di znak**, «sinal duro» | Sem som próprio. Marca separação antes de certas vogais. | `объём`, «volume» | Duke e *Languages* | Russo moderno |
| `Ы ы` | ы | **i** com a língua mais recuada, aproximado | [ɨ] | `выборка`, «amostra» em estatística | Duke e *Phonology* | Russo moderno |
| `Ь ь` | мягкий знак | **miákh-ki znak**, «sinal brando» | Sem som próprio. Pode marcar palatalização, separação ou uma função morfológica. | `соль`, «sal» | Duke e *Languages* | Russo moderno |
| `Э э` | э | **é** | /e/ sob acento | `электрон`, «elétron» | Duke | Russo moderno |
| `Ю ю` | ю | **iú** | /ju/ em certas posições. Após consoante, geralmente /u/ com indicação de palatalização quando aplicável. | `спектр Юпитера`, «espectro de Júpiter» | Duke e *Languages* | Russo moderno |
| `Я я` | я | **iá** | /ja/ em certas posições. Após consoante, geralmente /a/ sob acento e indicação de palatalização quando aplicável. | `ядро`, «núcleo» | Duke e *Languages* | Russo moderno |

## 5. Leitura guiada — `Ш` e a amostragem periódica

Para um período $T>0$, podemos escrever o pente de Dirac como:

$$
\text{Ш}_T(t)=\sum_{n\in\mathbb Z}\delta(t-nT).
$$

| Parte | Como se lê | Função na expressão |
|---|---|---|
| $\text{Ш}_T(t)$ | **Pente de Dirac de período $T$** | Representa a sequência periódica inteira. |
| $\sum_{n\in\mathbb Z}$ | **Soma para todos os inteiros $n$** | Inclui $n=\ldots,-2,-1,0,1,2,\ldots$. |
| $\delta(t-nT)$ | **Delta de Dirac centrado em $nT$** | Coloca um impulso idealizado em cada instante $nT$. |
| $T$ | **Período de amostragem** | Determina o intervalo entre dois impulsos consecutivos. |

Se $T=0{,}25\,\mathrm{s}$, os impulsos ficam em instantes como $0$, $0{,}25$, $0{,}50$ e $0{,}75\,\mathrm{s}$. Isso corresponde a **quatro instantes de amostragem por segundo**. Ao multiplicar um sinal contínuo pelo pente, no modelo ideal, obtemos impulsos cujos pesos são os valores do sinal nesses instantes. A letra `Ш` nomeia toda essa estrutura, enquanto cada `δ` descreve um dos seus componentes. [Buzug, Computed Tomography (cópia de terceiros)](https://www.nzdr.ru/data/media/biblio/kolxoz/Cs/CsIp/Buzug%20T.M.%20Computed%20tomography..%20From%20photon%20statistics%20to%20modern%20cone-beam%20CT%20%28Springer%2C%202008%29%28ISBN%203540394079%29%28O%29%28526s%29_CsIp_.pdf#page=122)

## Referências

- [Bracewell, The Fourier Transform (SLAC), p. 66](https://www.slac.stanford.edu/pubs/slacpubs/3000/slac-pub-3116.pdf#page=66).
- [Unicode, Core Specification 12.1, cap. 7](https://www.unicode.org/versions/Unicode12.1.0/ch07.pdf#page=33).
- [Unicode 17.0, Core Specification, p. 397](https://www.unicode.org/versions/Unicode17.0.0/UnicodeStandard-17.0.pdf#page=397).
- [Unicode, documento WG2 N4608, p. 1](https://www.unicode.org/wg2/docs/n4608.pdf#page=1).
- [CiteSeerX, reforma tipográfica russa, p. 4](https://citeseerx.ist.psu.edu/document?doi=e528d10c57a92b38f854435ace8ae56cd096dd06&repid=rep1&type=pdf#page=4).
- [Reference Grammar Russian (cópia de terceiros), p. 24](https://d15ormzb35khq6.cloudfront.net/Reference%20Grammar%20Russian.pdf#page=24).
- [Buzug, Computed Tomography (cópia de terceiros), p. 122](https://www.nzdr.ru/data/media/biblio/kolxoz/Cs/CsIp/Buzug%20T.M.%20Computed%20tomography..%20From%20photon%20statistics%20to%20modern%20cone-beam%20CT%20%28Springer%2C%202008%29%28ISBN%203540394079%29%28O%29%28526s%29_CsIp_.pdf#page=122).
- [Languages (MDPI), ortografia russa](https://www.mdpi.com/2226-471x/9/4/126).
- [Duke University, Leaping into Russian, p. 10](https://slaviccenters.duke.edu/sites/slaviccenters.duke.edu/files/site-images/LeapingIntoRussian-i.pdf#page=10).
