"""ExecutionEngine Protocol."""
from __future__ import annotations
from abc import ABC, abstractmethod

from ..domain.models import Signal, OrderIntent, Order, Fill


class ExecutionEngine(ABC):
    """Abstract base class for order execution engines."""
    
    @abstractmethod
    def execute_signal(self, signal: Signal) -> Order | None:
        """Execute a trading signal.
        
        Args:
            signal: Trading signal to execute
            
        Returns:
            Placed order, or None if execution failed
        """
        pass
    
    @abstractmethod
    def execute_intent(self, intent: OrderIntent) -> Order | None:
        """Execute an order intent.
        
        Args:
            intent: Order intent to execute
            
        Returns:
            Placed order, or None if execution failed
        """
        pass
    
    @abstractmethod
    def get_fills(self, order_id: str) -> list[Fill]:
        """Get fills for an order.
        
        Args:
            order_id: Order ID
            
        Returns:
            List of fills for the order
        """
        pass

