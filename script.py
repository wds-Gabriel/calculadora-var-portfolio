import yfinance as yf
import pandas as pd

ativos = ["PETR4.SA", "ABEV3.SA", "WEGE3.SA"]
precos = {}

for ativo in ativos:
    ticker = yf.Ticker(ativo)
    hist = ticker.history(period="2y")

    precos[ativo] = hist['Close']

# junta as colunas perfeitamente
precos_fechamento = pd.concat(precos, axis=1)

# limpa
precos_fechamento = precos_fechamento.dropna()

# ajusta fuso horario
precos_fechamento.index = precos_fechamento.index.strftime('%Y-%m-%d')

# Salva a tabela
precos_fechamento.to_csv("historico_portfolio_consolidado.csv")

print("Arquivo CSV unificado gerado com sucesso!")