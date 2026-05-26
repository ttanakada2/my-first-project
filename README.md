# my-first-project

A simple Python utility for common string operations.

## Features

- Reverse a string
- Check if a string is a palindrome
- Count word frequency in a text

## Usage

```python
from utils import reverse_string, is_palindrome, word_count

reverse_string("hello")   # "olleh"
is_palindrome("racecar")  # True
word_count("the cat sat on the mat")  # {"the": 2, "cat": 1, ...}
```

## Installation

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
python -m pytest
```
