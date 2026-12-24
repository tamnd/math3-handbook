---
title: Summary
---

- If $\phi(0) \ne 0$, the equation $T = x \, \phi(T)$ has exactly one solution $T$ with $T(0) = 0$, and the iteration $T_{j+1} = x \, \phi(T_j)$ fixes one more coefficient at each step. A series $F$ with $F(0) = 0$ and $F'(0) \ne 0$ has a compositional inverse, the solution of $T = x \, \phi(T)$ with $\phi = w/F(w)$.
- The Lagrange inversion formula: $[x^n] \, T = \frac{1}{n} [w^{n-1}] \, \phi(w)^n$, and $[x^n] \, T^k = \frac{k}{n} [w^{n-k}] \, \phi(w)^n$. One proof uses formal Laurent series: the residue of a derivative is 0, and the residue of $F'/F$ is the order of $F$.
- The Łukasiewicz word of a plane forest lists the numbers of children in preorder. By the cycle lemma, a word with the letters $c_i \ge 0$ and the sum $n - k$ has exactly $k$ rotations that are words of forests of $k$ trees. So the forests with $n_i$ nodes with $i$ children number $\frac{k}{N}\binom{N}{n_0, n_1, \dots}$, and this proves Lagrange's formula again.
- The $m$-ary trees with $n$ internal nodes number $C^{(m)}_n = \frac{1}{(m - 1)n + 1}\binom{mn}{n}$, the Fuss-Catalan numbers. A uniform random plane tree comes from a uniform word and its good rotation.
- From $T = x \, e^T$: there are $n^{n-1}$ rooted labelled trees on $[n]$, $n^{n-2}$ trees, $k \, n^{n-k-1}$ forests with the roots $1, \dots, k$, and $\binom{n-2}{d_1 - 1, \dots, d_n - 1}$ trees with the degrees $d_i$.
- The Lagrange-Bürmann formula: $[x^n] \, H(T) = \frac{1}{n}[w^{n-1}] \, H'(w)\phi(w)^n$, and $[x^n] \, H(T)/(1 - x\phi'(T)) = [w^n] \, H(w)\phi(w)^n$. It gives the $n^n$ mappings, the connected mappings, Abel's identity and the series $W(x) = \sum_n (-n)^{n-1} x^n/n!$ of the Lambert W function.
- The size $N$ of a Galton-Watson tree has the pgf $T = x \, \phi(T)$, and Dwass's formula $\mathbb{P}(N = n) = \frac{k}{n}\mathbb{P}(S_n = n - k)$ is Lagrange's formula. For a critical law with a finite variance $\sigma^2 > 0$ that is not concentrated on a lattice $d\mathbb{Z}$ with $d > 1$, we have $\mathbb{P}(N = n) \sim n^{-3/2}/(\sigma\sqrt{2\pi})$. The geometric law conditioned on $N = n$ gives a uniform plane tree.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[w^{-1}]$ | the formal residue, the coefficient of $w^{-1}$ in a formal Laurent series | @sec:lgi-formula |
| $W(x)$ | the Lambert $W$ function, the inverse of $w e^w$ | @sec:lgi-burmann |
