---
title: Solutions
---

## Check yourself

::: answer chk:ptn-set-partitions
1. $S(8, 3) = 3 \, S(7, 3) + S(7, 2) = 3 \cdot 301 + 63 = 966$.
2. Row 4 of @fig:ptn-stirling-triangle is $1, 7, 6, 1$, so $x^4 = x^{\underline{1}} + 7 x^{\underline{2}} + 6 x^{\underline{3}} + x^{\underline{4}}$.
3. The two groups form a partition of the 5 people into two blocks, so there are $S(5, 2) = 15$ ways.
:::

::: answer chk:ptn-bell
1. Row 7 starts with the last entry 877 of row 6, and each next entry adds the entry above to the left. The row is $877, 1080, 1335, 1657, 2066, 2589, 3263, 4140$. So $B_7 = 877$ and $B_8 = 4140$.
2. Equivalence relations correspond to partitions, so there are $B_5 = 52$.
3. Join 1 and 4 into one element. The partitions of $[4]$ with 1 and 4 in one block correspond to the partitions of a set of 3 elements, so there are $B_3 = 5$.
:::

::: answer chk:ptn-cycles
1. From 1 we go to 3, then to 2, and back to 1. The elements 4 and 5 swap. So the permutation is $(1\,3\,2)(4\,5)$.
2. $c(5, 2) = 4 \, c(4, 2) + c(4, 1) = 4 \cdot 11 + 6 = 50$.
3. $x^{\overline{4}} = x (x + 1)(x + 2)(x + 3) = x^4 + 6x^3 + 11x^2 + 6x$. The coefficients $6, 11, 6, 1$ of $x, x^2, x^3, x^4$ are row 4 of the table, as @prop:ptn-rising-expansion says.
:::

::: answer chk:ptn-parts
1. The columns of the diagram of $4 + 2 + 1$ have $3, 2, 1, 1$ cells, so the conjugate is $3 + 2 + 1 + 1$.
2. $p_3(11) = p_2(10) + p_3(8) = 5 + 5 = 10$.
3. By conjugation they are as many as the partitions of 6 into 2 parts, so there are $p_2(6) = 3$. They are $2 + 2 + 2$, $2 + 2 + 1 + 1$ and $2 + 1 + 1 + 1 + 1$.
:::

::: answer chk:ptn-table
1. With at most two boxes we get $S(5, 1) + S(5, 2) = 1 + 15 = 16$ placements. This is $2^5 / 2$. Here the two boxes never get the same set of books, so each placement comes from exactly 2 of the $2^5$ maps from the books to two labelled boxes.
2. There are $p_3(7) = 4$: $5 + 1 + 1$, $4 + 2 + 1$, $3 + 3 + 1$ and $3 + 2 + 2$.
3. Each partition of 4 has at most 4 parts, so there are $p(4) = 5$ placements.
:::

## Exercises

::: solution exr:ptn-small-stirling
1. Into two blocks: $1 \mid 234$, $134 \mid 2$, $124 \mid 3$, $123 \mid 4$, $12 \mid 34$, $13 \mid 24$ and $14 \mid 23$. Into three blocks: $12 \mid 3 \mid 4$, $13 \mid 2 \mid 4$, $14 \mid 2 \mid 3$, $1 \mid 23 \mid 4$, $1 \mid 24 \mid 3$ and $1 \mid 2 \mid 34$. Each partition into three blocks has one block of two elements, and we choose it in $\binom{4}{2} = 6$ ways.
2. From row 7, which is $1, 63, 301, 350, 140, 21, 1$, @eq:ptn-second-rule gives $S(8, 2) = 2 \cdot 63 + 1 = 127$, $S(8, 3) = 3 \cdot 301 + 63 = 966$, $S(8, 4) = 4 \cdot 350 + 301 = 1701$, $S(8, 5) = 5 \cdot 140 + 350 = 1050$, $S(8, 6) = 6 \cdot 21 + 140 = 266$, $S(8, 7) = 7 + 21 = 28$ and $S(8, 1) = S(8, 8) = 1$. The sum is $1 + 127 + 966 + 1701 + 1050 + 266 + 28 + 1 = 4140$.
:::

::: solution exr:ptn-small-bell
1. This is part 1 of @chk:ptn-bell: the row is $877$, $1080$, $1335$, $1657$, $2066$, $2589$, $3263$, $4140$, with $B_7 = 877$ and $B_8 = 4140$.
2. $B_6 = \sum_{i=0}^{5} \binom{5}{i} B_i = 1 \cdot 1 + 5 \cdot 1 + 10 \cdot 2 + 10 \cdot 5 + 5 \cdot 15 + 1 \cdot 52 = 203$.
3. A rhyme scheme is a partition of the five lines, so there are $B_5 = 52$. With exactly two rhymes there are $S(5, 2) = 15$.
:::

