import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from ta.momentum import RSIIndicator
from ta.trend import EMAIndicator, MACD
import time

# ------------------------------
# Page setup
# ------------------------------
st.set_page_config(page_title="Online Stock Dashboard", layout="wide")
st.title("📊 Online Multi-Stock Dashboard with Buy/Sell Signals")

# ------------------------------
# Sidebar Controls
# ------------------------------
st.sidebar.header("Settings")

tickers = st.sidebar.text_area(
    "Stock symbols (comma separated)",
    "AAPL,MSFT,GOOG,TSLA,AMZN,NVDA,META,JPM,DIS,NFLX"
).upper().replace(" ", "").split(",")

interval = st.sidebar.selectbox(
    "Timeframe",
    ["1m", "5m", "15m", "30m", "1h"],
    index=2
)

period = st.sidebar.selectbox(
    "History Range",
    ["1d", "5d", "1mo", "3mo"],
    index=2
)

refresh_rate = st.sidebar.slider("Auto refresh (seconds)", 30, 300, 60)

# Indicator settings
sma_short = st.sidebar.number_input("SMA Short", 5, 20, 8)
sma_long = st.sidebar.number_input("SMA Long", 20, 100, 34)
rsi_period = st.sidebar.number_input("RSI Period", 5, 30, 14)

# ------------------------------
# Functions
# ------------------------------
def generate_signal(df):
    df["SMA_S"] = df["Close"].rolling(sma_short).mean()
    df["SMA_L"] = df["Close"].rolling(sma_long).mean()
    df["RSI"] = RSIIndicator(df["Close"], rsi_period).rsi()

    last = df.iloc[-1]
    prev = df.iloc[-2]

    if prev["SMA_S"] < prev["SMA_L"] and last["SMA_S"] > last["SMA_L"]:
        return "BUY"
    if prev["SMA_S"] > prev["SMA_L"] and last["SMA_S"] < last["SMA_L"]:
        return "SELL"
    if last["RSI"] < 30:
        return "BUY"
    if last["RSI"] > 70:
        return "SELL"
    return "HOLD"

# ------------------------------
# Auto refresh
# ------------------------------
st_autorefresh = st.empty()
time.sleep(refresh_rate)

# ------------------------------
# Dashboard
# ------------------------------
summary = []

for ticker in tickers:
    try:
        df = yf.download(ticker, interval=interval, period=period, progress=False)
        if df.empty:
            continue

        signal = generate_signal(df)
        last_price = df["Close"].iloc[-1]
        change = (last_price - df["Close"].iloc[-2]) / df["Close"].iloc[-2] * 100

        summary.append({
            "Ticker": ticker,
            "Price": round(last_price, 2),
            "Change %": round(change, 2),
            "Signal": signal
        })

        # Chart
        fig = go.Figure()
        fig.add_trace(go.Candlestick(
            x=df.index,
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"]
        ))
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["Close"].rolling(sma_short).mean(),
            name=f"SMA {sma_short}"
        ))
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["Close"].rolling(sma_long).mean(),
            name=f"SMA {sma_long}"
        ))

        fig.update_layout(height=350, xaxis_rangeslider_visible=False)
        st.subheader(f"{ticker} — {signal}")
        st.plotly_chart(fig, use_container_width=True)

    except:
        st.warning(f"Could not load {ticker}")

# ------------------------------
# Summary Table
# ------------------------------
if summary:
    st.subheader("📌 Market Summary")
    st.dataframe(pd.DataFrame(summary))