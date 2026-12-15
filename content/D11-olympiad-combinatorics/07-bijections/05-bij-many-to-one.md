---
title: Maps that are not one to one
---

A map $f \colon A \to B$ that is one to one, an injection, proves $\lvert A \rvert \le \lvert B \rvert$. If some element of $B$ is not a value of $f$, then $\lvert A \rvert < \lvert B \rvert$. A map that is $k$ to 1 proves $\lvert A \rvert = k \lvert B \rvert$, as in Section 1. Many olympiad problems ask to compare two counts, or to count a set that is a fixed fraction of a larger one, and these two kinds of maps fit them well. The map rarely has to be a bijection. It only has to lose information in a way that we can control.

## An injection

The problem of IMO 1989 compares two sets of permutations. Call two numbers of $\{1, 2, \dots, 2n\}$ partners when they differ by $n$. Each number has exactly one partner: $i$ and $i + n$ are partners for $i = 1, \dots, n$. A permutation $(x_1, \dots, x_{2n})$ has the property P when some two neighbours $x_i$, $x_{i+1}$ are partners.

::: proposition prop:bij-imo1989 (IMO 1989, Problem 6)
For each $n \ge 1$, more permutations of $\{1, 2, \dots, 2n\}$ have the property P than do not [@imo1989].
:::

::: proof
Let $A$ be the set of permutations without P, and let $B$ be the set of permutations in which exactly one pair of neighbours are partners. Then $B$ is a part of the set of permutations with P. So it is enough to show $\lvert A \rvert \le \lvert B \rvert$, and to find one permutation with P that is not in $B$.

Let $x = (x_1, \dots, x_{2n})$ be in $A$, and let $x_j$ be the partner of $x_1$. Then $j \ge 3$, since $x_2$ is not the partner of $x_1$. Let $f(x)$ be the permutation that we get when we take $x_1$ out of the front and put it directly before $x_j$:
$$ f(x) = (x_2, \dots, x_{j-1}, x_1, x_j, \dots, x_{2n}) . $$
The new neighbours in $f(x)$ are the pairs $x_{j-1}, x_1$ and $x_1, x_j$, and the pair $x_1, x_2$ is gone. The only partner of $x_1$ is $x_j$, so $x_{j-1}$ and $x_1$ are not partners. All other pairs of neighbours were neighbours in $x$, and they are not partners. So $f(x)$ has exactly one pair of partners next to each other, at the places $j - 2$ and $j - 1$. That is, $f(x) \in B$.

The map $f$ is one to one, since we can undo it. In $f(x)$ find the one pair of neighbours that are partners, take the left number of the pair, and move it to the front. This gives $x$ back.

So $\lvert A \rvert \le \lvert B \rvert$. For $n = 1$ the set $A$ is empty, and both permutations of $\{1, 2\}$ have P. For $n \ge 2$ the permutation $(1, n + 1, 2, n + 2, \dots, n, 2n)$ has $n \ge 2$ pairs of partners next to each other, so it has P but is not in $B$. In both cases fewer permutations lack P than have it.
:::

For $n = 2$ there are $24$ permutations of $\{1, 2, 3, 4\}$, with the partners $1, 3$ and $2, 4$. Exactly 8 of them have no partners next to each other, such as $(1, 2, 3, 4)$, and 16 have the property P. Of these 16, exactly 8 have both pairs of partners next to each other, so $B$ has 8 elements and $f$ is a bijection from $A$ onto $B$ in this case. The permutations with two pairs make the difference. @exr:bij-imo1989-bonferroni gives a second proof, by the first two terms of inclusion and exclusion.

## Orbits of a shift

A map from a set to itself can split the set into classes. Let $g$ be a bijection of a finite set $X$ onto itself. The orbit of $x$ is the set $\{x, g(x), g(g(x)), \dots\}$. Two orbits are equal or disjoint, so the orbits split $X$, and the map $g$ moves each orbit around in a cycle. When the orbits have a known size and each orbit holds a known number of the objects we want, the count is a division.

The problem of IMO 1995 asks for a count of subsets with a condition on their sum. A shift of a part of each set does the work.

::: proposition prop:bij-imo1995 (IMO 1995, Problem 6)
Let $p$ be an odd prime. The number of $p$-element subsets of $\{1, 2, \dots, 2p\}$ whose sum is divisible by $p$ is
$$ \frac{1}{p} \left( \binom{2p}{p} - 2 \right) + 2 $$
[@imo1995].
:::

::: proof
Split $\{1, \dots, 2p\}$ into $L = \{1, \dots, p\}$ and $R = \{p + 1, \dots, 2p\}$. For a $p$-element set $A$, let $g(A)$ be the set we get when we add 1 to each element of $A \cap L$, with $p + 1$ read as 1, and keep $A \cap R$. Then $g$ is a bijection of the $p$-element sets, and applying it $p$ times gives each set back.

The sets $A = L$ and $A = R$ are fixed by $g$. Their sums are $1 + \dots + p = p(p + 1)/2$ and $p^2 + p(p + 1)/2$. Both are divisible by $p$, since $p + 1$ is even.

Now let $A$ be any other $p$-element set, so that $B = A \cap L$ has $t$ elements with $0 < t < p$. Each application of $g$ changes the sum of $A$ by $t$ modulo $p$: each of the $t$ elements of $B$ grows by 1, except that $p$ becomes 1, which is a change of $1 - p \equiv 1$. So the sums of $A, g(A), \dots, g^{p-1}(A)$ are $\sigma, \sigma + t, \dots, \sigma + (p - 1) t$ modulo $p$, where $\sigma$ is the sum of $A$. Since $p$ is a prime and $0 < t < p$, these $p$ numbers have different remainders modulo $p$. So the $p$ sets are all different, the orbit of $A$ has exactly $p$ elements, and exactly one of them has a sum divisible by $p$.

So the $\binom{2p}{p} - 2$ sets other than $L$ and $R$ fall into orbits of $p$ sets, with one good set in each orbit, and the two fixed sets are good. This gives the formula.
:::

@fig:bij-rotation shows the case $p = 3$. The $\binom{6}{3} = 20$ sets form 6 orbits of 3 sets and two fixed sets, and $8$ sets have a sum divisible by 3.

::: figure fig:bij-rotation {fig=d11-bij-rotation}
The 3-element subsets of $\{1, \dots, 6\}$ under the shift $g$ that adds 1 to the elements in $\{1, 2, 3\}$, with 4 read as 1. Each of the first six rows is an orbit, $A$, $g(A)$, $g(g(A))$, with the sum of each set modulo 3. Each orbit has exactly one shaded set, with the sum divisible by 3. The last row holds the two fixed sets, which are both shaded.
:::

The proof needs $p$ to be a prime only once: to make $\sigma, \sigma + t, \dots, \sigma + (p - 1) t$ different modulo $p$. For $p = 4$ and a set with $t = 2$, the shift changes the sum by 2, and the sums run through only two remainders. @exr:bij-subset-sums-p and @exr:bij-k-subsets-shift use the same shift in other settings.

::: check chk:bij-many-to-one
1. For $n = 2$, find $f(x)$ for $x = (1, 2, 3, 4)$ in the proof of @prop:bij-imo1989, and check that it has exactly one pair of partners next to each other.
2. In the proof of @prop:bij-imo1995 for $p = 5$, find the orbit of $A = \{1, 2, 6, 7, 8\}$ and its sums modulo 5.
3. Compute the answer of IMO 1995 for $p = 5$.
:::
