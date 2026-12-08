"""
Validador automático do desafio DIO — Consultas Relacionais no SQL Server.

O que faz:
  1. Recria o banco "Filmes" em SQLite (em memória) a partir do script
     oficial scripts/Script Filmes.sql (mesmas tabelas e os mesmos 103 INSERTs).
  2. Roda cada consulta de consultas/consultas.sql e consultas/bonus.sql.
  3. Compara as 12 consultas com os valores transcritos das imagens oficiais
     (imagens/esperado-01..12.png).
  4. Gera resultados/RESULTADOS.md e validacao/RELATORIO.md.

Por que SQLite? É só para conferir os resultados sem precisar do SQL Server.
As consultas usam apenas SQL padrão, que funciona igual nos dois bancos.
A entrega oficial continua sendo rodar no SQL Server (veja o README).

Uso:  python validacao/validar.py
"""
import re
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = RAIZ / "scripts" / "Script Filmes.sql"
ARQUIVOS = [RAIZ / "consultas" / "consultas.sql", RAIZ / "consultas" / "bonus.sql"]

SCHEMA = """
CREATE TABLE Atores(Id INTEGER PRIMARY KEY, PrimeiroNome VARCHAR(20), UltimoNome VARCHAR(20), Genero VARCHAR(1));
CREATE TABLE ElencoFilme(Id INTEGER PRIMARY KEY, IdAtor INT NOT NULL, IdFilme INT, Papel VARCHAR(30));
CREATE TABLE Filmes(Id INTEGER PRIMARY KEY, Nome VARCHAR(50), Ano INT, Duracao INT);
CREATE TABLE FilmesGenero(Id INTEGER PRIMARY KEY, IdGenero INT, IdFilme INT);
CREATE TABLE Generos(Id INTEGER PRIMARY KEY, Genero VARCHAR(20));
"""

