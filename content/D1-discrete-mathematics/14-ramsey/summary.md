---
title: Summary
---

- A coloring of the edges of $K_n$ with $r$ colors is any function from the edges to $\{1, \dots, r\}$, with no condition at the vertices. A set of vertices is monochromatic if all edges inside it have one color (@def:monochromatic).
- Every coloring of the edges of $K_6$ in two colors has a monochromatic triangle, and the pentagon with the pentagram shows that $K_5$ does not suffice (@thm:r33, @ex:ram-k5).
- The Ramsey number $R(s, t)$ is the least $n$ such that every red and blue coloring of $K_n$ has a red $K_s$ or a blue $K_t$ (@def:ramsey-number). In graphs: a clique of size $s$ or an independent set of size $t$.
- The split at one vertex (@lem:ram-split) proves that the numbers exist (@thm:ramsey-finite) and gives $R(s, t) \le R(s - 1, t) + R(s, t - 1)$ and $R(s, t) \le \binom{s + t - 2}{s - 1}$, so $R(k, k) < 4^{k-1}$ (@thm:ramsey-upper-bound).
- Exact values are rare: $R(3, 3) = 6$, $R(3, 4) = 9$, $R(4, 4) = 18$, $R(4, 5) = 25$, and $43 \le R(5, 5) \le 46$ (@fig:ramsey-table).
- Merging two colors into one proves Ramsey's theorem for $r$ colors (@thm:ram-multicolor). For triangles, $R(3, 3, 3) = 17$ (@prop:ram-r333).
- Counting colorings proves $R(k, k) > 2^{k/2}$ without a construction: most colorings of $K_n$ are good when $n \le 2^{k/2}$ (@thm:erdos-lower-bound).
- Schur's theorem: each coloring of $\{1, \dots, R_r(3) - 1\}$ with $r$ colors has $x$, $y$ and $x + y$ of one color. The proof colors the edge $\{i, j\}$ by the color of $|i - j|$ (@thm:schur).
- Every coloring of the pairs of $\mathbb{N}$ with two colors has an infinite monochromatic set (@prop:ramsey-infinite-pairs). The proof uses the infinite pigeonhole principle twice.
- Van der Waerden's theorem gives monochromatic arithmetic progressions in each coloring of a long enough interval (@thm:van-der-waerden).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R(s, t)$ | the Ramsey number $R(s, t)$, the least $n$ such that every coloring of the edges of $K_n$ in red and blue has a red $K_s$ or a blue $K_t$ | @sec:ramsey-numbers |
