from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base
import pandas as pd

# --- ETAPA 1: CRIAR O BANCO E DADOS ---
engine = create_engine('sqlite:///meu_banco.db')
Base = declarative_base()

class Produto(Base):
    __tablename__ = 'produtos'
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    preco = Column(Float)

Base.metadata.create_all(engine)

# Inserindo dados iniciais
Session = sessionmaker(bind=engine)
session = Session()
if session.query(Produto).count() == 0:
    session.add_all([
        Produto(nome="Teclado", preco=150.0),
        Produto(nome="Mouse", preco=80.0),
        Produto(nome="Monitor", preco=900.0)
    ])
    session.commit()

# --- ETAPA 2: RECOUPERAR COM PANDAS ---
# O pandas usa a engine do SQLAlchemy para ler a query
df_produtos = pd.read_sql("SELECT * FROM produtos", engine)

print("### Exercício 4: Banco de Dados SQL ###")
print(df_produtos)