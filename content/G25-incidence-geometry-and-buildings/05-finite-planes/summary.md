---
title: Summary
---

- The incidence matrix $A$ of a plane of order $n$ satisfies $A A^{\mathsf T} = A^{\mathsf T} A = n I + J$ and $|\det A| = (n + 1) n^{n(n + 1)/2}$ (@prop:fnpl-matrix). So a collineation fixes as many points as lines (@cor:fnpl-orbits). A polarity of a plane of order $n$ has $n + 1$ absolute points if $n$ is not a square (@thm:fnpl-absolute).
- If $n \equiv 1$ or $2 \pmod 4$ and a plane of order $n$ exists, then $n$ is a sum of two squares (@thm:fnpl-bruck-ryser). The proof uses only @lem:fnpl-four-squares and @lem:fnpl-two-squares. It excludes $6, 14, 21, 22, 30, 33, 38$ up to $40$ (@cor:fnpl-excluded).
- An arc has at most $n + 1$ points if $n$ is odd and at most $n + 2$ if $n$ is even (@prop:fnpl-arc-bound). For even $n$ all tangents of an oval pass through one point, the nucleus, and an oval with its nucleus is a hyperoval (@thm:fnpl-nucleus). Each conic of $\mathbf{P}^2(\mathbb{F}_q)$ is an oval (@prop:fnpl-conic-oval).
- For odd $q$ each oval of $\mathbf{P}^2(\mathbb{F}_q)$ is a conic (@thm:fnpl-segre). The proof uses @lem:fnpl-wilson and Segre's @lem:fnpl-tangents. For $q \ge 8$ even there are ovals that are not conics (@prop:fnpl-pointed-conic).
- Each $\mathbf{P}^d(\mathbb{F}_q)$ has a Singer cycle, a collineation that moves all points in one cycle (@thm:fnpl-singer). Cyclic planes of order $n$ are the same as planar difference sets modulo $n^2 + n + 1$ (@prop:fnpl-cyclic-plane).
- If $p$ divides $n$, then $p D$ is a translate of each planar difference set $D$ of order $n$ (@thm:fnpl-multiplier). So there is no cyclic plane of order $10$ (@cor:fnpl-cyclic-ten), nor of order $12$ or $15$.
- If $p$ divides $n$ exactly once, the code $C_p(\Pi)$ has the dimension $(n^2 + n + 2)/2$ (@thm:fnpl-code). Its smallest words are the multiples of the lines. For $p = 2$ a word of weight $n + 2$ with $\sigma(c) = 0$ is a hyperoval (@thm:fnpl-weight).
- The binary code of a plane of order $10$ has the dimension $56$, and its weights are $0$ or $3$ modulo $4$ (@cor:fnpl-ten-code). A computer search over the words of weight $12$, $15$, $16$ and $19$ shows that no plane of order $10$ exists (@thm:fnpl-ten). This theorem is stated and not proved here.
- The planes of order $2$, $3$ and $4$ are unique (@thm:fnpl-small). For the orders $5$, $7$ and $8$ this is also known, and there are four planes of order $9$. Whether each finite plane has a prime power order is open on 2026-12-31.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A$ | the incidence matrix, with a row for each line and a column for each point | @sec:fnpl-matrix |
| $v$ | the number $n^2 + n + 1$ of points of a plane of order $n$ | @sec:fnpl-matrix |
| $J$ | the $v \times v$ matrix with all entries $1$ | @sec:fnpl-matrix |
| $\mathbf{1}$ | the column vector with all entries $1$ | @sec:fnpl-matrix |
| $\pi$ | a polarity of a plane | @sec:fnpl-matrix |
| $C_0$ | the conic $y^2 = x z$ of $\mathbf{P}^2(\mathbb{F}_q)$ | @sec:fnpl-ovals |
| $D + j$ | the translate of a set $D$ of integers modulo $v$ | @sec:fnpl-singer |
| $p D$ | the set of the elements $p d$ modulo $v$ for $d \in D$ | @sec:fnpl-singer |
| $T(x)$ | the sum $1 + x + \dots + x^{v - 1}$ in $\mathbb{Z}[x]/(x^v - 1)$ | @sec:fnpl-singer |
| $C_p(\Pi)$ | the code of the plane $\Pi$ over $\mathbb{F}_p$ | @sec:fnpl-code |
| $\chi_L$ | the word of a line $L$, its row in $A$ | @sec:fnpl-code |
| $\mathrm{wt}(c)$ | the weight of a word, the number of its nonzero coordinates | @sec:fnpl-code |
| $\sigma(c)$ | the sum $\sum_L a_L$ for a word $c = \sum_L a_L \chi_L$ | @sec:fnpl-code |
| $\hat C$ | the extended code, spanned by the words $(\chi_L, 1)$ | @sec:fnpl-code |
| $w_k$ | the number of words of weight $k$ in the code of a plane of order $10$ | @sec:fnpl-ten |
