---
title: Entropy of interval maps
---

For a map of an interval the entropy can be read off the graphs of the iterates. Let $f$ be continuous on $[0, 1]$. It is piecewise monotone if there are points $0 = c_0 < c_1 < \cdots < c_\ell = 1$ such that $f$ is strictly monotone on each $[c_{i-1}, c_i]$. The least such $\ell$ is the **lap number** $\ell(f)$, and the intervals are the laps of $f$. @fig:chao-laps shows the iterates of the logistic map at $\mu = 3.83$, whose lap numbers are $2, 4, 8, 14$.

::: figure fig:chao-laps {fig=n10-chao-laps panels=4 width=1.0}
The graphs of $f, f^2, f^3, f^4$ for $f(x) = 3.83\, x(1 - x)$ on $[0, 1]$, with the diagonal dashed, and their lap numbers. The humps of $f^4$ have uneven heights. Some laps of $f^3$ have images that do not contain the turning point $\frac12$, so $f^4$ does not fold them, and it has $14$ laps rather than $16$.
:::

A unimodal map such as $f_\mu$ has two laps. If $f^n$ maps a lap $J$ onto an interval $I$, then $f^{n+1} = f \circ f^n$ is monotone on $J$ unless the turning point $c$ of $f$ lies inside $I$. In that case $J$ splits into two laps of $f^{n+1}$. So the lap numbers double only while the images of all laps contain $c$. The same argument applied to $f \circ g$ gives
$$ \ell(f \circ g) \le \ell(f) \, \ell(g) , \qquad \ell(f^{m + n}) \le \ell(f^m) \, \ell(f^n) . $$ {#eq:chao-laps-sub}
So $a_n = \log \ell(f^n)$ satisfies $a_{m+n} \le a_m + a_n$, and $a_n / n$ tends to $\inf_n a_n/n$, by the lemma on subadditive sequences of @exr:chao-entropy-power.

::: theorem thm:chao-misiurewicz-szlenk (Misiurewicz and Szlenk)
Let $f$ be a continuous, piecewise monotone map of $[0, 1]$. Then
$$ h(f) = \lim_{n \to \infty} \frac1n \log \ell(f^n) . $$ {#eq:chao-misiurewicz-szlenk}
:::

::: proof
We prove that $h(f)$ is at most the limit; the other inequality is in [@misiurewicz1980]. Let $E$ be an $(n, \varepsilon)$-separated set, and let $J$ be a lap of $f^n$. Every $f^i$ with $i \le n$ is monotone on $J$: if $f^i$ turned at a point inside $J$, then $f^n = f^{n-i} \circ f^i$ would take one value on both sides of it. List the points of $E \cap J$ as $x_1 < \cdots < x_m$. For each $i < n$ the intervals $f^i([x_k, x_{k+1}])$ do not overlap, so
$$ \sum_{k=1}^{m-1} \bigl| f^i(x_{k+1}) - f^i(x_k) \bigr| \le 1 . $$
Summing over $i < n$ gives at most $n$. For each $k$ some term with $i < n$ is at least $\varepsilon$, since $E$ is separated. So $(m - 1) \varepsilon \le n$, and
$$ s(n, \varepsilon) \le \ell(f^n) \Bigl( \frac{n}{\varepsilon} + 1 \Bigr) . $$
Take logarithms, divide by $n$ and let $n \to \infty$: the factor $n/\varepsilon + 1$ contributes nothing.
:::

The tent map has $\ell(T^n) = 2^n$, so $h(T) = \log 2$, and so $h(L) = \log 2$ by @thm:chao-entropy-conjugacy. For the logistic family the lap numbers are computed by following the image of each lap, as above. The images are intervals whose ends lie on the orbit of $c$ and on the orbits of the ends of $[0, 1]$. So few distinct intervals occur, and each is stored once with the number of laps that it carries.

::: algorithm alg:chao-laps (The lap numbers of a unimodal map)
1. input: a unimodal map $f$ of $[0, 1]$ with the turning point $c$, and a number $n$ of steps
2. $C \leftarrow \{ [0, 1] \mapsto 1 \}$, a table from intervals to counts
3. for $k = 1, \ldots, n$: let $C'$ be an empty table. For each entry $[a, b] \mapsto m$ of $C$: if $a < c < b$, add $m$ to the entries of $f([a, c])$ and $f([c, b])$ in $C'$, else to the entry of $f([a, b])$. Let $\ell_k$ be the sum of the counts of $C'$, and $C \leftarrow C'$
4. return $\ell_1, \ldots, \ell_n$
:::

The function `Laps` of the Go package `chaos` follows the algorithm, and `Entropy` returns the estimate $\log(\ell_n/\ell_{n-1})$. The counts are at most $2^n$, and `Laps` refuses $n > 62$, so that they fit in $64$ bits.

```go file=examples/N10/chaos/chaos.go region=laps
type iv struct{ lo, hi float64 }
mk := func(a, b float64) iv { return iv{math.Min(a, b), math.Max(a, b)} }
count := map[iv]int64{{0, 1}: 1}
out := make([]int64, n)
for k := 0; k < n; k++ {
    next := map[iv]int64{}
    var total int64
    for j, m := range count {
        if j.lo < c && c < j.hi {
            next[mk(f(j.lo), f(c))] += m
            next[mk(f(j.hi), f(c))] += m
            total += 2 * m
        } else {
            next[mk(f(j.lo), f(j.hi))] += m
            total += m
        }
    }
    count, out[k] = next, total
}
return out, nil
```

At $\mu = 3.83$ it gives $2, 4, 8, 14, 24, 40, 66, 108$, and at $\mu = 3.9$ it gives $2, 4, 8, 16, 30, 54, 96, 168$. The ratios approach $1.618$ and $1.716$. At $\mu = 3.2$, where the attractor is a $2$-cycle, it gives $\ell(f^n) = 2n$, which grows too slowly for positive entropy.

A faster method for the logistic family uses the kneading sequence of @def:logi-kneading. Let $\theta_0 = 1$ and $\theta_i = \epsilon_1 \cdots \epsilon_i$, where $\epsilon_i = 1$ if $f^i(c) < c$ and $\epsilon_i = -1$ if $f^i(c) > c$. Milnor and Thurston proved that $h(f) = -\log t_*$, where $t_*$ is the least zero in $(0, 1)$ of $\sum_{i \ge 0} \theta_i t^i$, and $h(f) = 0$ if there is none [@milnor1988]. @fig:chao-entropy-logistic uses it.

::: figure fig:chao-entropy-logistic {fig=n10-chao-entropy-logistic panels=1 width=0.8}
The topological entropy $h(f_\mu)$ for $3.4 \le \mu \le 4$, from $400$ terms of the kneading series at $301$ parameters. It is $0$ up to $\mu_\infty = 3.5699$, the limit of the cascade, and then it grows to $\log 2$ at $\mu = 4$. It is flat at $\log \frac{1 + \sqrt5}{2}$ across the window of period three, which opens at $1 + \sqrt8$. At $\mu = 3.7, 3.83, 3.9$ and $4$ the lap numbers agree with it to $10^{-3}$.
:::

The entropy never decreases as $\mu$ grows. The kneading sequence does not decrease (@thm:logi-monotone-kneading), and the entropy is a monotone function of it [@milnor1988]. It is $0$ exactly up to $\mu_\infty$, where the periods are powers of $2$. This is a case of a general theorem, stated here without proof. A continuous map of an interval has positive entropy if and only if it has a periodic point whose prime period is not a power of $2$ [@demelo1993]. By @thm:logi-sharkovskii, such a map has points of the period $2^k \cdot 3$ for every large $k$.

::: check chk:chao-interval-entropy
1. Find $\ell(f^n)$ for $f(x) = x^2$ and for $f(x) = 1 - x$ on $[0, 1]$, and the entropy of each.
2. Let $f$ have $\ell(f) = 3$. What is the largest entropy that @eq:chao-laps-sub allows?
3. At $\mu = 3.83$ the attractor is a $3$-cycle. Why is the entropy nevertheless positive?
:::
