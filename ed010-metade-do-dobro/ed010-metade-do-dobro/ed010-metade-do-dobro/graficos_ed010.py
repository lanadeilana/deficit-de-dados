"""Ed010 - Metade do dobro. Gera as imagens estáticas para o Substack e o LinkedIn.

Lê dados/ipca_eletro_out_nov_dez.csv (gerado por reproduzir_ed010.py) e salva em img/:
  ed010_grafico_substack.png   1456x816   IPCA de novembro, TV, som e informática, 2012-2025
  ed010_grafico_quadrado.png   1080x1080  o mesmo gráfico, para o LinkedIn
  ed010_escada_substack.png    1456x816   placa x desconto típico x o que o IBGE vê
  ed010_procon_substack.png    1456x816   as 500 ofertas do Procon-RJ
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PASTA = Path(__file__).parent
DADOS = PASTA / "dados" / "ipca_eletro_out_nov_dez.csv"
IMG = PASTA / "img"

PRETO = "#0D0D0D"
LARANJA = "#FF6B35"
BRANCO = "#F2F2F2"
CINZA = "#A3A3A3"
CINZA_BARRA = "#6B6B6B"
GRADE = "#262626"

ITEM = "Tv, som e informática"

# Números que não vêm do IPCA (fontes no README)
PLACA_SABONETE = 30.0       # de R$ 9,99 por R$ 6,99
DESCONTO_TIPICO_2025 = 8.4  # Ibevar-FIA, Black Friday 2025
PROCON_RJ = [               # Procon-RJ, 500 ofertas, 22/10 a 19/11/2026
    ("Mais caras que o menor preço do período", 36.0, LARANJA),
    ("Só repetiam o menor preço", 32.4, CINZA_BARRA),
    ("Realmente mais baratas", 30.2, BRANCO),
]


def br(x, casas=2):
    s = f"{abs(x):.{casas}f}".replace(".", ",")
    return ("−" if x < 0 else "+" if x > 0 else "") + s


def novembros(item):
    serie = {}
    with DADOS.open(encoding="utf-8") as f:
        linhas = (l for l in f if not l.startswith("#"))
        for r in csv.DictReader(linhas):
            nome = r["item"].split(".", 1)[-1]
            if nome == item and r["mes"].endswith("11"):
                serie[int(r["mes"][:4])] = float(r["variacao"])
    if not serie:
        raise SystemExit(f"'{item}' não está em {DADOS}. Rode reproduzir_ed010.py antes.")
    anos = sorted(serie)
    return anos, [serie[a] for a in anos]


def base(w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100, facecolor=PRETO)
    plt.rcParams["font.family"] = "DejaVu Sans"
    return fig


def rodape(fig, texto):
    fig.text(0.04, 0.035, texto, color=CINZA, fontsize=11, ha="left")
    fig.text(0.96, 0.035, "DÉFICIT DE DADOS", color=LARANJA, fontsize=11, ha="right", weight="bold")


def grafico_novembro(w, h, nome):
    anos, v = novembros(ITEM)
    quedas = sum(x < 0 for x in v)
    quadrado = w == h
    fig = base(w, h)

    topo = 0.80 if quadrado else 0.74
    fig.text(0.04, 0.93, "Novembro fica mais barato. Pouco.", color=BRANCO,
             fontsize=34 if quadrado else 30, weight="bold", va="top")
    fig.text(0.04, topo + (0.07 if quadrado else 0.08),
             f"Variação do preço de TV, som e informática em novembro, em relação a outubro (IPCA)\n"
             f"Mais barato em {quedas} de {len(v)} anos. A maior queda: {br(min(v))}%.",
             color=CINZA, fontsize=15 if quadrado else 14, va="top", linespacing=1.5)

    ax = fig.add_axes([0.08, 0.12, 0.88, topo - 0.12 - 0.04])
    ax.set_facecolor(PRETO)
    cores = [LARANJA if x < 0 else CINZA_BARRA for x in v]
    ax.bar(anos, v, color=cores, width=0.72, zorder=3)
    ax.axhline(0, color="#555555", lw=1, zorder=2)
    ax.set_ylim(-3.5, 1.5)
    ax.set_yticks([-3, -2, -1, 0, 1])
    ax.set_yticklabels([f"{br(t, 0)}%" if t else "0%" for t in [-3, -2, -1, 0, 1]], color=CINZA, fontsize=12)
    passo = 2 if quadrado else 1
    ax.set_xticks(anos[::passo])
    ax.set_xticklabels([str(a) for a in anos[::passo]], color=CINZA, fontsize=12)
    ax.tick_params(length=0)
    ax.grid(axis="y", color=GRADE, lw=1, zorder=0)
    for s in ax.spines.values():
        s.set_visible(False)

    i = v.index(min(v))
    ax.annotate(f"{br(v[i])}%", (anos[i], v[i]), xytext=(0, -16), textcoords="offset points",
                ha="center", color=BRANCO, fontsize=13, weight="bold")
    ax.annotate(f"{br(v[-1])}%", (anos[-1], v[-1]), xytext=(0, -16), textcoords="offset points",
                ha="center", color=BRANCO, fontsize=13, weight="bold")

    rodape(fig, "Fonte: IBGE, IPCA (SIDRA, tabelas 1419 e 7060)")
    fig.savefig(IMG / nome, facecolor=PRETO)
    plt.close(fig)


def escada():
    anos, v = novembros(ITEM)
    ibge = -sum(v[-4:]) / 4
    itens = [
        ("O que a placa do sabonete anunciou", PLACA_SABONETE, LARANJA),
        ("Desconto típico medido na Black Friday de 2025 (Ibevar-FIA)", DESCONTO_TIPICO_2025, BRANCO),
        (f"Queda média de novembro que o IBGE registra ({anos[-4]}–{anos[-1]})", ibge, CINZA_BARRA),
    ]
    fig = base(1456, 816)
    fig.text(0.04, 0.92, "Tudo pela metade do dobro", color=BRANCO, fontsize=30, weight="bold", va="top")
    fig.text(0.04, 0.82, "Desconto em TV, som e informática e no sabonete da perfumaria, em %",
             color=CINZA, fontsize=14, va="top")

    ax = fig.add_axes([0.04, 0.14, 0.92, 0.58])
    ax.set_facecolor(PRETO)
    y = list(range(len(itens)))[::-1]
    ax.barh(y, [x for _, x, _ in itens], color=[c for *_, c in itens], height=0.42)
    for yy, (rot, x, _) in zip(y, itens):
        ax.text(0, yy + 0.36, rot, color=CINZA, fontsize=14, va="bottom")
        ax.text(x + 0.4, yy, f"{x:.1f}%".replace(".", ","), color=BRANCO, fontsize=22, weight="bold", va="center")
    ax.set_xlim(0, 36)
    ax.set_ylim(-0.5, len(itens) - 0.2)
    ax.axis("off")

    rodape(fig, "Fontes: observação da autora (nov/2026); Ibevar-FIA; IBGE, IPCA")
    fig.savefig(IMG / "ed010_escada_substack.png", facecolor=PRETO)
    plt.close(fig)


def procon():
    fig = base(1456, 816)
    fig.text(0.04, 0.92, "Das 500 ofertas, 3 em cada 10 eram desconto de verdade", color=BRANCO,
             fontsize=28, weight="bold", va="top")
    fig.text(0.04, 0.82, "Preço da Black Friday comparado com o menor preço da própria loja entre 22/10 e 19/11/2026",
             color=CINZA, fontsize=14, va="top")

    ax = fig.add_axes([0.04, 0.30, 0.92, 0.26])
    esq = 0
    for rot, x, cor in PROCON_RJ:
        ax.barh(0, x - 0.4, left=esq, color=cor, height=1)
        ax.text(esq, -0.9, f"{x:.1f}%".replace(".", ","), color=BRANCO, fontsize=24, weight="bold", va="top")
        ax.text(esq, -2.1, rot, color=CINZA, fontsize=13, va="top", wrap=True)
        esq += x
    ax.set_xlim(0, esq)
    ax.set_ylim(-3, 0.6)
    ax.axis("off")

    rodape(fig, "Fonte: Procon-RJ e Sedcon-RJ, 90 produtos, 9 lojas, 3.102 preços")
    fig.savefig(IMG / "ed010_procon_substack.png", facecolor=PRETO)
    plt.close(fig)


def main():
    IMG.mkdir(exist_ok=True)
    grafico_novembro(1456, 816, "ed010_grafico_substack.png")
    grafico_novembro(1080, 1080, "ed010_grafico_quadrado.png")
    escada()
    procon()
    print(f"Imagens salvas em {IMG}")


if __name__ == "__main__":
    main()
