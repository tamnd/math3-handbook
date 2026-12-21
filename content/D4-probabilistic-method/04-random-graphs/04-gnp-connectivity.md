---
title: Isolated vertices and connectivity
---

A connected graph on $n \ge 2$ vertices has no isolated vertex, that is, no vertex of degree 0. The converse fails in general, as two disjoint edges show. But in $G(n, p)$ near $p = \ln n / n$ the converse holds whp, and the isolated vertices decide connectivity.

## Factorial moments

A count $X$ of rare events often tends to a Poisson law. One proof shows that the factorial moments $\mathbb{E}[X^{\underline{r}}]$ tend to those of the Poisson law. For $Y$ Poisson with mean $\lambda$,
$$ \mathbb{E}[Y^{\underline{r}}] = \sum_{k \ge r} k^{\underline{r}} e^{-\lambda} \frac{\lambda^k}{k!} = \lambda^r \sum_{k \ge r} e^{-\lambda} \frac{\lambda^{k - r}}{(k - r)!} = \lambda^r . $$
When $X$ counts objects, $X^{\underline{r}}$ counts the ordered $r$-tuples of distinct objects, and linearity of expectation gives its mean.

::: proposition prop:gnp-factorial-moments (The method of factorial moments)
Let $\lambda > 0$, and let $X_n$ be random variables with values in $\{0, 1, 2, \dots\}$ and finite moments. If $\mathbb{E}[X_n^{\underline{r}}] \to \lambda^r$ for every integer $r \ge 1$, then for every $k \ge 0$
$$ \mathbb{P}(X_n = k) \to e^{-\lambda} \frac{\lambda^k}{k!} . $$
:::

::: proof
Fix $k \ge 0$ and an integer $x \ge 0$. For $t \ge 0$ put
$$ S_t(x) = \binom{x}{k} \sum_{j = 0}^{t} (-1)^j \binom{x - k}{j} , $$
with $S_t(x) = 0$ for $x < k$. If $x = k$, then $S_t(x) = 1$. If $x > k$, then @lem:ie-partial-binomial with $m = x - k$ gives $S_t(x) = (-1)^t \binom{x}{k} \binom{x - k - 1}{t}$. So $S_t(x) - \mathbf{1}[x = k]$ is at least 0 for even $t$ and at most 0 for odd $t$. These are the Bonferroni inequalities of @thm:bonferroni, applied to the sets of the $x$ objects. Since $\binom{x}{k} \binom{x - k}{j} = \binom{k + j}{k} \binom{x}{k + j}$ and $\binom{x}{r} = x^{\underline{r}} / r!$,
$$ S_t(x) = \sum_{j = 0}^{t} (-1)^j \binom{k + j}{k} \frac{x^{\underline{k + j}}}{(k + j)!} . $$
Put $x = X_n$ and take expectations. For even $t$,
$$ \mathbb{P}(X_n = k) \le \sum_{j = 0}^{t} (-1)^j \binom{k + j}{k} \frac{\mathbb{E}[X_n^{\underline{k + j}}]}{(k + j)!} \to \sum_{j = 0}^{t} (-1)^j \frac{\lambda^{k + j}}{k! \, j!} = \frac{\lambda^k}{k!} \sum_{j = 0}^{t} \frac{(-\lambda)^j}{j!} , $$
and for odd $t$ the same holds with $\ge$. So the upper limit of $\mathbb{P}(X_n = k)$ is at most the right side for each even $t$, and the lower limit is at least the right side for each odd $t$. As $t \to \infty$ the right side tends to $e^{-\lambda} \lambda^k / k!$, which gives the claim.
:::

## Isolated vertices

::: theorem thm:gnp-isolated-poisson (Isolated vertices)
Let $c$ be a real constant, let $p = (\ln n + c)/n$, and let $X$ be the number of isolated vertices of $G(n, p)$. Then $\mathbb{E}[X^{\underline{r}}] \to e^{-cr}$ for each $r \ge 1$, and $X$ tends in law to the Poisson law with mean $e^{-c}$. In particular $\mathbb{P}(X = 0) \to e^{-e^{-c}}$.
:::

