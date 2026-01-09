"""Backtest runner (pure, uses adapters for candles)."""
from __future__ import annotations
from datetime import datetime
from decimal import Decimal
from typing import Protocol

from ..models import Signal, Order, Fill
from ..strategy.ema_rsi_pa import CandleData, generate_signal


class ExchangeAdapter(Protocol):
    """Protocol for exchange adapter to fetch candles."""
    
    def get_candles(
        self,
        symbol: str,
        interval: str,
        start_time: datetime,
        end_time: datetime,
    ) -> list[CandleData]:
        """Fetch historical candles."""
        ...


class BacktestResult:
    """Results from a backtest run."""
    
    def __init__(self):
        self.signals: list[Signal] = []
        self.orders: list[Order] = []
        self.fills: list[Fill] = []
        self.start_balance: Decimal = Decimal("0")
        self.end_balance: Decimal = Decimal("0")
        self.total_trades: int = 0
        self.winning_trades: int = 0
        self.losing_trades: int = 0


def run_backtest(
    exchange: ExchangeAdapter,
    symbol: str,
    start_time: datetime,
    end_time: datetime,
    initial_balance: Decimal,
    interval: str = "1h",
) -> BacktestResult:
    """Run a backtest using the strategy.
    
    Args:
        exchange: Exchange adapter for fetching candles
        symbol: Trading symbol
        start_time: Backtest start time
        end_time: Backtest end time
        initial_balance: Starting balance
        interval: Candle interval (default "1h")
        
    Returns:
        BacktestResult with performance metrics
    """
    result = BacktestResult()
    result.start_balance = initial_balance
    result.end_balance = initial_balance
    
    # Fetch historical candles
    candles = exchange.get_candles(symbol, interval, start_time, end_time)
    
    if not candles:
        return result
    
    # Process candles and generate signals
    for i in range(len(candles)):
        candle_window = candles[:i + 1]
        signal = generate_signal(candle_window)
        
        if signal:
            # Create signal with correct symbol (Signal is frozen, so create new instance)
            from ..models import Signal
            signal_with_symbol = Signal(
                symbol=symbol,
                side=signal.side,
                timestamp=signal.timestamp,
                confidence=signal.confidence,
            )
            result.signals.append(signal_with_symbol)
            # TODO: Execute orders based on signals
            # TODO: Track fills and update balance
    
    return result

