"""Local simulator (no real orders)."""
from __future__ import annotations
from datetime import datetime
from decimal import Decimal
import uuid

from ...domain.models import Signal, OrderIntent, Order, Fill
from ...ports.execution import ExecutionEngine
from ...core.time import Clock, SystemClock


class PaperExecutionEngine(ExecutionEngine):
    """Paper trading execution engine (simulates orders without real execution)."""
    
    def __init__(self, clock: Clock | None = None):
        """Initialize paper execution engine.
        
        Args:
            clock: Clock for timestamp generation (defaults to SystemClock)
        """
        self._clock = clock or SystemClock()
        self._orders: dict[str, Order] = {}
        self._fills: dict[str, list[Fill]] = {}
    
    def execute_signal(self, signal: Signal) -> Order | None:
        """Execute a trading signal (paper trading).
        
        Args:
            signal: Trading signal to execute
            
        Returns:
            Simulated order, or None if execution failed
        """
        # Convert signal to order intent (simplified)
        # In real implementation, this would use risk management to size the order
        intent = OrderIntent(
            symbol=signal.symbol,
            side=signal.side,
            quantity=Decimal("0.001"),  # Placeholder
            order_type="MARKET",
        )
        return self.execute_intent(intent)
    
    def execute_intent(self, intent: OrderIntent) -> Order | None:
        """Execute an order intent (paper trading).
        
        Args:
            intent: Order intent to execute
            
        Returns:
            Simulated order
        """
        order_id = str(uuid.uuid4())
        now = self._clock.now()
        
        order = Order(
            order_id=order_id,
            symbol=intent.symbol,
            side=intent.side,
            quantity=intent.quantity,
            order_type=intent.order_type,
            price=intent.price,
            status="FILLED",  # Paper trading fills immediately
            timestamp=now,
        )
        
        self._orders[order_id] = order
        
        # Simulate immediate fill for market orders
        if intent.order_type == "MARKET":
            fill = Fill(
                fill_id=str(uuid.uuid4()),
                order_id=order_id,
                symbol=intent.symbol,
                side=intent.side,
                quantity=intent.quantity,
                price=intent.price or Decimal("0"),  # Placeholder
                timestamp=now,
            )
            if order_id not in self._fills:
                self._fills[order_id] = []
            self._fills[order_id].append(fill)
        
        return order
    
    def get_fills(self, order_id: str) -> list[Fill]:
        """Get fills for an order.
        
        Args:
            order_id: Order ID
            
        Returns:
            List of fills for the order
        """
        return self._fills.get(order_id, [])

