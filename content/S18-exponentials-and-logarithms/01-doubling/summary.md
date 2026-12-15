---
title: Summary
---

1. On the chessboard, square $n$ holds $2^{n-1}$ grains, and squares 1 to $n$ hold $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ grains. The proof doubles the sum and subtracts.
2. The estimate $2^{10} = 1024 \approx 10^3$ gives the size of a power of 2 quickly.
3. A quantity grows by the factor $b > 1$, or decays by the factor $b$ with $0 < b < 1$, when each value is $b$ times the value before it. With the initial value $a$, the value after $n$ steps is $a \cdot b^n$.
4. Ratio test: positive values have the form $a \cdot b^n$ exactly when the ratio of each value to the value before it is the same number $b$. Linear rules have equal differences instead.
5. A growth of $p$ % per step has the factor $1 + \frac{p}{100}$, and a decrease of $p$ % has the factor $1 - \frac{p}{100}$. The factors of several steps multiply; the percents do not add.
6. A decay never reaches 0, but it falls below every positive level. For halving, $\left(\frac12\right)^n \le \frac{1}{n + 1}$.
7. Inequality of Bernoulli: $(1 + r)^n \ge 1 + nr$ for $r \ge -1$ and every whole number $n \ge 0$.
8. Growth by a factor $b > 1$ overtakes every growth by a fixed amount: $b^n > c + dn$ for all large $n$.
9. The rule $a \cdot b^t$ works for every integer time $t$. Negative $t$ is the past, and $b^{-t} = \left(\frac1b\right)^t$, so a decay is a growth read backwards.
10. A step $k$ times as long has the factor $b^k$. A shorter step needs a root of $b$, which Chapter 2 defines.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Q_n$ | the value of a quantity after $n$ steps; with the initial value $a$ and the factor $b$, $Q_n = a \cdot b^n$ | @sec:dbl-growth-factor |