::: solution exr:ptn-cycle-notation
1. $2\,3\,1\,5\,4 = (1\,2\,3)(4\,5)$ and $6\,5\,4\,3\,2\,1 = (1\,6)(2\,5)(3\,4)$.
2. The permutation maps 1 to 5, 2 to 1, 3 to 6, 4 to 4, 5 to 2 and 6 to 3, so the word is $5\,1\,6\,4\,2\,3$.
3. The inverse runs each cycle backwards: $\sigma^{-1} = (1\,3\,4)(2\,7)(5\,8)(6)$, which is the word $3\,7\,4\,1\,8\,6\,2\,5$. The square moves two steps along each cycle. On a cycle of length 2 this is the identity, so $\sigma^2 = (1\,3\,4)$, which is the word $3\,2\,4\,1\,5\,6\,7\,8$.
:::

::: solution exr:ptn-conjugates
1. The columns of $6 + 4 + 1$ have $3, 2, 2, 2, 1, 1$ cells, so the conjugate is $3 + 2 + 2 + 2 + 1 + 1$. The diagram of $3 + 3 + 3$ is a square, and the diagram of $5 + 1 + 1 + 1 + 1$ is a hook with arms of equal length. Both are self-conjugate.
2. For 6 the only one is $3 + 2 + 1$. For 9 there are two, $5 + 1 + 1 + 1 + 1$ and $3 + 3 + 3$. To find them, note that the first row and the first column of a symmetric diagram have the same length $a$, and they contain $2a - 1$ cells. Then try each $a$.
:::

::: solution exr:ptn-falling-powers
1. By row 4 of @fig:ptn-stirling-triangle, $x^4 = x^{\underline{1}} + 7 x^{\underline{2}} + 6 x^{\underline{3}} + x^{\underline{4}}$.
2. By @thm:hockey-stick, $\sum_{j=0}^{m-1} \binom{j}{k} = \binom{m}{k+1}$. Multiply by $k!$: $\sum_{j=0}^{m-1} j^{\underline{k}} = \frac{m^{\underline{k+1}}}{k + 1}$. So
$$ \sum_{j=0}^{m-1} j^4 = \frac{m^{\underline{2}}}{2} + \frac{7 m^{\underline{3}}}{3} + \frac{6 m^{\underline{4}}}{4} + \frac{m^{\underline{5}}}{5} . $$
For $m = 4$ the terms are $6 + 56 + 36 + 0 = 98$, and $0 + 1 + 16 + 81 = 98$.
3. First, $x \cdot x^{\underline{k}} = (x - k) x^{\underline{k}} + k x^{\underline{k}} = x^{\underline{k+1}} + k x^{\underline{k}}$. For $n = 0$ both sides of @eq:ptn-powers are 1. If the identity holds for $n - 1$, then
$$ x^n = \sum_k S(n - 1, k) \, x \cdot x^{\underline{k}} = \sum_k S(n - 1, k) \bigl( x^{\underline{k+1}} + k \, x^{\underline{k}} \bigr) . $$
The coefficient of $x^{\underline{k}}$ is $S(n - 1, k - 1) + k \, S(n - 1, k)$, which is $S(n, k)$ by @eq:ptn-second-rule.
:::

::: solution exr:ptn-one-cycle
1. By @eq:ptn-first-rule, $c(n, 1) = (n - 1) \, c(n - 1, 1) + c(n - 1, 0)$, and $c(n - 1, 0) = 0$ for $n \ge 2$. With $c(1, 1) = 1$, induction gives $c(n, 1) = (n - 1)!$. To count directly, write the one cycle in the standard form $(1 \; a_2 \; \cdots \; a_n)$. The elements $a_2, \dots, a_n$ are any order of $2, \dots, n$, so there are $(n - 1)!$ cycles.
2. A permutation with $n - 1$ cycles has one cycle of length 2 and $n - 2$ fixed points. It is determined by the two elements of its 2-cycle, so there are $\binom{n}{2}$. In the same way a partition into $n - 1$ blocks has one block of two elements and $n - 2$ blocks of one, so $S(n, n - 1) = \binom{n}{2}$.
3. A permutation with $n - 2$ cycles has its cycle lengths add up to $n$, so it has one 3-cycle or two 2-cycles, and fixed points elsewhere. One 3-cycle: choose its 3 elements and one of the $2! = 2$ cyclic orders, which gives $2\binom{n}{3}$. Two 2-cycles: choose 4 elements and one of the 3 ways to pair them, which gives $3\binom{n}{4}$.
:::

