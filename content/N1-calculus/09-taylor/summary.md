---
title: Summary
---

- The Taylor polynomial $T_n(x) = \sum_{k \le n} f^{(k)}(a)(x - a)^k/k!$ is the only polynomial of degree at most $n$ with the same derivatives as $f$ at $a$ up to the order $n$ (@def:taylor-polynomial). The remainder is $R_n = f - T_n$ (@def:taylor-remainder).
- If $f$ is $n + 1$ times differentiable, then $R_n(x) = f^{(n+1)}(\xi)(x - a)^{n+1}/(n+1)!$ for some $\xi$ between $a$ and $x$ (@thm:taylor-lagrange). The Cauchy form is $R_n(x) = f^{(n+1)}(\xi)(x - \xi)^n (x - a)/n!$ (@thm:taylor-cauchy).
- If $|f^{(n+1)}| \le M$ between $a$ and $x$, then $|R_n(x)| \le M |x - a|^{n+1}/(n+1)!$ (@cor:tay-bound). This gives $e$, square roots and the values of $\sin$ with a proved error.
- If $f'(c) = 0$ and $f''(c) > 0$, then $c$ is a strict local minimum; if $f''(c) < 0$, a strict local maximum (@thm:second-derivative-test). If $f''(c) = 0$, the test says nothing.
- $f(x) = o(g(x))$ as $x \to a$ means that $f$ is small compared with $g$ near $a$ (@def:little-o-at-point). If $f^{(n)}(a)$ exists, then $f(x) = T_n(x) + o\big((x - a)^n\big)$ (@thm:taylor-peano), and $T_n$ is the only polynomial of degree at most $n$ with this property (@prop:taylor-uniqueness).
- The function $\exp(-1/x^2)$ is smooth, and all its derivatives at 0 are 0 (@ex:tay-flat). Its Taylor series at 0 converges, but not to the function.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_{n}$ | the Taylor polynomial of degree $n$ of $f$ at $a$ | @sec:tay-polynomial |
| $R_{n}$ | the remainder $f - T_n$ | @sec:tay-polynomial |
| $o(g)$ | a function that is small compared with $g$ near a point | @sec:tay-little-o |
| $O(g)$ | a function that is at most a constant times $g$ near a point | @sec:tay-little-o |
