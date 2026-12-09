
import pandas as pd
import numpy as np

df_plamolha_de_custo = pd.read_csv('./aula02/planilha_de_custos.csv')

print(df_plamolha_de_custo.head(5))

# preparando os dados
df_plamolha_de_custo['custo total R$'] =( 
df_plamolha_de_custo ['Preco de compra (R$)'] + 
(df_plamolha_de_custo['Preco de compra (R$)'] * df_plamolha_de_custo ['Imposto (%)'] /100) + 
df_plamolha_de_custo['frete (R$)'] + 
df_plamolha_de_custo ['taxa operacional (R$)']
)

print('\n\n exibindo os custos dos produtos ')
print(df_plamolha_de_custo['produtos, custo total R$'])

# numpy
# biblioteca p/ trabalhar com calculos no python 
# array nupy - ganho de performace
array_custo_total = np.array()

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

print(f'Média: {media}')
print(f'mediama: {mediana}')

# Também chamdo de medidas de posição
#obtendo quartis
q1 = np.quantile(array_custo_total,0.25)
q2 = np.quantile(array_custo_total,0.50)
q3 = np.quantile(array_custo_total,0.75)

print(f'\n\n Quartis: ')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')

print('\n\n Produtos com mais custo')
print(df_plamolha_de_custo[df_plamolha_de_custo['custo total R$']> q3])
