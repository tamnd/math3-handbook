---
title: Exercises
---

::: exercise exr:ram-small-values {level=1}
1. Show that $R(s, t) \le R(s', t')$ when $s \le s'$ and $t \le t'$.
2. Generalize @ex:ram-blocks: use $t - 1$ blocks of $s - 1$ vertices to show $R(s, t) > (s - 1)(t - 1)$.
3. Bound $R(3, 5)$ from above with @eq:ram-recursion and from below with part 2. Compare both bounds with @fig:ramsey-table.
:::

::: exercise exr:ram-petersen {level=1}
The Petersen graph has the outer vertices $0, \dots, 4$ with the edges $\{i, i + 1 \bmod 5\}$, the inner vertices $5, \dots, 9$ with the edges $\{5 + i, 5 + (i + 2 \bmod 5)\}$, and the spokes $\{i, 5 + i\}$.

1. Show that the Petersen graph has no triangle.
2. Find an independent set of size 4 in it.
3. Show that it has no independent set of size 5. (An independent set has at most 2 outer and at most 2 inner vertices.)
4. Color the edges of the Petersen graph red and the other edges of $K_{10}$ blue. What does this coloring prove about $R(3, 5)$?
:::

::: exercise exr:ram-schur-small {level=1}
1. Split $\{1, \dots, 8\}$ into three sum-free sets.
2. Is the set of the powers of 2, $\{1, 2, 4, 8, \dots\}$, sum-free? Is the set of the powers of 3?
3. Show that $\{n + 1, \dots, 2n + 1\}$ is a sum-free subset of $\{1, \dots, 2n + 1\}$ with $n + 1$ elements.
:::

::: exercise exr:ram-infinite-examples {level=1}
Color the pair $\{i, j\}$ of distinct positive integers as follows. In each case, find an infinite monochromatic set, and decide whether there is an infinite set in the other color.

1. Red if $3$ divides $j - i$, blue otherwise.
2. Red if $i + j$ is a prime number, blue otherwise.
3. Red if $i$ and $j$ have the same number of decimal digits, blue otherwise.
:::

::: exercise exr:ram-binomial-bound {level=2}
1. Show with @eq:ram-binomial that $R(3, t) \le t(t + 1)/2$ for $t \ge 1$.
2. Compute this bound for $t = 4, 5, 6$ and compare it with the values $R(3, 4) = 9$, $R(3, 5) = 14$ and $R(3, 6) = 18$.
3. Show that $\binom{2m}{m} \ge 4^m / (2m + 1)$. Conclude that @eq:ram-binomial for $s = t = k$ cannot give a bound of the form $c^k$ with $c < 4$.
:::

::: exercise exr:ram-multicolor-bound {level=2}
1. Prove by induction on $r$ that @eq:ram-triangle-colors gives $R_r(3) \le 3 \cdot r!$ for all $r \ge 1$.
2. Compute the bounds that @eq:ram-triangle-colors gives for $R_4(3)$ and $R_5(3)$, and compare them with $3 \cdot 4!$ and $3 \cdot 5!$.
3. Deduce from @thm:schur that each coloring of $\{1, \dots, 3 \cdot r! - 1\}$ with $r$ colors has $x$, $y$ and $x + y$ of one color.
:::

::: exercise exr:ram-erdos-small {level=2}
The proof of @thm:erdos-lower-bound works for each $n$ with $\binom{n}{k} \, 2^{1 - \binom{k}{2}} < 1$.

1. For $k = 4$, find the largest $n$ with $\binom{n}{4} \, 2^{-5} < 1$. Which lower bound for $R(4, 4)$ does this give? Compare it with $2^{k/2}$ and with $R(4, 4) = 18$.
2. Do the same for $k = 5$.
3. Use $\binom{n}{k} \le n^k / k!$ and $k! \ge (k/e)^k$ to show that the counting proof gives $R(k, k) > k \, 2^{k/2} / (2e)$ for $k \ge 3$. How much better is this than @thm:erdos-lower-bound?
:::

::: exercise exr:ram-sum-free-size {level=2}
Let $A \subseteq \{1, \dots, N\}$ be sum-free, and let $m$ be the largest element of $A$.

1. Show that the numbers $m - a$ with $a \in A$ and $a < m$ are not in $A$.
2. Deduce that $2|A| - 1 \le m \le N$, so $|A| \le (N + 1)/2$.
3. Find all sum-free subsets of $\{1, \dots, 5\}$ with 3 elements.
:::

::: exercise exr:ram-search {level=2 compute=true}
The Go package `examples/D1/ramsey` has the function `Search` of @alg:ramsey-search and the function `Paley`.

