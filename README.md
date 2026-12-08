<h1 align="center">🎬 Consultas Relacionais no SQL Server</h1>

<p align="center">
  <b>Desafio de Projeto DIO · Trilha .NET — Banco de Dados</b><br>
  12 consultas SQL sobre um banco de filmes, validadas automaticamente contra o gabarito oficial,
  explicadas passo a passo para quem nunca escreveu uma linha de SQL.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white" alt="SQL Server">
  <img src="https://img.shields.io/badge/T--SQL-0078D4?style=for-the-badge&logo=databricks&logoColor=white" alt="T-SQL">
  <img src="https://img.shields.io/badge/DIO-Desafio%20de%20Projeto-E4105D?style=for-the-badge" alt="DIO">
  <img src="https://img.shields.io/badge/Valida%C3%A7%C3%A3o-12%2F12%20✔-2EA043?style=for-the-badge" alt="12/12 validadas">
</p>

---

## 📑 Sumário

1. [O desafio em 30 segundos](#-o-desafio-em-30-segundos)
2. [Resultado da validação](#-resultado-da-validação)
3. [Antes de começar: glossário](#-antes-de-começar-glossário)
4. [Entendendo o banco de dados](#-entendendo-o-banco-de-dados)
5. [A escada de dificuldade](#-a-escada-de-dificuldade)
6. [As 12 consultas, explicadas](#-as-12-consultas-explicadas)
7. [Pontos de atenção (armadilhas do enunciado)](#-pontos-de-atenção-armadilhas-do-enunciado)
8. [Bônus: indo além do desafio](#-bônus-indo-além-do-desafio)
9. [Pratique: 3 mini exercícios](#-pratique-3-mini-exercícios)
10. [Como executar (passo a passo)](#-como-executar-passo-a-passo)
11. [Estrutura do repositório](#-estrutura-do-repositório)
12. [O que eu aprendi](#-o-que-eu-aprendi)
13. [Autor](#-autor)

---

## 🎯 O desafio em 30 segundos

Imagine que você cuida do banco de dados de um **site de filmes**. Lá estão guardados os filmes, os atores, os gêneros (ação, drama, mistério…) e quem atuou em qual filme.

O desafio pede **12 perguntas** a esse banco, escritas em **SQL**, a linguagem usada para conversar com bancos de dados. Cada pergunta precisa devolver exatamente o resultado mostrado nas imagens oficiais do desafio.

> **Contexto:** o banco já vem pronto no arquivo [`scripts/Script Filmes.sql`](scripts/Script%20Filmes.sql), fornecido pela DIO no repositório oficial [`digitalinnovationone/trilha-net-banco-de-dados-desafio`](https://github.com/digitalinnovationone/trilha-net-banco-de-dados-desafio). Este repositório é um fork dele com a solução completa.

---

## ✅ Resultado da validação

Para não depender de "acho que está certo", criei um **validador automático** ([`validacao/validar.py`](validacao/validar.py)). Ele:

1. recria o banco a partir do script oficial (**103 INSERTs** → 28 filmes, 22 atores, 13 gêneros, 21 participações em elenco, 19 classificações de gênero);
2. roda cada consulta de [`consultas/consultas.sql`](consultas/consultas.sql);
3. compara o resultado, linha por linha, com os valores das imagens oficiais.

| # | Consulta | Bate com o gabarito oficial? |
|:-:|---|:-:|
| 1 | Nome e ano dos filmes | ✅ |
| 2 | Nome e ano, ordenados pelo ano | ✅ |
| 3 | O filme *De Volta para o Futuro* | ✅ |
| 4 | Filmes de 1997 | ✅ |
| 5 | Filmes após 2000 | ✅ |
| 6 | Duração entre 100 e 150 (exclusivo) | ✅ |
| 7 | Quantidade de filmes por ano | ✅ ¹ |
| 8 | Atores (masculino) | ✅ |
| 9 | Atrizes, ordenadas pelo nome | ✅ |
| 10 | Filme + gênero | ✅ |
| 11 | Filmes de *Mistério* | ✅ |
| 12 | Filme + ator + papel | ✅ |

**12/12 idênticas ao gabarito.** O relatório completo está em [`validacao/RELATORIO.md`](validacao/RELATORIO.md) e a saída de todas as consultas em [`resultados/RESULTADOS.md`](resultados/RESULTADOS.md).

¹ *Mesmas contagens e mesma ordem decrescente; anos com a mesma quantidade (empate) podem aparecer em outra posição. Veja os [pontos de atenção](#-pontos-de-atenção-armadilhas-do-enunciado).*

> 🔎 **Transparência:** a validação automática usa SQLite (um banco leve) carregado com as mesmas tabelas e os mesmos dados do script oficial, porque as consultas usam apenas SQL padrão. A execução oficial é no SQL Server, conforme o passo a passo [mais abaixo](#-como-executar-passo-a-passo).

---

## 📖 Antes de começar: glossário

| Termo | Em palavras simples | Analogia |
|---|---|---|
| **Banco de dados** | Lugar organizado onde as informações ficam guardadas. | Um arquivo de escritório com várias pastas. |
| **Tabela** | Um conjunto de dados sobre um mesmo assunto. | Uma planilha do Excel (ex.: a planilha "Filmes"). |
| **Coluna** | Um tipo de informação dentro da tabela. | O cabeçalho da planilha: *Nome*, *Ano*, *Duracao*. |
| **Linha (registro)** | Um item completo da tabela. | Uma linha da planilha: *Titanic, 1997, 194*. |
| **Chave primária (PK)** | Número que identifica cada linha de forma única. | O CPF de cada filme: nunca se repete. |
| **Chave estrangeira (FK)** | Coluna que aponta para a chave primária de outra tabela. | Uma etiqueta "ver pasta nº 15". |
| **SELECT** | Escolhe **quais colunas** quero ver. | "Me mostre o nome e o ano…" |
| **FROM** | Diz **de qual tabela** vêm os dados. | "…da planilha Filmes." |
| **WHERE** | **Filtra** as linhas por uma condição. | O filtro do Excel. |
| **ORDER BY** | **Ordena** o resultado (`ASC` crescente, `DESC` decrescente). | Classificar de A→Z ou Z→A. |
| **GROUP BY** | **Agrupa** linhas iguais para fazer contas. | Separar fichas em montinhos por ano. |
| **COUNT** | **Conta** quantas linhas existem (em cada grupo). | Contar quantas fichas tem em cada montinho. |
| **JOIN** | **Junta** duas tabelas por uma coluna em comum. | Cruzar duas planilhas pelo código, como um PROCV. |
| **Relação N:N** | "Muitos para muitos": um filme tem vários atores, e um ator faz vários filmes. | Alunos × disciplinas. |

---

## 🧩 Entendendo o banco de dados

O banco **Filmes** tem 5 tabelas:

```mermaid
erDiagram
    Filmes ||--o{ ElencoFilme  : "tem no elenco"
    Atores ||--o{ ElencoFilme  : "atua em"
    Filmes ||--o{ FilmesGenero : "é classificado em"
    Generos ||--o{ FilmesGenero : "classifica"

    Filmes {
        int Id PK
        varchar Nome
        int Ano
        int Duracao "minutos"
    }
    Atores {
        int Id PK
        varchar PrimeiroNome
        varchar UltimoNome
        varchar Genero "M ou F"
    }
    Generos {
        int Id PK
        varchar Genero "Ação, Drama..."
    }
    ElencoFilme {
        int Id PK
        int IdAtor FK
        int IdFilme FK
        varchar Papel
    }
    FilmesGenero {
        int Id PK
        int IdGenero FK
        int IdFilme FK
    }
```

<details>
<summary>📷 Ver o diagrama original do SQL Server</summary>

![Diagrama do banco](imagens/diagrama.png)

</details>

### Por que existem as tabelas "de ligação"?

Um filme tem **vários** atores, e um ator pode estar em **vários** filmes. Se colocássemos uma coluna "Ator" dentro de Filmes, ela só caberia um nome. A solução é uma **terceira tabela que guarda os pares**: `ElencoFilme` diz "o ator 13 atuou no filme 14 como Lester Burnham". O mesmo vale para `FilmesGenero`, que liga filmes a gêneros.

> ⚠️ **Cuidado com o nome repetido:** a coluna `Genero` aparece em duas tabelas com sentidos diferentes. Em **Atores** é o sexo (`M`/`F`). Em **Generos** é o gênero do filme (Ação, Drama…).

---

## 🪜 A escada de dificuldade

```mermaid
flowchart LR
    A["Degrau 1<br/>Consultas simples<br/>SELECT · FROM · WHERE<br/>(1 a 5)"] --> B["Degrau 2<br/>Filtros e ordenação<br/>AND · ORDER BY<br/>(6, 8 e 9)"]
    B --> C["Degrau 3<br/>Agrupamento<br/>GROUP BY · COUNT<br/>(7)"]
    C --> D["Degrau 4<br/>Juntar tabelas<br/>INNER JOIN<br/>(10 a 12)"]
```

Cada degrau usa tudo o que veio antes. Se travar em um, volte ao anterior.

---

## 🧠 As 12 consultas, explicadas

Todas as consultas estão em [`consultas/consultas.sql`](consultas/consultas.sql). Cada uma segue o mesmo roteiro:

> **🗣️ A pergunta** · **🔧 O SQL, linha por linha** · **💡 Analogia** · **📊 Resultado** · **⚠️ Erro comum**

### Degrau 1 — Consultas simples

#### 1️⃣ Buscar o nome e o ano dos filmes

🗣️ *"Quero ver o nome e o ano de todos os filmes."*

```sql
SELECT
    Nome,
    Ano
FROM Filmes;
```

| Linha | O que faz |
|---|---|
| `SELECT Nome, Ano` | Escolhe só as colunas Nome e Ano. |
| `FROM Filmes` | Pega os dados da tabela Filmes. |
| `;` | Marca o fim da instrução. |

💡 **Analogia:** abrir a planilha de filmes e esconder todas as colunas, menos Nome e Ano.

📊 **Resultado:** 28 filmes. [Ver todos](resultados/RESULTADOS.md#q01--1---buscar-o-nome-e-ano-dos-filmes) · [Gabarito oficial](imagens/esperado-01.png)

⚠️ **Erro comum:** usar `SELECT *` (todas as colunas). Funciona, mas traz mais do que foi pedido.

---

#### 2️⃣ Buscar o nome e o ano, ordenados pelo ano

🗣️ *"Agora quero a lista em ordem cronológica, do mais antigo ao mais novo."*

```sql
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
ORDER BY Ano ASC;
```

| Linha | O que faz |
|---|---|
| `SELECT Nome, Ano, Duracao` | Colunas escolhidas (o gabarito oficial também mostra a Duração). |
| `FROM Filmes` | Tabela de origem. |
| `ORDER BY Ano ASC` | Ordena pelo ano, do menor para o maior (`ASC` = crescente). |

💡 **Analogia:** organizar DVDs na prateleira pelo ano de lançamento.

📊 **Resultado (primeiras linhas):**

| Nome | Ano | Duracao |
|---|---|---|
| Os Sete Samurais | 1954 | 207 |
| Um Corpo que Cai | 1958 | 128 |
| Os Inocentes | 1961 | 100 |
| … | … | … |
| Avatar | 2009 | 162 |

[Ver as 28 linhas](resultados/RESULTADOS.md) · [Gabarito oficial](imagens/esperado-02.png)

⚠️ **Erro comum:** achar que o banco já devolve tudo ordenado. **Sem `ORDER BY`, a ordem não é garantida.**

---

#### 3️⃣ Buscar o filme *De Volta para o Futuro*

🗣️ *"Quero só o filme De Volta para o Futuro, com nome, ano e duração."*

```sql
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Nome = 'De Volta para o Futuro';
```

| Linha | O que faz |
|---|---|
| `WHERE Nome = '...'` | Mantém só as linhas em que o Nome é exatamente esse texto. |

💡 **Analogia:** usar o filtro do Excel para mostrar um único título.

📊 **Resultado:**

| Nome | Ano | Duracao |
|---|---|---|
| De Volta para o Futuro | 1985 | 116 |

[Gabarito oficial](imagens/esperado-03.png)

⚠️ **Erro comum:** procurar *"Back to the Future"*. No banco o nome está **em português**. Outro erro: esquecer as **aspas simples** em volta do texto.

---

#### 4️⃣ Buscar os filmes lançados em 1997

🗣️ *"Quais filmes saíram em 1997?"*

```sql
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Ano = 1997;
```

| Linha | O que faz |
|---|---|
| `WHERE Ano = 1997` | Filtra pelo ano. Número vai **sem aspas**. |

💡 **Analogia:** separar da pilha só os ingressos de 1997.

📊 **Resultado:**

| Nome | Ano | Duracao |
|---|---|---|
| Boogie Nights - Prazer Sem Limites | 1997 | 155 |
| Princesa Mononoke | 1997 | 134 |
| Titanic | 1997 | 194 |
| Gênio Indomável | 1997 | 126 |

[Gabarito oficial](imagens/esperado-04.png)

⚠️ **Erro comum:** escrever `'1997'` com aspas. Às vezes funciona porque o banco converte, mas texto e número são tipos diferentes. Use número sem aspas.

---

#### 5️⃣ Buscar os filmes lançados **após** o ano 2000

🗣️ *"Quais filmes são do ano 2001 em diante?"*

```sql
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Ano > 2000;
```

| Linha | O que faz |
|---|---|
| `WHERE Ano > 2000` | "Maior que 2000": 2000 fica de fora, entra de 2001 em diante. |

💡 **Analogia:** "após o ano 2000" é como "depois da meia-noite": a meia-noite em si não conta.

📊 **Resultado:**

| Nome | Ano | Duracao |
|---|---|---|
| O Grande Truque | 2006 | 130 |
| Donnie Darko | 2001 | 113 |
| Quem Quer Ser um Milionário? | 2008 | 120 |
| Uma Vida sem Limites | 2004 | 118 |
| Avatar | 2009 | 162 |
| A Viagem de Chihiro | 2001 | 125 |

[Gabarito oficial](imagens/esperado-05.png)

⚠️ **Erro comum:** usar `>=` (maior **ou igual**). Isso incluiria 2000, que o enunciado exclui.

---

### Degrau 2 — Filtros e ordenação

#### 6️⃣ Duração maior que 100 e menor que 150, ordenada pela duração

🗣️ *"Quero filmes com mais de 100 e menos de 150 minutos, do mais curto ao mais longo."*

```sql
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Duracao > 100
  AND Duracao < 150
ORDER BY Duracao ASC;
```

| Linha | O que faz |
|---|---|
| `WHERE Duracao > 100` | Primeira condição: mais de 100 minutos. |
| `AND Duracao < 150` | Segunda condição: menos de 150. `AND` exige **as duas** ao mesmo tempo. |
| `ORDER BY Duracao ASC` | Do mais curto para o mais longo. |

💡 **Analogia:** uma faixa de altura num brinquedo do parque: "mais de 1,00 m **e** menos de 1,50 m".

📊 **Resultado:** 16 filmes, de *Os Suspeitos* (106) a *Um Sonho de Liberdade* (142). [Ver todos](resultados/RESULTADOS.md) · [Gabarito oficial](imagens/esperado-06.png)

⚠️ **Erro comum:** usar `BETWEEN 100 AND 150`. O `BETWEEN` **inclui** os limites. Prova real: *Os Inocentes* tem **exatamente 100 minutos**. Com `BETWEEN` ele entraria; com `>` ele fica de fora, como no gabarito.

---

#### 8️⃣ Buscar os atores do gênero masculino

🗣️ *"Quero a lista dos atores homens."*

```sql
SELECT
    Id,
    PrimeiroNome,
    UltimoNome,
    Genero
FROM Atores
WHERE Genero = 'M';
```

| Linha | O que faz |
|---|---|
| `SELECT Id, PrimeiroNome, UltimoNome, Genero` | O enunciado pede PrimeiroNome e UltimoNome; o gabarito oficial mostra também Id e Genero. |
| `WHERE Genero = 'M'` | Filtra quem está marcado como `M`. |

💡 **Analogia:** numa lista de chamada, separar a fila dos meninos.

📊 **Resultado:** 16 atores. [Ver todos](resultados/RESULTADOS.md) · [Gabarito oficial](imagens/esperado-08.png)

⚠️ **Erro comum:** confundir com a tabela **Generos** (gênero de filme). Aqui o filtro é na coluna `Genero` **da tabela Atores**.

---

#### 9️⃣ Buscar as atrizes, ordenadas pelo primeiro nome

🗣️ *"Quero a lista das atrizes em ordem alfabética."*

```sql
SELECT
    Id,
    PrimeiroNome,
    UltimoNome,
    Genero
FROM Atores
WHERE Genero = 'F'
ORDER BY PrimeiroNome;
```

| Linha | O que faz |
|---|---|
| `WHERE Genero = 'F'` | Só as atrizes. |
| `ORDER BY PrimeiroNome` | Ordem alfabética. Sem `ASC` nem `DESC`, o padrão é **crescente**. |

💡 **Analogia:** organizar uma agenda de contatos de A a Z.

📊 **Resultado:**

| Id | PrimeiroNome | UltimoNome | Genero |
|---|---|---|---|
| 23 | Ali | Astin | F |
| 11 | Claire | Danes | F |
| 2 | Deborah | Kerr | F |
| 14 | Kate | Winslet | F |
| 19 | Maggie | Gyllenhaal | F |
| 21 | Sigourney | Weaver | F |

[Gabarito oficial](imagens/esperado-09.png)

⚠️ **Erro comum:** colocar o `ORDER BY` antes do `WHERE`. A ordem das cláusulas é fixa: `SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY`.

---

### Degrau 3 — Agrupamento

#### 7️⃣ Quantidade de filmes por ano

🗣️ *"Em cada ano, quantos filmes foram lançados? Mostre primeiro os anos com mais filmes."*

```sql
SELECT
    Ano,
    COUNT(*) AS Quantidade
FROM Filmes
GROUP BY Ano
ORDER BY Quantidade DESC;
```

| Linha | O que faz |
|---|---|
| `SELECT Ano, COUNT(*) AS Quantidade` | Mostra o ano e a contagem; `AS` dá o nome *Quantidade* à coluna calculada. |
| `GROUP BY Ano` | Junta todos os filmes do mesmo ano num só grupo. |
| `ORDER BY Quantidade DESC` | Do ano com mais filmes para o com menos (`DESC` = decrescente). |

💡 **Analogia:** espalhar fichas de filmes na mesa, fazer um montinho por ano e contar cada montinho.

```
1997 ████ 4
1995 ██   2
1999 ██   2
2001 ██   2
(demais anos) █ 1 cada
```

📊 **Resultado:** 22 anos diferentes. [Ver todos](resultados/RESULTADOS.md) · [Gabarito oficial](imagens/esperado-07.png)

⚠️ **Erro comum:** colocar no `SELECT` uma coluna que não está no `GROUP BY` (ex.: `Nome`). O SQL Server dá erro, porque cada montinho tem vários nomes e ele não sabe qual mostrar.

---

### Degrau 4 — Juntando tabelas (JOIN)

#### 🔟 Buscar o nome do filme e o gênero

🗣️ *"Para cada filme, qual é o gênero dele?"*

O nome do filme está em **Filmes** e o nome do gênero em **Generos**. Quem liga os dois é **FilmesGenero**. Por isso precisamos de **dois JOINs**:

```mermaid
flowchart LR
    F["Filmes<br/>Id · Nome"] -- "f.Id = fg.IdFilme" --> FG["FilmesGenero<br/>IdFilme · IdGenero"]
    FG -- "fg.IdGenero = g.Id" --> G["Generos<br/>Id · Genero"]
```

```sql
SELECT
    f.Nome,
    g.Genero
FROM Filmes AS f
INNER JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id
INNER JOIN Generos      AS g  ON g.Id       = fg.IdGenero;
```

| Linha | O que faz |
|---|---|
| `FROM Filmes AS f` | Começa pela tabela Filmes e dá a ela o apelido (alias) `f`. |
| `INNER JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id` | Encontra, para cada filme, a linha de ligação com o mesmo Id. |
| `INNER JOIN Generos AS g ON g.Id = fg.IdGenero` | Com o IdGenero em mãos, busca o nome do gênero. |
| `SELECT f.Nome, g.Genero` | Mostra o nome do filme (de `f`) e o gênero (de `g`). |

💡 **Analogia:** um PROCV em duas etapas. A planilha do meio funciona como uma "tabela de tradução" de códigos.

📊 **Resultado:** 19 pares filme–gênero. [Ver todos](resultados/RESULTADOS.md) · [Gabarito oficial](imagens/esperado-10.png)

⚠️ **Erro comum:** tentar ligar `Filmes` direto em `Generos`. Eles **não têm coluna em comum**; o caminho obrigatório passa por `FilmesGenero`. Outro erro: esquecer o `ON`, o que gera combinações sem sentido.

> 💬 **Curiosidade:** o banco tem 28 filmes, mas o resultado tem 19 linhas. O `INNER JOIN` só mostra filmes que **têm** gênero cadastrado. Os 9 que faltam aparecem no [Bônus 2](#bônus-2--auditoria-filmes-sem-gênero-left-join).

---

#### 1️⃣1️⃣ Buscar os filmes do gênero "Mistério"

🗣️ *"Quais filmes são de mistério?"*

```sql
SELECT
    f.Nome,
    g.Genero
FROM Filmes AS f
INNER JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id
INNER JOIN Generos      AS g  ON g.Id       = fg.IdGenero
WHERE g.Genero = 'Mistério';
```

| Linha | O que faz |
|---|---|
| Os dois `JOIN` | Iguais aos da consulta 10. |
| `WHERE g.Genero = 'Mistério'` | Depois de juntar, filtra só o gênero Mistério. |

💡 **Analogia:** a consulta 10 monta a lista completa; o `WHERE` é a lupa que mostra só uma parte.

📊 **Resultado:**

| Nome | Genero |
|---|---|
| De Olhos Bem Fechados | Mistério |
| A Viagem de Chihiro | Mistério |
| Um Corpo que Cai | Mistério |

[Gabarito oficial](imagens/esperado-11.png)

⚠️ **Erro comum:** escrever `'Misterio'` **sem acento**. O texto precisa ser idêntico ao que está no banco.

---

#### 1️⃣2️⃣ Buscar o nome do filme, os atores e o papel de cada um

🗣️ *"Quem atuou em cada filme e qual personagem fez?"*

```mermaid
flowchart LR
    F["Filmes<br/>Id · Nome"] -- "f.Id = e.IdFilme" --> E["ElencoFilme<br/>IdFilme · IdAtor · Papel"]
    E -- "e.IdAtor = a.Id" --> A["Atores<br/>Id · PrimeiroNome · UltimoNome"]
```

```sql
SELECT
    f.Nome,
    a.PrimeiroNome,
    a.UltimoNome,
    e.Papel
FROM Filmes AS f
INNER JOIN ElencoFilme AS e ON e.IdFilme = f.Id
INNER JOIN Atores      AS a ON a.Id      = e.IdAtor;
```

| Linha | O que faz |
|---|---|
| `INNER JOIN ElencoFilme AS e ON e.IdFilme = f.Id` | Liga cada filme às suas linhas de elenco. |
| `INNER JOIN Atores AS a ON a.Id = e.IdAtor` | Busca o nome do ator de cada linha de elenco. |
| `e.Papel` | O papel fica na tabela de ligação, porque depende **do par** ator + filme. |

💡 **Analogia:** o crachá de um evento: o evento (filme), a pessoa (ator) e a função dela ali (papel).

📊 **Resultado (primeiras linhas):**

| Nome | PrimeiroNome | UltimoNome | Papel |
|---|---|---|---|
| Um Corpo que Cai | James | Stewart | John Scottie Ferguson |
| Os Inocentes | Deborah | Kerr | Miss Giddens |
| Lawrence da Arábia | Peter | OToole | T.E. Lawrence |
| Blade Runner | Harrison | Ford | Rick Deckard |
| … | … | … | … |

[Ver as 21 linhas](resultados/RESULTADOS.md) · [Gabarito oficial](imagens/esperado-12.png)

⚠️ **Erro comum:** procurar a coluna `Papel` na tabela Atores. O mesmo ator pode ter papéis diferentes em filmes diferentes (Kevin Spacey tem dois), por isso o papel mora na **ligação**.

---

## 🚧 Pontos de atenção (armadilhas do enunciado)

| # | O que o enunciado diz | O que o gabarito oficial mostra | Decisão tomada |
|:-:|---|---|---|
| 2 | "nome e ano" | Nome, Ano **e Duracao** | Incluí a Duracao para bater 100% com o gabarito. |
| 6 | "maior que 100 e menor que 150" | *Os Inocentes* (100 min) **não** aparece | Usei `>` e `<`. Com `BETWEEN`, ele entraria indevidamente. |
| 7 | "ordenando pela **duração**" | Ordenado pela **quantidade** (1997 = 4 em primeiro) | O enunciado tem um erro de digitação; segui o gabarito: `ORDER BY Quantidade DESC`. |
| 7 | — | Anos empatados (ex.: vários com 1) em certa ordem | O SQL não garante a ordem entre empates; as contagens são idênticas. |
| 8 e 9 | "retornando PrimeiroNome, UltimoNome" | Mostra também **Id** e **Genero** | Incluí as quatro colunas, como no gabarito. As pedidas estão todas lá. |
| 10 a 12 | Não pedem ordenação | Ordem segue a tabela de ligação | Sem `ORDER BY`, como no enunciado. A ordem bateu com o gabarito na validação. |

---

## 🚀 Bônus: indo além do desafio

Consultas extras em [`consultas/bonus.sql`](consultas/bonus.sql), **todas validadas** pelo mesmo script.

### Bônus 1 — Atores em mais de um filme (`HAVING`)

🗣️ *"Algum ator aparece em mais de um filme?"*

```sql
SELECT
    a.PrimeiroNome,
    a.UltimoNome,
    COUNT(*) AS QtdFilmes
FROM Atores AS a
INNER JOIN ElencoFilme AS e ON e.IdAtor = a.Id
GROUP BY a.Id, a.PrimeiroNome, a.UltimoNome
HAVING COUNT(*) > 1
ORDER BY QtdFilmes DESC;
```

**O que é novo:** `HAVING` filtra **depois** de agrupar. O `WHERE` filtra linhas antes; o `HAVING` filtra os montinhos depois de contados.

💡 **Analogia:** primeiro você conta as fichas de cada ator; depois guarda só os montinhos com mais de uma ficha.

📊 **Resultado:** só **Kevin Spacey**, com 2 filmes (*Beleza Americana* e *Uma Vida sem Limites*).

⚠️ **Erro comum:** escrever `WHERE COUNT(*) > 1`. Dá erro: o `WHERE` roda antes da contagem existir.

### Bônus 2 — Auditoria: filmes sem gênero (`LEFT JOIN`)

🗣️ *"Quais filmes estão sem gênero cadastrado?"*

```sql
SELECT
    f.Nome,
    f.Ano
FROM Filmes AS f
LEFT JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id
WHERE fg.Id IS NULL
ORDER BY f.Nome;
```

**O que é novo:** o `LEFT JOIN` mantém **todos** os filmes, mesmo os sem par. Quem não tem par recebe `NULL` (vazio), e o `WHERE ... IS NULL` pega exatamente esses.

💡 **Analogia:** fazer a chamada com a lista completa da turma e marcar quem não entregou o trabalho.

📊 **Resultado:** **9 dos 28 filmes (32%) não têm gênero**: Amadeus, Avatar, Boogie Nights, Chinatown, Coração Valente, Donnie Darko, Gênio Indomável, O Grande Truque e Titanic.

⚠️ **Erro comum:** escrever `= NULL`. Em SQL, `NULL` só se compara com `IS NULL` / `IS NOT NULL`.

### Bônus 3 — Duração média por gênero (`AVG`)

🗣️ *"Qual gênero tem os filmes mais longos, em média?"*

```sql
SELECT
    g.Genero,
    COUNT(*) AS QtdFilmes,
    CAST(ROUND(AVG(f.Duracao * 1.0), 1) AS DECIMAL(5,1)) AS DuracaoMedia
FROM Generos AS g
INNER JOIN FilmesGenero AS fg ON fg.IdGenero = g.Id
INNER JOIN Filmes       AS f  ON f.Id        = fg.IdFilme
GROUP BY g.Genero
ORDER BY DuracaoMedia DESC;
```

**O que é novo:** `AVG` calcula a média. O `* 1.0` evita a **divisão inteira** do SQL Server: a média de números inteiros sairia 137 em vez de 137,3.

📊 **Resultado (topo):** Guerra 183,0 · Aventura 162,5 · Mistério 137,3 · Ação 137,0 · Drama 134,3.

⚠️ **Leitura crítica:** vários gêneros têm **1 filme só**, então "média" ali é o próprio filme. Média com amostra pequena não permite conclusões gerais.

### 🔍 Diagnóstico de qualidade dos dados (achados da exploração)

| Achado | Evidência |
|---|---|
| 9 de 28 filmes sem gênero | Bônus 2 |
| Nenhum filme tem mais de um gênero | Consulta B04 em `bonus.sql` retorna **vazio** |
| 2 atores sem nenhum filme | Ali Astin e David Aston (LEFT JOIN Atores → ElencoFilme) |
| O gênero "Biografia" existe, mas não é usado | LEFT JOIN Generos → FilmesGenero |

> **Por que isso importa:** um `INNER JOIN` esconde silenciosamente esses casos. Em análise de dados real, conferir o que **ficou de fora** é tão importante quanto o que apareceu.

---

## 📝 Pratique: 3 mini exercícios

Tente sozinho antes de abrir a resposta. Gabarito validado em [`consultas/bonus.sql`](consultas/bonus.sql).

**Exercício 1 (fácil):** quais filmes têm **mais de 3 horas** (180 minutos)? Mostre do mais longo para o mais curto.

<details>
<summary>Ver resposta</summary>

```sql
SELECT Nome, Duracao
FROM Filmes
WHERE Duracao > 180
ORDER BY Duracao DESC;
```

Resultado: Lawrence da Arábia (216), Os Sete Samurais (207), Titanic (194), O Franco Atirador (183).
</details>

**Exercício 2 (médio):** quantos **atores** (M) e quantas **atrizes** (F) existem no banco?

<details>
<summary>Ver resposta</summary>

```sql
SELECT Genero, COUNT(*) AS Quantidade
FROM Atores
GROUP BY Genero;
```

Resultado: F = 6, M = 16.
</details>

**Exercício 3 (desafiador):** em quais filmes **Kevin Spacey** atuou e qual foi o papel?

<details>
<summary>Ver resposta</summary>

```sql
SELECT f.Nome, f.Ano, e.Papel
FROM Atores AS a
INNER JOIN ElencoFilme AS e ON e.IdAtor = a.Id
INNER JOIN Filmes      AS f ON f.Id     = e.IdFilme
WHERE a.PrimeiroNome = 'Kevin'
  AND a.UltimoNome   = 'Spacey'
ORDER BY f.Ano;
```

Resultado: Beleza Americana (1999) — Lester Burnham; Uma Vida sem Limites (2004) — Bobby Darin.
</details>

---

## 💻 Como executar (passo a passo)

### 1. Instale o SQL Server

1. Baixe o **SQL Server 2022 Developer** (gratuito para estudo) no site oficial da Microsoft: <https://www.microsoft.com/sql-server/sql-server-downloads>.
2. Rode o instalador e escolha a instalação **Básica**.
3. No final, anote o **nome da instância** mostrado (geralmente `localhost` ou `.\SQLEXPRESS`).

### 2. Instale uma ferramenta para escrever as consultas

Escolha **uma**:

- **SSMS (SQL Server Management Studio)**, para Windows: <https://learn.microsoft.com/sql/ssms/download-sql-server-management-studio-ssms>
- **VS Code + extensão "SQL Server (mssql)"**, para Windows, Mac ou Linux.

> ℹ️ O Azure Data Studio, citado em cursos antigos, foi aposentado pela Microsoft (suporte encerrado em 28/02/2026). A recomendação oficial é o VS Code com a extensão MSSQL, ou o SSMS.

### 3. Conecte ao servidor

No SSMS, a janela **Connect to Server** abre sozinha. Em **Server name** digite `localhost` (ou o nome anotado no passo 1), em **Authentication** deixe *Windows Authentication* e clique em **Connect**. Em versões novas do SSMS, se aparecer um aviso de certificado, marque **Trust server certificate**.

### 4. Crie o banco de filmes

1. Menu **File → Open → File…** e abra [`scripts/Script Filmes.sql`](scripts/Script%20Filmes.sql).
2. Clique em **Execute** (ou aperte **F5**).
3. No painel da esquerda (**Object Explorer**), clique com o botão direito em **Databases → Refresh**. O banco **Filmes** aparece, com as 5 tabelas.

### 5. Rode as consultas

1. Abra [`consultas/consultas.sql`](consultas/consultas.sql).
2. **Selecione só o trecho** de uma consulta e aperte **F5**. O resultado aparece na grade **Results**, embaixo.
3. Compare com a imagem correspondente em [`imagens/`](imagens/).

### 6. (Opcional) Rode o validador automático

Com Python 3 instalado, na pasta do projeto:

```bash
python validacao/validar.py
```

Saída esperada: `Resultado: 12/12 consultas idênticas às imagens oficiais`.

---

## 📂 Estrutura do repositório

```
trilha-net-banco-de-dados-desafio/
├── README.md                  ← você está aqui
├── scripts/
│   └── Script Filmes.sql      ← cria o banco e os dados (oficial da DIO)
├── consultas/
│   ├── consultas.sql          ← as 12 consultas do desafio
│   └── bonus.sql              ← bônus + gabarito dos exercícios
├── resultados/
│   └── RESULTADOS.md          ← saída real de todas as consultas
├── validacao/
│   ├── validar.py             ← validador automático
│   └── RELATORIO.md           ← 12/12 conferidas contra o gabarito
└── imagens/
    ├── diagrama.png           ← diagrama oficial do banco
    └── esperado-01..12.png    ← gabarito oficial de cada consulta
```

---

## 🎓 O que eu aprendi

- **Ler o resultado esperado é tão importante quanto ler o enunciado.** Três itens tinham diferenças entre texto e gabarito (2, 7, 8/9), e só a comparação mostrou isso.
- **Detalhes mudam a resposta.** `>` × `>=` e `BETWEEN` × `>`/`<` mudaram quais filmes entram: *Os Inocentes*, com exatamente 100 minutos, é a prova disso.
- **Relações N:N** são resolvidas com uma tabela de ligação, e o JOIN atravessa essa ponte.
- **INNER JOIN esconde quem não tem par.** O LEFT JOIN revelou 9 filmes sem gênero, um problema real de qualidade de dados.
- **Validar com código** dá confiança: um script que confere tudo sozinho vale mais que "rodei e parecia certo".

---

## 👤 Autor

**Matheus Florindo de Deus**
Desenvolvedor e pesquisador · DIO Campus Expert

[![GitHub](https://img.shields.io/badge/GitHub-matheusflorindo32-181717?style=flat-square&logo=github)](https://github.com/matheusflorindo32)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Matheus%20Florindo%20de%20Deus-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/matheus-florindo-de-deus-b953b017a)

<sub>Desafio original: <a href="https://github.com/digitalinnovationone/trilha-net-banco-de-dados-desafio">digitalinnovationone/trilha-net-banco-de-dados-desafio</a> · Expert: Leonardo Buta (DIO)</sub>
