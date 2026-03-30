import pandas as pd

# --- ETAPA 1: CRIAR OS DADOS ---
relatorio_anual = pd.DataFrame({
    'Mes': ['Jan', 'Fev', 'Mar'],
    'Lucro': [10000, 12000, 15000]
})

dados_brutos_fake = pd.DataFrame({
    'ID_Transacao': [101, 102],
    'Status': ['OK', 'Falha']
})

# Salvando duas abas diferentes em um arquivo novo
with pd.ExcelWriter("relatorio_complexo.xlsx") as writer:
    relatorio_anual.to_excel(writer, sheet_name="Resultados", index=False)
    dados_brutos_fake.to_excel(writer, sheet_name="Dados Brutos", index=False)

# --- ETAPA 2: LER APENAS UMA ABA ---
df_so_brutos = pd.read_excel("relatorio_complexo.xlsx", sheet_name="Dados Brutos")

print("### Exercício 2: Excel (Aba Dados Brutos) ###")
print(df_so_brutos)
print("-" * 30 + "\n")