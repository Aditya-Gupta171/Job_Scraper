import csv
import json
from pathlib import Path
from typing import List

from .models import Job


def export_to_csv(jobs: List[Job], filepath: str) -> None:
    if not jobs:
        print("No jobs to export to CSV.")
        return

    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = list(jobs[0].to_dict().keys())

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for job in jobs:
            writer.writerow(job.to_dict())

    print(f"Saved CSV to {path.resolve()}")


def export_to_json(jobs: List[Job], filepath: str) -> None:
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = [job.to_dict() for job in jobs]
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Saved JSON to {path.resolve()}")