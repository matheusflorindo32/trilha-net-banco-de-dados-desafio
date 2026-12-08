# Relatório de validação

- Script oficial carregado: **103 INSERTs** → Filmes: 28, Atores: 22, Generos: 13, ElencoFilme: 21, FilmesGenero: 19
- Motor usado na validação: SQLite (SQL padrão, mesmas tabelas e dados do script oficial)
- **Resultado: 12/12 consultas idênticas às imagens oficiais**

| Consulta | Enunciado | Bate com a imagem? | Detalhe |
|---|---|---|---|
| Q01 | 1 - Buscar o nome e ano dos filmes | ✅ Bate | 28 linhas; as 14 linhas visíveis na imagem batem na mesma ordem |
| Q02 | 2 - Buscar o nome e ano dos filmes, ordenados por ordem crescente pelo ano | ✅ Bate | 28 linhas; as 14 linhas visíveis na imagem batem na mesma ordem |
| Q03 | 3 - Buscar pelo filme de volta para o futuro, trazendo o nome, ano e a duração | ✅ Bate | 1 linhas; resultado inteiro idêntico à imagem |
| Q04 | 4 - Buscar os filmes lançados em 1997 | ✅ Bate | 4 linhas; resultado inteiro idêntico à imagem |
| Q05 | 5 - Buscar os filmes lançados APÓS o ano 2000 | ✅ Bate | 6 linhas; resultado inteiro idêntico à imagem |
| Q06 | 6 - Buscar os filmes com a duracao maior que 100 e menor que 150, | ✅ Bate | 16 linhas; as 14 linhas visíveis na imagem batem na mesma ordem |
| Q07 | 7 - Buscar a quantidade de filmes lançadas no ano, agrupando por ano, | ✅ Bate | 22 anos; contagens idênticas e ordem decrescente correta (anos empatados podem trocar de posição) |
| Q08 | 8 - Buscar os Atores do gênero masculino, retornando o PrimeiroNome, UltimoNome | ✅ Bate | 16 linhas; as 14 linhas visíveis na imagem batem na mesma ordem |
| Q09 | 9 - Buscar os Atores do gênero feminino, retornando o PrimeiroNome, UltimoNome, | ✅ Bate | 6 linhas; resultado inteiro idêntico à imagem |
| Q10 | 10 - Buscar o nome do filme e o gênero | ✅ Bate | 19 linhas; as 14 linhas visíveis na imagem batem na mesma ordem |
| Q11 | 11 - Buscar o nome do filme e o gênero do tipo "Mistério" | ✅ Bate | 3 linhas; resultado inteiro idêntico à imagem |
| Q12 | 12 - Buscar o nome do filme e os atores, trazendo o PrimeiroNome, UltimoNome e seu Papel | ✅ Bate | 21 linhas; as 14 linhas visíveis na imagem batem na mesma ordem |
