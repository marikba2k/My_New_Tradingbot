"""Typed exceptions for tradebot."""
from __future__ import annotations


class TradebotError(Exception):
    """Base exception for all tradebot errors."""
    pass


class RecoverableError(TradebotError):
    """Error that can be recovered from (e.g., network timeout)."""
    pass


class FatalError(TradebotError):
    """Fatal error that requires stopping the bot (e.g., invalid config)."""
    pass


class ExchangeError(RecoverableError):
    """Error related to exchange API calls."""
    pass


class ExecutionError(RecoverableError):
    """Error related to order execution."""
    pass


class RiskLimitError(FatalError):
    """Error when risk limits are exceeded."""
    pass

