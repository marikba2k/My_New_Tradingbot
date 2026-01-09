"""EMA50/14 + RSI14 + PA confirmation strategy (pure functions)."""
from __future__ import annotations
from decimal import Decimal
from typing import Protocol
from datetime import datetime

from ..models import Signal


class CandleData(Protocol):
    """Protocol for candle data."""
    timestamp: datetime
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: Decimal


def calculate_ema(prices: list[Decimal], period: int) -> Decimal:
    """Calculate Exponential Moving Average.
    
    Args:
        prices: List of prices (most recent last)
        period: EMA period
        
    Returns:
        EMA value
    """
    if len(prices) < period:
        raise ValueError(f"Need at least {period} prices for EMA{period}")
    
    multiplier = Decimal("2") / Decimal(str(period + 1))
    ema = prices[-period]
    
    for price in prices[-period + 1:]:
        ema = (price * multiplier) + (ema * (Decimal("1") - multiplier))
    
    return ema


def calculate_rsi(prices: list[Decimal], period: int = 14) -> Decimal:
    """Calculate Relative Strength Index.
    
    Args:
        prices: List of closing prices (most recent last)
        period: RSI period (default 14)
        
    Returns:
        RSI value (0-100)
    """
    if len(prices) < period + 1:
        raise ValueError(f"Need at least {period + 1} prices for RSI{period}")
    
    gains = []
    losses = []
    
    for i in range(len(prices) - period, len(prices)):
        change = prices[i] - prices[i - 1]
        if change > 0:
            gains.append(change)
            losses.append(Decimal("0"))
        else:
            gains.append(Decimal("0"))
            losses.append(abs(change))
    
    avg_gain = sum(gains) / Decimal(str(len(gains)))
    avg_loss = sum(losses) / Decimal(str(len(losses)))
    
    if avg_loss == 0:
        return Decimal("100")
    
    rs = avg_gain / avg_loss
    rsi = Decimal("100") - (Decimal("100") / (Decimal("1") + rs))
    
    return rsi


def generate_signal(
    candles: list[CandleData],
    ema_period: int = 50,
    rsi_period: int = 14,
) -> Signal | None:
    """Generate trading signal based on EMA, RSI, and price action.
    
    Args:
        candles: List of candle data (most recent last)
        ema_period: EMA period (default 50)
        rsi_period: RSI period (default 14)
        
    Returns:
        Signal if conditions are met, None otherwise
    """
    if len(candles) < max(ema_period, rsi_period) + 1:
        return None
    
    closes = [c.close for c in candles]
    current_candle = candles[-1]
    
    # Calculate indicators
    ema = calculate_ema(closes, ema_period)
    rsi = calculate_rsi(closes, rsi_period)
    
    # Price action confirmation
    price_above_ema = current_candle.close > ema
    bullish_candle = current_candle.close > current_candle.open
    
    # Generate signal
    if price_above_ema and rsi < 70 and rsi > 30 and bullish_candle:
        return Signal(
            symbol="",  # Should be set by caller
            side="BUY",
            timestamp=current_candle.timestamp,
            confidence=float(rsi / Decimal("100")),
        )
    elif not price_above_ema and rsi > 30 and rsi < 70 and not bullish_candle:
        return Signal(
            symbol="",  # Should be set by caller
            side="SELL",
            timestamp=current_candle.timestamp,
            confidence=float((Decimal("100") - rsi) / Decimal("100")),
        )
    
    return None

