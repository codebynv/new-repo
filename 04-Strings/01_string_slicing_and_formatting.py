"""String slicing, URL slug creation, and character classification counts.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    to_slug("  Python 3.13: Basics & Beyond! ") -> "python-3-13-basics-beyond"
    count_vowels_consonants("Hello World") -> (3, 7)
"""

import re


def to_slug(text: str) -> str:
    """Convert arbitrary text into a lowercase hyphenated URL slug."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    cleaned = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return cleaned


def count_vowels_consonants(text: str) -> tuple[int, int]:
    """Count ASCII vowels and consonants in a string, ignoring non-letters."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    vowels_set = set("aeiou")
    vowels = 0
    consonants = 0
    for ch in text.lower():
        if "a" <= ch <= "z":
            if ch in vowels_set:
                vowels += 1
            else:
                consonants += 1
    return vowels, consonants


def mask_sensitive_tail(value: str, visible_chars: int = 4) -> str:
    """Mask all but the trailing `visible_chars` characters of a string."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    if isinstance(visible_chars, bool) or not isinstance(visible_chars, int):
        raise TypeError("visible_chars must be an integer")
    if visible_chars < 0:
        raise ValueError("visible_chars cannot be negative")
    if len(value) <= visible_chars:
        return value
    masked_len = len(value) - visible_chars
    if visible_chars == 0:
        return "*" * len(value)
    return "*" * masked_len + value[-visible_chars:]


def main() -> None:
    """Demonstrate string slicing, slugs, character counts, and masking."""
    sample = "  Python 3.13: Basics & Beyond! "
    slug = to_slug(sample)
    assert slug == "python-3-13-basics-beyond"

    v, c = count_vowels_consonants("Hello, World!")
    assert (v, c) == (3, 7)

    masked = mask_sensitive_tail("4111111111114242", visible_chars=4)
    assert masked == "************4242"
    assert mask_sensitive_tail("abc", visible_chars=4) == "abc"

    print("Slug:", slug)
    print(f"Vowels/Consonants in 'Hello, World!': {v} vowels, {c} consonants")
    print("Masked card:", masked)


if __name__ == "__main__":
    main()
