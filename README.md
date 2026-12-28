# Dashboard de Vendas em Power BI

Análise de faturamento, lucro e crescimento de uma loja fictícia de tecnologia (2025 e 2026).

> Projeto de demonstração com dados fictícios.

## Perguntas que o painel responde

- Quanto a empresa faturou e lucrou?
- O faturamento cresceu em relação ao ano anterior?
- Quais produtos, categorias e lojas vendem mais?

## Modelo de dados

Esquema estrela: `vendas` (fato), ligada a `produtos`, `lojas` e `Calendario`.

## Arquivos

- `dados/`: bases em CSV
- `medidas.dax`: tabela calendário e medidas
- `tema.json`: cores do painel
- `gerar_dados.py`: script que gera as bases

![Painel](painel.png)
