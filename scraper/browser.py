import time
from contextlib import contextmanager

import undetected_chromedriver as uc
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .config import ScraperConfig


class Browser:
    def __init__(self, config: ScraperConfig):
        self.config = config
        self.driver = self._create_driver()

    def _create_driver(self):
        options = Options()

        if self.config.headless:
            options.add_argument("--headless=new")

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-extensions")
        options.add_argument("--window-size=1400,900")

        driver = uc.Chrome(options=options)

        driver.implicitly_wait(self.config.implicit_wait)

        return driver

    def get(self, url: str):
        print(f"[Browser] Navigating to: {url}")
        self.driver.get(url)
        time.sleep(7)

    def wait_for_css(self, css_selector: str, timeout: int = 20):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, css_selector))
        )

    def wait_for_all_css(self, css_selector: str, timeout: int = 20):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, css_selector))
        )

    def scroll_to_bottom(self, pause: float = 1.0):
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        while True:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(pause)
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

    def close(self):
        try:
            self.driver.quit()
        except Exception:
            pass


@contextmanager
def browser_context(config: ScraperConfig):
    br = Browser(config)
    try:
        yield br
    finally:
        br.close()