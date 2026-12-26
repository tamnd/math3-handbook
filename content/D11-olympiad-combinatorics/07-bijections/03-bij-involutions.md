---
title: Involutions
---

A bijection proves that two counts are equal. An alternating sum such as $1 - 4 + 6$ is a difference of counts, and a bijection between the positive and the negative terms makes most of it cancel. What is left over is the value of the sum. D1 Chapter 1 used this idea once: toggling the element 1 pairs the even and the odd subsets of $[n]$, so $\sum_k (-1)^k \binom{n}{k} = 0$ (@prop:cnt-even-odd). This section makes the idea a general method.

## Sign-reversing involutions

Let $X$ be a finite set, and give each $x \in X$ a sign $\varepsilon(x)$, either $+1$ or $-1$. An involution of $X$ is a map $\varphi \colon X \to X$ with $\varphi(\varphi(x)) = x$ for all $x$. A fixed point of $\varphi$ is an $x$ with $\varphi(x) = x$.

::: lemma lem:bij-involution (Sign-reversing involutions)
Let $\varphi$ be an involution of a finite signed set $X$ such that $\varepsilon(\varphi(x)) = -\varepsilon(x)$ whenever $\varphi(x) \ne x$. Then
$$ \sum_{x \in X} \varepsilon(x) = \sum_{x \in X, \ \varphi(x) = x} \varepsilon(x) . $$ {#eq:bij-involution}
:::

::: proof
Let $x$ be an element with $\varphi(x) \ne x$, and let $y = \varphi(x)$. Then $\varphi(y) = x \ne y$, so $y$ is not a fixed point either, and $\varphi$ maps the set $\{x, y\}$ to itself. So the elements that are not fixed points fall into disjoint pairs $\{x, \varphi(x)\}$ of two different elements. The two elements of a pair have opposite signs, so each pair adds 0 to the sum. Only the fixed points remain.
:::

::: lean lem:bij-involution
:::

In practice the involution changes one small feature of an object, and the sign records the parity of a size. The work is to choose the feature so that the change is always possible, except on a small set of objects that we can count.

::: example ex:bij-partial-alternating (Partial alternating sums)
We prove again the identity of D1 Chapter 3 (@prop:bin-partial-alternating): for $n \ge 1$ and $m \ge 0$,
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n - 1}{m} . $$
Let $X$ be the set of subsets $S$ of $[n]$ with at most $m$ elements, with the sign $(-1)^{\lvert S \rvert}$. Then the left side is $\sum_{S \in X} \varepsilon(S)$. Let $\varphi$ toggle the element 1, as in D1, when the result is still in $X$. The only sets for which the toggle leaves $X$ are the sets with $m$ elements that do not contain 1, since adding 1 would give $m + 1$ elements. On these sets let $\varphi(S) = S$. The toggle changes the size by one, so it reverses the sign. There are $\binom{n-1}{m}$ fixed points, each with the sign $(-1)^m$, and @eq:bij-involution gives the identity. @fig:bij-involution shows the case $n = 4$ and $m = 2$.
:::

::: figure fig:bij-involution {fig=d11-bij-involution}
The subsets of $\{1, 2, 3, 4\}$ with at most two elements, in rows by size, with the signs $+$, $-$, $+$. Each line joins a set to the set that the toggle of 1 gives. The three shaded sets have no partner, since adding 1 would give three elements. So $1 - 4 + 6 = 3 = \binom{3}{2}$.
:::

## Inclusion and exclusion

The principle of inclusion and exclusion of D1 Chapter 5 (@thm:inclusion-exclusion) is an alternating sum, and an involution proves it in a few lines. Recall the notation: $A_1, \dots, A_n$ are subsets of a finite set $U$, and $A_J$ is the set of the elements of $U$ that lie in $A_j$ for all $j \in J$, with $A_\varnothing = U$.

::: proof (A second proof of @thm:inclusion-exclusion)
Let $X$ be the set of pairs $(u, J)$ with $J \subseteq [n]$ and $u \in A_J$, with the sign $(-1)^{\lvert J \rvert}$. For a fixed $J$ there are $\lvert A_J \rvert$ pairs, so $\sum_{X} \varepsilon = \sum_J (-1)^{\lvert J \rvert} \lvert A_J \rvert$, the right side of @eq:ie-general.

