---
title: Summary
---

- Euclid's algorithm on $a$ and $b$ gives the expansion $a/b = [a_0; a_1, \dots, a_n]$ (@alg:cfr-expand). The rational numbers are exactly the numbers with a finite expansion, and each has exactly two (@prop:cfr-rational-finite).
- The convergents $p_n/q_n$ follow the recurrence $p_n = a_n p_{n-1} + p_{n-2}$, $q_n = a_n q_{n-1} + q_{n-2}$ (@thm:cfr-recurrence). The identity $p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}$ (@prop:cfr-determinant) gives Bézout's identity and the solutions of $ax - by = c$.
- For irrational $x$ the expansion is infinite, the convergents alternate around $x$ (@prop:cfr-alternating), and $1/(q_n(q_n + q_{n+1})) < |x - p_n/q_n| < 1/(q_n q_{n+1})$ (@thm:cfr-error).
- The convergents are the best approximations of $x$ (@thm:cfr-best-approximation). Every fraction with $|x - p/q| < 1/(2q^2)$ is a convergent (@thm:cfr-legendre-criterion), and $\sqrt 5$ is the best constant in $|x - p/q| < 1/(c q^2)$ (@prop:cfr-hurwitz). The nearest fraction with a bounded denominator is a convergent or an intermediate fraction (@alg:cfr-best).
- An expansion is periodic exactly when $x$ is a quadratic irrational (@prop:cfr-euler-periodic, @thm:cfr-lagrange-periodic), and purely periodic exactly when $x$ is reduced (@prop:cfr-galois). So $\sqrt d = [a_0; \overline{a_1, \dots, a_{k-1}, 2a_0}]$ with a palindrome before $2a_0$, computed in integers by @prop:cfr-sqrt-algorithm.
- The expansion of $e$ has the pattern $1, 2k, 1$, that of $\pi$ has no known pattern, and the partial quotients of almost all numbers follow the Gauss-Kuzmin law (@prop:cfr-gauss-kuzmin).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[a_0; a_1, \dots, a_n]$ | the continued fraction $a_0 + 1/(a_1 + 1/(\dots + 1/a_n))$ | @sec:cfr-finite |
| $x_k$ | the $k$-th complete quotient of $x$, with $x = [a_0; a_1, \dots, a_{k-1}, x_k]$ | @sec:cfr-finite |
| $p_n/q_n$ | the $n$-th convergent of a continued fraction, in lowest terms | @sec:cfr-convergents |
| $x'$ | the conjugate $(P - \sqrt d)/Q$ of the quadratic irrational $x = (P + \sqrt d)/Q$ | @sec:cfr-periodic |
| $\overline{a_m, \dots, a_{m+k-1}}$ | the period of a periodic continued fraction | @sec:cfr-periodic |
