# indian_market_equity_backtest

Project Overview

This project is a Python-based financial data analysis and equity backtesting system focused on the Indian stock market.

The project analyses three individual stocks and compares their performance against the Nifty 50 benchmark.

Instruments
Company / Index	Yahoo Finance Ticker
Reliance Industries	RELIANCE.NS
Infosys	INFY.NS
HDFC Bank	HDFCBANK.NS
Nifty 50	^NSEI
Project Objectives
Collect historical stock market data.
Clean and validate financial datasets.
Perform exploratory data analysis.
Calculate financial performance and risk metrics.
Compare individual stocks against Nifty 50.
Analyse portfolio performance and diversification.
Develop and evaluate a basic trading strategy.
Test financial calculations using pytest.
Technologies Used
Python
Pandas
NumPy
Matplotlib
yfinance
pytest
Git and GitHub
VS Code
Project Structure
text
indian_market_equity_backtest/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── download_data.py
│   ├── data.py
│   ├── check_data.py
│   ├── metrics.py
│   ├── comparision.py
│   ├── portfolio.py
│   └── backtest.py
│
├── tests/
│   ├── test_metrics.py
│   └── test_backtest.py
│
├── .gitignore
├── requirements.txt
└── README.md

Analysis Performed
1. Data Collection and Cleaning

Historical market data is collected using Yahoo Finance through yfinance.

The datasets are processed and stored for further analysis.

2. Financial Metrics

The project calculates:

Daily returns
Cumulative returns
Total returns
Annualised returns
Daily volatility
Annualised volatility
Sharpe ratio
Maximum drawdown
Skewness
Kurtosis
3. Comparative Analysis

Reliance, Infosys and HDFC Bank are compared against Nifty 50 using historical performance and risk metrics.

4. Portfolio Analysis

An equally weighted portfolio of the three stocks is analysed.

Portfolio returns, volatility, Sharpe ratio, maximum drawdown and stock correlations are calculated.

5. Backtesting

A basic 50-day and 200-day Simple Moving Average crossover strategy is implemented using Reliance historical data.

Its performance is compared against a Buy and Hold approach.

6. Testing

Pytest is used to test financial calculations and basic trading-position logic.

How to Run
1. Clone the repository
bash
git clone https://github.com/sagarrkhuranaa/indian_market_equity_backtest.git
cd indian_market_equity_backtest

2. Create a virtual environment
bash
python -m venv .venv

3. Activate the environment

Mac/Linux:

bash
source .venv/bin/activate

4. Install dependencies
bash
pip install -r requirements.txt

5. Run the analysis scripts
bash
python src/comparision.py
python src/portfolio.py
python src/backtest.py


The data collection and processing scripts should be executed before analysis when the processed datasets are not already available.

6. Run tests
bash
python -m pytest tests -v

Data Source

Historical market data is obtained from Yahoo Finance using the yfinance Python library.

Data availability, accuracy and historical adjustments are subject to the data provider. This project is intended for educational and research purposes.

Limitations
Historical performance does not guarantee future performance.
The analysis does not include all real-world trading costs and taxes.
The initial backtesting implementation uses simplified execution assumptions.
Data-provider errors and missing observations may affect results.
The portfolio analysis uses simplified equal-weight allocation assumptions.
The results should not be treated as investment recommendations.
Disclaimer

This project is an educational quantitative finance and Python programming project. It is not intended to provide investment advice or trading recommendations.