# ---------------------------------------------------------------------------
# Valores transcritos das imagens oficiais.
# "completo" = a imagem mostra o resultado inteiro (comparação exata).
# "inicio"   = a imagem está cortada; compara as primeiras linhas visíveis.
# "q7"       = contagem por ano: mesmos números; empates podem mudar de ordem.
# ---------------------------------------------------------------------------
ESPERADO = {
    "Q01": ("inicio", 28, [
        ("Um Corpo que Cai", 1958), ("Os Inocentes", 1961), ("Lawrence da Arábia", 1962),
        ("O Franco Atirador", 1978), ("Amadeus", 1984), ("Blade Runner", 1982),
        ("De Olhos Bem Fechados", 1999), ("Os Suspeitos", 1995), ("Chinatown", 1974),
        ("Boogie Nights - Prazer Sem Limites", 1997), ("Noivo Neurótico, Noiva Nervosa", 1977),
        ("Princesa Mononoke", 1997), ("Um Sonho de Liberdade", 1994), ("Beleza Americana", 1999)]),
    "Q02": ("inicio", 28, [
        ("Os Sete Samurais", 1954, 207), ("Um Corpo que Cai", 1958, 128), ("Os Inocentes", 1961, 100),
        ("Lawrence da Arábia", 1962, 216), ("Amargo pesadelo", 1972, 109), ("Chinatown", 1974, 130),
        ("Noivo Neurótico, Noiva Nervosa", 1977, 93), ("O Franco Atirador", 1978, 183),
        ("Blade Runner", 1982, 117), ("Amadeus", 1984, 160), ("De Volta para o Futuro", 1985, 116),
        ("Aliens, O Resgate", 1986, 137), ("Um Sonho de Liberdade", 1994, 142), ("Os Suspeitos", 1995, 106)]),
    "Q03": ("completo", 1, [("De Volta para o Futuro", 1985, 116)]),
    "Q04": ("completo", 4, [
        ("Boogie Nights - Prazer Sem Limites", 1997, 155), ("Princesa Mononoke", 1997, 134),
        ("Titanic", 1997, 194), ("Gênio Indomável", 1997, 126)]),
    "Q05": ("completo", 6, [
        ("O Grande Truque", 2006, 130), ("Donnie Darko", 2001, 113),
        ("Quem Quer Ser um Milionário?", 2008, 120), ("Uma Vida sem Limites", 2004, 118),
        ("Avatar", 2009, 162), ("A Viagem de Chihiro", 2001, 125)]),
    "Q06": ("inicio", None, [
        ("Os Suspeitos", 1995, 106), ("Amargo pesadelo", 1972, 109), ("Donnie Darko", 2001, 113),
        ("De Volta para o Futuro", 1985, 116), ("Blade Runner", 1982, 117),
        ("Uma Vida sem Limites", 2004, 118), ("Quem Quer Ser um Milionário?", 2008, 120),
        ("Beleza Americana", 1999, 122), ("A Viagem de Chihiro", 2001, 125),
        ("Gênio Indomável", 1997, 126), ("Um Corpo que Cai", 1958, 128), ("Chinatown", 1974, 130),
        ("O Grande Truque", 2006, 130), ("Princesa Mononoke", 1997, 134)]),
    "Q07": ("q7", None, [
        (1997, 4), (1999, 2), (2001, 2), (1995, 2), (1996, 1), (2004, 1), (2006, 1),
        (2008, 1), (2009, 1), (1954, 1), (1958, 1), (1961, 1), (1962, 1), (1972, 1)]),
    "Q08": ("inicio", None, [
        (1, "James", "Stewart", "M"), (3, "Peter", "OToole", "M"), (4, "Robert", "DeNiro", "M"),
        (6, "Harrison", "Ford", "M"), (7, "Stephen", "Baldwin", "M"), (8, "Jack", "Nicholson", "M"),
        (9, "Mark", "Wahlberg", "M"), (10, "Woody", "Allen", "M"), (12, "Tim", "Robbins", "M"),
        (13, "Kevin", "Spacey", "M"), (15, "Robin", "Williams", "M"), (16, "Jon", "Voight", "M"),
        (17, "Ewan", "McGregor", "M"), (18, "Christian", "Bale", "M")]),
    "Q09": ("completo", 6, [
        (23, "Ali", "Astin", "F"), (11, "Claire", "Danes", "F"), (2, "Deborah", "Kerr", "F"),
        (14, "Kate", "Winslet", "F"), (19, "Maggie", "Gyllenhaal", "F"), (21, "Sigourney", "Weaver", "F")]),
    "Q10": ("inicio", None, [
        ("Aliens, O Resgate", "Ação"), ("Amargo pesadelo", "Aventura"), ("Lawrence da Arábia", "Aventura"),
        ("Princesa Mononoke", "Animação"), ("Noivo Neurótico, Noiva Nervosa", "Comédia"),
        ("Os Suspeitos", "Crime"), ("Um Sonho de Liberdade", "Crime"), ("Os Sete Samurais", "Drama"),
        ("De Volta para o Futuro", "Drama"), ("Trainspotting - Sem Limites", "Drama"),
        ("Quem Quer Ser um Milionário?", "Drama"), ("Os Inocentes", "Horror"),
        ("Uma Vida sem Limites", "Musical"), ("De Olhos Bem Fechados", "Mistério")]),
    "Q11": ("completo", 3, [
        ("De Olhos Bem Fechados", "Mistério"), ("A Viagem de Chihiro", "Mistério"),
        ("Um Corpo que Cai", "Mistério")]),
    "Q12": ("inicio", None, [
        ("Um Corpo que Cai", "James", "Stewart", "John Scottie Ferguson"),
        ("Os Inocentes", "Deborah", "Kerr", "Miss Giddens"),
        ("Lawrence da Arábia", "Peter", "OToole", "T.E. Lawrence"),
        ("O Franco Atirador", "Robert", "DeNiro", "Michael"),
        ("Blade Runner", "Harrison", "Ford", "Rick Deckard"),
        ("Os Suspeitos", "Stephen", "Baldwin", "McManus"),
        ("Boogie Nights - Prazer Sem Limites", "Mark", "Wahlberg", "Eddie Adams"),
        ("Noivo Neurótico, Noiva Nervosa", "Woody", "Allen", "Alvy Singer"),
        ("Princesa Mononoke", "Claire", "Danes", "San"),
        ("Um Sonho de Liberdade", "Tim", "Robbins", "Andy Dufresne"),
        ("Beleza Americana", "Kevin", "Spacey", "Lester Burnham"),
        ("Titanic", "Kate", "Winslet", "Rose DeWitt Bukater"),
        ("Gênio Indomável", "Robin", "Williams", "Sean Maguire"),
        ("Amargo pesadelo", "Jon", "Voight", "Ed")]),
}


