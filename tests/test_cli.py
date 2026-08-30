"""Tests for the CLI argument parser (offline, no API calls)."""
from amazon_scraper.cli import build_parser


def test_search_defaults() -> None:
    args = build_parser().parse_args(["search", "headphones"])
    assert args.cmd == "search"
    assert args.keyword == "headphones"
    assert args.marketplace == "amazon.com"
    assert args.sort == "featured"


def test_product_marketplace() -> None:
    args = build_parser().parse_args(
        ["product", "B08N5WRWNW", "--marketplace", "amazon.co.uk"]
    )
    assert args.cmd == "product"
    assert args.asin == "B08N5WRWNW"
    assert args.marketplace == "amazon.co.uk"
