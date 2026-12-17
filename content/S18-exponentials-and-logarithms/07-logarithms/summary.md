---
title: Summary
---

1. For $b > 0$ with $b \ne 1$, the equation $b^x = y$ has exactly one real solution when $y > 0$, and none when $y \le 0$. A search by decimals finds the solution, and each step of the search compares two whole powers: $b^{p/q} < y$ if and only if $b^p < y^q$.
2. The logarithm $\log_b y$ is the exponent $x$ with $b^x = y$. It exists for $y > 0$ only. A logarithm is an exponent: $\log_2 8 = 3$ because $2^3 = 8$.
3. The power and the logarithm undo each other: $b^{\log_b y} = y$ for $y > 0$, and $\log_b b^x = x$ for every real $x$. In particular $\log_b 1 = 0$ and $\log_b b = 1$.
4. The common logarithm is $\log y = \log_{10} y$, and $\log 10^k = k$. A whole number $n$ has $k + 1$ digits, where $k$ is the whole part of $\log n$. So $2^{100}$, with $\log 2^{100} = 30.10\ldots$, has 31 digits.
5. The natural logarithm is $\ln y = \log_e y$. Since $b^h = e^{h \ln b}$, the slope of $y = b^x$ at $(0, 1)$ is $\ln b$: about $0.693$ for the base 2.
6. The logarithmic function $x \mapsto \log_b x$ is the inverse of $x \mapsto b^x$. Its domain is all $x > 0$, and its range is all real numbers. Its graph is the mirror image of the graph of $b^x$ in the line $y = x$, and it passes through $(1, 0)$ and $(b, 1)$.
7. For $b > 1$ the logarithm is increasing, falls without bound near the vertical asymptote $x = 0$, and rises without bound, but slowly. Since $\log_{1/b} x = -\log_b x$, a base between 0 and 1 gives a decreasing logarithm.
8. Comparisons of integer powers catch a logarithm between fractions: $3^2 > 2^3$ and $3^5 < 2^8$ give $\frac{3}{2} < \log_2 3 < \frac{8}{5}$.
9. The number $\log_2 3$ is not a fraction, since $2^p = 3^q$ would make an even number equal to an odd one. So no chain of musical fifths closes to a whole number of octaves.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\log_b y$ | the logarithm of $y$ to the base $b$: the exponent $x$ with $b^x = y$ | @sec:logd-definition |
| $\log y$ | the common logarithm, $\log_{10} y$ | @sec:logd-common-natural |
| $\ln y$ | the natural logarithm, $\log_e y$ | @sec:logd-common-natural |
