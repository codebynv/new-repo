# 09 - Functions

Modular reusable logic in Python: parameter kinds, `*args`/`**kwargs`,
closures, higher-order functions, and custom decorators.

## Topics Covered

- Positional, keyword, and default parameters (avoiding mutable default bugs)
- Variadic `*args` and `**kwargs` signatures
- First-class functions, closures, `functools.partial`, and pipelines
- Custom decorators (`@timer`, `@retry`, `@validate_positive`) with `functools.wraps`

## Programs

| File | Level | Description |
| :--- | :--- | :--- |
| [01_parameters_args_and_kwargs.py](01_parameters_args_and_kwargs.py) | Beginner | Parameter styles, safe defaults, `*args`, and `**kwargs` |
| [02_closures_and_higher_order.py](02_closures_and_higher_order.py) | Intermediate | Closures, function composition pipelines, and `partial` |
| [03_decorators_and_memoization.py](03_decorators_and_memoization.py) | Advanced | Custom decorators with `wraps`, retry logic, and `lru_cache` |

## Running the Examples

```bash
python 01_parameters_args_and_kwargs.py
python 02_closures_and_higher_order.py
python 03_decorators_and_memoization.py
```