1. Run `Search` for $(s, t) = (3, 4)$ on $K_8$ and on $K_9$, and for $(3, 5)$ on $K_{13}$. What do the results prove?
2. The squares modulo 17 are $1, 2, 4, 8, 9, 13, 15, 16$. The Paley graph $P_{17}$ has the vertices $0, \dots, 16$, and $i$ and $j$ are joined when $j - i$ is a square modulo 17. Explain why this rule does not depend on the order of $i$ and $j$.
3. Use the program to check that $P_{17}$ has no clique of size 4 and no independent set of size 4. Conclude that $R(4, 4) = 18$, with the bound $R(4, 4) \le 18$ from @eq:ram-recursion.
:::

::: exercise exr:ram-lean {level=2 lean=true}
Finite colorings can be checked by a computer, and Lean's `decide` does this inside a proof.

1. Define the coloring of @ex:ram-k5 as a function `pent : Fin 5 → Fin 5 → Bool`, where `true` means red. Prove with `decide` that no three distinct vertices span a monochromatic triangle.
2. Define the coloring of @fig:schur-coloring as a function on the natural numbers. Prove with `decide` that no $x, y \ge 1$ with $x + y \le 13$ have $x$, $y$ and $x + y$ in one color.
3. Why can the same method not prove $R(4, 5) \le 25$ in practice?
:::

::: lean exr:ram-lean
:::

::: exercise exr:ram-infinite-monotone {level=2}
1. Deduce @prop:pig-infinite-monotone from @prop:ramsey-infinite-pairs.
2. Use the infinite Ramsey theorem with three colors to show: every sequence of real numbers has an infinite subsequence that is strictly increasing, strictly decreasing or constant.
3. Give a sequence with no strictly increasing and no constant infinite subsequence.
:::

::: exercise exr:ram-r34 {level=3}
In this exercise you prove $R(3, 4) = 9$.

1. Take a coloring of $K_9$ with no red triangle and no blue $K_4$. Show that each vertex has at most 3 red edges and at most 5 blue edges.
2. Deduce that each vertex has exactly 3 red edges, and use the handshake lemma (@thm:handshake) to reach a contradiction. So $R(3, 4) \le 9$.
3. Color the edges of $K_8$ on the vertices $0, \dots, 7$: the edge $\{i, j\}$ is red if $j - i \equiv \pm 1$ or $4 \pmod 8$. Show that there is no red triangle and no blue $K_4$. So $R(3, 4) > 8$.
4. Generalize part 2: if $R(s - 1, t)$ and $R(s, t - 1)$ are both even, then $R(s, t) \le R(s - 1, t) + R(s, t - 1) - 1$.
:::

::: exercise exr:ram-goodman {level=3}
Color the edges of $K_6$ in red and blue. Call a pair of edges at a common vertex an angle, and call it mixed if its two edges have different colors.

1. A vertex with $r$ red edges has $r(5 - r)$ mixed angles. Show that this is at most 6.
2. Show that a triangle that is not monochromatic has exactly two mixed angles, and a monochromatic triangle has none.
3. Deduce that at most 18 of the 20 triangles are not monochromatic, so every coloring has at least two monochromatic triangles.
4. Find a coloring of $K_6$ with exactly two monochromatic triangles.
:::

::: exercise exr:ram-vdw-9 {level=3}
Prove that $W(2, 3) = 9$: every coloring of $\{1, \dots, 9\}$ in red and blue has a monochromatic 3-term arithmetic progression. With @ex:ram-vdw this gives the exact value.
:::

::: exercise exr:ram-r333 {level=4}
Greenwood and Gleason found a coloring of $K_{16}$ with three colors and no monochromatic triangle. Take the field $\mathbb{F}_{16}$ with 16 elements as the vertex set. The nonzero cubes form a subgroup $C$ of order 5 of the multiplicative group, and the multiplicative group is the union of the three cosets $C$, $gC$ and $g^2 C$ for a generator $g$.

1. Color the edge $\{x, y\}$ by the coset that contains $x - y$. Explain why the color does not depend on the order of $x$ and $y$.
2. Show that a monochromatic triangle exists if and only if there are $a, b \in C$ with $a + b \in C$.
3. Show that no such $a$ and $b$ exist. Conclude that $R(3, 3, 3) = 17$.
:::

## Talk about it

- The proof of @thm:erdos-lower-bound shows that almost every coloring is good, but it does not give one. Discuss whether such a proof tells you something about the coloring, and whether you find it as convincing as a construction.
- A computer proved $R(4, 5) = 25$ and $S(5) = 160$ by searches too large for a person to check. Discuss what makes such a result trustworthy, and what a check in a proof assistant would add.
- "Complete disorder is impossible." Find a statement in daily life or in another subject with the form of Ramsey's theorem. Say what plays the role of the colors and of the monochromatic set.
