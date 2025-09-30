# 📊 Real-Time Market Data Pipeline (Power BI)

## Overview  
This project builds a **real-time market data pipeline** in Python and connects it to a **Power BI dashboard**.  
It’s designed as a Bloomberg-style mini analytics tool, showing **market trends, risk/return insights, and portfolio metrics**.  

---

## 🔗 Data Pipeline (Python)  
- **Source:** Yahoo Finance (`yfinance` library)  
- **Data collected:** Daily OHLCV (Open, High, Low, Close, Volume) for selected tickers  
- **Script:** `src/data_pipeline.py`  
- **Processing:**  
  - Daily returns  
  - Volatility (std dev of returns)  
  - 50-day and 200-day moving averages  
- **Output:** `data/market_data.csv`  

---

## 📈 Analytics  
- Latest Closing Price  
- Volatility  
- Average Daily Return  
- Sharpe Ratio (return-to-risk)  
- 50D & 200D Moving Averages  

---

## 📊 Power BI Dashboard  

### Page 1 – Market Overview  
- **KPI Cards:** Latest Close, Volatility  
- **Line Chart:** Close vs Date + 50D & 200D MA  
- **Bar Chart:** Avg Daily Returns by Ticker  

### Page 2 – Risk/Return Analysis  
- **Scatter Chart:** Volatility (x) vs Avg Return (y), colored by Ticker  
- **Table:** Avg Return, Volatility, Sharpe Ratio per ticker  

---

## 📂 Repository Structure

real-time-market-data-pipeline/
│── src/
│ └── data_pipeline.py # Python script for fetching + processing data
│
│── data/
│ └── market_data.csv # Clean dataset for Power BI
│
│── dashboard/
│ └── PowerBi.pbix # Power BI dashboard file
│
│── README.md # Project documentation

---

## 🚀 How to Run  

1. **Clone the repo**  
   ```bash
   git clone https://github.com/Manav472/real-time-market-data-pipeline.git
2. **Install dependencies**
   '''bash
   pip install yfinance pandas
3. **Run the pipeline**
   '''bash
   python src/data_pipeline.py
   → This generates data/market_data.csv.
4. **Open Power BI Desktop**
   - Import dashboard/PowerBi.pbix
   - Click Refresh to load the latest data

---

## 🌟 Future Improvements

- Real-time streaming via Kafka/WebSockets
- Sector/industry comparison dashboards
- Portfolio optimization metrics



