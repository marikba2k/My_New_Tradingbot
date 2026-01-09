"""Position sizing and risk limits (pure functions)."""
from __future__ import annotations
from decimal import Decimal


def calculate_position_size(
    account_balance: Decimal,
    risk_per_trade: Decimal,
    entry_price: Decimal,
    stop_loss_price: Decimal,
) -> Decimal:
    """Calculate position size based on risk management rules.
    
    Args:
        account_balance: Total account balance
        risk_per_trade: Percentage of balance to risk per trade (e.g., 0.02 for 2%)
        entry_price: Entry price for the trade
        stop_loss_price: Stop loss price
        
    Returns:
        Position size in base currency
    """
    if entry_price <= 0 or stop_loss_price <= 0:
        raise ValueError("Prices must be positive")
    
    if risk_per_trade <= 0 or risk_per_trade > 1:
        raise ValueError("Risk per trade must be between 0 and 1")
    
    risk_amount = account_balance * risk_per_trade
    price_risk = abs(entry_price - stop_loss_price)
    
    if price_risk == 0:
        raise ValueError("Entry and stop loss prices cannot be the same")
    
    position_size = risk_amount / price_risk
    return position_size


def check_risk_limits(
    account_balance: Decimal,
    position_size: Decimal,
    max_position_pct: Decimal = Decimal("0.1"),  # 10% max position
    min_balance_after_trade: Decimal = Decimal("0.5"),  # 50% min balance
) -> bool:
    """Check if a position size violates risk limits.
    
    Args:
        account_balance: Total account balance
        position_size: Proposed position size
        max_position_pct: Maximum position as percentage of balance
        min_balance_after_trade: Minimum balance to maintain after trade
        
    Returns:
        True if position is within limits, False otherwise
    """
    if position_size <= 0:
        return False
    
    max_position = account_balance * max_position_pct
    if position_size > max_position:
        return False
    
    remaining_balance = account_balance - position_size
    min_required = account_balance * min_balance_after_trade
    if remaining_balance < min_required:
        return False
    
    return True

