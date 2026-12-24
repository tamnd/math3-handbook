---
title: Summary
---

- A metric on a set $X$ is a function $d$ with $d(x, y) \ge 0$, with equality only for $x = y$, with $d(x, y) = d(y, x)$, and with the triangle inequality $d(x, z) \le d(x, y) + d(y, z)$ (@def:ms-metric-space). A metric space is a set with a metric. The reverse triangle inequality $|d(x, z) - d(y, z)| \le d(x, y)$ follows (@prop:ms-reverse-triangle).
- One set carries many metrics. The plane has $d_1$, $d_2$ and $d_\infty$, with $d_\infty \le d_2 \le d_1 \le 2 d_\infty$. Each set has the discrete metric, each part of a metric space is a subspace, and the sphere has the great-circle distance.
- The spaces $\ell^1$, $\ell^2$ and $\ell^\infty$ of sequences, and the space $B(X)$ of bounded functions with the uniform distance, are metric spaces (@thm:ms-cauchy-schwarz-sequences, @thm:ms-uniform-distance). On $C[a, b]$ the area between two graphs is a metric too.
- The Hamming distance counts the places where two words differ, and the edit distance counts the edits that turn one string into another (@thm:ms-edit-distance). A table computes the edit distance in time proportional to $mn$ (@alg:ms-edit-distance). A code with minimum distance $2e + 1$ corrects $e$ errors, and the packing bound limits its size (@thm:ms-packing-bound).
- The $p$-adic distance $|x - y|_p$ on $\mathbb{Q}$ is an ultrametric. In an ultrametric space each triangle is isosceles, each point of a ball is a centre of it, and two balls are disjoint or nested (@thm:ms-ultrametric-balls).
- The open and closed balls $B(x, r)$ and $\overline{B}(x, r)$ take many shapes. A set is bounded when it lies in a ball, which holds exactly when its diameter is finite. The distance $d(x, A)$ from a point to a set satisfies $|d(x, A) - d(y, A)| \le d(x, y)$ (@prop:ms-distance-to-set-lipschitz).
- An isometry is a map onto that keeps distances. The isometries of $\mathbb{R}$ are $x \mapsto \pm x + c$. The product metrics on $X \times Y$ are comparable with factors, and comparable metrics have the same bounded sets (@prop:ms-product-metric).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d(x, y)$ | the distance between two points of a metric space, the value of its metric; $d(x, A)$ is the distance from a point $x$ to a set $A$, the infimum of the distances $d(x, a)$ over $a$ in $A$ | @sec:ms-metric-spaces |
| $\ell^p$ | the space of the real sequences $x$ with $\sum_k \lvert x_k \rvert^p$ finite, with the $p$-norm; $\ell^\infty$ is the space of the bounded sequences | @sec:ms-function-spaces |
| $d_H(u, v)$ | the Hamming distance of two words of the same length, the number of places where they differ | @sec:ms-hamming |
| $d_E(s, t)$ | the edit distance of two strings, the least number of insertions, deletions and substitutions that turn one into the other | @sec:ms-hamming |
| $v_p(x)$ | the $p$-adic valuation of a nonzero rational number $x$, the exponent of the prime $p$ in $x$ | @sec:ms-p-adic |
| $\lvert x\rvert_p$ | the $p$-adic absolute value of a rational number $x$, equal to $p^{-v_p(x)}$ for $x \ne 0$ and to 0 for $x = 0$ | @sec:ms-p-adic |
| $B(x, r)$ | the open ball of radius $r$ around a point $x$ of a metric space; $B(X)$ is the space of the bounded real functions on a set $X$, with the uniform distance | @sec:ms-balls |
| $\overline{B}(x, r)$ | the closed ball of radius $r$ around a point $x$ of a metric space | @sec:ms-balls |
| $\operatorname{diam} A$ | the diameter of a set $A$ of a metric space, the supremum of the distances between two of its points | @sec:ms-balls |
