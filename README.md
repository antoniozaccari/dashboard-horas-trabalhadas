# Dashboard de Horas Trabalhadas (Jan x Fev)

Comparação de horas **trabalhadas**, **previstas** e **saldo** por funcionário (Jan e Fev).

## Como rodar (macOS)
1. (Opcional) criar ambiente virtual:
   python3 -m venv .venv
   source .venv/bin/activate

2. Instalar dependências:
   pip install -r requirements.txt

3. Executar:
   streamlit run app.py

## Estrutura
- app.py — app Streamlit
- data/horas.csv — dados de exemplo
- requirements.txt — dependências
- .gitignore — arquivos ignorados
