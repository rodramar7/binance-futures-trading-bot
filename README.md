# Binance Futures Testnet Trading Bot

## Features

- Market Orders
- Limit Orders
- BUY / SELL support
- CLI Interface
- Logging
- Error Handling

## Installation

pip install -r requirements.txt

## Environment Variables

API_KEY=xxxx
API_SECRET=xxxx

## Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000