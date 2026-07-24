
from flask import Flask, render_template, request, jsonify
import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()

def calculate_rsi(close, period=14):
    delta = close.diff()
    gain = delta.where(delta > 0, 0).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def ema(series, period):
    return series.ewm(span=period, adjust=False).mean()

def macd(close):
    ema12 = ema(close, 12)
    ema26 = ema(close, 26)
    return ema12 - ema26

def bollinger(close, period=20):
    sma = close.rolling(period).mean()
    std = close.rolling(period).std()
    return sma + 2*std, sma - 2*std

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        ticker = request.json.get("ticker", "INFY.NS").upper()
        df = yf.download(
            ticker,
            period="6mo",
            interval="1d",
            progress=False,
            auto_adjust=True,
            group_by="column"
        )

        # FIX FOR NEW YFINANCE
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        if df.empty:
            return jsonify({"error":"Invalid ticker"})

        df["RSI"] = calculate_rsi(df["Close"])
        df["EMA20"] = ema(df["Close"],20)
        df["EMA50"] = ema(df["Close"],50)
        df["MACD"] = macd(df["Close"])
        df["Upper"], df["Lower"] = bollinger(df["Close"])
        df.dropna(inplace=True)

        df["Target"]=(df["Close"].shift(-1)>df["Close"]).astype(int)
        X=df[["RSI","MACD","EMA20","EMA50"]][:-1]
        y=df["Target"][:-1]
        model=RandomForestClassifier(n_estimators=100,random_state=42)
        model.fit(X,y)

        latest = df.iloc[-1]
        latest_x = pd.DataFrame({
            "RSI": [float(latest["RSI"])],
            "MACD": [float(latest["MACD"])],
            "EMA20": [float(latest["EMA20"])],
            "EMA50": [float(latest["EMA50"])]
        })

        pred = int(model.predict(latest_x)[0])

        conf = round(float(model.predict_proba(latest_x).max() * 100),2)

        trend = "Bullish" if pred == 1 else "Bearish"

        rsi = float(latest["RSI"])

        rec = "HOLD"

        if rsi < 35 and pred == 1:
            rec = "STRONG BUY"
        elif rsi < 45 and pred == 1:
            rec = "BUY"
        elif rsi > 70 and pred == 0:
            rec = "STRONG SELL"
        elif rsi > 60 and pred == 0:
            rec = "SELL"

        headlines=[
            f"{ticker} reports strong earnings",
            f"{ticker} expands AI business",
            f"Analysts optimistic about {ticker}"
        ]
        scores=[analyzer.polarity_scores(h)["compound"] for h in headlines]
        sent_score=round(np.mean(scores)*100,2)
        sentiment="Positive" if sent_score>30 else "Negative" if sent_score<-30 else "Neutral"

        return jsonify({
            "ticker":ticker,
            "price":round(float(latest["Close"]),2),
            "change": round(float(df["Close"].iloc[-1] - df["Close"].iloc[-2]), 2),

"change_percent": round(
    float(
        (df["Close"].iloc[-1] - df["Close"].iloc[-2])
        / df["Close"].iloc[-2] * 100
    ),
    2
),
            "rsi":round(float(latest["RSI"]),2),
            "macd":round(float(latest["MACD"]),2),
            "ema20":round(float(latest["EMA20"]),2),
            "ema50":round(float(latest["EMA50"]),2),
            "upper_band":round(float(latest["Upper"]),2),
            "lower_band":round(float(latest["Lower"]),2),
            "support":round(float(df["Low"].tail(20).min()),2),
            "resistance":round(float(df["High"].tail(20).max()),2),
            "prediction":trend,
            "confidence":conf,
            "recommendation":rec,
            "sentiment":sentiment,
            "sentiment_score":sent_score,
            "summary":f"{ticker}: {rec}. Trend {trend}. Confidence {conf}%.",
            "headlines":headlines,
            "chart":{
                "dates":[d.strftime("%Y-%m-%d") for d in df.index],
                "prices":[round(float(x),2) for x in df["Close"]]
            }
        })
    except Exception as e:
        return jsonify({"error":str(e)}),500

if __name__=="__main__":
    app.run(debug=True)
