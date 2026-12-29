import datetime

def date_range(year: int, month: int | None = None) -> tuple[datetime.date, datetime.date]:
    """Return (start,save) where start is included and end is excluded."""
    