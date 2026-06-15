# string-utils

A tiny Python utility libary for common string operations.

## Functions

- `reverse(s)` — reverses a string
- `is_palindrome(s)` — checks wether a string is a palindrome
- `truncate(s, max_len)` — truncates a string to a maximum lenght with ellipsis

## Usage

```python
from string_utils import reverse, is_palindrome, truncate

reverse("hello")         # "olleh"
is_palindrome("racecar") # True
truncate("Hello world", 5)  # "Hello..."
```

## Instalation

```bash
pip install string-utils
```
