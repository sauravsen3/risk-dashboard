import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
from datetime import datetime, timedelta


def get_returns(ticker, years=5):
    """
    Download historical prices and calculate daily returns.
    """
    end = datetime.now()
    start = end - timedelta(days=365*years)
    data = yf.download(ticker, start=start, end=end, progress=False)
    returns = data['Close'].pct_change().dropna()
    print(f"Downloaded {len(returns)} days of returns for {ticker}")
    return returns


def calculate_var(returns, confidence=0.95):
    """
    Calculate Historical VaR and CVaR at given confidence level.
    """
    var = np.percentile(returns, (1 - confidence) * 100)
    cvar = returns[returns <= var].mean()
    return var, cvar


def plot_risk(returns, var, cvar, ticker):
    """
    Plot return distribution with VaR and CVaR highlighted.
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.hist(returns, bins=100, color='steelblue', alpha=0.7,
            edgecolor='white', label='Daily Returns')
    ax.axvline(x=var, color='orange', linestyle='--', linewidth=2,
               label=f'VaR 95%: {var:.2%}')
    ax.axvline(x=cvar, color='red', linestyle='--', linewidth=2,
               label=f'CVaR 95%: {cvar:.2%}')
    ax.fill_betweenx([0, ax.get_ylim()[1] if ax.get_ylim()[1] > 0 else 100],
                      returns.min(), var,
                      alpha=0.3, color='red', label='Tail Risk Zone')
    ax.set_xlabel('Daily Return')
    ax.set_ylabel('Frequency')
    ax.set_title(f'Risk Dashboard — {ticker} Return Distribution')
    ax.legend()
    plt.tight_layout()
    plt.savefig('risk_dashboard.png')
    plt.show()


if __name__ == "__main__":
    ticker = 'AAPL'
    returns = get_returns(ticker)
    var, cvar = calculate_var(returns)
    print(f"\n--- Risk Dashboard: {ticker} ---")
    print(f"Daily VaR (95%):  {var:.2%}")
    print(f"Daily CVaR (95%): {cvar:.2%}")
    print(f"")
    print(f"On a £100,000 portfolio:")
    print(f"VaR:  £{abs(var)*100000:,.0f} maximum loss on 95% of days")
    print(f"CVaR: £{abs(cvar)*100000:,.0f} average loss on worst 5% of days")
    plot_risk(returns, var, cvar, ticker)
