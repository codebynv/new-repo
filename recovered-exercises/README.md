# Recovered Historical Python Exercises (Jan–Jun 2026)

This directory preserves authentic personal Python practice exercises recovered
from local filesystem backups on the author's machine, with their original file
contents intact and original modification timestamps preserved in Git author
dates.

## Source & Evidence

- **Local Source Directory**: `C:\Users\Nirav\Downloads\SKIILS\AI ML\Python Programming`
- **Verification Basis**:
  - Preserved NTFS `CreationTime` and `LastWriteTime` metadata in the range
    `2026-01-01` through `2026-08-01`.
  - Authentic personal study comments and notes written by Nirav Vala.
  - Verified not to duplicate files in any other GitHub repository.
- **Excluded Candidates (Extended Local Audit)**:
  - `10_strings.py/01_string.py` (`2026-07-17 19:39:33`): excluded because its
    only difference from a 3-line template was a trailing stray `d`.
  - `07_operators/precedence.py` & `prectice que/two.py` (created `2026-06-26`,
    modified `2026-10-04`): excluded due to ambiguous post-August modification
    timestamps (exact June 26 byte state cannot be separated from October 4 edits).
  - `30_Days_of_Python/02_Day_Variables_builtin_functions/variables.py`
    (`2026-02-02`): third-party repository (`Asabeneh/30-Days-Of-Python`) with
    only a single deleted leading blank line.
  - `SKIILS/AI ML/LEC/Day - *.zip` (`2026-05-11`), `other/01 - Introduction.zip`,
    and `C:\Users\Nirav\n8n-workflows` (`2026-01-20`): third-party course/repo
    downloads, not personal Python exercises.

## Verification Summary

- **Syntax (`py_compile`)**: 42 / 42 recovered `.py` files compiled cleanly.
- **Execution (`timeout=3s`)**: 29 non-interactive scripts passed with exit code
  `0`; 13 interactive scripts using `input()` were skipped from execution.

## Recovered Commits by Verified Date

| Author Date | Commit | Files Recovered | Summary |
| :--- | :--- | :---: | :--- |
| `2026-01-05` | `c639716` | 1 | `one-shot/Lecture-2/Day22.py` (multi-line strings) |
| `2026-02-02` | `425e897` | 1 | `one-shot/Lecture-2/Day25.py` (string indexing) |
| `2026-05-09` | `37fc9d7` | 4 | `one-shot/Lecture-1/Day8.py`, `Day9.py`, `Day11.py`, `Day13.py` |
| `2026-06-25` | `238f6bf` | 7 | `one-shot` `Day1`, `Day4`, `Day5`, `Day23`, `DAY24`, `Day29`, `Day30` |
| `2026-06-26` | `b40d07a` | 7 | `codebynv-practice` variables, comments, operators, `one.py` |
| `2026-06-27` | `2102b62` | 4 | `codebynv-practice` typecasting & `three.py` |
| `2026-06-28` | `cebf2b3` | 18 | `codebynv-practice` conditionals, loops, and `for.py`–`eleven.py` |

## Unverified Dates

All other dates between **January 1, 2026 and August 1, 2026** had no reliable
local or GitHub evidence of unpushed work for `codebynv/new-repo` and are
intentionally left without fabricated commits.
