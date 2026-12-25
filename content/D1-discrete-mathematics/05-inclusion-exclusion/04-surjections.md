---
title: Surjections
---

Chapter 1 counted all functions from an $n$-set to a $k$-set, and Chapter 2 counted the injective ones. The [[surjective]] functions, the functions onto the target, were left open: in the table of the twelvefold way their cell pointed to this chapter. Inclusion and exclusion fills it.

## The surjection numbers

The number of surjections from a set $X$ onto a set $Y$ depends only on $\lvert X \rvert$ and $\lvert Y \rvert$: bijections $X \to [n]$ and $Y \to [k]$ turn each surjection $X \to Y$ into a surjection $[n] \to [k]$, and back. So it is enough to count the surjections from $[n]$ onto $[k]$.

::: definition def:surjection-count (Surjection number)
For integers $n, k \ge 0$, the **surjection number** $\operatorname{Sur}(n, k)$ is the number of surjective functions from $[n]$ onto $[k]$.
:::

::: lean def:surjection-count
:::

A function from $[3]$ to $[2]$ is onto unless it is constant, so $\operatorname{Sur}(3, 2) = 2^3 - 2 = 6$. If $n < k$, a function from $[n]$ hits at most $n$ values, so $\operatorname{Sur}(n, k) = 0$. A surjection from $[n]$ onto $[n]$ is a bijection, so $\operatorname{Sur}(n, n) = n!$. And $\operatorname{Sur}(0, 0) = 1$, the empty function, while $\operatorname{Sur}(n, 0) = 0$ for $n \ge 1$.

::: theorem thm:surjection-count (Counting surjections)
For integers $n, k \ge 0$,
$$ \operatorname{Sur}(n, k) = \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n . $$ {#eq:ie-surjections}
:::

::: proof
Let $U$ be the set of all functions from $[n]$ to $[k]$; there are $k^n$ of them by @thm:count-functions. For $i \in [k]$ let $A_i$ be the set of functions that miss the value $i$. A function is onto exactly when it lies in none of the $A_i$. For $J \subseteq [k]$, the functions in $A_J$ miss each value in $J$, so they are the functions from $[n]$ to $[k] \setminus J$, and $\lvert A_J \rvert = (k - \lvert J \rvert)^n$. This depends only on $\lvert J \rvert$, and @cor:ie-symmetric gives @eq:ie-surjections.
:::

::: lean thm:surjection-count
:::

For four balls in three boxes with no box empty, @eq:ie-surjections gives $3^4 - 3 \cdot 2^4 + 3 \cdot 1^4 - 0 = 81 - 48 + 3 = 36$. The first values of $\operatorname{Sur}(n, k)$ for $1 \le k \le n \le 5$ are below.

| | $k = 1$ | $k = 2$ | $k = 3$ | $k = 4$ | $k = 5$ |
| --- | --- | --- | --- | --- | --- |
| $n = 1$ | 1 | | | | |
| $n = 2$ | 1 | 2 | | | |
| $n = 3$ | 1 | 6 | 6 | | |
| $n = 4$ | 1 | 14 | 36 | 24 | |
| $n = 5$ | 1 | 30 | 150 | 240 | 120 |

The cases $n < k$ and $n = k$ of the theorem give two identities that are hard to see from the sums themselves.

::: corollary cor:ie-surjection-identities (Two identities)
For integers $k \ge 1$ and $0 \le n < k$,
$$ \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n = 0 , \qquad \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^k = k! . $$
:::

::: lean cor:ie-surjection-identities
:::

For $k = 3$, the second identity reads $27 - 3 \cdot 8 + 3 \cdot 1 - 0 = 6$.

## Stirling numbers of the second kind

A surjection $f$ from $[n]$ onto $[k]$ splits $[n]$ into the $k$ blocks $f^{-1}(1), \dots, f^{-1}(k)$, each nonempty. In the twelvefold way of Chapter 2 this is the cell of different balls and different boxes, at least one ball in each box. If we forget the names of the boxes, only the split remains: a partition of $[n]$ into $k$ nonempty blocks. The number of such partitions is the Stirling number of the second kind $S(n, k)$, which Chapter 8 studies (@def:stirling-second).

::: proposition prop:ie-stirling-formula (A formula for $S(n, k)$)
For integers $n, k \ge 0$, $\operatorname{Sur}(n, k) = k! \, S(n, k)$, and so
$$ S(n, k) = \frac{1}{k!} \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n . $$
:::

::: proof
Send each surjection $f$ to the partition $\{ f^{-1}(1), \dots, f^{-1}(k) \}$ of $[n]$. Each partition into $k$ nonempty blocks comes from exactly $k!$ surjections, one for each way to give the $k$ blocks the $k$ names $1, \dots, k$ (a bijection from the set of blocks to $[k]$, @thm:count-permutations). The division rule, @prop:sel-division-rule, gives $\operatorname{Sur}(n, k) = k! \, S(n, k)$. Then use @eq:ie-surjections.
:::

::: lean prop:ie-stirling-formula
:::

@fig:ie-surjections shows the case $n = 4$, $k = 3$: six partitions, each named in $3! = 6$ ways, give the 36 surjections.

::: figure fig:ie-surjections {fig=d1-surjection-boxes width=0.8}
The six partitions of the balls $1, 2, 3, 4$ into three nonempty blocks; in each, one block holds two balls. So $S(4, 3) = 6$, and naming the blocks $a$, $b$, $c$ in $3!$ ways gives $\operatorname{Sur}(4, 3) = 36$.
:::

::: example ex:ie-toys (Toys for three children)
Six different toys go to three children so that each child gets at least one. A gift plan is a surjection from the toys onto the children, so there are
$$ \operatorname{Sur}(6, 3) = 3^6 - 3 \cdot 2^6 + 3 \cdot 1^6 = 729 - 192 + 3 = 540 $$
plans. If instead the toys go into three plain bags, with no bag empty and the bags not told apart, there are $S(6, 3) = 540 / 6 = 90$ ways.
:::

::: example ex:ie-two-blocks (Two blocks)
For $k = 2$ the formula gives $S(n, 2) = \frac12 (2^n - 2) = 2^{n-1} - 1$ for $n \ge 1$. A direct count agrees: a partition of $[n]$ into two blocks is fixed by the block $B$ that does not contain $n$, and $B$ can be any nonempty subset of $[n - 1]$, which gives $2^{n-1} - 1$ choices.
:::

The formula of @prop:ie-stirling-formula has signs and a division, so it is not a good way to see that $S(n, k)$ is a nonnegative integer. Chapter 8 gives a recurrence for $S(n, k)$ with only additions, and a table of its values.

::: check chk:ie-surjections
1. Compute $\operatorname{Sur}(4, 2)$ from @eq:ie-surjections, and check it by a direct count.
2. Compute $\operatorname{Sur}(5, 3)$ and $S(5, 3)$.
3. In how many ways can 5 people be split into 3 nonempty teams named Red, Green and Blue?
:::
