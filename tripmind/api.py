from __future__ import annotations
import json
import logging
import time
from typing import Dict, Any, Tuple
import requests
from .config import MOCK_API_URL, REQUEST_TIMEOUT_SECONDS, MAX_RETRIES

log = logging.getLogger(__name__)

def _backoff(retry_index: int) -> float:
    # 0→0.5s, 1→1s, 2→2s, capped at 4s
    return min(0.5 * (2 ** retry_index), 4.0)

def call_ai_api(query: str) -> Tuple[bool, str]:
    """
    Calls the mock AI API.

    Returns (ok, answer_or_error).
    """
    payload: Dict[str, Any] = {"query": query}
    for attempt in range(MAX_RETRIES + 1):
        try:
            resp = requests.post(
                MOCK_API_URL,
                json=payload,
                timeout=REQUEST_TIMEOUT_SECONDS,
                headers={"Content-Type": "application/json"},
            )
            if 500 <= resp.status_code < 600:
                raise requests.RequestException(f"Server {resp.status_code}")

            if resp.status_code != 200:
                return False, f"HTTP {resp.status_code}: {resp.text}"

            data = resp.json()
            # Expect exactly {"answer": "..."}
            answer = data.get("answer")
            if not isinstance(answer, str):
                return False, "Malformed response: missing 'answer' string"
            return True, answer

        except (requests.Timeout, requests.ConnectionError, requests.RequestException) as e:
            if attempt < MAX_RETRIES:
                delay = _backoff(attempt)
                log.warning("API call failed (%s). Retrying in %.1fs…", e, delay)
                time.sleep(delay)
                continue
            return False, f"Request failed after retries: {e}"
        except json.JSONDecodeError:
            return False, "Malformed JSON from server"

    return False, "Unknown error"
