---
title: Solutions
---

## Check yourself

::: answer chk:lbl-classes
1. The involutions of $[0], [1], [2], [3]$ number $1, 1, 2, 4$, so the series starts $1 + x + x^2 + \frac23 x^3$.
2. The symmetries swap the two ends of the edge and swap the two other vertices, so $s = 4$, and there are $24/4 = 6$ graphs, one for each pair.
3. The relabelled word is $4 9 3 8$, and the reduction of $9 3 8 4$ is $4 1 3 2$.
:::

::: answer chk:lbl-constructions
1. By @eq:lbl-product there are $\binom{5}{1} \cdot 1 \cdot 3! = 30$. Each is a single label together with a cyclic permutation of the other four labels.
2. The coefficients of $1/(2 - \exp x)$ give 75. The surjection counts are $1, 14, 36, 24$, with the sum 75.
3. They form $\operatorname{SET}_2(\operatorname{CYC}(\mathcal{Z}))$, with the series $\frac12 \bigl( \log \frac{1}{1 - x} \bigr)^2$. The coefficient of $x^4$ is $\frac12 \bigl( \frac23 + \frac14 \bigr) = \frac{11}{24}$, so there are 11: 8 with a 3-cycle and a fixed point, and 3 with two 2-cycles.
:::

::: answer chk:lbl-exponential
1. $c_5 = 1024 - (1 \cdot 1 \cdot 64 + 4 \cdot 1 \cdot 8 + 6 \cdot 4 \cdot 2 + 4 \cdot 38 \cdot 1) = 1024 - 296 = 728$.
2. With $c_1, c_2, c_3, c_4 = 1, 1, 3, 16$: $g_2 = 2$, $g_3 = 2 + 2 + 3 = 7$ and $g_4 = 7 + 6 + 9 + 16 = 38$.
3. The coefficient of $u^2$ in @eq:lbl-exp-bivariate is $\frac12 C(x)^2$, where $C(x)$ is the series @eq:lbl-connected.
:::

::: answer chk:lbl-restricted
1. $t_7 = 76 + 6 \cdot 26 = 232$ and $t_8 = 232 + 7 \cdot 76 = 764$.
2. The series is $\exp(x^2/2)$, and the coefficient of $x^6/6!$ is $6!/(2^3 \cdot 3!) = 15$.
3. The product is $u^4 + 6u^3 + 11u^2 + 6u$, so $c(4, 2) = 11$.
:::

::: answer chk:lbl-trees
1. The coefficient of $x^3$ in $\exp T$ is $\frac32 + 1 + \frac16 = \frac83$, so $t_4 = 4! \cdot \frac83 = 64 = 4^3$.
2. The cyclic points are 1, 2, 3, which form a 3-cycle, and the fixed point 6. The tree of 1 holds 4 and 5, with 4 a child of 1 and 5 a child of 4. The trees of 2, 3 and 6 are single vertices.
3. One forest has three single vertices. Six have one edge, with 3 choices of the edge and 2 of its root, and a single vertex. Nine are rooted trees. The total is $16 = 4^2$.
:::

::: answer chk:lbl-alternating
1. 1324, 1423, 2314, 2413 and 3412.
2. $2 E_5 = 5 + 4 \cdot 2 + 6 \cdot 1 + 4 \cdot 2 + 5 = 32$, so $E_5 = 16$.
3. Row 4 is $0, 2, 4, 5, 5$ and row 5 is $0, 5, 10, 14, 16, 16$. So $E_4 = 5$, $E_5 = 16$, and $E_6 = 61$ is the sum of row 5.
:::

## Exercises

::: solution exr:lbl-small-egf
1. The urns of size at least 2 have the series $\exp x - 1 - x$. The cyclic permutations of length $2m$ number $(2m - 1)!$, so their series is $\sum_m x^{2m}/(2m) = \frac12 \log \frac{1}{1 - x^2}$.
2. A function $f$ splits $[n]$ into the sequence of sets $f^{-1}(1), \dots, f^{-1}(m)$, some of them empty, with no structure on each. So the functions form $\operatorname{SEQ}_m(\mathcal{U}) = \mathcal{U} \star \dots \star \mathcal{U}$, with the series $(\exp x)^m = \exp(mx)$ by @lem:smb-exp-log. Its coefficients $m^n$ agree with the count of functions.
3. It is $\mathcal{Z} \star \mathcal{U}$: a marked label and the urn of the others. There are $n! \, [x^n] \, x \exp x = n$ of size $n$, one for each choice of the marked label.
:::

