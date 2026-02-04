import typer
import os
from dotenv import set_key, load_dotenv
from bot.client import BinanceClient

app = typer.Typer()
ENV_PATH = ".env"

@app.command()
def config(api_key: str, api_secret: str):
    set_key(ENV_PATH, "API_KEY", api_key)
    set_key(ENV_PATH, "API_SECRET", api_secret)
    typer.echo("Config Saved.")

@app.command()
def order(symbol: str, side: str, order_type: str, qty: float, price: float = None):
    load_dotenv()
    client = BinanceClient(os.getenv("API_KEY"), os.getenv("API_SECRET"))
    res = client.place_order(symbol, side, order_type, qty, price)
    
    if "orderId" in res:
        typer.secho(f"SUCCESS: {res['orderId']} | {res['status']} | AvgPrice: {res.get('avgPrice', 'N/A')}", fg="green")
    else:
        typer.secho(f"FAIL: {res.get('msg')}", fg="red")

if __name__ == "__main__":
    app()