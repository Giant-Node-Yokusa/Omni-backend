# Auto-generated Strategy Scaffold for: How do I calculate order book imbalance using numpy arrays?
import numpy as np

def evaluate_order_book(bids, asks):
    imbalance = (np.sum(bids) - np.sum(asks)) / (np.sum(bids) + np.sum(asks))
    return 'BUY' if imbalance > 0.3 else 'SELL' if imbalance < -0.3 else 'HOLD'
