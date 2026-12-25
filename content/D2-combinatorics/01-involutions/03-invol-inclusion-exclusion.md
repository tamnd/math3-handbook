---
title: Inclusion-exclusion as an involution
---

D1 proved the principle of inclusion and exclusion by counting how often the formula counts each element, and the binomial theorem did the cancelling (@thm:inclusion-exclusion). At the end of the proof D1 noted that a pairing of sets can replace the binomial theorem. This section turns that remark into one sign-reversing involution on one signed set. The same involution then counts derangements and surjections, and proves the identity behind binomial inversion.

## One signed set for the whole formula

Let $U$ be a finite set and let $A_1, \dots, A_n \subseteq U$, with $A_J = \bigcap_{i \in J} A_i$ and $A_\varnothing = U$ as in D1. For $x \in U$ let $P(x) = \{ i : x \in A_i \}$ be the set of the properties of $x$.

::: proposition prop:invol-inclusion-exclusion (Inclusion and exclusion by an involution) {lean="none: this library has only the value of the signed sum, not the involution"}
Let $\Omega$ be the set of the pairs $(x, T)$ with $x \in U$ and $T \subseteq P(x)$, with the sign $(-1)^{\lvert T \rvert}$. The map
$$ \iota(x, T) = \begin{cases} (x, T \triangle \{\min P(x)\}) & \text{if } P(x) \neq \varnothing , \\ (x, T) & \text{if } P(x) = \varnothing \end{cases} $$
is a sign-reversing involution of $\Omega$. Its fixed points are the pairs $(x, \varnothing)$ with $x$ in none of the $A_i$, and
$$ \Bigl\lvert U \setminus \bigcup_{i=1}^n A_i \Bigr\rvert = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \lvert A_J \rvert . $$
:::

::: proof
The pair $(x, T)$ lies in $\Omega$ exactly when $x \in A_T$. So for each $J \subseteq [n]$ the pairs with $T = J$ are the elements of $A_J$, and the signed sum of $\Omega$ is the right side. The map keeps $x$, so it keeps $P(x)$ and its least element $i_0$. The set $T \triangle \{i_0\}$ is again a subset of $P(x)$. Toggling $i_0$ twice gives $T$ back, so $\iota$ is an involution, and off its fixed points it changes $\lvert T \rvert$ by one. If $P(x) \neq \varnothing$, then $(x, T)$ is not fixed. If $P(x) = \varnothing$, then $T = \varnothing$ is the only choice. So the fixed points are the pairs $(x, \varnothing)$ with $P(x) = \varnothing$, all positive, and @thm:invol-signed-sum gives the formula.
:::

The proof uses the pattern of @sec:invol-signed-sets. The element $x$ determines a place, its least property, and the involution changes $T$ at that place. Changing $T$ does not move the place, since the place depends only on $x$. @fig:invol-toggle shows the pairs for three elements.

::: figure fig:invol-toggle {fig=d2-invol-toggle width=0.95}
The pairs $(x, T)$ for one element $x$, drawn as the subsets $T$ of $P(x)$ ordered by inclusion. Left: $x$ has no property, and $(x, \varnothing)$ is a fixed point. Middle: $P(x) = \{2, 3\}$, and the toggle of 2 pairs the four sets along the coloured edges. Right: $P(x) = \{1, 2, 3\}$, and the toggle of 1 pairs the eight sets along the four coloured edges of the cube.
:::

