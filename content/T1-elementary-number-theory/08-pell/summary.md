---
title: Summary
---

- Pell's equation is $x^2 - d y^2 = 1$ for a positive non-square $d$ (@def:pell-equation). Its solutions are the numbers $x + y\sqrt d$ of norm 1 in $\mathbb{Z}[\sqrt d]$, and Brahmagupta's composition multiplies them (@prop:pell-composition).
- Every positive solution of $x^2 - d y^2 = \pm 1$ is a convergent of $\sqrt d$, and $p_n^2 - d q_n^2 = (-1)^{n+1} Q_{n+1}$ (@lem:pell-norm-q). The solutions are the convergents $p_{jk-1}/q_{jk-1}$ at the ends of the periods (@thm:pell-from-cf), so a solution always exists (@thm:pell-existence).
- The fundamental solution $\varepsilon = x_1 + y_1\sqrt d$ is the least one (@def:pell-fundamental). All solutions are $\pm\varepsilon^n$ (@thm:pell-all-solutions), and $u_{n+1} = 2x_1 u_n - u_{n-1}$ (@prop:pell-recurrence).
- The chakravala method composes a running triple $a^2 - d b^2 = k$ with $m^2 - d$ and divides by $k^2$ (@prop:pell-chakravala, @alg:pell-chakravala). It reaches the fundamental solution in fewer steps than the continued fraction.
- The negative equation $x^2 - d y^2 = -1$ is solvable exactly when the period of $\sqrt d$ is odd, and then its least solution squares to $\varepsilon$ (@thm:pell-negative). The solutions of $x^2 - d y^2 = N$ fall into finitely many classes with a representative in a bounded window (@prop:pell-general-classes).
- The cattle problem leads to $h^2 - 410286423278424\, t^2 = 1$, whose least solution gives an answer of 206545 digits.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Z}[\sqrt d]$ | the ring of the numbers $x + y \sqrt{d}$ with integers $x$ and $y$ | @sec:pell-composition |
| $N(x + y\sqrt d)$ | the norm $x^2 - d y^2$ of $x + y\sqrt{d}$ | @sec:pell-composition |
| $x_1 + y_1\sqrt d$ | the fundamental solution of $x^2 - d y^2 = 1$, also written $\varepsilon$ | @sec:pell-all |
