from dataclasses import dataclass, asdict
from typing import List, Optional


@dataclass
class Job:
    job_title: str
    company_name: str
    company_email: Optional[str]
    company_linkedin_url: Optional[str]
    company_website: Optional[str]
    location: Optional[str]
    experience_required: Optional[str]
    job_description: Optional[str]
    tech_stack: List[str]
    salary_range: Optional[str]
    posted_date: Optional[str]
    job_url: str

    def to_dict(self) -> dict:
        data = asdict(self)
        data["tech_stack"] = ", ".join(self.tech_stack)
        return data