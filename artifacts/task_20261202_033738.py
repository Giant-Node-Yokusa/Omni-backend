# Auto-generated Strategy Scaffold for: Analyze current Bitcoin order book depth, liquidity walls, and short-term trend reversal triggers
import numpy as np

def evaluate_order_book(bids, asks):
    imbalance = (np.sum(bids) - np.sum(asks)) / (np.sum(bids) + np.sum(asks))
    return 'BUY' if imbalance > 0.3 else 'SELL' if imbalance < -0.3 else 'HOLD'
