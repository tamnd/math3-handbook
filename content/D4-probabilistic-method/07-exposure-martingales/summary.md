---
title: Summary
---

- The edge and the vertex exposure martingales of a function $f$ of $G(n, p)$ reveal the pairs or the vertices one at a time. They are Doob martingales, and a Lipschitz $f$ gives steps of size at most 1.
- The bounded differences inequality: if a change of the coordinate $k$ changes $f$ by at most $c_k$, then each tail of $f - \mathbb{E}f$ at $t$ is at most $e^{-2t^2/C}$ with $C = \sum_k c_k^2$. For graphs it gives windows of the size $\sqrt{N}$ for edge Lipschitz and $\sqrt{n}$ for vertex Lipschitz functions.
- For $p = n^{-\alpha}$ with $\alpha > 5/6$, whp small sets span 3-colorable graphs, and $\chi(G(n, p))$ takes one of four consecutive values whp.
- The independence number of $G(n, p)$ lies within $O(\sqrt{n})$ of its mean, and a set of measure at least $\varepsilon$ in a product space has all but $\varepsilon$ of the measure within the Hamming distance $\sqrt{2N \ln(1/\varepsilon)}$.
- Talagrand's inequality: $\mathbb{P}(A) \, \mathbb{P}(d_T(\xi, A) \ge t) \le e^{-t^2/4}$, with no $N$ in the bound. A certifiable function that is Lipschitz has tails of the scale $\sqrt{m}$ around its median $m$.
- The longest increasing subsequence $L_n$ of a random permutation has $\mathbb{E} L_n \ge \sqrt{n}$ and a median at most $3\sqrt{n}$, and it lies within $s n^{1/4}$ of its median with probability at least $1 - 4e^{-s^2/16}$ for $0 < s \le n^{1/4}$. Its true spread has the order $n^{1/6}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d_H(x, A)$ | the Hamming distance from a point $x$ to a set $A$ | @sec:expo-applications |
| $d_T(x, A)$ | the convex distance from a point $x$ to a set $A$ | @sec:expo-talagrand |
| $L_n$ | the length of a longest increasing subsequence of a random permutation of $[n]$ | @sec:expo-lis |
