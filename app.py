import streamlit as st
import os
import json
from bot.client import BinanceClient

# Page configuration
st.set_page_config(page_title="Binance Trading Bot", layout="wide")

# --- CUSTOM CSS FOR BETTER UI ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #f0b90b; color: black; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 Binance Futures Testnet Bot")

# --- SIDEBAR: CREDENTIALS ---
with st.sidebar:
    st.header("🔑 API Settings")
    st.info("Keys are used for the current session only.")
    api_key = st.text_input("API Key", type="password", help="Get this from Binance Futures Testnet")
    api_secret = st.text_input("API Secret", type="password")
    
    st.divider()
    st.markdown("### 📝 Bot Status")
    if api_key and api_secret:
        st.success("API Keys Loaded")
    else:
        st.warning("Awaiting Credentials")

# --- MAIN INTERFACE ---
col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📊 Place Order")
    with st.form("order_form"):
        symbol = st.text_input("Symbol", value="BTCUSDT").upper()
        side = st.selectbox("Side", ["BUY", "SELL"])
        order_type = st.selectbox("Type", ["MARKET", "LIMIT"])
        quantity = st.number_input("Quantity", min_value=0.0001, step=0.001, format="%.4f")
        
        price = None
        if order_type == "LIMIT":
            price = st.number_input("Limit Price", min_value=0.0, step=0.1)
            
        submit = st.form_submit_button("SEND ORDER")

    if submit:
        if not api_key or not api_secret:
            st.error("Missing API Credentials! Please check the sidebar.")
        else:
            with st.spinner("Executing trade..."):
                client = BinanceClient(api_key, api_secret)
                response = client.place_order(symbol, side, order_type, quantity, price)
                
                if "orderId" in response:
                    st.balloons()
                    st.success(f"Order Executed: {response['orderId']}")
                    st.json(response)
                else:
                    st.error(f"Execution Failed: {response.get('msg', 'Unknown Error')}")

with col2:
    st.subheader("📋 Execution Logs")
    log_file_path = os.path.join("logs", "bot.log")
    
    if st.button("🔄 Refresh Logs"):
        st.rerun()

    if os.path.exists(log_file_path):
        try:
            with open(log_file_path, "r") as f:
                logs = f.readlines()
                # Show last 15 lines in a clean code block
                st.code("".join(logs[-15:]), language="text")
        except Exception as e:
            st.error(f"Could not read log file: {e}")
    else:
        st.info("No logs found. Place an order to start logging.")

st.divider()
st.caption("Simplified Trading Bot MVP | Built for Application Task")