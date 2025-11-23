from dataclasses import dataclass

HIRIST_BASE_URL = "https://www.hirist.tech"  

@dataclass
class ScraperConfig:
    keyword: str = "Python Developer"
    location: str | None = None
    max_jobs: int = 50
    headless: bool = False  
    implicit_wait: int = 5
    page_load_timeout: int = 30  