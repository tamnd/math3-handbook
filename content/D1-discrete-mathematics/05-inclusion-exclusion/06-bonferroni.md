---
title: Bonferroni inequalities
---

The sum of @thm:inclusion-exclusion has $2^n$ terms. For twenty properties that is more than a million intersections to count, and often most of them are hard to count. This section shows that the sum can stop early and still give a useful answer: each partial sum is an upper or a lower bound, and the signs tell which.

## Partial sums

Keep the notation of Section 2, and group the terms of @eq:ie-general by size. For $0 \le j \le n$ let
$$ S_j = \sum_{J \subseteq [n], \; \lvert J \rvert = j} \lvert A_J \rvert , $$
so $S_0 = \lvert U \rvert$, $S_1 = \lvert A_1 \rvert + \dots + \lvert A_n \rvert$, and $S_2$ is the sum of the sizes of the pairwise intersections. Let $N_0$ be the number of elements with none of the properties. Then @thm:inclusion-exclusion reads
$$ N_0 = S_0 - S_1 + S_2 - \dots + (-1)^n S_n . $$
What happens if we stop after the term $(-1)^t S_t$? The answer rests on one identity for binomial coefficients.

::: lemma lem:ie-partial-binomial (Partial alternating sums)
Let $m \ge 1$ and $t \ge 0$ be integers. Then
$$ \sum_{j=0}^{t} (-1)^j \binom{m}{j} = (-1)^t \binom{m - 1}{t} . $$
:::

::: proof
Induction on $t$. For $t = 0$ both sides are 1. Suppose the identity holds for $t$. Pascal's rule gives $\binom{m}{t+1} = \binom{m-1}{t+1} + \binom{m-1}{t}$, so
$$ \sum_{j=0}^{t+1} (-1)^j \binom{m}{j} = (-1)^t \binom{m-1}{t} + (-1)^{t+1} \binom{m-1}{t+1} + (-1)^{t+1} \binom{m-1}{t} = (-1)^{t+1} \binom{m-1}{t+1} . $$
For $t \ge m$ the right side is 0, as the full sum $(1-1)^m$ must be.
:::

::: lean lem:ie-partial-binomial
:::

::: theorem thm:bonferroni (Bonferroni inequalities)
Let $A_1, \dots, A_n$ be subsets of a finite set $U$, and let $0 \le t \le n$. Then
$$ N_0 \le \sum_{j=0}^{t} (-1)^j S_j \quad \text{if $t$ is even,} \qquad N_0 \ge \sum_{j=0}^{t} (-1)^j S_j \quad \text{if $t$ is odd.} $$
:::

::: proof
As in the proof of @thm:inclusion-exclusion, count how often the partial sum counts each element $x$. Let $m$ be the number of properties of $x$. Then $x$ lies in $\binom{m}{j}$ of the sets $A_J$ with $\lvert J \rvert = j$, so it adds $\sum_{j=0}^{t} (-1)^j \binom{m}{j}$ to the partial sum. If $m = 0$, this is 1, the same as its contribution to $N_0$. If $m \ge 1$, it is $(-1)^t \binom{m-1}{t}$ by @lem:ie-partial-binomial, while $x$ adds 0 to $N_0$. So
$$ \sum_{j=0}^{t} (-1)^j S_j - N_0 = (-1)^t \sum_{x \,:\, m(x) \ge 1} \binom{m(x) - 1}{t} , $$
where $m(x)$ is the number of properties of $x$. The sum on the right is at least 0, so the difference has the sign of $(-1)^t$ or is 0.
:::

::: lean thm:bonferroni
:::

The proof gives more than the inequalities: it gives the error. The error is small when few elements have more than $t$ properties, since $\binom{m-1}{t} = 0$ for $m \le t$.

## Examples

For $t = 1$ the theorem says $N_0 \ge \lvert U \rvert - \sum_i \lvert A_i \rvert$. In the form of the union, this is
$$ \lvert A_1 \cup \dots \cup A_n \rvert \le \lvert A_1 \rvert + \dots + \lvert A_n \rvert , $$
the union bound. It is the first estimate to try when a union is hard to count, and P1 uses it in the form of probabilities. For $t = 2$ it gives a lower bound for the union: $\lvert A_1 \cup \dots \cup A_n \rvert \ge S_1 - S_2$.

::: example ex:ie-bonferroni-primes (None of 2, 3, 5, 7)
Count the numbers in $[1000]$ divisible by none of 2, 3, 5 and 7. The four primes give
$$ S_0 = 1000, \quad S_1 = 500 + 333 + 200 + 142 = 1175, \quad S_2 = 166 + 100 + 71 + 66 + 47 + 28 = 478 , $$
$$ S_3 = 33 + 23 + 14 + 9 = 79, \quad S_4 = 4 . $$
The partial sums are $1000$, $-175$, $303$, $224$ and $228$, and the last one is the exact count. @fig:ie-bonferroni shows them: they lie above and below the true value in turn, as @thm:bonferroni says.
:::

::: figure fig:ie-bonferroni {fig=d1-bonferroni-bounds width=0.8}
The partial sums $\sum_{j \le t} (-1)^j S_j$ for the numbers in $[1000]$ that none of 2, 3, 5, 7 divides. The sums for even $t$ (filled dots) are upper bounds and those for odd $t$ (open dots) are lower bounds of the true count 228, the dashed line.
:::

The first bounds of the example are poor: $-175$ is a true lower bound but says nothing. The partial sums are useful when the terms $S_j$ get small, as they do for derangements. There $S_j = \binom{n}{j} (n - j)! = n!/j!$, so the bounds say that $D_n / n!$ lies between any two consecutive partial sums of $\sum_k (-1)^k / k!$. Stopping at $t = 2$ shows that at most half of all permutations of $[n]$ are derangements, and stopping at $t = 3$ that at least a third are, for each $n \ge 3$.

::: example ex:ie-birthdays (Shared birthdays, a rough bound)
Each of 23 people writes down one of 365 days. How many of the $365^{23}$ lists have at least one pair of people with the same day? Let $B_{ab}$ be the set of lists in which people $a$ and $b$ write the same day, for each of the $\binom{23}{2} = 253$ pairs. Each $B_{ab}$ has $365^{22}$ lists, so the union bound gives at most $253 \cdot 365^{22}$ lists, which is $253/365 \approx 0.69$ of all lists. The exact proportion, which P1 computes, is about $0.51$.
:::

::: check chk:ie-bonferroni
1. Compute the bounds for $t = 1$ and $t = 2$ in @ex:ie-none-of-three, and check that they lie on the right sides of 26.
2. Use @thm:bonferroni with $t = 2$ and $t = 3$ to bound $D_5 / 5!$, and compare with $44/120$.
3. For which $t$ is the partial sum equal to $N_0$ when no element has more than two properties?
:::
