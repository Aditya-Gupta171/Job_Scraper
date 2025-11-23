from __future__ import annotations

import time
from typing import List

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException

from .browser import Browser
from .config import HIRIST_BASE_URL, ScraperConfig
from .models import Job
from .utils import extract_tech_stack


class HiristScraper:
    def __init__(self, browser: Browser, config: ScraperConfig):
        self.browser = browser
        self.config = config

    def _build_list_page_url(self, page: int) -> str:
        """
        Use Hirist product jobs listing with pagination.
        Example: https://www.hirist.tech/product-jobs?page=1&source=homepage
        """
        return f"{HIRIST_BASE_URL}/product-jobs?page={page}&source=homepage"

    def _collect_job_links_from_page(self) -> List[str]:
        """
        Collect all job detail URLs from the current results page.
        Uses the job card container + inner <a> as selector.
        """
        job_links: List[str] = []
        try:

            cards = self.browser.wait_for_all_css(
                "div.MuiBox-root.mui-style-bq23jk a",
                timeout=20,
            )
        except TimeoutException:
            print("No job cards found on this page.")
            return job_links

        for card in cards:
            href = card.get_attribute("href")
            if href:
                job_links.append(href)

        return list(dict.fromkeys(job_links))

    def get_all_job_links(self) -> List[str]:
        """
        Go through paginated product-jobs pages until max_jobs or no more jobs.
        """
        collected: List[str] = []
        page = 1

        while len(collected) < self.config.max_jobs:
            url = self._build_list_page_url(page)
            print(f"Opening list page {page}: {url}")
            self.browser.get(url)
            time.sleep(3)

            page_links = self._collect_job_links_from_page()
            print(f"Found {len(page_links)} job links on page {page}.")
            if not page_links:
                print("No more jobs found; stopping pagination.")
                break

            for link in page_links:
                if link not in collected:
                    collected.append(link)
                if len(collected) >= self.config.max_jobs:
                    break

            if len(collected) >= self.config.max_jobs:
                break

            page += 1  

        print(f"Total job links collected: {len(collected)}")
        return collected

    def _safe_get_text(self, by: By, selector: str) -> str | None:
        try:
            el = self.browser.driver.find_element(by, selector)
            text = el.text.strip()
            return text or None
        except NoSuchElementException:
            return None

    def _safe_get_attr(self, by: By, selector: str, attr: str) -> str | None:
        try:
            el = self.browser.driver.find_element(by, selector)
            value = el.get_attribute(attr)
            if value:
                value = value.strip()
            return value or None
        except NoSuchElementException:
            return None

    def parse_job_page(self, url: str) -> Job | None:
        """
        Open one job detail page and parse fields into a Job object.
        Uses real Hirist selectors based on actual HTML structure.
        """
        print(f"Parsing job: {url}")
        self.browser.get(url)
        time.sleep(3)

        job_title = (
            self._safe_get_text(By.CSS_SELECTOR, "h1.mui-style-1w5uyqa")
            or "Unknown Title"
        )

        
        company_name = (
            self._safe_get_text(By.CSS_SELECTOR, "span[data-testid='company-name'] a")
            or "Unknown Company"
        )

        location = self._safe_get_text(By.CSS_SELECTOR, "span[data-testid='company-location']")

        experience_required = self._safe_get_text(By.CSS_SELECTOR, "span[data-testid='experience']")

        posted_date = self._safe_get_text(By.CSS_SELECTOR, "p[data-testid='job-posted-on'] span")

        job_description = self._safe_get_text(
            By.CSS_SELECTOR, "div[data-testid='job-description-container']"
        )

        tech_stack_elements = []
        try:
            tech_elements = self.browser.driver.find_elements(
                By.CSS_SELECTOR, "div[data-testid='job-header-main'] a"
            )
            tech_stack_elements = [el.text.strip() for el in tech_elements if el.text.strip()]
        except NoSuchElementException:
            pass

        tech_from_desc = extract_tech_stack(job_description or "")
        tech_stack = list(dict.fromkeys(tech_stack_elements + tech_from_desc)) 

        salary_range = None  
        company_email = self._safe_get_attr(By.CSS_SELECTOR, "a[href^='mailto:']", "href")
        if company_email and company_email.startswith("mailto:"):
            company_email = company_email.replace("mailto:", "").strip()

        company_linkedin_url = self._safe_get_attr(
            By.CSS_SELECTOR, "a[href*='linkedin.com']", "href"
        )
        company_website = self._safe_get_attr(
            By.CSS_SELECTOR, "a[href*='www.'][target='_blank']:not([href*='hirist'])", "href"
        )

        return Job(
            job_title=job_title,
            company_name=company_name,
            company_email=company_email,
            company_linkedin_url=company_linkedin_url,
            company_website=company_website,
            location=location,
            experience_required=experience_required,
            job_description=job_description,
            tech_stack=tech_stack,
            salary_range=salary_range,
            posted_date=posted_date,
            job_url=url,
        )

    def scrape_jobs(self) -> List[Job]:
        job_links = self.get_all_job_links()
        jobs: List[Job] = []

        for i, link in enumerate(job_links, start=1):
            try:
                job = self.parse_job_page(link)
                if job:
                    jobs.append(job)
                    print(f"[{i}/{len(job_links)}] Parsed: {job.job_title} at {job.company_name}")
            except Exception as e:
                print(f"Error parsing {link}: {e}")

        print(f"Successfully scraped {len(jobs)} jobs.")
        return jobs