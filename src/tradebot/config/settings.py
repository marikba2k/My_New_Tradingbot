from __future__ import annotations

from dataclasses import dataclass
import os
from dotenv import load_dotenv


@dataclass(frozen=True)
class AppConfig:
    run_mode: str  # PAPER | DEMO | LIVE
    exchange: str  # BYBIT
    symbol: str
    bybit_api_key: str
    bybit_api_secret: str
    bybit_recv_window: int
    bybit_base_url: str
    kill_switch: bool
    live_trading_enabled: bool

    @staticmethod
    def load() -> "AppConfig":
        load_dotenv()

        run_mode = os.getenv("RUN_MODE", "PAPER").upper().strip()
        exchange = os.getenv("EXCHANGE", "BYBIT").upper().strip()

        symbol = os.getenv("SYMBOL", "BTCUSDT").upper().strip()

        api_key = os.getenv("BYBIT_API_KEY", "").strip()
        api_secret = os.getenv("BYBIT_API_SECRET", "").strip()
        recv_window = int(os.getenv("BYBIT_RECV_WINDOW", "5000").strip())

        kill_switch = os.getenv("KILL_SWITCH", "0").strip() == "1"
        live_trading_enabled = os.getenv("LIVE_TRADING_ENABLED", "0").strip() == "1"

        # Default domain selection (NO guessing: these are explicitly documented)
        # DEMO mainnet REST: https://api-demo.bybit.com  (Bybit Demo Trading Service doc)
        # LIVE mainnet REST: https://api.bybit.com       (Bybit Integration Guidance doc)
        base_url_override = os.getenv("BYBIT_BASE_URL", "").strip()

        if base_url_override:
            base_url = base_url_override
        else:
            if run_mode == "DEMO":
                base_url = "https://api-demo.bybit.com"
            else:
                # PAPER uses no exchange calls by default, but we keep a sane default:
                base_url = "https://api.bybit.com"

        return AppConfig(
            run_mode=run_mode,
            exchange=exchange,
            symbol=symbol,
            bybit_api_key=api_key,
            bybit_api_secret=api_secret,
            bybit_recv_window=recv_window,
            bybit_base_url=base_url,
            kill_switch=kill_switch,
            live_trading_enabled=live_trading_enabled,
        )

    def preflight(self) -> None:
        if self.run_mode not in {"PAPER", "DEMO", "LIVE"}:
            raise ValueError(f"RUN_MODE must be PAPER|DEMO|LIVE, got: {self.run_mode}")

        if self.exchange != "BYBIT":
            raise ValueError(f"Only BYBIT supported in MVP. Got: {self.exchange}")

        if self.run_mode == "LIVE" and not self.live_trading_enabled:
            raise ValueError("LIVE mode blocked: LIVE_TRADING_ENABLED=0")

        # For Step 1, we only need keys when calling DEMO/LIVE endpoints.
        if self.run_mode in {"DEMO", "LIVE"}:
            if not self.bybit_api_key or not self.bybit_api_secret:
                raise ValueError("Missing BYBIT_API_KEY/BYBIT_API_SECRET for DEMO/LIVE mode")
