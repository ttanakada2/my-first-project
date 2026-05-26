def reverse_string(s):
    return s[::-1]


def is_palindrome(s):
    return s == s[::-1]


def word_count(text):
    words = text.lower().split()
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts
