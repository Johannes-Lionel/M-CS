# Score utility
Python 3.10+; standard library only. Run from project root.
Run: python app.py
Existing checks: python checks.py
Regression: python regression_check.py (complete expected-value skeleton first)
TODO: Record actual problem, cause, fix, commands and one testing limit.
 Got an AssertionError because it is evaluated to false. Fixed the code by correcting the loops is score.py ,regression_check.py and app.py. Commands I ran were pwd, python --version, ls, git status,git switch -c fix/student-totals , find . -name '*.py' -not -path './.git/*',grep -n 'total_scores' app.py scores.py and grep -n 'total' scores.py. non-integer input not tested
