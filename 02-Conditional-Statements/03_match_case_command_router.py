"""Command router using Python 3.10+ structural pattern matching (match/case).

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    route_command(["add", "10", "5"]) -> "Result: 15.0"
    route_command(["div", "10", "0"]) -> "Error: division by zero"
    route_command(["status"]) -> "System status: healthy"
"""


def route_command(tokens: list[str]) -> str:
    """Parse and execute tokenized CLI commands via match/case with guards.

    Supported commands:
        - add|sub|mul|div <a> <b>
        - greet <name>
        - status
        - help
    """
    if not isinstance(tokens, list):
        raise TypeError("tokens must be a list of strings")

    match [token.strip() for token in tokens if token.strip()]:
        case []:
            return "Error: empty command"
        case ["help"] | ["?"]:
            return "Commands: add|sub|mul|div <a> <b>, greet <name>, status"
        case ["status"]:
            return "System status: healthy"
        case ["greet", name] if name.isalpha():
            return f"Hello, {name.title()}!"
        case ["greet", _]:
            return "Error: name must contain alphabetic characters only"
        case ["add" | "sub" | "mul" | "div" as op, raw_a, raw_b]:
            try:
                a = float(raw_a)
                b = float(raw_b)
            except ValueError:
                return f"Error: invalid numeric operands ({raw_a}, {raw_b})"

            match op:
                case "add":
                    return f"Result: {a + b}"
                case "sub":
                    return f"Result: {a - b}"
                case "mul":
                    return f"Result: {a * b}"
                case "div" if b == 0:
                    return "Error: division by zero"
                case "div":
                    return f"Result: {a / b}"
        case [unknown, *_]:
            return f"Error: unknown command '{unknown}'"
    return "Error: unhandled command"


def main() -> None:
    """Run command-routing assertions and display outputs."""
    cases = [
        (["add", "10", "5"], "Result: 15.0"),
        (["div", "10", "0"], "Error: division by zero"),
        (["greet", "nirav"], "Hello, Nirav!"),
        (["greet", "123"], "Error: name must contain alphabetic characters only"),
        (["status"], "System status: healthy"),
        ([], "Error: empty command"),
        (["fly", "high"], "Error: unknown command 'fly'"),
    ]

    for tokens, expected in cases:
        actual = route_command(tokens)
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"
        print(f"{tokens} -> {actual}")


if __name__ == "__main__":
    main()
