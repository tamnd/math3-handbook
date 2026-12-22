---
title: Exercises
---

::: exercise exr:pst-small-stats {level=1}
Find $\operatorname{inv}$, $\operatorname{des}$, $\operatorname{maj}$, $\operatorname{exc}$, $\operatorname{cyc}$ and $\operatorname{rec}$ for the permutations $31524$, $2413$ and $54321$.
:::

::: exercise exr:pst-lehmer-codes {level=1}
1. Find the Lehmer codes of $3412$ and of $54321$.
2. Run @alg:pst-lehmer on the codes $(1, 2, 0, 0)$ and $(3, 1, 1, 0, 0)$, and check the number of inversions of the results by @eq:pst-inv-code.
:::

::: exercise exr:pst-eulerian-five {level=1}
1. Compute row 5 of the Eulerian triangle and check that it adds up to $5!$.
2. A permutation with exactly one descent increases up to some place $k$ and from place $k + 1$ on. Show that it is fixed by the set of its first $k$ values, and deduce $A(n, 2) = 2^n - n - 1$.
:::

::: exercise exr:pst-distributions {level=1 compute=true}
Use `Distribution` of `examples/D2/permstat` to print the distributions of $\operatorname{inv}$, $\operatorname{maj}$ and $\operatorname{des}$ on $S_5$ and $S_6$. Compare the first two with @eq:pst-inversion-gf and the third with @fig:pst-eulerian-triangle.
:::

::: exercise exr:pst-inverse-inversions {level=2 lean=true}
Show that $\operatorname{inv}(w^{-1}) = \operatorname{inv}(w)$ for each permutation $w$, by a bijection between the inversions of $w$ and those of $w^{-1}$. What does $w \mapsto w^{-1}$ do to the plot of $w$ in @fig:pst-inversion-diagram?
:::

::: lean exr:pst-inverse-inversions
:::

::: exercise exr:pst-average-inversions {level=2}
Show in two ways that the average of $\operatorname{inv}(w)$ over $w \in S_n$ is $n (n - 1)/4$.

1. Pair each $w$ with the permutation that has the values $w_i$ and $w_j$ exchanged, for a fixed pair of places $i < j$.
2. Take the derivative of @eq:pst-inversion-gf at $q = 1$, as in @sec:pst-statistics.
:::

::: exercise exr:pst-sign-sum {level=2 lean=true}
Put $q = -1$ into @eq:pst-inversion-gf and @eq:pst-macmahon. Deduce that for $n \ge 2$ there are as many even as odd permutations of $[n]$, and as many permutations with even major index as with odd major index.
:::

::: lean exr:pst-sign-sum
:::

::: exercise exr:pst-des-gf {level=2 compute=true}
Show that @eq:pst-eulerian-rec is equivalent to
$$ A_n(x) = n x \, A_{n-1}(x) + x (1 - x) \, A_{n-1}'(x) \qquad (n \ge 2) . $$
Compute $A_4(x)$ from $A_3(x) = x + 4x^2 + x^3$ in this way, and check $A_n(x)$ for $n \le 10$ against `EulerianRow` with the polynomials of `examples/D2/poly`.
:::

::: exercise exr:pst-squares {level=2}
1. Use @thm:pst-eulerian-gf to write $\sum_m m^2 x^m$ and $\sum_m m^3 x^m$ as fractions, and check the coefficient of $x^3$ in the second.
2. Multiply the first by $1/(1 - x)$ and use @prop:gf-negative-powers to show $1^2 + 2^2 + \dots + m^2 = \binom{m+2}{3} + \binom{m+1}{3}$.
:::

::: exercise exr:pst-avoiders-four {level=2}
1. List the 14 permutations of $[4]$ that avoid $132$.
2. Find the Dyck path of $3412$ under the bijection after @thm:pst-avoid-132.
:::

::: exercise exr:pst-last-letter {level=3}
Show that $\operatorname{inv}$ and $\operatorname{maj}$ are equidistributed on the set of $w \in S_n$ with $w_n = k$, for each $k \in [n]$. Find the common polynomial for $k = n$.
:::

::: exercise exr:pst-foata-inverse {level=3}
1. Compute $F^{-1}(2143)$ and $F^{-1}(534126)$ by the steps in the proof of @thm:pst-foata, and check $\operatorname{maj}(F^{-1}(u)) = \operatorname{inv}(u)$.
2. Show that one backward step undoes one forward step of @alg:pst-foata, by checking that it finds the same blocks.
:::

::: exercise exr:pst-worpitzky-induction {level=3}
Prove @thm:pst-worpitzky by induction on $n$ from @eq:pst-eulerian-rec, without the count of words. Use the identity
$$ x \binom{x + k - 1}{n - 1} = k \binom{x + k - 1}{n} + (n - k) \binom{x + k}{n} . $$
:::

::: exercise exr:pst-k-excedances {level=3}
Let $E(n, k)$ be the number of $w \in S_n$ with $\operatorname{exc}(w) = k - 1$. Prove that $E(n, k)$ satisfies @eq:pst-eulerian-rec directly, by inserting $n$ into the cycles of a permutation of $[n - 1]$, as in the proof of @thm:stirling-first-recurrence. This gives a second proof that $E(n, k) = A(n, k)$.
:::

::: exercise exr:pst-maj-q-binomial {level=4 source=macmahon1917}
Let $W(n, k)$ be the set of words of $k$ ones and $n - k$ zeros. An inversion of a word $u$ is a pair $i < j$ with $u_i > u_j$, and its descents and major index are defined as for permutations. Write $[m]_q! = \prod_{j=1}^{m} (1 + q + \dots + q^{j-1})$.

1. Show that $\sum_{u \in W(n, k)} q^{\operatorname{inv}(u)} = [n]_q! / ([k]_q! \, [n - k]_q!)$.
2. Show that $\operatorname{maj}$ has the same polynomial on $W(n, k)$.

Chapter 4 studies these polynomials, the Gaussian binomial coefficients.
:::

::: exercise exr:pst-foata-words {level=4 source=foata1968}
Extend @alg:pst-foata to words with repeated letters: in steps 5 and 6, a letter equal to $x$ counts as smaller than $x$. Show that the map is a bijection of the rearrangements of any word with $\operatorname{inv}(F(u)) = \operatorname{maj}(u)$. Check by hand that $\operatorname{inv}$ and $\operatorname{maj}$ both have the distribution $1, 1, 2, 1, 1$ on the six rearrangements of $1122$.
:::

::: exercise exr:pst-avoid-1342 {level=4 compute=true source=bona1997}
1. Use `Contains` to count the avoiders of $1342$ in $S_n$ for $n \le 8$.
2. Show that every avoider of $132$ avoids $1342$, so $|\operatorname{Av}_n(1342)| \ge C_n$.
3. Bóna proved that $|\operatorname{Av}_n(1342)|^{1/n} \to 8$. Compute the ratios of consecutive counts in part 1. Are they close to 8?
:::

::: exercise exr:pst-simion-schmidt {level=4 source=simion1985}
A left-to-right minimum of $w$ is an entry smaller than all entries before it. Show that a permutation in $\operatorname{Av}_n(123)$, and also one in $\operatorname{Av}_n(132)$, is fixed by the places and values of its left-to-right minima. Deduce a bijection from $\operatorname{Av}_n(123)$ to $\operatorname{Av}_n(132)$, and so $|\operatorname{Av}_n(123)| = C_n$.
:::
