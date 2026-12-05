# Artigo 5 — O alfabeto hebraico e a notação dos conjuntos infinitos

**Foco:** Separar letra, numeral e símbolo de cardinalidade na história de $\aleph$.

**Convenção:** vírgula decimal; nomes de letras em português brasileiro; AFI entre barras; $i^2=-1$.

**Série:** [Da escrita à notação científica](da-escrita-a-notacao-cientifica.md) · [Artigo anterior](aramaico.md) · [Próximo artigo](cirilico.md)

Em um texto hebraico, `א` é a primeira letra do alfabeto. Em uma data escrita com letras, pode representar o número **1**. Na teoria dos conjuntos, sua forma deu origem a `ℵ`, que aparece em $\aleph_0$, o símbolo da cardinalidade dos números naturais. **O valor 1 e a cardinalidade infinita pertencem a convenções diferentes.** A primeira emprega letras para escrever números. A segunda emprega uma letra para nomear uma família de cardinalidades. [Cataloguing Hebrew (fonte terceira)](https://historiclibrariesforum.com/wp-content/uploads/2018/02/cataloguing-hebrew.pdf#page=5)

## 1. Contexto histórico

A história da escrita hebraica inclui uma tradição antiga, geralmente chamada de **paleo-hebraica**, e a tradição **quadrática** da qual descendem as formas impressas atuais. O paleo-hebraico pertence à família das escritas semíticas ocidentais antigas. A escrita quadrática, por sua vez, desenvolveu-se a partir da escrita **aramaica imperial**, difundida na região durante e depois do exílio babilônico. Esse parentesco explica a relação entre o álefe aramaico `𐡀` do artigo anterior e o hebraico `א` deste artigo. [Core Specification](https://www.unicode.org/versions/Unicode17.0.0/UnicodeStandard-17.0.pdf#page=512)

O **Grande Rolo de Isaías**, preservado entre os Manuscritos do Mar Morto e datado aproximadamente do **século II a.C.**, oferece um testemunho da escrita hebraica da época do Segundo Templo. Ele antecede em muitos séculos os manuscritos medievais nos quais se encontra plenamente documentada a tradição de pontuação vocálica. Essa distância permite acompanhar duas histórias que se sobrepõem: a transmissão das letras e o desenvolvimento dos sinais auxiliares de leitura. [Israel Museum](https://museum.imj.org.il/pdf/dss-english.pdf#page=10)

O alfabeto tem **22 letras**, escritas da **direita para a esquerda**. Cinco assumem uma forma própria no fim da palavra: `כ/ך`, `מ/ם`, `נ/ן`, `פ/ף` e `צ/ץ`. As letras são predominantemente consonantais, embora algumas possam também indicar vogais. O ***niqqud***, sistema de pontos e traços, registra informações vocálicas e auxilia a leitura em textos como edições bíblicas, dicionários e materiais de alfabetização. [Unicode Consortium](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-10/)

## 2. Principais agentes e estudiosos

| Pessoa ou grupo | Contribuição documentada | Período |
|---|---|---|
| **Escribas judeus da Antiguidade** | Transmitiram textos em tradições gráficas antigas e quadráticas. O Grande Rolo de Isaías documenta a escrita hebraica do período do Segundo Templo. [Core Specification](https://www.unicode.org/versions/Unicode17.0.0/UnicodeStandard-17.0.pdf#page=512) | séc. II a.C. para o rolo |
| **Massoretas** | Desenvolveram e transmitiram sistemas de anotação que auxiliavam a leitura dos textos bíblicos, entre eles a tradição tiberiense de vocalização. [Unicode Consortium](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-10/) | Idade Média |
| **Georg Cantor** | Introduziu a notação com álefes para cardinalidades infinitas. Em *Beiträge zur Begründung der transfiniten Mengenlehre*, empregou $\aleph_0$ para a menor cardinalidade infinita e $\aleph_1$ para a seguinte. [MacTutor History of Mathematics](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/) | 1895 |
| **Florian Cajori** | Documentou a notação de Cantor em *A History of Mathematical Notations*, situando os álefes entre os símbolos usados para cardinalidades. [Cajori, A History of Mathematical Notations (cópia de terceiros)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cajorinot.pdf#page=526) | 1929, volume II |
| **Asher Laufer** | Descreveu sons do hebraico moderno no *Journal of the International Phonetic Association*, oferecendo uma referência para a leitura fonética das letras. [Cambridge University Press](https://www.cambridge.org/core/journals/journal-of-the-international-phonetic-association/article/hebrew/D23594A30B44604EFD3E88172BE58EB1) | 1990 |

## 3. Aplicações na escrita, na numeração e na matemática

**Na escrita**, uma letra pode conservar sua identidade e variar de forma ou de som. `מ` e `ם` são formas de *mem*, com `ם` reservado ao fim de palavra. Já `שׁ` e `שׂ` se distinguem pela posição do ponto e representam, na pronúncia moderna de referência, /ʃ/ e /s/. O primeiro caso é uma variação de forma conforme a posição. O segundo é uma distinção sonora indicada por um sinal gráfico. [Unicode Consortium](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-10/)

**Na numeração hebraica**, as letras recebem valores convencionais. De `א` a `ט`, representam as unidades de 1 a 9. De `י` a `צ`, representam as dezenas de 10 a 90. De `ק` a `ת`, representam as centenas de 100 a 400. A escrita é **aditiva**: `י״ח` representa $10+8=18$. Essa convenção aparece, entre outros usos, em datas e numeração de páginas. A **gematria** emprega os mesmos valores para calcular e interpretar o valor de palavras ou expressões. [Hebrew letter values (fonte terceira)](https://www.thehebrewcafe.com/uploads/pdf/letter_values.pdf#page=1)

**Na teoria dos conjuntos**, `ℵ` deriva de `א`, e `ℶ` deriva de `ב`, o *bet*. Os **álefes** enumeram as cardinalidades infinitas em ordem crescente. Os **bets** seguem uma construção diferente: começa-se em $\beth_0=\aleph_0$, e o próximo termo é a cardinalidade do conjunto das partes de um conjunto com a cardinalidade anterior. Assim, $\beth_1=2^{\aleph_0}$. A relação entre $\beth_1$ e $\aleph_1$ é justamente o que a **hipótese do contínuo** põe em questão. [Cajori, A History of Mathematical Notations (cópia de terceiros)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cajorinot.pdf#page=526)

## 4. Tabela das 22 letras hebraicas

**Pronúncia** indica uma leitura aproximada do **nome da letra** em português brasileiro. **Fonética** indica seus valores de referência no **hebraico israelense moderno**, que variam conforme o falante e a tradição. `∅` indica que a letra pode ficar sem realização consonantal naquele contexto. As formas finais aparecem junto da letra correspondente e mantêm seu valor na numeração comum. [Cambridge University Press](https://www.cambridge.org/core/journals/journal-of-the-international-phonetic-association/article/hebrew/D23594A30B44604EFD3E88172BE58EB1)

Para as letras cujo exemplo é a numeração, **guia de catalogação** designa a referência *Cataloguing Hebrew*, que documenta os valores e seu uso em datas e páginas. **Século XXI** data essa referência, enquanto a prática é mais antiga. Nas duas primeiras linhas, a tabela acrescenta usos documentados em teoria dos conjuntos. [Cataloguing Hebrew (fonte terceira)](https://historiclibrariesforum.com/wp-content/uploads/2018/02/cataloguing-hebrew.pdf#page=5)

| Símbolo | Nome | Pronúncia aproximada | Fonética moderna | Aplicação ou uso | Estudo, autor ou referência | Período do registro |
|---|---|---|---|---|---|---|
| `א` | Álefe (*alef*) | **á**-lef | /ʔ/ ou ∅ | **1** na numeração. Sua forma deu origem a `ℵ`. | Guia de catalogação e Cantor, *Beiträge*. [Cataloguing Hebrew (fonte terceira)](https://historiclibrariesforum.com/wp-content/uploads/2018/02/cataloguing-hebrew.pdf#page=5) | 1895 para $\aleph_0$ |
| `ב` | Bet | **bét** | /b/ em `בּ`, /v/ em `ב` | **2** na numeração. Sua forma deu origem a `ℶ`. | Guia de catalogação e *MathWorld*, «Beth Number». [MathWorld, Beth Number](https://mathworld.wolfram.com/BethNumber.html) · [Cataloguing Hebrew (fonte terceira)](https://historiclibrariesforum.com/wp-content/uploads/2018/02/cataloguing-hebrew.pdf#page=5) | séc. XXI para as referências |
| `ג` | Guímel | **guí**-mel | /ɡ/ | **3** na numeração | Guia de catalogação | séc. XXI |
| `ד` | Dálet | **dá**-let | /d/ | **4** na numeração | Guia de catalogação | séc. XXI |
| `ה` | He | **hê**, com sopro inicial | /h/ ou ∅ conforme a posição e o falante | **5** na numeração. Em fim de palavra, pode indicar vogal. | Guia de catalogação e descrição ortográfica | séc. XXI |
| `ו` | Vav | **váv** | /v/ como consoante | **6** na numeração. Pode integrar grafias de /o/ e /u/. | Guia de catalogação e descrição ortográfica | séc. XXI |
| `ז` | Záin (*zayin*) | **zá**-in | /z/ | **7** na numeração | Guia de catalogação | séc. XXI |
| `ח` | Het | **rét**, com r forte aproximado | /χ/ em muitas pronúncias e /ħ/ em outras tradições | **8** na numeração | Guia de catalogação e descrição fonética de Laufer | 1990 para a referência fonética |
| `ט` | Tet | **tét** | /t/ | **9** na numeração | Guia de catalogação | séc. XXI |
| `י` | Yod | **iód** | /j/ como consoante | **10** na numeração. Pode indicar /i/ em determinadas grafias. | Guia de catalogação e descrição ortográfica | séc. XXI |
| `כ ך` | Kaf | **cáf** | /k/ em `כּ`, /χ/ em `כ` e `ך` | **20** na numeração. `ך` é a forma final. | Guia de catalogação e Unicode | séc. XXI |
| `ל` | Lámed | **lá**-med | /l/ | **30** na numeração | Guia de catalogação | séc. XXI |
| `מ ם` | Mem | **mém** | /m/ | **40** na numeração. `ם` é a forma final. | Guia de catalogação e Unicode | séc. XXI |
| `נ ן` | Nun | **nun** | /n/ | **50** na numeração. `ן` é a forma final. | Guia de catalogação e Unicode | séc. XXI |
| `ס` | Sámec (*samekh*) | **sá**-mec | /s/ | **60** na numeração | Guia de catalogação | séc. XXI |
| `ע` | Áin (*ayin*) | **á**-in | /ʕ/ em algumas tradições. Pode ocorrer como /ʔ/ ou ∅. | **70** na numeração | Guia de catalogação e descrição fonética de Laufer | 1990 para a referência fonética |
| `פ ף` | Pe | **pê** | /p/ em `פּ`, /f/ em `פ` e usualmente em `ף` | **80** na numeração. `ף` é a forma final. | Guia de catalogação e Unicode | séc. XXI |
| `צ ץ` | Tsádi (*tsadi*) | **tsá**-di | /ts/ | **90** na numeração. `ץ` é a forma final. | Guia de catalogação e Unicode | séc. XXI |
| `ק` | Qof | **cóf** | /k/ na pronúncia moderna de referência | **100** na numeração | Guia de catalogação | séc. XXI |
| `ר` | Resh | **résh**, com final /ʃ/ | Frequentemente [ʁ], com variantes | **200** na numeração | Guia de catalogação e descrição fonética de Laufer | 1990 para a referência fonética |
| `ש` | Shin ou sin | **chin** ou **sin** | /ʃ/ em `שׁ`, /s/ em `שׂ` | **300** na numeração. O ponto distingue as duas leituras. | Guia de catalogação e Unicode | séc. XXI |
| `ת` | Tav | **táv** | /t/ na pronúncia moderna de referência | **400** na numeração | Guia de catalogação | séc. XXI |

## 5. Leitura guiada — por que $\aleph_0$ é o tamanho dos naturais?

Se adotarmos $\mathbb N=\{0,1,2,3,\ldots\}$, os pares não negativos formam o conjunto $P=\{0,2,4,6,\ldots\}$. A função $f(n)=2n$ associa cada natural a exatamente um par. A operação inversa, dividir por dois, recupera um único natural para cada elemento de $P$. Como existe uma **correspondência um a um** entre os dois conjuntos, eles têm a mesma cardinalidade:

$$
|\mathbb N|=|P|=\aleph_0.
$$

| Parte | Como se lê | Função |
|---|---|---|
| `ℵ` | **Álefe** | Identifica a família dos álefes. Sua forma vem da letra hebraica `א`. |
| `₀` | **Zero**, em subscrito | Indica a posição inicial na sequência de cardinalidades infinitas. |
| $\aleph_0$ | **Álefe zero** | Designa a cardinalidade de um conjunto infinito que pode ser posto em correspondência um a um com os naturais. |

O exemplo mostra o que Cantor pôde expressar com essa notação: **um conjunto infinito pode ter a mesma cardinalidade que uma parte própria dele**. Os pares excluem todos os ímpares e, ainda assim, podem ser emparelhados com todos os naturais. É essa correspondência que justifica escrever $\aleph_0$ para ambos. [Cajori, A History of Mathematical Notations (cópia de terceiros)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cajorinot.pdf#page=526)

## Referências

- [Cataloguing Hebrew, p. 5](https://historiclibrariesforum.com/wp-content/uploads/2018/02/cataloguing-hebrew.pdf#page=5).
- [Unicode 17.0, Core Specification, p. 512](https://www.unicode.org/versions/Unicode17.0.0/UnicodeStandard-17.0.pdf#page=512).
- [Israel Museum, Manuscritos do Mar Morto, p. 10](https://museum.imj.org.il/pdf/dss-english.pdf#page=10).
- [Unicode, Core Specification 16.0, cap. 10](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-10/).
- [MacTutor, história da notação de conjuntos](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/).
- [Cajori, A History of Mathematical Notations (cópia), p. 526](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cajorinot.pdf#page=526).
- [Laufer, hebraico (JIPA)](https://www.cambridge.org/core/journals/journal-of-the-international-phonetic-association/article/hebrew/D23594A30B44604EFD3E88172BE58EB1).
- [Hebrew letter values, p. 1](https://www.thehebrewcafe.com/uploads/pdf/letter_values.pdf#page=1).
- [MathWorld, Beth Number](https://mathworld.wolfram.com/BethNumber.html).
