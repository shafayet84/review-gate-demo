# Review Gate Demo

This is a small demo of a review gate for code.
Every pull request must pass:

1. Unit tests (pytest)
2. Security scan 1 (Bandit)
3. Security scan 2 (Semgrep)
4. A six-item review checklist
5. One named approval before merge

Everything runs on the GitHub website. You do not need to install anything.

## Files

| File | What it does |
|---|---|
| `app/students.py` | Simple code for student marks |
| `tests/test_students.py` | Unit tests for the code |
| `.github/workflows/review-gate.yml` | Runs the tests and the two scanners |
| `.github/pull_request_template.md` | The six-item review checklist |
| `for_pull_request/login_with_flaws.py` | Code with 5 planted security flaws |
| `for_pull_request/login_fixed.py` | The same code with the 5 flaws fixed |

## The 5 planted flaws

| No. | Flaw | Fix |
|---|---|---|
| 1 | Password written in the code | Read it from the system |
| 2 | `eval` runs any text as code | Use `int()` |
| 3 | SQL made by joining strings | Use `?` in the SQL |
| 4 | Weak MD5 hash | Use SHA-256 |
| 5 | `pickle` loads unknown data | Use JSON |

## Steps

1. Make a new **public** repository on GitHub.
2. Upload all the files. (On Ubuntu, press Ctrl+H to see the hidden `.github` folder.)
3. Open the **Actions** tab. The first run should pass (green).
4. Go to **Settings > Branches** and protect `main`:
   - Require a pull request before merging
   - Require 1 approval
   - Require status checks to pass (pick the three jobs)
5. Make a new branch and add `app/login.py` with the code from `login_with_flaws.py`. Open a pull request.
6. The scanners should fail (red). Check the review checklist and write down the time.
7. In the same branch, replace `app/login.py` with the code from `login_fixed.py`. The checks should pass (green).
8. Re-run the jobs a few times to get more timings.
9. Take screenshots of each step.
