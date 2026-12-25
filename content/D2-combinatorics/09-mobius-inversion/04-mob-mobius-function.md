---
title: The Möbius function
---

The zeta function has the value 1 on the diagonal, so @thm:mob-incidence-inverse gives it an inverse. This inverse is the Möbius function. It inverts sums over the elements below a point, and it multiplies over products of posets. With the product rule we find it on the Boolean lattice, and inclusion-exclusion follows.

## The recursion

::: definition def:mob-mobius (Möbius function)
Let $P$ be a locally finite poset. The **Möbius function of the poset** $P$ is the inverse $\mu = \zeta^{-1}$ of its zeta function in $I(P)$.
:::

::: lean def:mob-mobius
:::

::: proposition prop:mob-recursion (The recursion for $\mu$)
Let $P$ be a locally finite poset. Then $\mu(s, s) = 1$ for each $s$, and for $s < t$,
$$ \mu(s, t) = -\sum_{s \le u < t} \mu(s, u) = -\sum_{s < u \le t} \mu(u, t) . $$ {#eq:mob-recursion}
In particular $\mu(s, t) = -1$ when $t$ covers $s$.
:::

::: proof
The equation $\mu \zeta = \delta$ says that $\sum_{s \le u \le t} \mu(s, u)$ is 1 for $s = t$ and 0 for $s < t$. Move the term $u = t$ to the other side to get the first form. The equation $\zeta \mu = \delta$ gives the second form in the same way. If $t$ covers $s$, the first sum has the one term $\mu(s, s) = 1$.
:::

::: lean prop:mob-recursion
:::

The first form fixes $s$ and climbs through the elements above it. Each value $\mu(s, t)$ is minus the sum of the values already found below $t$, as in @fig:mob-recursion. The values $\mu(s, t)$ depend only on the interval $[s, t]$ as a poset, since the recursion never leaves it. So two isomorphic intervals have the same value of $\mu$ at their ends.

::: figure fig:mob-recursion {fig=d2-mob-recursion width=0.8}
The values $\mu(\hat{0}, t)$ on a poset with six elements, found from the bottom up in three steps. Each value is minus the sum of the values in the coloured region below $t$. The atoms $a, b, c$ get $-1$, the element $d$ above $a$ and $b$ gets $-(1 - 1 - 1) = 1$, and the top gets $-(1 - 3 + 1) = 1$.
:::

On the chain $C_n$, the interval $[i, j]$ is a chain with $j - i + 1$ elements. The recursion gives $\mu(i, i) = 1$, $\mu(i, i + 1) = -1$ and then $\mu(i, j) = -(1 - 1) = 0$ for $j \ge i + 2$. On the numbers $0, 1, 2, \dots$ the inverse of $\zeta$ is thus the difference: if $g(n) = \sum_{k \le n} f(k)$, then $f(n) = g(n) - g(n - 1)$.

For a finite poset, the recursion is an algorithm. Its loop over $u$ visits only the elements before $t$ in a list that puts each element after the elements below it.

::: algorithm alg:mob-mobius (The Möbius function of a finite poset)
1. input: a poset on $s_1, \dots, s_N$, listed so that $s_i < s_j$ implies $i < j$
2. for $i = 1, \dots, N$:
3. | $\mu(s_i, s_i) \gets 1$
4. | for $j = i + 1, \dots, N$ with $s_i < s_j$:
5. | | $\mu(s_i, s_j) \gets -\sum \mu(s_i, s_k)$ over the $k$ with $i \le k < j$ and $s_i \le s_k \le s_j$
6. return the values $\mu(s_i, s_j)$
:::

The algorithm uses at most $N^3$ comparisons and additions. In `examples/D2/poset` a poset is a matrix of the relation $s \le t$, with the elements in such a list, and the loop reads:

```go file=examples/D2/poset/poset.go region=mobius
for s := 0; s < p.N; s++ {
    mu[s][s] = 1
    for t := s + 1; t < p.N; t++ {
        if !p.Leq[s][t] {
            continue
        }
        var sum int64
        for u := s; u < t; u++ {
            if p.Leq[s][u] && p.Leq[u][t] {
                sum += mu[s][u]
            }
        }
        mu[s][t] = -sum
    }
}
```

## Möbius inversion

A function $f$ on the elements of a poset gives a new function $g$ by summing $f$ over the elements below each point. If you know $g$, the Möbius function gives $f$ back.

::: theorem thm:mob-inversion-below (Möbius inversion from below) {lean="none: this library has only one direction, for posets with a least element"}
Let $P$ be a poset in which each set $\{s : s \le t\}$ is finite, and let $f, g : P \to \mathbb{Q}$. Then
$$ g(t) = \sum_{s \le t} f(s) \text{ for all } t \in P \quad \text{if and only if} \quad f(t) = \sum_{s \le t} g(s) \, \mu(s, t) \text{ for all } t \in P . $$ {#eq:mob-inversion-below}
:::

::: proof
For a function $h : P \to \mathbb{Q}$ and $\alpha \in I(P)$, let $h \alpha$ be the function $t \mapsto \sum_{s \le t} h(s) \, \alpha(s, t)$. The sum is finite. For $\alpha, \beta \in I(P)$, both $(h \alpha) \beta$ and $h (\alpha \beta)$ give at $t$ the sum of $h(s) \, \alpha(s, u) \, \beta(u, t)$ over $s \le u \le t$, so they are equal. Also $h \delta = h$.

The left side of @eq:mob-inversion-below says $g = f \zeta$, and the right side says $f = g \mu$. If $g = f \zeta$, then $g \mu = f (\zeta \mu) = f \delta = f$. If $f = g \mu$, then $f \zeta = g (\mu \zeta) = g$.
:::

::: theorem thm:mob-inversion-above (Möbius inversion from above) {lean="none: this library has only one direction, for posets with a greatest element"}
Let $P$ be a poset in which each set $\{t : t \ge s\}$ is finite, and let $f, g : P \to \mathbb{Q}$. Then
$$ g(s) = \sum_{t \ge s} f(t) \text{ for all } s \in P \quad \text{if and only if} \quad f(s) = \sum_{t \ge s} \mu(s, t) \, g(t) \text{ for all } s \in P . $$ {#eq:mob-inversion-above}
:::

::: proof
Let $\alpha h$ be the function $s \mapsto \sum_{t \ge s} \alpha(s, t) \, h(t)$. As before, $\beta (\alpha h) = (\beta \alpha) h$. The left side says $g = \zeta f$, the right side says $f = \mu g$, and each follows from the other by $\mu \zeta = \zeta \mu = \delta$.
:::

The two theorems together are **Möbius inversion on a poset**. In a finite poset both conditions of finiteness hold. On the numbers $0, 1, 2, \dots$ with $\mu$ of the chain, @eq:mob-inversion-below is the rule that a sum $g(n) = f(0) + \dots + f(n)$ has the differences $f(n) = g(n) - g(n - 1)$.

## Products

::: theorem thm:mob-product (The product theorem)
Let $P$ and $Q$ be locally finite posets. The Möbius function of $P \times Q$ is
$$ \mu_{P \times Q}\bigl( (s, s'), (t, t') \bigr) = \mu_P(s, t) \, \mu_Q(s', t') . $$
:::

::: proof
Let $\nu$ be the function on the right side. By the first form of @eq:mob-recursion it is enough to show that the sum of $\nu((s, s'), (u, u'))$ over $(u, u') \in [(s, s'), (t, t')]$ is 1 when $(s, s') = (t, t')$ and 0 otherwise. This interval is $[s, t] \times [s', t']$, so the sum is
$$ \Bigl( \sum_{s \le u \le t} \mu_P(s, u) \Bigr) \Bigl( \sum_{s' \le u' \le t'} \mu_Q(s', u') \Bigr) = \delta(s, t) \, \delta(s', t') , $$
which is 1 exactly when $s = t$ and $s' = t'$.
:::

::: lean thm:mob-product
:::

By induction the theorem holds for products of more than two posets. With the values of $\mu$ on a chain, it gives $\mu$ on each product of chains. @fig:mob-product shows the values on $C_3 \times C_2$.

::: figure fig:mob-product {fig=d2-mob-product width=0.55}
The product $C_3 \times C_2$ as a grid, with the values $\mu((0, 0), (i, j)) = \mu(0, i) \, \mu(0, j)$. Only the four coloured points of the square $[(0, 0), (1, 1)]$ have a value that is not 0, with the signs of a checkerboard. The grid is also the divisor lattice $D_{72}$, with $72 = 2^3 \cdot 3^2$.
:::

## The Boolean lattice and inclusion-exclusion

::: theorem thm:mob-boolean (The Möbius function of $B_n$)
For subsets $S \subseteq T$ of a finite set, $\mu(S, T) = (-1)^{\lvert T \setminus S \rvert}$.
:::

::: proof
By @ex:mob-divisors-product the Boolean lattice $B_n$ is the product of $n$ copies of $C_1$, and $S$ is its vector of zeros and ones. In each coordinate, $\mu_{C_1}$ is 1 if the two sets agree and $-1$ if $T$ has the element and $S$ does not. By @thm:mob-product, $\mu(S, T)$ is the product of these $n$ numbers.
:::

::: lean thm:mob-boolean
:::

::: proposition prop:mob-inclusion-exclusion (Inclusion-exclusion by Möbius inversion)
Let $A_1, \dots, A_n$ be subsets of a finite set $U$. For $J \subseteq [n]$ let $A_J$ be the intersection of the $A_i$ with $i \in J$, with $A_\varnothing = U$. Then
$$ \Bigl\lvert U \setminus \bigcup_{i=1}^{n} A_i \Bigr\rvert = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \, \lvert A_J \rvert . $$
:::

::: proof
For $x \in U$ let $M(x)$ be the set of the $i$ with $x \in A_i$. For $J \subseteq [n]$ let $f(J)$ be the number of $x$ with $M(x) = J$. An element $x$ lies in $A_J$ exactly when $J \subseteq M(x)$, so $g(J) = \lvert A_J \rvert$ is the sum of $f(K)$ over $K \supseteq J$. By @thm:mob-inversion-above in $B_n$ and @thm:mob-boolean,
$$ f(J) = \sum_{K \supseteq J} (-1)^{\lvert K \setminus J \rvert} \, \lvert A_K \rvert . $$
For $J = \varnothing$ the left side counts the elements in none of the $A_i$.
:::

::: lean prop:mob-inclusion-exclusion
:::

This is @thm:inclusion-exclusion of D1, and the proof gives more: the number of elements with exactly the properties in $J$. Take the form from below in $B_N$, $g(T) = \sum_{S \subseteq T} f(S)$, with $f(S) = a_{\lvert S \rvert}$ and $g(T) = b_{\lvert T \rvert}$. Then @thm:mob-inversion-below and @thm:mob-boolean give the binomial inversion of Chapter 1: if $b_n = \sum_k \binom{n}{k} a_k$ for $n \le N$, then $a_n = \sum_k (-1)^{n-k} \binom{n}{k} b_k$ for $n \le N$.

::: check chk:mob-mobius
1. Compute $\mu(\hat{0}, \hat{1})$ for the poset with $\hat{0}$, three atoms and $\hat{1}$, by @eq:mob-recursion.
2. Use @thm:mob-product to find $\mu((0, 0, 0), (1, 1, 1))$ in $C_1 \times C_1 \times C_1$, and compare with @thm:mob-boolean.
3. A function on the subsets of $[3]$ has $g(J) = \sum_{K \subseteq J} f(K)$ with $g(J) = 2^{\lvert J \rvert}$. Find $f(\{1, 2, 3\})$ by @thm:mob-inversion-below.
:::