Now define $\varphi$. If $u$ lies in some of the sets $A_i$, let $i$ be the least such index, and let $\varphi(u, J) = (u, J \triangle \{i\})$, the pair with $i$ put into $J$ or taken out of it. Since $u \in A_i$, the element $u$ still lies in $A_{J \triangle \{i\}}$, and the least index $i$ is the same for the new pair, so $\varphi$ is an involution. It changes $\lvert J \rvert$ by one, so it reverses the sign. If $u$ lies in no $A_i$, let $\varphi(u, J) = (u, J)$; then $J = \varnothing$, since $u \in A_J$. So the fixed points are the pairs $(u, \varnothing)$ with $u$ in none of the $A_i$, each with the sign $+1$. By @lem:bij-involution, the signed sum is the number of these elements.
:::

For derangements, let $U$ be the set of permutations of $[n]$, and let $A_i$ be the set of permutations that fix $i$. A permutation that fixes all of a set $J$ of $k$ elements is a permutation of the other $n - k$ elements, so $\lvert A_J \rvert = (n - k)!$. The proof turns into a statement about pairs $(\sigma, J)$, where $J$ is a set of fixed points of $\sigma$: the involution puts the least fixed point of $\sigma$ into $J$ or takes it out. The fixed points of the involution are the derangements, and
$$ D_n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)! = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!} , $$
the formula of @thm:derangement-count.

## A recurrence by a bijection

Derangements also satisfy a recurrence with two earlier terms, and this one has a direct bijective proof. Recall that $D_0 = 1$ and $D_1 = 0$.

::: proposition prop:bij-derangement-recurrence (A recurrence for derangements)
For $n \ge 2$,
$$ D_n = (n - 1) \bigl( D_{n-1} + D_{n-2} \bigr) . $$
:::

::: proof
Let $\sigma$ be a derangement of $[n]$, and let $j = \sigma(n)$. Then $j \ne n$, so there are $n - 1$ choices for $j$. We show that for each $j$ there are $D_{n-1} + D_{n-2}$ derangements with $\sigma(n) = j$, split into two kinds by the value $\sigma(j)$.

First kind: $\sigma(j) = n$. Then $(j \, n)$ is a cycle of $\sigma$, and $\sigma$ restricted to the other $n - 2$ elements is a derangement of them. Conversely, a derangement of $[n] \setminus \{j, n\}$ together with the cycle $(j \, n)$ is a derangement of this kind. So there are $D_{n-2}$ of them.

Second kind: $\sigma(j) \ne n$. Take $n$ out of its cycle: let $\tau(i) = \sigma(i)$ for $i \ne \sigma^{-1}(n)$, and $\tau(\sigma^{-1}(n)) = j$. The cycle of $n$ has length at least 3, so $\tau$ is a derangement of $[n - 1]$. Conversely, from a derangement $\tau$ of $[n - 1]$ we get $\sigma$ back by putting $n$ into the cycle of $j$, directly before $j$: $\sigma(\tau^{-1}(j)) = n$, $\sigma(n) = j$, and $\sigma(i) = \tau(i)$ for the other $i$. Then $\sigma(j) = \tau(j) \ne n$, so $\sigma$ is of the second kind, and the two maps are inverse to each other. So there are $D_{n-1}$ derangements of this kind.
:::

::: lean prop:bij-derangement-recurrence
:::

For example, $D_2 = 1 \cdot (0 + 1) = 1$, $D_3 = 2 \cdot (1 + 0) = 2$ and $D_4 = 3 \cdot (2 + 1) = 9$. The recurrence of D1 follows from this one. Subtract $n D_{n-1}$ from both sides:
$$ D_n - n D_{n-1} = -\bigl( D_{n-1} - (n - 1) D_{n-2} \bigr) . $$
So the difference $D_n - n D_{n-1}$ changes its sign at each step and keeps its size. It starts at $D_1 - D_0 = -1$, so $D_n = n D_{n-1} + (-1)^n$, which is @prop:ie-derangement-step. The bijection also follows the sign of a permutation, and @exr:bij-even-derangements uses it to compare the even and the odd derangements.

::: check chk:bij-involutions
1. Check the identity of @ex:bij-partial-alternating for $n = 5$ and $m = 2$, and name the sets that have no partner.
2. In the involution for derangements with $n = 3$, what is the partner of the pair (the identity, $\{2, 3\}$)? Which pairs are fixed?
3. Sort the 9 derangements of $[4]$ by the two kinds in the proof of @prop:bij-derangement-recurrence.
:::