::: proof
Fix $r \ge 1$. The variable $X^{\underline{r}}$ counts the ordered $r$-tuples of distinct isolated vertices. A fixed tuple $(v_1, \dots, v_r)$ is isolated exactly when no pair that meets $\{v_1, \dots, v_r\}$ is an edge. There are $r(n - r)$ such pairs with one end in the tuple and $\binom{r}{2}$ with both ends in it, so $rn - r(r + 1)/2$ in all. By linearity of expectation,
$$ \mathbb{E}[X^{\underline{r}}] = n^{\underline{r}} \, (1 - p)^{rn - r(r + 1)/2} . $$ {#eq:gnp-isolated-moment}
For $0 \le p \le 1/2$ we have $-p - p^2 \le \ln(1 - p) \le -p$. So the logarithm of $(1 - p)^{rn - r(r + 1)/2}$ is
$$ -\Big( rn - \frac{r(r + 1)}{2} \Big) p + O(n p^2) = -r(\ln n + c) + O\Big( \frac{(\ln n)^2}{n} \Big) + O(p) = -r \ln n - rc + o(1) . $$
Since $n^{\underline{r}} / n^r \to 1$, the right side of @eq:gnp-isolated-moment tends to $e^{-cr}$. Now @prop:gnp-factorial-moments with $\lambda = e^{-c}$ gives the Poisson limit, and $k = 0$ gives $\mathbb{P}(X = 0) \to e^{-e^{-c}}$.
:::

@fig:gnp-isolated compares the counts in samples with the Poisson law.

::: figure fig:gnp-isolated {fig=d4-gnp-isolated width=1}
The number of isolated vertices of $G(1000, p)$ at $p = (\ln n + c)/n$, in 1000 samples with the seed 2026, against the Poisson law with mean $e^{-c}$, shown as dots. (a) $c = -1$: the mean count is 2.70, near $e = 2.72$. (b) $c = 1$: the mean count is 0.36, near $e^{-1} = 0.37$, and about 69 percent of the graphs have no isolated vertex.
:::

If $c = c(n) \to \infty$, then $\mathbb{E} X = n(1 - p)^{n - 1} \to 0$ and Markov's inequality gives $X = 0$ whp.

## Connectivity

::: theorem thm:gnp-connectivity (Connectivity of G(n, p))
Let $c$ be a real constant and $p = (\ln n + c)/n$. Then
$$ \mathbb{P}(G(n, p) \text{ is connected}) \to e^{-e^{-c}} . $$ {#eq:gnp-connectivity}
If $c = c(n) \to \infty$, the probability tends to 1, and if $c = c(n) \to -\infty$, it tends to 0.
:::

::: proof
Let $X$ be the number of isolated vertices. A connected graph on $n \ge 2$ vertices has $X = 0$. If $X = 0$ and the graph is not connected, then its smallest component has $k$ vertices with $2 \le k \le n/2$. So
$$ \mathbb{P}(X = 0) - \mathbb{P}(\text{connected}) \le \sum_{k = 2}^{\lfloor n/2 \rfloor} T_k , $$
where $T_k$ is the expected number of components with exactly $k$ vertices. By @thm:gnp-isolated-poisson it is enough to show that the sum tends to 0.

A set $S$ of $k$ vertices is a component exactly when the graph on $S$ is connected and no pair between $S$ and $[n] \setminus S$ is an edge. A connected graph on $S$ contains a spanning tree, and by Cayley's formula (@thm:cayley-formula) there are $k^{k - 2}$ trees on $S$. A fixed tree needs its $k - 1$ edges, and the $k(n - k)$ pairs that leave $S$ must be absent. These sets of pairs are disjoint, so with the union bound over the trees
$$ T_k \le \binom{n}{k} k^{k - 2} p^{k - 1} (1 - p)^{k(n - k)} . $$
Use $\binom{n}{k} \le (en/k)^k$ and $(1 - p)^{k(n - k)} \le e^{-pkn} e^{pk^2}$, with $e^{-pkn} = n^{-k} e^{-ck}$. Then
$$ T_k \le \frac{e^k n^k}{k^k} \, k^{k - 2} p^{k - 1} \, n^{-k} e^{-ck} e^{pk^2} = \frac{y_k^{\,k}}{k^2 p} , \qquad y_k = e^{1 - c} \, p \, e^{pk} . $$ {#eq:gnp-component-bound}

Small components, $2 \le k \le \sqrt{n}$. Here $pk \le (\ln n + c)/\sqrt{n} \to 0$, so $e^{pk} \le 2$ for large $n$ and $y_k \le Bp$ with $B = 2e^{1 - c}$. Then
$$ \sum_{k = 2}^{\sqrt{n}} T_k \le \frac{1}{p} \sum_{k \ge 2} (Bp)^k = \frac{B^2 p}{1 - Bp} \to 0 . $$

Large components, $\sqrt{n} < k \le n/2$. Here $e^{pk} \le e^{pn/2} = e^{c/2} \sqrt{n}$, so $y_k \le e^{1 - c/2} (\ln n + c) / \sqrt{n} \le n^{-1/3}$ for large $n$. Also $1/(k^2 p) \le n$ once $\ln n + c \ge 1$. So each of these $T_k$ is at most $n \cdot n^{-\sqrt{n}/3}$, and their sum is at most $n^2 \, n^{-\sqrt{n}/3} \to 0$.

Hence $\mathbb{P}(\text{connected}) = \mathbb{P}(X = 0) + o(1) \to e^{-e^{-c}}$. Connectivity is increasing. If $c(n) \to \infty$, then for each fixed $C$ the probability is at least $\mathbb{P}_{(\ln n + C)/n}(\text{connected})$ for large $n$, whose limit is $e^{-e^{-C}}$; let $C \to \infty$. When $p$ would exceed 1, the graph is complete and connected. The case $c(n) \to -\infty$ is the same with the upper bound $\mathbb{P}(\text{connected}) \le \mathbb{P}(X = 0)$.
:::

The proof shows more: whp no component has between 2 and $n/2$ vertices, so a graph that is not connected is a giant component and some isolated vertices. In the random graph process of @sec:gnp-monotone, whp the graph becomes connected at the edge that joins its last isolated vertex [@bollobas2001].

## Sharp and coarse thresholds

::: definition def:gnp-sharp-threshold (Sharp threshold)
Let $Q = (Q_n)$ be a nontrivial increasing property. A function $p^* = p^*(n)$ with values in $(0, 1)$ is a **sharp threshold** for $Q$ if for every $\varepsilon > 0$:

1. if $p \le (1 - \varepsilon) p^*$, then $\mathbb{P}_p(Q_n) \to 0$;
2. if $p \ge (1 + \varepsilon) p^*$, then $\mathbb{P}_p(Q_n) \to 1$.

A threshold function that is not, up to a constant factor, a sharp threshold is called a [coarse threshold]{.idx}.
:::

::: corollary cor:gnp-connectivity-sharp (Connectivity has a sharp threshold)
The function $\ln n / n$ is a sharp threshold for connectivity, and also for the property of having no isolated vertex.
:::

::: proof
Let $\varepsilon > 0$. The value $p = (1 + \varepsilon) \ln n / n$ is $(\ln n + c)/n$ with $c = \varepsilon \ln n \to \infty$, so by @thm:gnp-connectivity the probability of connectivity tends to 1, and by monotonicity it does so for all larger $p$. The value $(1 - \varepsilon) \ln n / n$ has $c = -\varepsilon \ln n \to -\infty$. The same argument with $\mathbb{P}(X = 0)$ handles the isolated vertices.
:::

The window of connectivity is narrow: the probability goes from $e^{-e^{2}} \approx 0.0006$ to $e^{-e^{-4}} \approx 0.98$ as $c$ goes from $-2$ to $4$, a change of $6/n$ in $p$, while $p^* = \ln n / n$. The thresholds of an edge in @ex:gnp-has-edge and of a triangle are coarse: at $p = a \, p^*$ with a constant $a$ the probability tends to a limit strictly between 0 and 1.

## Computing components

A disjoint-set structure holds a partition of the vertices and joins two classes in nearly constant time, so it finds the components of a sampled graph fast.

::: algorithm alg:gnp-components (Components by union-find)
1. start with $n$ classes $\{0\}, \{1\}, \dots, \{n - 1\}$
2. for each edge $\{u, v\}$, join the classes of $u$ and $v$
3. return the sizes of the classes, largest first
:::

After all edges are read, two vertices lie in one class exactly when a path joins them, so the classes are the components. The program `Components` keeps the size of each class at its root.

```go file=examples/D4/gnp/gnp.go region=components
d := NewDSU(n)
for _, e := range edges {
    d.Union(e.U, e.V)
}
var sizes []int
for v := 0; v < n; v++ {
    if d.Find(v) == v {
        sizes = append(sizes, d.size[v])
    }
}
slices.SortFunc(sizes, func(a, b int) int { return b - a })
```

The graph is connected when one class is left. @fig:gnp-connectivity compares the limit @eq:gnp-connectivity with simulations.

::: figure fig:gnp-connectivity {fig=d4-gnp-connectivity width=1}
The probability that $G(n, p)$ is connected at $p = (\ln n + c)/n$ against $c$, for $n = 100$, $1000$ and $10\,000$, from 400, 400 and 200 runs of the random graph process with the seed 2026. The dashed curve is the limit $e^{-e^{-c}}$. At $c = 0$ the estimates are 0.39, 0.40 and 0.35, and the limit is 0.37.
:::

::: remark rem:gnp-gilbert-recursion (Gilbert's exact formula)
Let $C_n$ be the probability that $G(n, p)$ is connected. The component of vertex 1 has $k$ vertices with probability $\binom{n - 1}{k - 1} C_k (1 - p)^{k(n - k)}$: choose the other $k - 1$ vertices, make the graph on them connected, and forbid the $k(n - k)$ pairs that leave. So
$$ C_n = 1 - \sum_{k = 1}^{n - 1} \binom{n - 1}{k - 1} C_k \, (1 - p)^{k(n - k)} , \qquad C_1 = 1 . $$
Gilbert gave this exact recursion in 1959 [@gilbert1959]. With the binomial coefficients computed through their logarithms it takes order $n^2$ steps, and at $p = \ln n / n$ it gives $C_n = 0.3886$, $0.3785$ and $0.3740$ for $n = 100$, $400$ and $1000$.
:::

::: check chk:gnp-connectivity
1. For $n = 10^6$ and $p = (\ln n + 2)/n$, what is the limit probability that $G(n, p)$ is connected?
2. Compute $\mathbb{E}[X^{\underline{2}}]$ for the number $X$ of isolated vertices of $G(n, p)$, and find its limit at $p = \ln n / n$.
3. Use @rem:gnp-gilbert-recursion to find $C_2$ and $C_3$ as polynomials in $p$.
:::
