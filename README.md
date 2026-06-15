# string-utils

A tiny Python utility library for common string operations.

## Functions

- `reverse(s)` — reverses a string
- `is_palindrome(s)` — checks whether a string is a palindrome
- `truncate(s, max_len)` — truncates a string to a maximum length with ellipsis

## Usage

```python
from string_utils import reverse, is_palindrome, truncate

reverse("hello")         # "olleh"
is_palindrome("racecar") # True
truncate("Hello world", 5)  # "Hello..."
```

## Installation

```bash
pip install string-utils
```