::: solution exr:lbl-involutions-small
1. The identity; the six transpositions $(12), (13), (14), (23), (24), (34)$; and the three products $(12)(34)$, $(13)(24)$, $(14)(23)$.
2. The values are $1, 1, 2, 4, 10, 26, 76$. For $n = 6$ the sum is $1 + 15 + 45 + 15 = 76$, and $t_5 + 5 t_4 = 26 + 50 = 76$.
:::

::: solution exr:lbl-connected-small
1. The three paths, with the middle vertex 1, 2 or 3, and the triangle.
2. The path has $s = 2$ and gives 12 graphs. The star has $s = 6$ and gives 4, and the cycle has $s = 8$ and gives 3. The triangle with a tail has $s = 2$ and gives 12, the cycle with a chord has $s = 4$ and gives 6, and the complete graph has $s = 24$ and gives 1. The sum is 38.
3. The share is about $0.98045$ for $n = 10$ and $0.99414$ for $n = 12$, close to $1 - n/2^{n-1}$.
:::

::: solution exr:lbl-cycles-three
1. $A = \exp(x + x^2/2 + x^3/3)$, so $A' = (1 + x + x^2) A$ by @lem:smb-exp-log. The coefficient of $x^n/n!$ gives the recurrence.
2. $1, 1, 2, 6, 18, 66, 276, 1212$.
3. A permutation of $[5]$ with a 4-cycle has one fixed point, so there are $5 \cdot 3! = 30$ of them, and there are $4! = 24$ five-cycles. So $a_5 = 120 - 30 - 24 = 66$.
:::

::: solution exr:lbl-blocks-two-three
1. $\exp(x^2/2 + x^3/6)$, by @prop:lbl-restricted-blocks.
2. $1, 0, 1, 1, 3, 10, 25, 105, 385, 1540$ for $n = 0, \dots, 9$.
3. There are $6!/(2^3 \cdot 3!) = 15$ partitions into three pairs and $\frac12 \binom{6}{3} = 10$ into two triples, so 25.
:::

::: solution exr:lbl-no-fixed-maps
1. Each $i$ has $n - 1$ choices of $f(i) \ne i$, so there are $(n - 1)^n$.
2. A fixed point is a cycle of length 1 in the set of cycles of trees. The cycles of length 1 form $\operatorname{CYC}_1(\mathcal{T})$, with the series $T$. So the mappings with no fixed point form $\operatorname{SET}$ of the other cycles, with the series $\exp \bigl( \log \frac{1}{1 - T} - T \bigr) = \exp(-T)/(1 - T)$.
3. With $T = x + x^2 + \frac32 x^3 + \dots$, we get $\exp(-T) = 1 - x - \frac12 x^2 - \frac23 x^3 + \dots$ and $1/(1 - T) = 1 + x + 2x^2 + \frac92 x^3 + \dots$. The product is $1 + 0 \cdot x + \frac12 x^2 + \frac43 x^3 + \dots$, which gives $0, 1, 8$ for $n = 1, 2, 3$.
:::

::: solution exr:lbl-zigzag-eight
1. Rows 6 to 8 are $0, 16, 32, 46, 56, 61, 61$, then $0, 61, 122, 178, 224, 256, 272, 272$, then $0, 272, 544, 800, 1024, 1202, 1324, 1385, 1385$. So $E_7 = 272$, $E_8 = 1385$, and $E_9 = 7936$ is the sum of row 8.
2. $2 E_8 = 2 (E_0 E_7 + 7 E_1 E_6 + 21 E_2 E_5 + 35 E_3 E_4) = 2 (272 + 427 + 336 + 350) = 2 \cdot 1385$.
3. The ratio of $E_n/n!$ to $2 (2/\pi)^{n+1}$ is $1.0014$ for $n = 5$ and about $1 - 6 \cdot 10^{-6}$ for $n = 10$. It tends to 1 fast. Chapter 11 explains this by the pole of $\sec x + \tan x$ at $x = \pi/2$.
:::

