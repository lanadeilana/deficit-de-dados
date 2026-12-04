# Ed010 · Tudo pela metade do dobro

Edição do Déficit de Dados sobre a Black Friday de 2026: recorde de pedidos, tíquete médio em queda, poucas ofertas com desconto de verdade e o que a inflação oficial (IPCA) registra em novembro desde 2012.

- Texto: [Déficit de Dados no Substack](https://lanadeilana.substack.com)
- Simulador: [lanadeilana.github.io/deficit-de-dados/ed010-metade-do-dobro](https://lanadeilana.github.io/deficit-de-dados/ed010-metade-do-dobro/)

## Arquivos

| Arquivo | O que é |
|---|---|
| `index.html` | Peça interativa: IPCA de novembro por produto e o simulador "desconto em relação a quê?" |
| `reproduzir_ed010.py` | Baixa do SIDRA/IBGE a variação mensal do IPCA de eletroeletrônicos em outubro, novembro e dezembro, de 2012 a 2025, e conta em quantos anos novembro ficou mais barato |
| `graficos_ed010.py` | Gera as imagens de `img/` a partir de `dados/` |
| `dados/ipca_eletro_out_nov_dez.csv` | Saída do `reproduzir_ed010.py` (fonte na última linha) |
| `img/` | Gráficos para o Substack (1456x816) e para o LinkedIn (1080x1080) |

## Como rodar

```
pip install -r requirements.txt
python reproduzir_ed010.py
python graficos_ed010.py
```

## Fontes

- **IPCA:** IBGE, SIDRA, tabelas 1419 (jan/2012 a dez/2019) e 7060 (a partir de jan/2020), variável 63 (variação mensal, %). Em 2020 o IBGE atualizou a cesta do índice; alguns subitens (como microcomputador) não existem nos dois períodos.
- **Procon-RJ e Sedcon-RJ:** 90 produtos, 9 varejistas, 3.102 preços, 500 ofertas, de 22/10 a 19/11/2026.
- **Ibevar-FIA:** Estudo das Datas do Varejo, Black Friday de 2025 (44 produtos campeões de venda, desconto típico de 8,4%).
- **Sabonete líquido:** observação da autora, perfumaria no centro de São Paulo, novembro de 2026 (R$ 5,99 no começo do mês; "de R$ 9,99 por R$ 6,99" na Black Friday).
- **Notebook do simulador:** Procon-RJ (queda de 29,7% na sexta, preço final 44% acima do menor preço do período), convertido em índice com a véspera = 100.

## Limites

O IPCA é a média de preços do mês inteiro. Um desconto que dura um dia se dilui no índice, e o IBGE não separa a Black Friday do resto de novembro. Não existe série pública de desconto real na Black Friday.
