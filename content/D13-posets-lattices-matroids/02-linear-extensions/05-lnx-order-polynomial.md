---
title: The order polynomial
---

A linear extension puts the elements in $n$ different places. If we allow several elements in one place, we get the order-preserving maps to a chain. Their number is a polynomial in the length of the chain, and its leading coefficient is $e(P)$ divided by $n!$.

For $m \ge 0$, let $[m]$ be the chain $1 < 2 < \dots < m$, with $[0] = \varnothing$. A map $f : P \to [m]$ is *order-preserving* when $x \le y$ implies $f(x) \le f(y)$. Two comparable elements may have the same value.

::: definition def:lnx-order-polynomial (Order polynomial) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset. For $m \ge 0$, $\Omega(P, m)$ is the number of order-preserving maps from $P$ to $[m]$. As a function of $m$, it is the **order polynomial** of $P$.
:::

@thm:lnx-order-polynomial justifies the name. First, three examples. For an antichain with $n$ elements, each map is order-preserving, so $\Omega(P, m) = m^n$. For a chain $x_1 < \dots < x_n$, an order-preserving map is a sequence $f(x_1) \le \dots \le f(x_n)$ of values in $[m]$. Such a sequence is a multiset of size $n$ from $m$ values, so $\Omega(P, m) = \binom{m + n - 1}{n}$.

For $2 + 1$, with $a < b$ and $c$ apart, the pair $f(a) \le f(b)$ has $\binom{m + 1}{2}$ choices, and $f(c)$ has $m$ choices. So
$$ \Omega(2 + 1, m) = m \binom{m + 1}{2} = \frac{m^2 (m + 1)}{2} = \frac{m^3 + m^2}{2} . $$ {#eq:lnx-omega-two-one}
For $m = 2$ this is $6$, and @fig:lnx-order-maps shows the six maps.

::: figure fig:lnx-order-maps {fig=d13-lnx-order-maps width=0.85}
The six order-preserving maps from $2 + 1$ to the chain $1 < 2$. In each panel, the lower row is the value $1$ and the upper row is the value $2$. The element $b$ is never below $a$, and $c$ may take either value.
:::

::: theorem thm:lnx-order-polynomial (The order polynomial) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset with $n \ge 1$ elements. For $1 \le k \le n$, let $c_k$ be the number of order-preserving maps from $P$ onto $[k]$. Then for each $m \ge 0$,
$$ \Omega(P, m) = \sum_{k=1}^{n} c_k \binom{m}{k} . $$ {#eq:lnx-omega-sum}
Here $c_n = e(P)$. So $\Omega(P, m)$ is a polynomial in $m$ of degree $n$, with the leading coefficient $e(P) / n!$.
:::

::: proof
Let $f : P \to [m]$ be order-preserving, and let $S = f(P)$ be its set of values. It has $k$ elements, with $1 \le k \le n$, since $P$ is not empty. Let $s_1 < \dots < s_k$ be the elements of $S$, and let $g(x) = i$ when $f(x) = s_i$. Then $g$ is an order-preserving map from $P$ onto $[k]$. Conversely, a set $S$ of $k$ values and an order-preserving map $g$ onto $[k]$ give $f(x) = s_{g(x)}$, and $f$ is order-preserving. These two maps are inverse to each other. There are $\binom{m}{k}$ sets $S$ with $k$ elements, so the maps with $k$ values number $c_k \binom{m}{k}$. The sum over $k$ is @eq:lnx-omega-sum.

Now let $g$ be an order-preserving map from $P$ onto $[n]$. It is a bijection, since $P$ and $[n]$ both have $n$ elements. If $x < y$, then $g(x) \le g(y)$ and $g(x) \ne g(y)$, so $g(x) < g(y)$. So the list $g^{-1}(1), \dots, g^{-1}(n)$ is a linear extension of $P$ (@def:lnx-extension). Conversely, a linear extension $L$ gives the bijection $g = r_L$ onto $[n]$, and $r_L$ is order-preserving. So $c_n = e(P)$.

Finally, $\binom{m}{k} = m (m - 1) \cdots (m - k + 1) / k!$ is a polynomial in $m$ of degree $k$, with the leading coefficient $1/k!$. In @eq:lnx-omega-sum, only the term with $k = n$ has degree $n$. Its coefficient of $m^n$ is $c_n / n! = e(P)/n!$, which is not $0$.
:::

So a polynomial that counts maps into chains also counts the linear extensions:
$$ e(P) = n! \lim_{m \to \infty} \frac{\Omega(P, m)}{m^n} . $$
For $2 + 1$, @eq:lnx-omega-two-one has the leading coefficient $1/2$, and $3! \cdot 1/2 = 3 = e(2 + 1)$. Also $c_1 = 1$, and $c_2 = 4$, since four panels of @fig:lnx-order-maps have both values. The formula gives $\Omega(2 + 1, 3) = 3 + 4 \cdot 3 + 3 \cdot 1 = 18$, and @eq:lnx-omega-two-one gives $9 \cdot 4/2 = 18$ too.

The polynomial also has values at numbers $m$ that count nothing, such as $m = -1$. For $2 + 1$, @eq:lnx-omega-two-one gives $\Omega(2 + 1, -1) = 0$ and $\Omega(2 + 1, -2) = -2$. Chapter 6 explains these values with the Möbius function.

To compute $\Omega(P, m)$, note that an order-preserving map $f$ is fixed by the sets $D_k = \{x : f(x) \le k\}$ for $k = 1, \dots, m$. Each $D_k$ is a down-set, and $D_1 \subseteq D_2 \subseteq \dots \subseteq D_m = P$. Conversely, each such sequence of down-sets comes from exactly one map: $f(x)$ is the least $k$ with $x \in D_k$. So $\Omega(P, m)$ is the number of these sequences of down-sets. The function `Order` of `examples/D13/linext` counts them one step at a time, with `c[d]` the number of sequences that end at the down-set $d$:

```go file=examples/D13/linext/linext.go region=order
for range m - 1 {
    next := make(map[uint64]*big.Int, len(downs))
    for _, d := range downs {
        s := new(big.Int)
        for _, e := range downs {
            if e&^d == 0 {
                s.Add(s, c[e])
            }
        }
        next[d] = s
    }
    c = next
}
```

Here `e&^d == 0` says that the down-set `e` is a subset of `d`. Before the loop, `c[d]` is $1$ for each down-set $d$: a sequence of length $1$ is a single down-set. The program gives $\Omega(2 + 1, m) = 1, 6, 18, 40, 75$ for $m = 1, \dots, 5$, as @eq:lnx-omega-two-one says.

::: check chk:lnx-order-polynomial

1. Show that $\Omega(2 + 2, m) = \binom{m + 1}{2}^2$, and read $e(2 + 2)$ from the leading coefficient.
2. Why is $\Omega(P, 1) = 1$ for each finite poset $P$?
3. Use @eq:lnx-omega-sum to show that $c_1 = 1$ for each nonempty poset.
:::
