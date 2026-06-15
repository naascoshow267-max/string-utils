"""A tiny Python utility library for common string operations."""


def reverse(s: str) -> str:
    """Reverse a string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check whether a string is a palindrome (case-insensitive)."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def truncate(s: str, max_len: int) -> str:
    """Truncate a string to max_len characters, appending '...' if truncated."""
    if len(s) <= max_len:
        return s
    return s[:max_len] + "..."
