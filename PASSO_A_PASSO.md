# Como montar o painel (Power BI Desktop)

## 1. Importar
1. Obter dados > Texto/CSV > `vendas.csv`.
2. Confira: delimitador ponto e vírgula, origem UTF-8. Clique em Transformar Dados.
3. Em `preco_unitario` e `custo_unitario`: tipo > Usando Localidade > Número decimal fixo > Português (Brasil). Se o Power BI já criou a etapa "Tipo Alterado" com valores errados, apague essa etapa antes.
4. `data` como Data; `quantidade` e os ids como Número inteiro.
5. Repita a importação para `produtos.csv` e `lojas.csv` (ative "Usar a primeira linha como cabeçalho" se preciso). Feche e Aplique.

## 2. Modelo
1. Crie a tabela `Calendario` de `medidas.dax`.
2. Em Ferramentas da tabela, marque como tabela de data (coluna Date).
3. Selecione a coluna `Mes` > Classificar por coluna > `MesNum`.
4. Na exibição de modelo, ligue (um para muitos):
   - `produtos[id_produto]` → `vendas[id_produto]`
   - `lojas[id_loja]` → `vendas[id_loja]`
   - `Calendario[Date]` → `vendas[data]`

## 3. Medidas
Crie as medidas de `medidas.dax`. Formate valores como R$ e as duas com % como porcentagem.

## 4. Visual
Aplique o tema: Exibição > Temas > Procurar temas > `tema.json`.

| Onde | Visual | Campos |
|---|---|---|
| Topo | Segmentação | `Calendario[Ano]` (seleção única, 2026) e `lojas[loja]` |
| Linha 1 | 4 cartões | Faturamento, Lucro, Margem %, Crescimento % |
| Meio esquerda | Linhas | Eixo `Mes`; valores Faturamento e Faturamento Ano Anterior |
| Meio direita | Barras | `produtos[produto]` x Faturamento |
| Base esquerda | Rosca | `produtos[categoria]` x Faturamento |
| Base direita | Matriz | `lojas[loja]`: Faturamento, Margem %, Ticket Medio |

## 5. Conferir (sem filtro de loja)
Os cartões devem bater com estes valores:

```
2025: vendas=1707 faturamento=1,387,676.50 lucro=381,449.50 margem=27.5% ticket=812.93
2026: vendas=2502 faturamento=1,942,074.00 lucro=539,803.00 margem=27.8% ticket=776.21
```

## 6. Publicar
Salve como `dashboard-vendas.pbix`, tire um print como `painel.png`, coloque os dois na pasta e adicione no README a linha `![Painel](painel.png)`.
