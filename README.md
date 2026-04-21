# Binance Futures Testnet Order App (USDT-M)

Small Python application to place MARKET and LIMIT orders on Binance Futures Testnet with:
- reusable project structure
- centralized logging
- input validation and clear error handling

## 1) Setup

1. Create and activate a Binance Futures Testnet account.
2. Generate API credentials.
3. Clone/copy this project.
4. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

5. Configure environment variables:

```powershell
Copy-Item .env.example .env
```

Then edit `.env` with your credentials:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
BINANCE_TESTNET_URL=https://testnet.binancefuture.com
```

## 2) Run

From project root, set `PYTHONPATH`:

```powershell
$env:PYTHONPATH="src"
```

### MARKET order examples

```powershell
python app.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001 --log-level INFO
```

```powershell
python app.py --symbol BTCUSDT --side SELL --order-type MARKET --quantity 0.001 --log-level INFO
```

### LIMIT order examples

```powershell
python app.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 60000 --log-level INFO
```

```powershell
python app.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 70000 --log-level INFO
```

### CLI options

- `--symbol` (required): trading symbol, e.g. `BTCUSDT`
- `--side` (required): `BUY` or `SELL`
- `--order-type` (required): `MARKET` or `LIMIT`
- `--quantity` (required): number greater than 0
- `--price` (required for LIMIT only): number greater than 0
- `--log-level` (optional): `DEBUG`, `INFO`, `WARNING`, `ERROR`

## 3) Project structure

- `app.py`: CLI entrypoint
- `src/binance_testnet_trader/config.py`: env/config loading
- `src/binance_testnet_trader/logging_config.py`: logging setup
- `src/binance_testnet_trader/client.py`: Binance API wrapper (testnet URL)
- `src/binance_testnet_trader/service.py`: business validation + order flow
- `src/binance_testnet_trader/exceptions.py`: custom exception types

## Output you will see

Each run prints:
- order request summary
- key response fields (`orderId`, `status`, `executedQty`, `avgPrice`)
- success/failure message

## Notes

- Orders are submitted with `futures_create_order`.
- LIMIT orders use `timeInForce=GTC`.
- Use only Binance Testnet credentials.
