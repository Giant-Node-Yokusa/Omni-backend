# Auto-generated Strategy Scaffold for: Build a complete python backtesting script for an ATR-based mean reversion scalper designed for a 75 percent win rate with dynamic trailing stops
import numpy as np

def evaluate_order_book(bids, asks):
    imbalance = (np.sum(bids) - np.sum(asks)) / (np.sum(bids) + np.sum(asks))
    return 'BUY' if imbalance > 0.3 else 'SELL' if imbalance < -0.3 else 'HOLD'
