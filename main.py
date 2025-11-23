import argparse

from scraper.browser import browser_context
from scraper.config import ScraperConfig
from scraper.hirist_scraper import HiristScraper
from scraper.exporters import export_to_csv, export_to_json


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Hirist.tech job scraper using undetected-chromedriver"
    )
    parser.add_argument(
        "--keyword",
        type=str,
        default="Python Developer",
        help="Job keyword to search for (default: 'Python Developer')",
    )
    parser.add_argument(
        "--location",
        type=str,
        default=None,
        help="Location to filter by (optional)",
    )
    parser.add_argument(
        "--max-jobs",
        type=int,
        default=30,
        help="Maximum number of jobs to scrape (default: 30)",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    config = ScraperConfig(
        keyword=args.keyword,
        location=args.location,
        max_jobs=args.max_jobs,
        headless=args.headless,
    )

    with browser_context(config) as br:
        scraper = HiristScraper(browser=br, config=config)
        jobs = scraper.scrape_jobs()

    if not jobs:
        print("No jobs scraped. Nothing to export.")
        return

    export_to_csv(jobs, "data/hirist_jobs.csv")
    export_to_json(jobs, "data/hirist_jobs.json")


if __name__ == "__main__":
    main()