::: solution exr:ptn-second-column
1. $S(1, 2) = 0 = 2^0 - 1$. If $S(n, 2) = 2^{n-1} - 1$, then $S(n + 1, 2) = 2 \, S(n, 2) + S(n, 1) = 2^n - 2 + 1 = 2^n - 1$.
2. Write $H_m = 1 + \frac12 + \dots + \frac1m$. By @eq:ptn-first-rule and the first part of @exr:ptn-one-cycle, $c(n + 1, 2) = n \, c(n, 2) + (n - 1)!$. Divide by $n!$:
$$ \frac{c(n + 1, 2)}{n!} = \frac{c(n, 2)}{(n - 1)!} + \frac{1}{n} . $$
Since $c(2, 2) = 1 = 1! \, H_1$, induction gives $c(n, 2) = (n - 1)! \, H_{n-1}$.
3. $S(5, 2) = 2^4 - 1 = 15$ and $c(5, 2) = 24 \bigl( 1 + \frac12 + \frac13 + \frac14 \bigr) = 24 \cdot \frac{25}{12} = 50$. Both agree with the tables.
:::

::: solution exr:ptn-parts-small
1. A partition of $n$ into $n - 1$ parts has the sum of its parts minus $n - 1$ equal to 1, so one part is 2 and the others are 1. For $n - 2$ parts the excess is 2, so the partition is $3 + 1 + \dots + 1$ or $2 + 2 + 1 + \dots + 1$. The second one needs $n - 2 \ge 2$.
2. Remove the first column of the diagram of a partition of $n$ into $n - m$ parts. What remains is a partition of $m$ into at most $n - m$ parts. Each partition of $m$ has at most $m$ parts, and $m \le n - m$, so each partition of $m$ arises. Add the column back to get the inverse map. So $p_{n-m}(n) = p(m)$.
3. With $p_3(n) = p_2(n - 1) + p_3(n - 3)$ and $p_2(n) = \lfloor n/2 \rfloor$, the values for $n = 0, \dots, 12$ are $0, 0, 0, 1, 1, 2, 3, 4, 5, 7, 8, 10, 12$. The numbers $n^2/12$ are $0, 0.08, 0.33, 0.75, 1.33, 2.08, 3, 4.08, 5.33, 6.75, 8.33, 10.08, 12$. In each case $p_3(n)$ is the integer nearest to $n^2/12$.
:::

::: solution exr:ptn-no-singletons
1. $N_0 = 1$ and $N_1 = 0$. For $n = 2, 3$ the only partition is one block, so $N_2 = N_3 = 1$. For $n = 4$ the block sizes are $4$ or $2 + 2$, which gives $1 + 3 = 4$. For $n = 5$ they are $5$ or $3 + 2$, which gives $1 + \binom{5}{3} = 11$. So the poem has 11 rhyme schemes.
2. In a partition of $[n]$, let $J$ be the set of the elements whose block has one element, with $|J| = j$. The other $n - j$ elements form a partition with no block of one element. Choose $J$ in $\binom{n}{j}$ ways and the rest in $N_{n-j}$ ways. The sum rule over $j$ gives $B_n$. For $n = 5$: $11 + 5 \cdot 4 + 10 \cdot 1 + 10 \cdot 1 + 5 \cdot 0 + 1 = 52$.
:::

::: solution exr:ptn-compute
`Second(10)` and `First(10)` of `examples/D1/stirling` give the triangles. The test `TestRowSums` checks the row sums against `BellSum` and $n!$ up to $n = 100$. Row 10 of $S$ is $1, 511, 9330, 34105, 42525, 22827, 5880, 750, 45, 1$ with the sum $B_{10} = 115975$. Row 10 of $c$ adds up to $10! = 3628800$.

1. See above.
2. $B_{25} = 4638590332229999353 < 2^{64}$ and $B_{26} = 49631246523618756274 > 2^{64}$, so the least $n$ is 26. This is the output of `ExampleBellTriangle`. For $c(n, 2)$ the least $n$ is 22.
3. Modulo 2 the sequence is $1, 1, 0, 1, 1, 0, \dots$ with the period 3. Modulo 3 it starts $1, 1, 2, 2, 0, 1, 2, 1, 0, 0, 1, 0, 1$ and has the period 13.
:::