def criar_banco():
    con = sqlite3.connect(":memory:")
    con.executescript(SCHEMA)
    total = 0
    for linha in SCRIPT.read_text(encoding="utf-8").splitlines():
        if linha.startswith("INSERT"):
            sql = linha.replace("[dbo].", "").replace("INSERT ", "INSERT INTO ", 1)
            con.execute(re.sub(r"\bN'", "'", sql))  # N'texto' é só sintaxe do SQL Server
            total += 1
    return con, total


def ler_consultas(arquivo):
    """Separa o arquivo pelos marcadores -- [Q01], -- [B01], -- [E01]..."""
    texto = arquivo.read_text(encoding="utf-8")
    partes = re.split(r"^-- \[([QBE]\d{2})\]", texto, flags=re.M)
    consultas = {}
    for i in range(1, len(partes), 2):
        codigo, bloco = partes[i], partes[i + 1]
        titulo = bloco.splitlines()[0].strip()
        sql = "\n".join(l for l in bloco.splitlines()[1:] if not l.strip().startswith("--"))
        sql = sql.split(";")[0].strip()
        sql = sql.split("/*")[0].strip()
        consultas[codigo] = (titulo, sql)
    return consultas


def comparar(codigo, linhas):
    modo, total, esperado = ESPERADO[codigo]
    n = len(esperado)
    if modo == "completo":
        ok = linhas == esperado
        detalhe = f"{len(linhas)} linhas; resultado inteiro idêntico à imagem" if ok else "difere da imagem"
    elif modo == "inicio":
        ok = linhas[:n] == esperado and (total is None or len(linhas) == total)
        detalhe = (f"{len(linhas)} linhas; as {n} linhas visíveis na imagem batem na mesma ordem"
                   if ok else "difere da imagem")
    else:  # q7
        conjunto_ok = set(esperado) <= set(linhas)
        ordem_ok = all(linhas[i][1] >= linhas[i + 1][1] for i in range(len(linhas) - 1))
        topo_ok = linhas[0] == esperado[0]
        ok = conjunto_ok and ordem_ok and topo_ok
        detalhe = (f"{len(linhas)} anos; contagens idênticas e ordem decrescente correta "
                   "(anos empatados podem trocar de posição)" if ok else "difere da imagem")
    return ok, detalhe


def tabela_md(cabecalho, linhas):
    out = ["| " + " | ".join(cabecalho) + " |", "|" + "---|" * len(cabecalho)]
    for l in linhas:
        out.append("| " + " | ".join("" if v is None else str(v) for v in l) + " |")
    return "\n".join(out)


def main():
    con, total_inserts = criar_banco()
    contagens = {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                 for t in ["Filmes", "Atores", "Generos", "ElencoFilme", "FilmesGenero"]}

    resultados_md = ["# Resultados obtidos\n",
                     "Saída real de cada consulta, gerada por `validacao/validar.py`.\n"]
    relatorio = []
    aprovadas = 0

    for arquivo in ARQUIVOS:
        for codigo, (titulo, sql) in ler_consultas(arquivo).items():
            cur = con.execute(sql)
            cab = [d[0] for d in cur.description]
            linhas = cur.fetchall()
            resultados_md.append(f"\n## {codigo} — {titulo}\n")
            resultados_md.append(f"**{len(linhas)} linha(s)**\n")
            resultados_md.append(tabela_md(cab, linhas) if linhas else "_Nenhuma linha (resultado vazio)._")
            if codigo in ESPERADO:
                ok, detalhe = comparar(codigo, linhas)
                aprovadas += ok
                relatorio.append((codigo, titulo, "✅ Bate" if ok else "❌ Não bate", detalhe))

    (RAIZ / "resultados" / "RESULTADOS.md").write_text("\n".join(resultados_md) + "\n", encoding="utf-8")

    rel = ["# Relatório de validação\n",
           f"- Script oficial carregado: **{total_inserts} INSERTs** → "
           + ", ".join(f"{t}: {n}" for t, n in contagens.items()),
           "- Motor usado na validação: SQLite (SQL padrão, mesmas tabelas e dados do script oficial)",
           f"- **Resultado: {aprovadas}/12 consultas idênticas às imagens oficiais**\n",
           "| Consulta | Enunciado | Bate com a imagem? | Detalhe |", "|---|---|---|---|"]
    rel += [f"| {c} | {t} | {s} | {d} |" for c, t, s, d in relatorio]
    (RAIZ / "validacao" / "RELATORIO.md").write_text("\n".join(rel) + "\n", encoding="utf-8")

    print("\n".join(rel))
    return 0 if aprovadas == 12 else 1


if __name__ == "__main__":
    raise SystemExit(main())