Compare this proof with the proof of D1. D1 summed over $x$ first and computed each inner sum $\sum_{T \subseteq P(x)} (-1)^{\lvert T \rvert} = (1 - 1)^{\lvert P(x) \rvert}$. The involution works on all of $\Omega$ at once, and it needs no computation. It also gives the [weighted]{.idx} form for free. Give each $x$ a weight $w(x)$ and each pair $(x, T)$ the weight $w(x)$. The involution keeps $x$, so it keeps the weight, and
$$ \sum_{x \in U,\ P(x) = \varnothing} y^{w(x)} = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \sum_{x \in A_J} y^{w(x)} . $$ {#eq:invol-weighted-ie}

## Derangements and surjections again

In most uses the elements $x$ are themselves structures, and $T$ is a set of marked places where the structure is bad. A [[derangement|derangement]] of $[n]$ is a permutation with no fixed point. Their number $D_n$ is given by @eq:ie-derangements.

::: proposition prop:invol-derangement-involution (Derangements by an involution) {lean="none: this library has only the formula for the number of derangements, not the involution"}
Let $\Omega_n$ be the set of the pairs $(\sigma, T)$ where $\sigma$ is a permutation of $[n]$ and $T$ is a set of fixed points of $\sigma$, with the sign $(-1)^{\lvert T \rvert}$. Toggling the least fixed point of $\sigma$ in $T$ is a sign-reversing involution, whose fixed points are the pairs $(\sigma, \varnothing)$ with $\sigma$ a derangement. So
$$ D_n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)! . $$
:::

::: proof
This is @prop:invol-inclusion-exclusion with $U$ the permutations of $[n]$ and $A_i$ the permutations that fix $i$. To count the pairs with $\lvert T \rvert = k$, choose the set $T$ in $\binom{n}{k}$ ways and then a permutation that fixes each point of $T$, which is a permutation of the other $n - k$ points.
:::

For $n = 3$ the signed sum is $6 - 3 \cdot 2 + 3 \cdot 1 - 1 = 2$, and the two derangements are $231$ and $312$. Of the 16 pairs in $\Omega_3$, the involution matches 14 in seven pairs. For instance, the identity has the fixed points $1, 2, 3$, and the involution pairs $(123, T)$ with $(123, T \triangle \{1\})$ for each $T$.

[[surjection-count|Surjections]] work the same way. Let $\Omega$ be the set of the pairs $(f, T)$ where $f: [n] \to [k]$ is a map and $T$ is a set of values that $f$ misses. Toggling the least missed value is a sign-reversing involution whose fixed points are the surjections. There are $\binom{k}{j}(k - j)^n$ pairs with $\lvert T \rvert = j$, which gives @eq:ie-surjections.

## The identity behind binomial inversion

A single involution can also prove an identity of matrices.

::: example
For $0 \le m \le n$,
$$ \sum_{k=m}^{n} (-1)^{k - m} \binom{n}{k} \binom{k}{m} = [m = n] , $$ {#eq:invol-binomial-inverse}
where $[m = n]$ is 1 if $m = n$ and 0 otherwise. The left side is the signed sum of the pairs $(K, M)$ with $M \subseteq K \subseteq [n]$ and $\lvert M \rvert = m$, with the sign $(-1)^{\lvert K \rvert - m}$. If $M \neq [n]$, let $i$ be the least element of $[n] \setminus M$ and toggle $i$ in $K$. The set $M$ does not change, so $i$ does not change, and the sign is reversed. The only possible fixed point is $K = M = [n]$, which exists exactly when $m = n$.
:::

In matrix form, @eq:invol-binomial-inverse says that the lower triangular matrices $\bigl(\binom{n}{k}\bigr)$ and $\bigl((-1)^{n-k}\binom{n}{k}\bigr)$, with rows and columns $0, 1, \dots, N$, are inverse to each other. So if $b_n = \sum_k \binom{n}{k} a_k$ for all $n$, then $a_n = \sum_k (-1)^{n-k} \binom{n}{k} b_k$. This is [binomial inversion]{.idx}. For example, $n! = \sum_k \binom{n}{k} D_k$, since a permutation is a set of fixed points and a derangement of the rest. Binomial inversion turns this into the formula of @prop:invol-derangement-involution again. Chapter 9 extends this inversion from the subsets of $[n]$ to any finite poset.

::: check chk:invol-inclusion-exclusion
1. List the pairs $(\sigma, T)$ of $\Omega_3$ with $\sigma = 132$, and find the partner of each under the involution of @prop:invol-derangement-involution.
2. Check @eq:invol-binomial-inverse for $n = 3$ and $m = 1$ by computing the sum.
:::
