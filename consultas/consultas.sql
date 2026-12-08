/* =====================================================================
   DESAFIO DIO — Montando Consultas Relacionais no SQL Server
   ---------------------------------------------------------------------
   Autor ......: Matheus Florindo de Deus
   GitHub .....: https://github.com/matheusflorindo32
   Data .......: 08/12/2026
   Banco ......: Filmes (criado por scripts/Script Filmes.sql)
   Objetivo ...: Escrever 12 consultas que reproduzem os resultados
                 esperados do desafio (imagens/esperado-01..12.png).

   Como usar ..: 1) Rode scripts/Script Filmes.sql (cria o banco).
                 2) Rode este arquivo inteiro ou uma consulta por vez
                    (selecione o trecho e aperte F5 no SSMS).

   Padrão .....: palavras-chave em MAIÚSCULAS, um item por linha,
                 aliases curtos (f = Filmes, a = Atores, g = Generos,
                 fg = FilmesGenero, e = ElencoFilme) e JOINs explícitos.
   ===================================================================== */

USE Filmes;
GO

-- [Q01] 1 - Buscar o nome e ano dos filmes
SELECT
    Nome,
    Ano
FROM Filmes;

-- [Q02] 2 - Buscar o nome e ano dos filmes, ordenados por ordem crescente pelo ano
--       (o print oficial também mostra a Duracao, por isso ela foi incluída)
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
ORDER BY Ano ASC;

-- [Q03] 3 - Buscar pelo filme de volta para o futuro, trazendo o nome, ano e a duração
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Nome = 'De Volta para o Futuro';

-- [Q04] 4 - Buscar os filmes lançados em 1997
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Ano = 1997;

-- [Q05] 5 - Buscar os filmes lançados APÓS o ano 2000
--       ("após 2000" = a partir de 2001, por isso > e não >=)
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Ano > 2000;

-- [Q06] 6 - Buscar os filmes com a duracao maior que 100 e menor que 150,
--           ordenando pela duracao em ordem crescente
--       (> e < excluem 100 e 150; BETWEEN incluiria os dois limites)
SELECT
    Nome,
    Ano,
    Duracao
FROM Filmes
WHERE Duracao > 100
  AND Duracao < 150
ORDER BY Duracao ASC;

-- [Q07] 7 - Buscar a quantidade de filmes lançadas no ano, agrupando por ano,
--           ordenando pela duracao em ordem decrescente
--       (o enunciado diz "duração", mas o print oficial ordena pela
--        QUANTIDADE, do maior para o menor: 1997 = 4 vem primeiro)
SELECT
    Ano,
    COUNT(*) AS Quantidade
FROM Filmes
GROUP BY Ano
ORDER BY Quantidade DESC;

-- [Q08] 8 - Buscar os Atores do gênero masculino, retornando o PrimeiroNome, UltimoNome
--       (o print oficial mostra também Id e Genero; mantidos para bater 100%)
SELECT
    Id,
    PrimeiroNome,
    UltimoNome,
    Genero
FROM Atores
WHERE Genero = 'M';

-- [Q09] 9 - Buscar os Atores do gênero feminino, retornando o PrimeiroNome, UltimoNome,
--           e ordenando pelo PrimeiroNome
SELECT
    Id,
    PrimeiroNome,
    UltimoNome,
    Genero
FROM Atores
WHERE Genero = 'F'
ORDER BY PrimeiroNome;

-- [Q10] 10 - Buscar o nome do filme e o gênero
--        Filmes --(FilmesGenero)--> Generos
SELECT
    f.Nome,
    g.Genero
FROM Filmes AS f
INNER JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id
INNER JOIN Generos      AS g  ON g.Id       = fg.IdGenero;

-- [Q11] 11 - Buscar o nome do filme e o gênero do tipo "Mistério"
SELECT
    f.Nome,
    g.Genero
FROM Filmes AS f
INNER JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id
INNER JOIN Generos      AS g  ON g.Id       = fg.IdGenero
WHERE g.Genero = 'Mistério';

-- [Q12] 12 - Buscar o nome do filme e os atores, trazendo o PrimeiroNome, UltimoNome e seu Papel
--        Filmes --(ElencoFilme)--> Atores
SELECT
    f.Nome,
    a.PrimeiroNome,
    a.UltimoNome,
    e.Papel
FROM Filmes AS f
INNER JOIN ElencoFilme AS e ON e.IdFilme = f.Id
INNER JOIN Atores      AS a ON a.Id      = e.IdAtor;
