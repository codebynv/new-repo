"""Structured try / except / else / finally exception handling patterns.

Level: Beginner
Author: Nirav Vala

Sample Output:
    parse_and_divide('20', '4')
        -> {'status': 'ok', 'result': 5.0, 'events': ['try', 'else', 'finally']}
    parse_and_divide('20', '0')
        -> {'status': 'error', 'error': 'Cannot divide by zero', ...}
"""

from typing import Any


def parse_and_divide(raw_num: str, raw_den: str) -> dict[str, Any]:
    """Parse two numeric strings and divide, recording try/else/finally flow."""
    events: list[str] = ["try"]
    try:
        numerator = float(raw_num)
        denominator = float(raw_den)
        quotient = numerator / denominator
    except ValueError:
        events.append("except")
        return {"status": "error", "error": "Invalid numeric input", "events": events}
    except ZeroDivisionError:
        events.append("except")
        return {"status": "error", "error": "Cannot divide by zero", "events": events}
    else:
        events.append("else")
        return {"status": "ok", "result": quotient, "events": events}
    finally:
        events.append("finally")


def main() -> None:
    """Demonstrate exception paths and guaranteed finally execution."""
    ok_res = parse_and_divide("20", "4")
    zero_res = parse_and_divide("20", "0")
    bad_res = parse_and_divide("abc", "2")

    assert ok_res == {
        "status": "ok",
        "result": 5.0,
        "events": ["try", "else", "finally"],
    }
    assert zero_res["error"] == "Cannot divide by zero"
    assert zero_res["events"] == ["try", "except", "finally"]
    assert bad_res["error"] == "Invalid numeric input"

    print("Success case:", ok_res)
    print("Zero divisor:", zero_res)
    print("Bad literal :", bad_res)


if __name__ == "__main__":
    main()
