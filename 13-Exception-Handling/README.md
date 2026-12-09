# 13 - Exception Handling

Writing resilient Python code with `try`/`except`/`else`/`finally`, custom
exception hierarchies, exception chaining, and guaranteed resource cleanup.

## Topics Covered

- Catching specific exceptions (`ValueError`, `ZeroDivisionError`, `KeyError`)
- Execution flow across `try`, `except`, `else`, and `finally`
- Custom domain exceptions and `raise ... from exc` chaining
- Context managers (`__enter__`/`__exit__` and `@contextmanager`) for cleanup

## Programs

| File | Level | Description |
| :--- | :--- | :--- |
| [01_try_except_else_finally.py](01_try_except_else_finally.py) | Beginner | Specific exception handling and `else`/`finally` execution trace |
| [02_custom_exceptions_banking.py](02_custom_exceptions_banking.py) | Intermediate | Custom exception hierarchy and `raise ... from` chaining |
| [03_context_managers_and_safe_runner.py](03_context_managers_and_safe_runner.py) | Advanced | Custom context manager resource guard and fault-tolerant batch runner |

## Running the Examples

```bash
python 01_try_except_else_finally.py
python 02_custom_exceptions_banking.py
python 03_context_managers_and_safe_runner.py
```
