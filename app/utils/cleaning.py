import re
from typing import Optional


def normalize_salary(raw_salary: str | None) -> tuple[Optional[int], Optional[int]]:
    """Parse salary text to monthly min/max salary in CNY.

    Supports examples: "10k-15k", "15K", "8k以下".
    """
    if not raw_salary:
        return None, None

    text = raw_salary.strip().lower().replace("/月", "")
    nums = re.findall(r"\d+(?:\.\d+)?", text)
    if not nums:
        return None, None

    values = [int(float(x) * 1000) if "k" in text else int(float(x)) for x in nums]

    if len(values) == 1:
        return values[0], values[0]
    return min(values[0], values[1]), max(values[0], values[1])


def normalize_text(value: str | None) -> str:
    if not value:
        return ""
    return re.sub(r"\s+", " ", value).strip()
