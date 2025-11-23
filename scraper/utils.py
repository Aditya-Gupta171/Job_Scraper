from typing import List


TECH_KEYWORDS = [
    "python", "django", "flask", "fastapi",
    "javascript", "typescript", "react", "angular", "vue",
    "node.js", "nodejs", "express",
    "java", "spring", "spring boot",
    "c#", ".net", "dotnet",
    "c++", "golang", "go",
    "aws", "azure", "gcp", "google cloud",
    "docker", "kubernetes",
    "mysql", "postgresql", "mongodb", "redis",
    "rest", "graphql",
]


def extract_tech_stack(text: str) -> List[str]:
    text_lower = text.lower()
    found = []
    for tech in TECH_KEYWORDS:
        if tech in text_lower:
            found.append(tech)
    seen = set()
    unique = []
    for t in found:
        if t not in seen:
            seen.add(t)
            unique.append(t)
    return unique