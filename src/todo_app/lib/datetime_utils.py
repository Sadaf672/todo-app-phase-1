"""
Utility functions for date and time operations.

This module provides helper functions for date/time parsing, formatting,
and calculations used throughout the application.
"""
from datetime import datetime, timedelta
from typing import Optional


def parse_datetime_string(datetime_str: str) -> Optional[datetime]:
    """
    Parse a datetime string into a datetime object.

    Supports multiple formats:
    - ISO format: YYYY-MM-DDTHH:MM:SS
    - ISO format with timezone: YYYY-MM-DDTHH:MM:SS+HH:MM
    - Common formats: YYYY-MM-DD HH:MM:SS, MM/DD/YYYY HH:MM:SS

    Args:
        datetime_str: String representation of a datetime

    Returns:
        Parsed datetime object, or None if parsing fails
    """
    if not datetime_str:
        return None

    # List of supported formats to try
    formats = [
        "%Y-%m-%dT%H:%M:%S",      # ISO format
        "%Y-%m-%dT%H:%M:%S.%f",   # ISO format with microseconds
        "%Y-%m-%dT%H:%M:%S%z",    # ISO format with timezone
        "%Y-%m-%d %H:%M:%S",      # Common format
        "%m/%d/%Y %H:%M:%S",      # US format
        "%d/%m/%Y %H:%M:%S",      # EU format
        "%Y-%m-%d",               # Date only
        "%m/%d/%Y",               # US date only
        "%d/%m/%Y",               # EU date only
    ]

    for fmt in formats:
        try:
            return datetime.strptime(datetime_str, fmt)
        except ValueError:
            continue

    # If none of the formats worked, return None
    return None


def format_datetime_for_display(dt: Optional[datetime]) -> str:
    """
    Format a datetime object for display purposes.

    Args:
        dt: Datetime object to format

    Returns:
        Formatted string representation of the datetime
    """
    if not dt:
        return ""

    return dt.strftime("%Y-%m-%d %H:%M")


def is_overdue(dt: Optional[datetime]) -> bool:
    """
    Check if a datetime is in the past (overdue).

    Args:
        dt: Datetime object to check

    Returns:
        True if the datetime is in the past, False otherwise
    """
    if not dt:
        return False

    return dt <= datetime.now()


def add_time_units(dt: datetime, unit: str, value: int) -> datetime:
    """
    Add time units to a datetime.

    Args:
        dt: Base datetime
        unit: Time unit ('days', 'weeks', 'months', 'years')
        value: Number of units to add

    Returns:
        New datetime with added time units
    """
    if unit == 'days':
        return dt + timedelta(days=value)
    elif unit == 'weeks':
        return dt + timedelta(weeks=value)
    elif unit == 'months':
        # For months, use the same logic as in recurring_service
        from ..services.recurring_service import calculate_next_month_date
        result = dt
        for _ in range(value):
            result = calculate_next_month_date(result)
        return result
    elif unit == 'years':
        try:
            # Try to add the year directly
            return dt.replace(year=dt.year + value)
        except ValueError:
            # Handle leap year edge case (Feb 29 + 1 year = Feb 28)
            return dt.replace(year=dt.year + value, day=28)
    else:
        raise ValueError(f"Unsupported time unit: {unit}")


def get_time_until(dt: datetime) -> str:
    """
    Get a human-readable string representing time until a datetime.

    Args:
        dt: Future datetime

    Returns:
        Human-readable time string
    """
    if not dt:
        return ""

    now = datetime.now()
    if dt <= now:
        return "Overdue"

    diff = dt - now
    days = diff.days
    hours, remainder = divmod(diff.seconds, 3600)
    minutes, _ = divmod(remainder, 60)

    if days > 0:
        return f"{days}d {hours}h"
    elif hours > 0:
        return f"{hours}h {minutes}m"
    else:
        return f"{minutes}m"