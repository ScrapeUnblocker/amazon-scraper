"""Command-line interface for the Amazon scraper.

    amazon-scraper search "wireless headphones" --sort price_asc --out results.json
    amazon-scraper product B08N5WRWNW --marketplace amazon.com
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys

from .scraper import AmazonScraper


def _require_key() -> None:
    if not os.environ.get("SCRAPEUNBLOCKER_KEY"):
        sys.exit(
            "Set SCRAPEUNBLOCKER_KEY (get a free key at https://app.scrapeunblocker.com)"
        )


def _write(data: dict, out: str | None) -> None:
    if not out:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return
    if out.endswith(".csv"):
        rows = data.get("results", [])
        if not rows:
            sys.exit("nothing to write to CSV")
        with open(out, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
    else:
        with open(out, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"wrote {out}")


def _do_search(args: argparse.Namespace) -> dict:
    return AmazonScraper().search(
        args.keyword,
        marketplace=args.marketplace,
        page=args.page,
        sort=args.sort,
        min_price=args.min_price,
        max_price=args.max_price,
        proxy_country=args.country,
    )


def _do_product(args: argparse.Namespace) -> dict:
    return AmazonScraper().product(
        args.asin, marketplace=args.marketplace, proxy_country=args.country
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="amazon-scraper",
        description="Scrape Amazon search results and product data, unblocked.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="search Amazon by keyword")
    s.add_argument("keyword")
    s.add_argument("--marketplace", default="amazon.com")
    s.add_argument("--page", type=int, default=1)
    s.add_argument(
        "--sort",
        default="featured",
        help="featured | price_asc | price_desc | reviews | newest",
    )
    s.add_argument("--min-price", dest="min_price", type=float, default=None)
    s.add_argument("--max-price", dest="max_price", type=float, default=None)
    s.add_argument("--country", default=None, help="proxy country, e.g. US, DE")
    s.add_argument("--out", default=None, help="results.json or results.csv")
    s.set_defaults(func=_do_search)

    p = sub.add_parser("product", help="get one product by ASIN")
    p.add_argument("asin")
    p.add_argument("--marketplace", default="amazon.com")
    p.add_argument("--country", default=None, help="proxy country, e.g. US, DE")
    p.add_argument("--out", default=None)
    p.set_defaults(func=_do_product)

    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    _require_key()
    _write(args.func(args), args.out)


if __name__ == "__main__":
    main()
