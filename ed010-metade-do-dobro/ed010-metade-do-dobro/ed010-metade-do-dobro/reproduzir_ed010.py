"""Ed010 - Metade do dobro.

Baixa do SIDRA/IBGE a variação mensal do IPCA de eletroeletrônicos em
outubro, novembro e dezembro de 2012 a 2025 e mostra se novembro (o mês
da Black Friday) aparece como mês de queda.

Tabelas:
  1419 - IPCA, jan/2012 a dez/2019
  7060 - IPCA, a partir de jan/2020
Variável 63 = variação mensal (%).
"""
import csv
import sys
from pathlib import Path

import requests

ANOS = range(2012, 2026)
MESES = ("10", "11", "12")
TERMOS = (
    "televisor",
    "refrigerador",
    "máquina de lavar",
    "fogão",
    "ar-condicionado",
    "aparelho telefônico",
    "microcomputador",
    "tv, som e informática",
    "eletrodomésticos e equipamentos",
)
SAIDA = Path(__file__).parent / "dados" / "ipca_eletro_out_nov_dez.csv"


def baixar(tabela, periodos):
    url = (
        f"https://apisidra.ibge.gov.br/values/t/{tabela}/n1/all/v/63"
        f"/p/{','.join(periodos)}/c315/all"
    )
    resp = requests.get(url, timeout=120)
    resp.raise_for_status()
    try:
        cabecalho, *linhas = resp.json()
    except ValueError:
        sys.exit(f"Tabela {tabela}: o SIDRA não devolveu JSON. Início da resposta:\n{resp.text[:500]}")
    col_item = next(
        (k for k, v in cabecalho.items()
         if v.startswith("Geral, grupo") and not v.endswith("(Código)")),
        None,
    )
    col_mes = next((k for k, v in cabecalho.items() if v.startswith("Mês (Código)")), None)
    if col_item is None or col_mes is None:
        sys.exit(f"Tabela {tabela}: colunas inesperadas no cabeçalho:\n{cabecalho}")

    registros = []
    for linha in linhas:
        item = linha[col_item]
        if not any(t in item.lower() for t in TERMOS):
            continue
        try:
            valor = float(linha["V"].replace(",", "."))
        except ValueError:
            continue
        registros.append({"mes": linha[col_mes], "item": item, "variacao": valor})

    if not registros:
        nomes = sorted({linha[col_item] for linha in linhas})
        print(f"Tabela {tabela}: {len(linhas)} linhas, nenhum item bateu com TERMOS.")
        print("Exemplos de nomes que vieram:", nomes[:40])
        print("Exemplos de valores:", [linha["V"] for linha in linhas[:10]])
    return registros


def main():
    antes = [f"{a}{m}" for a in ANOS if a < 2020 for m in MESES]
    depois = [f"{a}{m}" for a in ANOS if a >= 2020 for m in MESES]
    registros = baixar(1419, antes) + baixar(7060, depois)
    if not registros:
        sys.exit("Nenhum item encontrado. Confira os nomes em TERMOS.")

    SAIDA.parent.mkdir(exist_ok=True)
    with SAIDA.open("w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=["mes", "item", "variacao"])
        escritor.writeheader()
        escritor.writerows(registros)
        f.write("# fonte: IBGE, IPCA, SIDRA tabelas 1419 e 7060, variável 63\n")

    por_item = {}
    for r in registros:
        por_item.setdefault(r["item"], {})[r["mes"]] = r["variacao"]

    print(f"Salvo em {SAIDA}\n")
    print("Variação de novembro (%) e se novembro ficou abaixo de outubro\n")
    for item, serie in sorted(por_item.items()):
        print(item)
        quedas = 0
        anos_com_dado = 0
        for ano in ANOS:
            nov = serie.get(f"{ano}11")
            out = serie.get(f"{ano}10")
            if nov is None:
                continue
            anos_com_dado += 1
            marca = ""
            if out is not None and nov < out:
                marca = "  < outubro"
            if nov < 0:
                quedas += 1
            print(f"  {ano}: {nov:+.2f}{marca}")
        print(f"  novembro com preço em queda: {quedas} de {anos_com_dado} anos\n")


if __name__ == "__main__":
    main()
