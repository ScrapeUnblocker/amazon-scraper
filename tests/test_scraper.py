"""Unit tests for the scraper logic.

These mock the ScrapeUnblocker client, so they run offline and never spend API
credit - they check our retry + shaping logic, not the live API.
"""

from unittest.mock import MagicMock

import pytest
from scrapeunblocker import ServerError

from amazon_scraper.scraper import AmazonScraper, _as_dict


def _scraper_with_client(client: MagicMock) -> AmazonScraper:
    scraper = AmazonScraper.__new__(AmazonScraper)
    scraper._client = client
    scraper._attempts = 3
    scraper._delay = 0
    return scraper


def test_as_dict_wraps_list() -> None:
    assert _as_dict([{"a": 1}]) == {"results": [{"a": 1}]}
    assert _as_dict({"results": []}) == {"results": []}


def test_search_adds_keyword_and_marketplace() -> None:
    client = MagicMock()
    client.amazon_search.return_value = {"results": [{"asin": "X"}]}
    scraper = _scraper_with_client(client)

    out = scraper.search("phone", marketplace="amazon.de")

    assert out["keyword"] == "phone"
    assert out["marketplace"] == "amazon.de"
    assert out["results"] == [{"asin": "X"}]


def test_retry_recovers_after_bot_wall() -> None:
    client = MagicMock()
    client.amazon_search.side_effect = [
        ServerError("502 bot wall", status_code=502),
        {"results": [{"asin": "OK"}]},
    ]
    scraper = _scraper_with_client(client)

    out = scraper.search("laptop")

    assert out["results"] == [{"asin": "OK"}]
    assert client.amazon_search.call_count == 2


def test_retry_gives_up_and_raises() -> None:
    client = MagicMock()
    client.amazon_search.side_effect = ServerError("502", status_code=502)
    scraper = _scraper_with_client(client)

    with pytest.raises(ServerError):
        scraper.search("tv")
    assert client.amazon_search.call_count == 3
