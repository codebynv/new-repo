"""Palindrome checker, anagram verifier, and Caesar cipher utility.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    is_palindrome("A man, a plan, a canal: Panama") -> True
    are_anagrams("Listen", "Silent") -> True
    caesar_cipher("Hello, World!", 3) -> "Khoor, Zruog!"
"""


def is_palindrome(text: str) -> bool:
    """Check if text is a palindrome ignoring case and non-alphanumerics."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    normalized = [ch.lower() for ch in text if ch.isalnum()]
    return normalized == normalized[::-1]


def are_anagrams(first: str, second: str) -> bool:
    """Determine whether two strings are anagrams ignoring spaces and case."""
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError("Both inputs must be strings")

    norm_first = sorted(ch.lower() for ch in first if ch.isalnum())
    norm_second = sorted(ch.lower() for ch in second if ch.isalnum())
    return norm_first == norm_second


def caesar_cipher(text: str, shift: int) -> str:
    """Shift ASCII letters by `shift` positions while preserving case/symbols."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    normalized_shift = shift % 26
    result: list[str] = []

    for ch in text:
        if "a" <= ch <= "z":
            base = ord("a")
            result.append(chr((ord(ch) - base + normalized_shift) % 26 + base))
        elif "A" <= ch <= "Z":
            base = ord("A")
            result.append(chr((ord(ch) - base + normalized_shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)


def main() -> None:
    """Run string algorithm assertions and sample output."""
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Python") is False
    assert is_palindrome("") is True

    assert are_anagrams("Listen", "Silent") is True
    assert are_anagrams("Astronomer", "Moon starer") is True
    assert are_anagrams("Hello", "World") is False

    encoded = caesar_cipher("Hello, World!", 3)
    decoded = caesar_cipher(encoded, -3)
    assert encoded == "Khoor, Zruog!"
    assert decoded == "Hello, World!"

    panama_ok = is_palindrome("A man, a plan, a canal: Panama")
    print("Palindrome check ('Panama'):", panama_ok)
    print("Anagram check ('Listen'/'Silent'):", are_anagrams("Listen", "Silent"))
    print(f"Caesar(+3): {encoded} -> Decoded: {decoded}")


if __name__ == "__main__":
    main()
