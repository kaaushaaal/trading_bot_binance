# Binance Futures Trading Bot (USDT-M)

A lightweight Python-based trading bot built for the Binance Futures Testnet. This project demonstrates manual API request signing, structured logging, and a modular CLI/UI interface.

## 🛠 Features
- **Direct REST Integration**: Built using `requests` and `hmac` for manual request signing (no heavy wrapper libraries).
- **Dual Interface**: Includes both a **CLI tool** (Typer) and a **Web Dashboard** (Streamlit).
- **Comprehensive Logging**: All API interactions are captured in `logs/bot.log`.
- **Credential Management**: Securely handles API keys via `.env` or session inputs.

## 📁 Project Structure
- `bot/client.py`: Core Binance API wrapper handling authentication and signing.
- `bot/logging_config.py`: Centralized logging to both file and console.
- `cli.py`: Command-line entry point for placing orders.
- `app.py`: Streamlit-based UI for manual trading and log monitoring.
- `logs/`: Directory containing execution logs.

## 🚀 Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd trading_bot