# Quant Backtesting Platform

## Project Overview

Quant Backtesting Platform is a web-based application that allows users to create, test, and evaluate stock investment strategies using historical market data and fundamental indicators.

The platform imports NSE stock data from Yahoo Finance, applies user-defined filters and ranking rules, constructs a portfolio, and evaluates performance using key financial metrics.

---

## Tech Stack

### Backend

* Python
* Django
* Django REST Framework (DRF)
* MySQL

### Frontend

* React.js
* Axios
* Recharts

### Data Source

* Yahoo Finance (yfinance)

---

## Features

### Data Management

* Import NSE stock universe
* Store historical OHLCV price data
* Store fundamental financial data

### Stock Filtering

* Market Capitalization Filter
* ROE / ROCE Filter
* Positive PAT Filter

### Ranking Engine

* Multi-factor stock ranking
* ROE Ranking
* PE Ratio Ranking

### Portfolio Construction

* Top N stock selection
* Equal Weight Allocation
* Market Cap Allocation
* ROE Based Allocation

### Backtesting

* Historical performance analysis
* Portfolio return calculation
* CAGR calculation
* Sharpe Ratio calculation
* Maximum Drawdown calculation

### Dashboard

* Strategy Inputs
* Performance Metrics
* Portfolio Growth Chart
* Portfolio Holdings Table

---

## System Architecture

React Dashboard
|
v
Django REST API
|
v
Backtest Engine
|
v
MySQL Database
|
v
Historical + Fundamental Data

---

## Database Models

### Company

* symbol
* company_name
* sector
* industry
* market_cap

### StockPrice

* company
* date
* open_price
* high_price
* low_price
* close_price
* volume

### FundamentalData

* company
* report_date
* market_cap
* roe
* pe_ratio
* pat
* revenue
* book_value
* debt_to_equity

---

## Installation

### Clone Repository

git clone <repository-url>

cd BacktestingPlatform

### Create Virtual Environment

python -m venv venv

### Activate Environment

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

### Install Requirements

pip install -r requirements.txt

### Database Migration

python manage.py makemigrations

python manage.py migrate

### Import Stock Data

python manage.py fetch_stock_data

### Run Backend

python manage.py runserver

### Run Frontend

cd frontend

npm install

npm run dev

---

## API Endpoint

### Run Backtest

POST

/api/backtest/run/

### Sample Request

{
"start_date": "2021-01-01",
"end_date": "2025-01-01",
"portfolio_size": 20,
"market_cap_min": 1000000000,
"roce_min": 5,
"position_sizing": "market_cap",
"initial_capital": 100000
}

### Sample Response

{
"portfolio_return": 118.49,
"initial_capital": 100000,
"final_capital": 218494.16,
"cagr": 21.58,
"sharpe_ratio": 1.15,
"max_drawdown": 0
}

---

## Performance Metrics

### CAGR

Compound Annual Growth Rate used to evaluate annualized portfolio returns.

### Sharpe Ratio

Measures risk-adjusted returns.

### Maximum Drawdown

Measures the largest decline from portfolio peak value.

---

## Future Improvements

* Monthly Rebalancing
* Benchmark Comparison (Nifty 50)
* Sector Allocation Constraints
* Export Portfolio Report
* Docker Deployment
* User Authentication

---

## Author

Omkar Hanmanth Pujari

Software Engineer | Python | Django | DRF | React
