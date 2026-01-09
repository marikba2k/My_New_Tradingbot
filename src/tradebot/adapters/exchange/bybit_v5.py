from __future__ import annotations

import hashlib
import hmac
import json
import time
from dataclasses import dataclass
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests


@dataclass(frozen=True)
class BybitCredentials:
    api_key: str
    api_secret: str
    recv_window: int = 5000


class BybitV5Client:
    """
    Minimal Bybit V5 REST client with HMAC signing.

    Signing rules (Bybit V5 Integration Guidance):
      - GET:  timestamp + api_key + recv_window + queryString
      - POST: timestamp + api_key + recv_window + jsonBodyString
    """
    def __init__(self, base_url: str, creds: BybitCredentials, session: Optional[requests.Session] = None):
        self.base_url = base_url.rstrip("/")
        self.creds = creds
        self.http = session or requests.Session()

    def _timestamp_ms(self) -> str:
        return str(int(time.time() * 1000))

    def _sign(self, prehash: str) -> str:
        sig = hmac.new(
            self.creds.api_secret.encode("utf-8"),
            prehash.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return sig  # lowercase hex

    def _headers(self, ts_ms: str, signature: str) -> Dict[str, str]:
        return {
            "X-BAPI-API-KEY": self.creds.api_key,
            "X-BAPI-TIMESTAMP": ts_ms,
            "X-BAPI-RECV-WINDOW": str(self.creds.recv_window),
            "X-BAPI-SIGN": signature,
            "Content-Type": "application/json",
        }

    def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        params = params or {}
        query = urlencode(params, doseq=True)
        ts = self._timestamp_ms()
        prehash = f"{ts}{self.creds.api_key}{self.creds.recv_window}{query}"
        sig = self._sign(prehash)

        url = f"{self.base_url}{path}"
        if query:
            url = f"{url}?{query}"

        resp = self.http.get(url, headers=self._headers(ts, sig), timeout=15)
        resp.raise_for_status()
        return resp.json()

    # --- Step 1 endpoint: wallet balance ---
    def get_wallet_balance(self, account_type: str = "UNIFIED", coin: Optional[str] = None) -> Dict[str, Any]:
        params: Dict[str, Any] = {"accountType": account_type}
        if coin:
            params["coin"] = coin
        return self.get("/v5/account/wallet-balance", params=params)
