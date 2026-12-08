/* =====================================================================
   BÔNUS — Indo além do desafio
   Autor: Matheus Florindo de Deus | 08/12/2026
   Consultas extras para mostrar HAVING, LEFT JOIN e funções de agregação,
   mais um gabarito dos exercícios propostos no README.
   ===================================================================== */

USE Filmes;
GO

-- [B01] Atores que aparecem em MAIS DE UM filme
--       HAVING filtra DEPOIS do agrupamento (o WHERE filtra antes).
SELECT
    a.PrimeiroNome,
    a.UltimoNome,
    COUNT(*) AS QtdFilmes
FROM Atores AS a
INNER JOIN ElencoFilme AS e ON e.IdAtor = a.Id
GROUP BY a.Id, a.PrimeiroNome, a.UltimoNome
HAVING COUNT(*) > 1
ORDER BY QtdFilmes DESC;

-- [B02] Auditoria de qualidade: filmes SEM gênero cadastrado
--       LEFT JOIN mantém todos os filmes; quem não tem par fica com NULL.
SELECT
    f.Nome,
    f.Ano
FROM Filmes AS f
LEFT JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id
WHERE fg.Id IS NULL
ORDER BY f.Nome;

-- [B03] Duração média por gênero (com 1 casa decimal)
--       Duracao * 1.0 evita a divisão inteira do SQL Server (137 em vez de 137.3).
SELECT
    g.Genero,
    COUNT(*) AS QtdFilmes,
    CAST(ROUND(AVG(f.Duracao * 1.0), 1) AS DECIMAL(5,1)) AS DuracaoMedia
FROM Generos AS g
INNER JOIN FilmesGenero AS fg ON fg.IdGenero = g.Id
INNER JOIN Filmes       AS f  ON f.Id        = fg.IdFilme
GROUP BY g.Genero
ORDER BY DuracaoMedia DESC;

-- [B04] Existe filme com MAIS DE UM gênero? (resposta: não — retorna vazio)
--       Resultado vazio também é resposta: a consulta está certa, os dados é que não têm esse caso.
SELECT
    f.Nome,
    COUNT(*) AS QtdGeneros
FROM Filmes AS f
INNER JOIN FilmesGenero AS fg ON fg.IdFilme = f.Id
GROUP BY f.Id, f.Nome
HAVING COUNT(*) > 1;

/* ---------------------------------------------------------------------
   GABARITO DOS EXERCÍCIOS DO README
   --------------------------------------------------------------------- */

-- [E01] Quais filmes têm mais de 3 horas (180 minutos)?
SELECT
    Nome,
    Duracao
FROM Filmes
WHERE Duracao > 180
ORDER BY Duracao DESC;

-- [E02] Quantos atores (M) e quantas atrizes (F) existem no banco?
SELECT
    Genero,
    COUNT(*) AS Quantidade
FROM Atores
GROUP BY Genero;

-- [E03] Em quais filmes Kevin Spacey atuou e qual foi o papel?
SELECT
    f.Nome,
    f.Ano,
    e.Papel
FROM Atores AS a
INNER JOIN ElencoFilme AS e ON e.IdAtor = a.Id
INNER JOIN Filmes      AS f ON f.Id     = e.IdFilme
WHERE a.PrimeiroNome = 'Kevin'
  AND a.UltimoNome   = 'Spacey'
ORDER BY f.Ano;
