import hmac, hashlib, time, requests, json
from .logging_config import logger

class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.base_url = "https://testnet.binancefuture.com"
        self.api_key = api_key
        self.api_secret = api_secret

    def place_order(self, symbol, side, order_type, quantity, price=None):
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "recvWindow": 15000,
            "timestamp": int(time.time() * 1000)
        }
        if price: params["price"] = price
        if order_type.upper() == "LIMIT": params["timeInForce"] = "GTC"

        query = '&'.join([f"{k}={v}" for k, v in params.items()])
        signature = hmac.new(self.api_secret.encode(), query.encode(), hashlib.sha256).hexdigest()
        params["signature"] = signature
        
        headers = {"X-MBX-APIKEY": self.api_key}
        logger.info(f"REQ: {params}")
        
        try:
            res = requests.post(f"{self.base_url}/fapi/v1/order", params=params, headers=headers)
            data = res.json()
            logger.info(f"RES: {json.dumps(data)}")
            return data
        except Exception as e:
            logger.error(f"ERR: {e}")
            return {"msg": str(e)}