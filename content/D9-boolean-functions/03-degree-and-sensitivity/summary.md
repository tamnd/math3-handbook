---
title: Summary
---

- A decision tree reads bits until it knows the value, and $D(f)$ is its least depth. A certificate is a set of bits that fixes the value. Then $C(f) \le D(f) \le C^0(f) C^1(f)$ and $\deg f \le D(f)$ (@prop:dsen-certificates).
- The sensitivity $s(f)$ counts the bits that change the value at one point, and the block sensitivity $\mathrm{bs}(f)$ counts disjoint blocks of bits. They satisfy $s \le \mathrm{bs} \le C \le s \cdot \mathrm{bs}$ (@prop:dsen-block), and the mean of $s(f, x)$ is $\mathbf{I}[f]$.
- A Boolean function of degree $d \ge 1$ has coefficients in $2^{1-d} \mathbb{Z}$ (@prop:dsen-granularity) and depends on at most $d 2^{d-1}$ bits (@thm:dsen-nisan-szegedy).
- A polynomial of degree $d$ that is bounded by 1 on $[-1, 1]$ has a slope of at most $d^2$ there (@thm:dsen-markov). With a mean over the layers, this gives $\mathrm{bs}(f) \le 2 (\deg f)^2$ (@thm:dsen-degree-bs) and $D(f) \le 16 (\deg f)^8$ (@cor:dsen-depth-degree).
- Huang's matrix $A_n$ puts signs on the edges of $Q_n$ so that $A_n^2 = nI$. Its eigenvalues are $\pm \sqrt{n}$, each $2^{n-1}$ times (@lem:dsen-signed-matrix).
- Every set of $2^{n-1} + 1$ vertices of $Q_n$ has a vertex with at least $\sqrt{n}$ neighbours in the set (@thm:dsen-huang), and $\lceil \sqrt{n} \rceil$ is reached (@prop:dsen-sharp).
- By the lemma of Gotsman and Linial (@lem:dsen-gotsman-linial), this gives $s(f) \ge \sqrt{\deg f}$ and $\mathrm{bs}(f) \le 2 s(f)^4$ (@thm:dsen-sensitivity). So $s$, $\mathrm{bs}$, $C$, $D$ and $\deg$ are all within powers of each other.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D(f)$ | the least depth of a decision tree that computes $f$ | @sec:dsen-trees |
| $C(f, x)$ | the smallest size of a certificate of $f$ at $x$ | @sec:dsen-trees |
| $C(f)$ | the certificate complexity, the largest $C(f, x)$ | @sec:dsen-trees |
| $C^0(f)$ | the largest $C(f, x)$ over the points with $f(x) = 1$ | @sec:dsen-trees |
| $C^1(f)$ | the largest $C(f, x)$ over the points with $f(x) = -1$ | @sec:dsen-trees |
| $x^{\oplus B}$ | the point $x$ with the signs of the coordinates in $B$ changed | @sec:dsen-sensitivity |
| $s(f, x)$ | the number of sensitive coordinates of $f$ at $x$ | @sec:dsen-sensitivity |
| $s(f)$ | the sensitivity of $f$, the largest $s(f, x)$ | @sec:dsen-sensitivity |
| $\mathrm{bs}(f)$ | the block sensitivity of $f$ | @sec:dsen-sensitivity |
| $\deg f$ | the Fourier degree of $f$ | @sec:dsen-degree |
| $T_d$ | the Chebyshev polynomial with $T_d(\cos \theta) = \cos d\theta$ | @sec:dsen-markov |
| $A_n$ | Huang's signed matrix of $Q_n$ | @sec:dsen-signs |
| $\lambda_i(A)$ | the eigenvalue number $i$ of a real symmetric matrix, in decreasing order | @sec:dsen-huang |
| $h(n)$ | the least largest degree in a set of $2^{n-1} + 1$ vertices of $Q_n$ | @sec:dsen-opening |
