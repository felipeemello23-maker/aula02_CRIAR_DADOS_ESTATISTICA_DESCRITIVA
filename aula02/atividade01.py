import pandas as pd

roupas_vd = pd.read_excel('./aula02/vendas_roupas.xlsx')

print(roupas_vd.head(10))

print('\n\nTotal do Faturamento')
print(f'Total: R$ {roupas_vd['Faturamento Total (R$)'].sum()}')

print('\n\nMédia do Faturamento')
print(f'Valor: R$ {round(roupas_vd['Faturamento Total (R$)'].mean(), 2)}')

print('\n\nMaior Valor de Faturamento')
print(f'Valor: R$ {roupas_vd['Faturamento Total (R$)'].max()}')

print('\n\nMenor Valor de Faturamento')
print(f'Valor: R$ {roupas_vd['Faturamento Total (R$)'].min()}')

print('\n\nProdutos com Nível de Satisfação Baixo')
print(roupas_vd[roupas_vd['Satisfacao'] == "BAIXO"])


print('\n\n produtos com faturamento acima da média')

# maiores_medias = (
#     df_vendas.groupby('Produto')['Valor']
#     .mean()
#     .sort_values(ascending=False)
# )

# print('Maiores médias por produto:')
# print(maiores_medias)


