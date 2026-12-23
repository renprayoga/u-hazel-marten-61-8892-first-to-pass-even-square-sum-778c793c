# First-to-Pass Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/renprayoga/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/renprayoga/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Python 3.13 program (`main.py`, standard library only) that reads the
grader's `/input/<id>.in` line of space-separated integers and writes the
sum of the squares of the even integers to `/output/<id>.out`.

Parity comes from each token's last digit, so odd integers (even
1000-digit ones) are skipped without conversion; even integers use exact
Python big-integer arithmetic. Handles negatives, zero, repeats, and
hundreds of thousands of integers well inside the time limit.
