"""Core Amazon scraping logic on top of the ScrapeUnblocker API."""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Any

from scrapeunblocker import Client, ServerError


class AmazonScraper:
    """Scrape Amazon search results and product pages as structured JSON.

    The ScrapeUnblocker API handles the anti-bot layer, browser rendering and
    proxies, so you get clean fields instead of a "Robot Check" page.

    Args:
        api_key: your ScrapeUnblocker key. If omitted, the SCRAPEUNBLOCKER_KEY
            environment variable is used.
        attempts: how many times to retry a request that hits Amazon's bot wall.
        delay: seconds to wait between retries.
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        attempts: int = 4,
        delay: float = 1.5,
    ) -> None:
        self._client = Client(api_key=api_key)
        self._attempts = attempts
        self._delay = delay

    def _retry(self, fn: Callable[[], Any]) -> Any:
        """Amazon occasionally serves a bot wall (HTTP 502) to a single request.
        Each retry goes out through a fresh exit, so a couple of attempts almost
        always gets through. The last error is raised if they all fail."""
        last: Exception | None = None
        for _ in range(self._attempts):
            try:
                return fn()
            except ServerError as exc:
                last = exc
                time.sleep(self._delay)
        assert last is not None
        raise last

    def search(
        self,
        keyword: str,
        *,
        marketplace: str = "amazon.com",
        page: int = 1,
        sort: str = "featured",
        min_price: float | None = None,
        max_price: float | None = None,
        proxy_country: str | None = None,
    ) -> dict:
        """Search Amazon and return the result cards as JSON.

        sort: featured | price_asc | price_desc | avg_review | newest
        """
        data = self._retry(
            lambda: self._client.amazon_search(
                keyword,
                marketplace=marketplace,
                page=page,
                sort=sort,
                min_price=min_price,
                max_price=max_price,
                proxy_country=proxy_country,
            )
        )
        return {"keyword": keyword, "marketplace": marketplace, **_as_dict(data)}

    def product(
        self,
        asin: str,
        *,
        marketplace: str = "amazon.com",
        proxy_country: str | None = None,
    ) -> dict:
        """Return full data for one product by ASIN."""
        data = self._retry(
            lambda: self._client.amazon_product(
                asin=asin,
                marketplace=marketplace,
                proxy_country=proxy_country,
            )
        )
        return _as_dict(data)


def _as_dict(data: Any) -> dict:
    """The SDK returns parsed JSON already; wrap a bare list for a stable shape."""
    if isinstance(data, dict):
        return data
    return {"results": data}


def search(keyword: str, **kwargs: Any) -> dict:
    """Convenience wrapper: one-off search with a fresh client."""
    return AmazonScraper().search(keyword, **kwargs)


def product(asin: str, **kwargs: Any) -> dict:
    """Convenience wrapper: one-off product lookup with a fresh client."""
    return AmazonScraper().product(asin, **kwargs)
