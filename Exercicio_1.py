import pandas as pd
import io

# --- ETAPA 1: CRIAR O ARQUIVO ---
conteudo_csv = """1,Eletrônicos,1500,ND
2,Roupas,500,10
3,Alimentos,ND,5
4,Livros,80,ND"""

with open('vendas.csv', 'w', encoding='utf-8') as f:
    f.write(conteudo_csv)

# --- ETAPA 2: LEITURA AVANÇADA ---
df_vendas = pd.read_csv(
    'vendas.csv', 
    header=None, 
    index_col=0, 
    na_values="ND",
    names=['ID', 'Categoria', 'Preço', 'Desconto'] # Dando nomes às colunas já que não há cabeçalho
)

print("### Exercício 1: CSV Avançado ###")
print(df_vendas)
print(f"Valores nulos detectados:\n{df_vendas.isnull().sum()}\n")