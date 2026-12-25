---
title: Summary
---

- The entropy $H(X) = \sum p(x) \log(1/p(x))$ is the mean surprise, in bits. It depends only on the chances (@def:entr-entropy).
- Gibbs' inequality: $\sum p \log(1/p) \le \sum p \log(1/q)$ if $q \ge 0$ has a total of at most 1, with equality only for $q = p$ if the left side is finite (@lem:entr-gibbs).
- On a finite alphabet $0 \le H(X) \le \log |\mathcal{X}|$. The bounds belong to sure laws and to uniform laws (@thm:entr-bounds). On a countable alphabet $H$ can be $\infty$.
- Chain rule: $H(X, Y) = H(X) + H(Y \mid X)$, also for $n$ variables and with a condition (@thm:entr-chain-rule).
- $H(X \mid Y) \le H(X)$, with equality exactly for independent variables (@thm:entr-conditioning). A single value of $Y$ can still increase the entropy.
- $H(X_1, \ldots, X_n) \le \sum H(X_i)$ (@cor:entr-subadditivity), and $H(f(X)) \le H(X)$ (@prop:entr-functions).
- Names, continuity, more choices and the grouping rule fix the formula up to a factor $c > 0$ (@thm:entr-uniqueness).
- A mixture has at least the mean of the entropies (@thm:entr-concave), and at most $h(\lambda)$ more (@prop:entr-mixing).
- If $H(p)$ is finite, the least mean number of fair flips that makes a letter with the law $p$ lies in $[H(p), H(p) + 2)$ (@thm:entr-coins).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{X}$ | an alphabet, a nonempty finite set of letters | @sec:entr-variables |
| $p(x)$, $p(y \mid x)$ | the law of $X$, and the conditional law of $Y$ given $X = x$ | @sec:entr-variables |
| $x^n$, $x_i^j$ | the word $x_1 \ldots x_n$, and its part from place $i$ to place $j$ | @sec:entr-variables |
| $H(X)$, $H(p)$ | the entropy of a variable or of a law, in bits | @sec:entr-entropy |
| $h(p)$ | the binary entropy function of a number $p$ in $[0, 1]$ | @sec:entr-entropy |
| $H(X, Y)$ | the joint entropy | @sec:entr-chain-rule |
| $H(Y \mid X)$ | the conditional entropy of $Y$ given $X$ | @sec:entr-chain-rule |
