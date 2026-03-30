import requests
import pandas as pd

# Usando uma API real de testes (Lista de usuários fake)
url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url)
    response.raise_for_status()
    
    # Transformando a lista de dicionários da API em DataFrame
    df_usuarios = pd.DataFrame(response.json())
    
    # Selecionando apenas algumas colunas para facilitar a visualização
    print("### Exercício 3: API Web ###")
    print(df_usuarios[['id', 'name', 'email', 'company']].head())
    print("-" * 30 + "\n")
except Exception as e:
    print(f"Erro na API: {e}")