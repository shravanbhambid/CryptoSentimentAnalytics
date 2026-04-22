# 📊 CryptoSentimentAnalytics

## 🚀 Overview
This project analyzes how **Bitcoin market sentiment (Fear vs Greed)** impacts trader behavior and performance on Hyperliquid.

The goal is to uncover **data-driven insights** that can help design smarter trading strategies.

## 📂 Datasets Used

### 1. Bitcoin Fear & Greed Index
- Columns: Date, Classification (Fear / Greed)

### 2. Hyperliquid Trader Data
- Fields include:
  - account
  - symbol
  - execution price
  - size
  - side (Long/Short)
  - time
  - closedPnL
  - leverage

## ⚙️ Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib / Seaborn
- Scikit-learn (optional)

## 🧹 Data Preparation
- Removed missing values and duplicates
- Converted timestamps → daily format
- Merged datasets on **date**

### 📊 Features Created:
- Daily PnL per trader
- Win rate
- Average trade size
- Leverage distribution
- Trades per day
- Long/Short ratio

## 📈 Analysis

### 🔹 Performance vs Sentiment
- Compared:
  - Profit & Loss (PnL)
  - Win rate
- Across:
  - Fear days
  - Greed days

### 🔹 Behavioral Changes
- Trade frequency
- Leverage usage
- Position sizing
- Long/Short bias

### 🔹 Trader Segmentation
- High vs Low leverage traders
- Frequent vs Infrequent traders
- Consistent vs Inconsistent traders
- 
## 🔍 Key Insights
- Traders use **higher leverage during Greed**
- **Fear markets show lower win rates but higher volatility**
- Frequent traders perform better in stable conditions
- Conservative traders perform better in Fear phases

## 🧠 Strategy Ideas

### 1. Risk Control Strategy
- Reduce leverage during Fear
- Avoid overtrading in volatile markets

### 2. Opportunistic Strategy
- Increase trade frequency during Greed
- Use trend-following strategies in bullish sentiment

## ▶️ How to Run

### 🔹 Step 1: Clone Repository
```bash
git clone https://github.com/shravanbhambid/CryptoSentimentAnalytics.git
cd CryptoSentimentAnalytics
