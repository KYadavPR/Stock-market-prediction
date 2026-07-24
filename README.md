
# 📈 Intelligent Stock Insights

An AI-powered stock market analysis web application built using **Flask**, **Python**, and **Machine Learning**. The application provides real-time stock market insights, technical indicators, AI-based buy/sell recommendations, sentiment analysis, and interactive price visualization.

---

## 🚀 Features

- 📊 Real-time stock data using Yahoo Finance
- 📈 Interactive stock price charts (Plotly)
- 🤖 AI-powered Buy/Sell/Hold recommendation
- 📉 Technical Indicators
  - RSI (Relative Strength Index)
  - EMA 20 & EMA 50
  - MACD
  - Bollinger Bands
  - Support & Resistance Levels
- 📰 Sentiment Analysis using VADER
- 📈 Trend Prediction using Random Forest Machine Learning
- 🎨 Modern and responsive user interface
- 🎥 Animated landing page with video background

---

## 🛠️ Technologies Used

### Backend
- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- yfinance
- VADER Sentiment Analysis

### Frontend
- HTML5
- CSS3
- JavaScript
- Plotly.js

---

## 📂 Project Structure

```
Intelligent-Stock-Insights/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── enigma.html
│
├── static/
│   ├── style.css
│   ├── script.js
│   ├── enigma.mp4
│   ├── logo.png
│   └── images/
│
└── screenshots/
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/Intelligent-Stock-Insights.git
```

### Navigate into the project

```bash
cd Intelligent-Stock-Insights
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📌 How It Works

1. Enter a stock ticker (Example: **AAPL**, **MSFT**, **INFY.NS**, **RELIANCE.NS**)
2. The application fetches historical stock data from Yahoo Finance.
3. Technical indicators are calculated.
4. A Random Forest model predicts the future market trend.
5. Sentiment analysis evaluates current market sentiment.
6. The application generates an intelligent investment recommendation.

---

## 📊 Technical Indicators Used

- Relative Strength Index (RSI)
- Exponential Moving Average (EMA 20 & EMA 50)
- Moving Average Convergence Divergence (MACD)
- Bollinger Bands
- Support & Resistance Levels

---

## 🤖 Machine Learning

The project uses a **Random Forest Classifier** trained on technical indicators to classify the next day's stock movement as:

- Bullish 📈
- Bearish 📉

Based on the prediction and technical indicators, the system recommends:

- 🟢 Strong Buy
- 🟢 Buy
- 🟡 Hold
- 🔴 Sell
- 🔴 Strong Sell

---

## 📰 Sentiment Analysis

The application performs sentiment analysis using **VADER Sentiment Analyzer** to evaluate market news and estimate investor sentiment.

Possible outputs:

- Positive 😊
- Neutral 😐
- Negative 😟

---

## 📷 Screenshots

### Landing Page

*(Add screenshot here)*

### Dashboard

*(Add screenshot here)*

### Stock Analysis

*(Add screenshot here)*

---

## 📌 Future Improvements

- Live market news integration
- Portfolio management
- Watchlist functionality
- Candlestick charts
- LSTM-based stock prediction
- Stock comparison dashboard
- Export reports as PDF
- User authentication
- Cloud deployment

---

## 📚 Requirements

```
Flask
pandas
numpy
scikit-learn
yfinance
vaderSentiment
plotly
```

Install using:

```bash
pip install Flask pandas numpy scikit-learn yfinance vaderSentiment plotly
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Karthik Yadav P R**

Computer Science Engineering Student

AI • Machine Learning • Data Science • Full Stack Development

GitHub: https://github.com/yourusername

LinkedIn: https://linkedin.com/in/yourprofile

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub!

```

### Before uploading, update:
- Replace `yourusername` with your GitHub username.
- Replace your LinkedIn URL.
- Add screenshots in the `screenshots/` folder and update the image links if desired.

This README is suitable for a portfolio project and presents the application professionally to recruiters and collaborators.


