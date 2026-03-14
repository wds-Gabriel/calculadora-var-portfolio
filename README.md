# Calculadora de Value at Risk (VaR) de Portfólio

## Objetivo do Projeto
Este projeto tem como objetivo quantificar o risco de mercado de uma carteira de renda variável utilizando a métrica de Value at Risk (VaR). A análise compara duas metodologias tradicionais de mercado (Histórica e Paramétrica) para demonstrar o impacto de eventos extremos ("Caudas Grossas" / Fat Tails) na precisão dos modelos estatísticos.

## Tecnologias e Ferramentas Utilizadas
* **Python (yfinance, pandas):** Automação da extração e consolidação de dados financeiros via API do Yahoo Finance.
* **LibreOffice Calc / Excel:** Modelagem financeira, cálculos matriciais e visualização de dados.
* **Estatística Descritiva:** Distribuição de frequência, variância, covariância e retornos logarítmicos.

## Metodologia e Pipeline de Dados
1. **Extração e Engenharia de Dados:** Desenvolvimento de um script em Python para coletar 2 anos de histórico de cotações de três ativos brasileiros (PETR4, ABEV3, WEGE3).
2. **Limpeza e Estruturação:** Tratamento de fusos horários divergentes (`tz_localize(None)`) e remoção de valores nulos em dias de feriados não coincidentes utilizando a biblioteca Pandas, garantindo o alinhamento perfeito da série temporal.
3. **Modelagem Financeira:** Transformação dos preços de fechamento em Retornos Logarítmicos Diários para garantir aditividade temporal e mitigar distorções geométricas.
4. **Construção do Portfólio:** Definição de pesos percentuais para os ativos e cálculo do retorno ponderado diário da carteira.
5. **Cálculo de Risco (Confiança de 95%):**
   * **VaR Histórico:** Aplicação da função de percentil sobre o histórico real de oscilações da carteira.
   * **VaR Paramétrico:** Cálculo da média diária, volatilidade (desvio padrão) e aplicação do Z-Score assumindo uma distribuição normal dos retornos.

## Conclusões e Insights de Negócio
A modelagem revelou uma discrepância significativa entre os dois métodos para o mesmo nível de confiança (95%):
* **VaR Histórico:** ~ 1,81% de perda máxima estimada.
* **VaR Paramétrico:** ~ 0,53% de perda máxima estimada.

**Insight Analítico:** A análise visual via histograma dos retornos da carteira evidenciou a presença de forte assimetria e caudas grossas (fat tails). O VaR Paramétrico, ao forçar a premissa de uma distribuição normal perfeita, subestimou severamente o risco de cauda do portfólio. Para a gestão de risco desta carteira na bolsa brasileira, o VaR Histórico provou ser uma métrica de proteção muito mais realista e conservadora.

## Como reproduzir este projeto
1. Clone o repositório.
2. Instale as dependências executando `pip install yfinance pandas`.
3. Execute o script `script.py` para gerar o arquivo `historico_portfolio_consolidado.csv`.
4. Abra o arquivo CSV gerado em seu software de planilhas preferido e aplique a modelagem matemática descrita acima.