::: solution exr:lbl-fubini
1. From $(2 - \exp x) A = 1$ we get $2A = 1 + \exp x \cdot A$. For $n \ge 1$ the coefficient of $x^n/n!$ gives $2 a_n = \sum_{k=0}^{n} \binom{n}{k} a_{n-k}$, and the term with $k = 0$ is $a_n$. Subtract it to get the claim. In words, the first block is a nonempty set of $k$ labels, and the other blocks form an ordered set partition of the rest.
2. $1, 1, 3, 13, 75, 541, 4683$.
3. An ordered set partition into $k$ blocks is a set partition into $k$ blocks with an order of its blocks, and there are $k!$ orders.
:::

::: solution exr:lbl-rooted-forests
1. On $[2]$: two single vertices, and the edge with the root 1 or the root 2, so $3 = 3^1$. On $[3]$ there are 16, as in @chk:lbl-trees.
2. Join the new vertex $n + 1$ to the root of each tree of the forest, and take $n + 1$ as the root. Removing the root $n + 1$ undoes this. The swap of the labels $r$ and $n + 1$ is a bijection from the trees with the root $r$ to those with the root $n + 1$, so each of the $n + 1$ roots has as many trees.
:::

::: solution exr:lbl-even-cycles
1. Let $L = \sum_{m \ge 1} x^{2m}/(2m)$. Then $L' = x/(1 - x^2)$, so $B' = L' B$. Also $2L = \log \frac{1}{1 - x^2}$, so $B^2 = \exp(2L) = 1/(1 - x^2)$ by @lem:smb-exp-log.
2. The coefficients of $x^n/n!$ in $(1 - x^2) B' = x B$ give $b_{n+1} - n (n - 1) b_{n-1} = n \, b_{n-1}$, that is, $b_{n+1} = n^2 b_{n-1}$. With $b_0 = 1$ and $b_1 = 0$ this gives the claims.
3. For $n = 4$: 6 four-cycles and 3 pairs of 2-cycles give 9 permutations with even cycles. The identity and the 8 permutations with a 3-cycle give 9 with odd cycles.
:::

::: hint exr:lbl-exp-formula-proof
For part 2, take the derivative of $\exp C$, as in the proof of the theorem, and use induction on $n$. In part 3 only $c_1$ is not 0: the objects with $g_n = 1$ are the urns, and their connected parts are the single labels.
:::

::: hint exr:lbl-dobinski-polynomial
In part 1 the coefficient of $u^k x^n/n!$ is $S(n, k)$, and the second series of the Cauchy product becomes $\sum_i (-u)^i/i!$, with the sum $e^{-u}$. In part 3 the derivative is $u \exp x$ times the series.
:::

::: hint exr:lbl-connected-mappings
The values are $1, 3, 17, 142, 1569$. A connected mapping with $k$ cyclic points is a choice of the $k$ points, one cycle on them and a rooted forest on $[n]$ with these $k$ roots. Use the count $k \, n^{n-k-1}$ of the rooted forests on $[n]$ with $k$ given roots.
:::

::: hint exr:lbl-mean-cycles
The derivative of $u^{\overline{n}} = \prod_{j=0}^{n-1} (u + j)$ in $u$ is $u^{\overline{n}} \sum_j 1/(u + j)$. For part 3, a given set of $k$ labels is a cycle of $\sigma$ with the probability $(k - 1)! \, (n - k)!/n!$, and there are $\binom{n}{k}$ such sets.
:::

::: hint exr:lbl-andre
In part 1, look for a differential equation for the series, as in the proof of @thm:lbl-andre. In part 2, the largest label is the root, and the parts to its left and right give the two subtrees. In part 3, an entry has a left child exactly when its left neighbour is smaller, and a right child exactly when its right neighbour is smaller.
:::

::: hint exr:lbl-riddell
The weight $y^e$ is multiplicative over the components, so the proof of @thm:lbl-exponential-formula works with weights. On $[4]$ the connected graphs have 3, 4, 5 and 6 edges in $16, 15, 6, 1$ ways.
:::

::: hint exr:lbl-gilbert
With loops allowed, there are $2^{\binom{n}{2} + n}$ graphs on $[n]$. The connected ones on $[1], [2], [3]$ number $2, 4, 32$: the loops can be chosen freely on a connected simple graph.
:::

::: hint exr:lbl-joyal
A species sends each finite set $U$ to a finite set $F[U]$, and each bijection $U \to V$ to a bijection $F[U] \to F[V]$, in a way that respects composition. For part 3, the extra point cuts a cycle into a sequence that starts after it.
:::
