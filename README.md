# 📉 Risk Dashboard — VaR & CVaR Analysis

A Python risk management tool that calculates Value at Risk (VaR) and Conditional Value at Risk (CVaR) from historical return distributions, visualised as an annotated histogram with tail risk highlighted.

## About Me

I am a Mechatronics Engineering graduate and a postgraduate in Finance from Henley Business School, looking to enter the field of finance in data science, machine learning, or quantitative finance.

- 💼 LinkedIn: [linkedin.com/in/sauravsen34](https://www.linkedin.com/in/sauravsen34)
- 📧 Email: saurav0sen34@gmail.com

---

## What Is VaR?

Value at Risk tells you the maximum loss you can expect on most days. Specifically — at 95% confidence, VaR answers: "What is the worst daily loss I will experience 95% of the time?"

If VaR is -2.72%, then on 95% of trading days your loss will not exceed 2.72% of portfolio value. Only on the worst 5% of days will you breach that threshold.

Banks and hedge funds are required by regulators to calculate and report VaR daily. It is a core metric in Basel III risk management frameworks.

---

## What Is CVaR — And Why Is It Better?

CVaR (Conditional Value at Risk) goes further. It answers: "On the worst 5% of days, what is the average loss?"

VaR tells you where the line is. CVaR tells you how bad things get once you cross it. This distinction proved critical in 2008 — banks knew their VaR figures but were blindsided by the severity of losses in the tail. CVaR captures that severity and is now considered the more robust risk metric.

---

## Results — Apple (AAPL), 5 Years

| Metric | Value | £100,000 Portfolio |
|--------|-------|-------------------|
| Daily VaR (95%) | -2.72% | £2,719 max loss on 95% of days |
| Daily CVaR (95%) | -3.89% | £3,886 average loss on worst 5% of days |

**What this tells us:** Apple exhibits typical tech sector risk characteristics — high reward potential but meaningful tail risk. The gap between VaR (2.72%) and CVaR (3.89%) shows the tail is fat — when Apple has bad days, they tend to be significantly worse than the threshold. This is consistent with a high-growth technology stock where product cycles, regulatory news, and macro sentiment can drive outsized moves. Some products become legends, others disappoint — and the market reacts sharply either way.

---

## Key Limitation

Historical VaR assumes the future will look like the past. It will not capture a black swan event — a scenario outside historical experience. This is why risk managers use VaR alongside stress testing and scenario analysis.

---

## How To Run

```bash
git clone https://github.com/sauravsen3/risk-dashboard.git
cd risk-dashboard
pip install -r requirements.txt
python risk.py
```

---

## Project Structure

```
risk-dashboard/
│
├── risk.py               # Returns download, VaR/CVaR calculation, chart
├── requirements.txt      # Python dependencies
└── risk_dashboard.png    # Generated on first run
```

---

## Tech Stack

- **yfinance** — 5 years of historical daily returns
- **numpy** — percentile calculation for VaR and CVaR
- **matplotlib** — return distribution histogram with tail risk zone

---

*Part of a series of quantitative finance projects. Previous: Comparable Companies Analysis. Next: Real-time Market Data Dashboard.*
