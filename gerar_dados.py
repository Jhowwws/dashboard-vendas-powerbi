"""Gera dados fictícios de vendas (2025 e 2026) para o dashboard."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

PASTA = Path(__file__).parent / "dados"
# id, produto, categoria, preço, custo, peso de popularidade
PRODUTOS = [
    (1, "Notebook", "Informática", 3200, 2500, 3), (2, "Monitor 24", "Informática", 750, 540, 6),
    (3, "Mouse sem fio", "Acessórios", 80, 42, 20), (4, "Teclado mecânico", "Acessórios", 220, 135, 12),
    (5, "Headset", "Acessórios", 180, 105, 11), (6, "Impressora", "Escritório", 900, 690, 4),
    (7, "Cadeira", "Escritório", 680, 450, 5), (8, "Roteador", "Redes", 250, 160, 9),
]
LOJAS = [(1, "Centro", "Campinas", "SP"), (2, "Norte", "Londrina", "PR"),
         (3, "Sul", "Juiz de Fora", "MG"), (4, "Online", "São Paulo", "SP")]


def decimal(valor: float) -> str:
    return f"{valor:.2f}".replace(".", ",")


def salvar(nome: str, cabecalho: list, linhas: list) -> None:
    with open(PASTA / nome, "w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(cabecalho)
        escritor.writerows(linhas)


def main() -> None:
    random.seed(7)
    PASTA.mkdir(exist_ok=True)
    vendas, dia, numero = [], date(2025, 1, 1), 1
    while dia <= date(2026, 12, 31):
        base = 4 + (2 if dia.year == 2026 else 0) + (5 if dia.month in (11, 12) else 0)
        for _ in range(random.randint(base - 3, base + 3)):
            p = random.choices(PRODUTOS, weights=[x[5] for x in PRODUTOS])[0]
            loja = random.choices([1, 2, 3, 4], weights=[30, 20, 15, 35])[0]
            preco = round(p[3] * random.choice([1, 1, 1, 0.95, 0.9]), 2)
            vendas.append([numero, dia.isoformat(), p[0], loja, random.randint(1, 3), decimal(preco), decimal(p[4])])
            numero += 1
        dia += timedelta(days=1)

    salvar("vendas.csv", ["id_venda", "data", "id_produto", "id_loja", "quantidade", "preco_unitario", "custo_unitario"], vendas)
    salvar("produtos.csv", ["id_produto", "produto", "categoria"], [p[:3] for p in PRODUTOS])
    salvar("lojas.csv", ["id_loja", "loja", "cidade", "uf"], LOJAS)

    num = lambda s: float(s.replace(",", "."))
    for ano in ("2025", "2026"):
        v = [x for x in vendas if x[1].startswith(ano)]
        fat = sum(x[4] * num(x[5]) for x in v)
        lucro = fat - sum(x[4] * num(x[6]) for x in v)
        print(f"{ano}: vendas={len(v)} faturamento={fat:,.2f} lucro={lucro:,.2f} margem={lucro / fat:.1%} ticket={fat / len(v):,.2f}")


if __name__ == "__main__":
    main()
