# Python Learning & Practice Repository

A structured collection of 45 practical, PEP 8 compliant Python programs
covering fundamentals, built-in data structures, functional patterns,
object-oriented design, file I/O, exception handling, standard library modules,
and algorithmic problem solving.

Every topic directory includes its own documentation (`README.md`) and three
progressive examples (**Beginner**, **Intermediate**, and **Advanced**) with
input validation, edge-case handling, and self-verifying sample runs.

---

## Table of Contents

- [Learning Roadmap](#learning-roadmap)
- [Curriculum & Topic Index](#curriculum--topic-index)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Author](#author)

---

## Learning Roadmap

Follow this four-phase progression to build strong Python fluency from the
ground up:

1. **Phase 1 — Core Foundations (`01` to `04`)**
   - Variables, dynamic types, safe casting, and operators
   - Decision-making with `if`/`elif`/`else` and `match`/`case`
   - Iteration patterns (`for`, `while`, `for...else`, nested loops)
   - String manipulation, formatting, ciphers, and regex parsing
2. **Phase 2 — Built-in Data Structures (`05` to `08`)**
   - Lists, comprehensions, matrices, and sliding-window techniques
   - Immutable tuples, coordinate records, and `NamedTuple` rankings
   - Sets, set algebra, duplicate detection, and `frozenset` RBAC diffs
   - Dictionaries, frequency maps, grouping, and recursive deep merges
3. **Phase 3 — Abstraction & Design (`09` to `11`)**
   - Functions, `*args`/`**kwargs`, closures, and custom decorators
   - Recursion, divide-and-conquer, backtracking, and memoization
   - Object-oriented design: encapsulation, inheritance, ABCs, and dataclasses
4. **Phase 4 — Applied Python & Algorithms (`12` to `15`)**
   - File handling: UTF-8 text, CSV aggregation, and JSON configs via `pathlib`
   - Resilient error handling, custom exception hierarchies, and context managers
   - Standard library mastery (`collections`, `itertools`, `argparse`)
   - Classic algorithmic problem solving (Two Sum, Intervals, LRU Cache, Dijkstra)

---

## Curriculum & Topic Index

| # | Topic | Focus Areas | Documentation |
| :-: | :--- | :--- | :--- |
| 01 | **Python Basics** | Variables, types, operators, unit conversion | [01-Python-Basics/README.md](01-Python-Basics/README.md) |
| 02 | **Conditional Statements** | Branching, leap years, tax brackets, `match`/`case` | [02-Conditional-Statements/README.md](02-Conditional-Statements/README.md) |
| 03 | **Loops** | Patterns, prime sieve, Armstrong, Collatz, binary guess | [03-Loops/README.md](03-Loops/README.md) |
| 04 | **Strings** | Slugs, palindromes, anagrams, Caesar cipher, log parser | [04-Strings/README.md](04-Strings/README.md) |
| 05 | **Lists** | Stats, comprehensions, dedup, matrices, sliding window | [05-Lists/README.md](05-Lists/README.md) |
| 06 | **Tuples** | Unpacking, 2D geometry, `NamedTuple` leaderboard | [06-Tuples/README.md](06-Tuples/README.md) |
| 07 | **Sets** | Set algebra, duplicate finder, pangrams, `frozenset` RBAC | [07-Sets/README.md](07-Sets/README.md) |
| 08 | **Dictionaries** | CRUD, word frequency, grouping, inventory, deep merge | [08-Dictionaries/README.md](08-Dictionaries/README.md) |
| 09 | **Functions** | `*args`/`**kwargs`, closures, composition, decorators | [09-Functions/README.md](09-Functions/README.md) |
| 10 | **Recursion** | Factorial, fast power, binary search, backtracking, DP | [10-Recursion/README.md](10-Recursion/README.md) |
| 11 | **Object-Oriented Programming** | Classes, inheritance, polymorphism, ABCs, dataclasses | [11-OOP/README.md](11-OOP/README.md) |
| 12 | **File Handling** | UTF-8 text I/O, CSV reports, JSON config via `pathlib` | [12-File-Handling/README.md](12-File-Handling/README.md) |
| 13 | **Exception Handling** | `try`/`except`/`else`/`finally`, custom errors, context managers | [13-Exception-Handling/README.md](13-Exception-Handling/README.md) |
| 14 | **Modules & Stdlib** | `math`, `datetime`, `collections`, `itertools`, `argparse` | [14-Modules/README.md](14-Modules/README.md) |
| 15 | **Problem Solving** | Two Sum, parentheses, intervals, LRU cache, Dijkstra | [15-Problem-Solving/README.md](15-Problem-Solving/README.md) |

---

## Repository Structure

```text
new-repo/
├── 01-Python-Basics/
├── 02-Conditional-Statements/
├── 03-Loops/
├── 04-Strings/
├── 05-Lists/
├── 06-Tuples/
├── 07-Sets/
├── 08-Dictionaries/
├── 09-Functions/
├── 10-Recursion/
├── 11-OOP/
├── 12-File-Handling/
├── 13-Exception-Handling/
├── 14-Modules/
├── 15-Problem-Solving/
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- Python **3.10+** (required for `match`/`case` structural pattern matching and PEP 604 `X | Y` union types; verified on Python 3.13)

### Running Any Program

Each file is self-contained and includes sample outputs and built-in assertions:

```bash
python 01-Python-Basics/01_variables_and_data_types.py
python 15-Problem-Solving/03_lru_cache_and_dijkstra.py
```

### Verifying All Programs

Run every script across all 15 modules:

```bash
# PowerShell (Windows)
Get-ChildItem -Recurse -Filter *.py | ForEach-Object { python $_.FullName; if (-not $?) { exit 1 } }
```

```bash
# Bash (Linux / macOS)
find . -name "*.py" -not -path "./.git/*" -exec python3 {} \;
```

---

## Author

**Nirav Vala**
GitHub: [@codebynv](https://github.com/codebynv)

## Program execution and assertion review

Before treating the practice collection as verified:

- Run scripts from a clean terminal and confirm their documented invocation works.
- Check that built-in assertions test meaningful expected values rather than only repeating the implementation.
- Include edge cases for empty collections, repeated values, and invalid input where relevant.
- Keep examples deterministic so the same command produces the same result.
- Ensure scripts that create files write to a documented location and do not overwrite unrelated user data.
