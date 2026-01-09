from __future__ import annotations

import argparse
import logging
import sys

from tradebot.config.settings import AppConfig
from tradebot.core.logging import setup_logging
from tradebot.adapters.exchange.bybit_v5 import BybitCredentials, BybitV5Client


log = logging.getLogger("tradebot")


def cmd_bybit_balance(cfg: AppConfig, coin: str | None) -> int:
    if cfg.run_mode == "PAPER":
        log.error("RUN_MODE=PAPER: balance check is skipped (no exchange connectivity in PAPER). Set RUN_MODE=DEMO to test demo connectivity.")
        return 2

    client = BybitV5Client(
        base_url=cfg.bybit_base_url,
        creds=BybitCredentials(
            api_key=cfg.bybit_api_key,
            api_secret=cfg.bybit_api_secret,
            recv_window=cfg.bybit_recv_window,
        ),
    )

    resp = client.get_wallet_balance(account_type="UNIFIED", coin=coin)
    ret_code = resp.get("retCode")
    if ret_code != 0:
        log.error(f"Bybit API error: retCode={ret_code} retMsg={resp.get('retMsg')} resp={resp}")
        return 1

    result = resp.get("result", {})
    log.info(f"Connectivity OK. base_url={cfg.bybit_base_url} accountType=UNIFIED coin={coin or 'ALL'}")
    log.info(f"Wallet balance snapshot: {result}")
    return 0


def main(argv: list[str] | None = None) -> int:
    setup_logging(level="INFO")
    parser = argparse.ArgumentParser(prog="tradebot")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("bybit:balance", help="Check Bybit demo/mainnet connectivity by fetching wallet balance")
    p.add_argument("--coin", default=None, help="Optional coin filter, e.g. USDT")

    args = parser.parse_args(argv)

    cfg = AppConfig.load()
    try:
        cfg.preflight()
    except Exception as e:
        log.error(f"Preflight failed: {e}")
        return 2

    if args.cmd == "bybit:balance":
        return cmd_bybit_balance(cfg, args.coin)

    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