::: solution exr:ptn-lean
1. `σ.cycleType` lists the cycle lengths at least 2. The number of fixed points is `Fintype.card α - σ.cycleType.sum`. Add this many parts 1 to `σ.cycleType`, and sort, to get the cycle type of this chapter. For the $\sigma$ of @fig:ptn-cycles, `σ.cycleType` is the multiset $\{3, 2, 2\}$, with the sum 7. So $\sigma$ has $8 - 7 = 1$ fixed point, and its cycle type is $3 + 2 + 2 + 1$.
2. The identity has only fixed points, so it has no cycle of length at least 2:
```lean
example : (1 : Equiv.Perm (Fin 5)).cycleType = 0 :=
  Equiv.Perm.cycleType_one
```
3. The recurrence holds by the definition, so the lemma is proved by `rfl` in Mathlib:
```lean
example (n k : ℕ) :
    Nat.stirlingSecond (n + 1) (k + 1) =
      (k + 1) * Nat.stirlingSecond n (k + 1) + Nat.stirlingSecond n k :=
  Nat.stirlingSecond_succ_succ n k

example : Nat.stirlingSecond 6 3 = 90 := by decide

example : Nat.stirlingFirst 5 2 = 50 := by decide
```
4. Let $b_i = \pi(a_i)$. Then $\tau(b_i) = \pi \sigma \pi^{-1} \pi(a_i) = \pi(\sigma(a_i)) = \pi(a_{i+1})= b_{i+1}$, with $a_{\ell+1} = a_1$. The $b_i$ are different because $\pi$ is injective. So $(b_1 \; \cdots \; b_\ell)$ is a cycle of $\tau$ of length $\ell$. Since $\pi$ maps the cycles of $\sigma$ onto the cycles of $\tau$ in this way, $\sigma$ and $\tau$ have the same cycle type.
:::

::: hint exr:ptn-stirling-binomial
1. Let $j$ be the number of elements of $[n]$ that are not in the block of $n + 1$. Choose them in $\binom{n}{j}$ ways and split them into the other $k$ blocks in $S(j, k)$ ways.
2. Let $j$ be the number of elements of $[n]$ not on the cycle of $n + 1$. They form $k$ cycles in $c(j, k)$ ways. The cycle of $n + 1$ holds $n - j + 1$ elements, and it has $(n - j)!$ cyclic orders.
3. The sum over $k$ of the left side is $B_{n+1}$, and the sum of the right side is $\sum_j \binom{n}{j} B_j$. This is @eq:ptn-bell-rule.
:::

::: hint exr:ptn-at-most
1. Remove the first column of the diagram. Its inverse adds a column of $k$ cells, and it fills in parts 0 when there are fewer than $k$ parts.
2. By conjugation, the partitions of $n - k$ into at most $k$ parts are as many as those with parts at most $k$. Then multiply @eq:gf-partitions-at-most by $x^k$.
3. Subtract $k - 1, k - 2, \dots, 1, 0$ from the parts of a partition into $k$ distinct parts, from the largest part down.
:::

::: hint exr:ptn-self-conjugate
In a symmetric diagram the hook of $(i, i)$ has $2(\lambda_i - i) + 1$ cells, an odd number, and these numbers decrease strictly in $i$. Conversely, place odd numbers $h_1 > h_2 > \dots$ as symmetric hooks, one inside the other. For $n = 8$ the two sides are $\{4 + 2 + 1 + 1, \; 3 + 3 + 2\}$ and $\{7 + 1, \; 5 + 3\}$. For $n = 12$ they are $\{6 + 2 + 1 + 1 + 1 + 1, \; 5 + 3 + 2 + 1 + 1, \; 4 + 4 + 2 + 2\}$ and $\{11 + 1, \; 9 + 3, \; 7 + 5\}$.
:::

::: hint exr:ptn-cycle-types
1. Fix a pattern with $m_i$ pairs of brackets of length $i$, and fill in each of the $n!$ words. Each permutation of the type arises $\prod_i i^{m_i} m_i!$ times: each cycle of length $i$ has $i$ rotations, and the $m_i$ cycles of length $i$ can change places in $m_i!$ ways.
2. The types $1 + 1 + 1 + 1$, $2 + 1 + 1$, $2 + 2$, $3 + 1$ and $4$ give $1, 6, 3, 8, 6$, with the sum 24.
3. The types with $m_1 = 0$ are $2 + 2$ and $4$, so $D_4 = 3 + 6 = 9$.
:::

::: hint exr:ptn-dobinski
1. For $m \ge k$, $\frac{m^{\underline{k}}}{m!} = \frac{1}{(m - k)!}$, and for $m < k$ the term is 0.
2. For each $m$, $\frac{m^n}{m!} = \sum_{k=0}^{n} S(n, k) \frac{m^{\underline{k}}}{m!}$ is a finite sum. Add the $n + 1$ convergent series over $m$ term by term, and use part 1.
3. The sum $\frac1e \sum_{m=0}^{29} \frac{m^5}{m!}$ agrees with $B_5 = 52$ to many decimal places.
4. The Poisson law gives $m$ the probability $e^{-1}/m!$. The moments of order 1 and 2 are $B_1 = 1$ and $B_2 = 2$, so the variance is $2 - 1^2 = 1$.
:::
