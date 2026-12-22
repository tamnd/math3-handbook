---
title: Isolated vertices and connectivity
---

A connected graph on $n \ge 2$ vertices has no isolated vertex, that is, no vertex of degree 0. The converse fails in general, but in $G(n, p)$ near $p = \ln n / n$ it holds whp.

## Factorial moments

A count $X$ of rare events often tends to a Poisson law. One proof compares the factorial moments $\mathbb{E}[X^{\underline{r}}]$ with $\lambda^r$, the factorial moments of the Poisson law with mean $\lambda$. Here $X^{\underline{r}}$ counts the ordered $r$-tuples of distinct objects.

::: proposition prop:gnp-factorial-moments (The method of factorial moments) {lean="none: the method of moments for the Poisson law; the proof is long"}
Let $\lambda > 0$, and let $X_n$ be random variables with values in $\{0, 1, 2, \dots\}$ and finite moments. If $\mathbb{E}[X_n^{\underline{r}}] \to \lambda^r$ for every integer $r \ge 1$, then $\mathbb{P}(X_n = k) \to e^{-\lambda} \lambda^k / k!$ for every $k \ge 0$.
:::

::: proof
Fix $k \ge 0$ and an integer $x \ge 0$. For $t \ge 0$ put
$$ S_t(x) = \binom{x}{k} \sum_{j = 0}^{t} (-1)^j \binom{x - k}{j} , $$
with $S_t(x) = 0$ for $x < k$. If $x = k$, then $S_t(x) = 1$. If $x > k$, then @lem:ie-partial-binomial with $m = x - k$ gives $S_t(x) = (-1)^t \binom{x}{k} \binom{x - k - 1}{t}$. So $S_t(x) - \mathbf{1}[x = k]$ is at least 0 for even $t$ and at most 0 for odd $t$, as in @thm:bonferroni. Since $\binom{x}{k} \binom{x - k}{j} = \binom{k + j}{k} \binom{x}{k + j}$ and $\binom{x}{r} = x^{\underline{r}} / r!$,
$$ S_t(x) = \sum_{j = 0}^{t} (-1)^j \binom{k + j}{k} \frac{x^{\underline{k + j}}}{(k + j)!} . $$
Put $x = X_n$ and take expectations. For even $t$,
$$ \mathbb{P}(X_n = k) \le \sum_{j = 0}^{t} (-1)^j \binom{k + j}{k} \frac{\mathbb{E}[X_n^{\underline{k + j}}]}{(k + j)!} \to \sum_{j = 0}^{t} (-1)^j \frac{\lambda^{k + j}}{k! \, j!} = \frac{\lambda^k}{k!} \sum_{j = 0}^{t} \frac{(-\lambda)^j}{j!} , $$
and for odd $t$ the same holds with $\ge$. Let $t \to \infty$ through even and odd values.
:::

## Isolated vertices

::: theorem thm:gnp-isolated-poisson (Isolated vertices) {lean="none: rests on prop:gnp-factorial-moments"}
Let $c$ be a real constant, let $p = (\ln n + c)/n$, and let $X$ be the number of isolated vertices of $G(n, p)$. Then $\mathbb{E}[X^{\underline{r}}] \to e^{-cr}$ for each $r \ge 1$, and $X$ tends in law to the Poisson law with mean $e^{-c}$. In particular $\mathbb{P}(X = 0) \to e^{-e^{-c}}$.
:::

::: proof
Fix $r \ge 1$. A tuple of $r$ distinct vertices is isolated when none of the $r(n - r) + \binom{r}{2} = rn - r(r + 1)/2$ pairs that meet it is an edge. So
$$ \mathbb{E}[X^{\underline{r}}] = n^{\underline{r}} \, (1 - p)^{rn - r(r + 1)/2} . $$ {#eq:gnp-isolated-moment}
Since $\ln(1 - p) = -p + O(p^2)$, the logarithm of the power of $1 - p$ is
$$ -\Big( rn - \frac{r(r + 1)}{2} \Big) p + O(n p^2) = -r(\ln n + c) + O\Big( \frac{(\ln n)^2}{n} \Big) + O(p) = -r \ln n - rc + o(1) . $$
Since $n^{\underline{r}} / n^r \to 1$, @eq:gnp-isolated-moment tends to $e^{-cr}$, and @prop:gnp-factorial-moments with $\lambda = e^{-c}$ ends the proof.
:::

@fig:gnp-isolated compares the counts in samples with the Poisson law.

::: figure fig:gnp-isolated {fig=d4-gnp-isolated width=1}
Isolated vertices of $G(1000, (\ln n + c)/n)$ in 1000 samples (seed 2026), against the Poisson law with mean $e^{-c}$ (dots). (a) $c = -1$: mean count 2.70. (b) $c = 1$: mean count 0.36.
:::

## Connectivity

::: theorem thm:gnp-connectivity (Connectivity of G(n, p)) {lean="none: rests on thm:gnp-isolated-poisson and a count of small components; the proof is long"}
Let $c$ be a real constant and $p = (\ln n + c)/n$. Then
$$ \mathbb{P}(G(n, p) \text{ is connected}) \to e^{-e^{-c}} . $$ {#eq:gnp-connectivity}
If $c = c(n) \to \infty$, the probability tends to 1, and if $c = c(n) \to -\infty$, it tends to 0.
:::

::: proof
Let $X$ be the number of isolated vertices. If $X = 0$ and the graph is not connected, its smallest component has $k$ vertices with $2 \le k \le n/2$. So
$$ \mathbb{P}(X = 0) - \mathbb{P}(\text{connected}) \le \sum_{k = 2}^{\lfloor n/2 \rfloor} T_k , $$
where $T_k$ is the expected number of components with $k$ vertices. We show that the sum tends to 0.

A set $S$ of $k$ vertices is a component when it carries a spanning tree, one of $k^{k - 2}$ by @thm:cayley-formula, and none of the $k(n - k)$ pairs that leave $S$ is an edge. By the union bound over the trees,
$$ T_k \le \binom{n}{k} k^{k - 2} p^{k - 1} (1 - p)^{k(n - k)} . $$
With $\binom{n}{k} \le (en/k)^k$ and $(1 - p)^{k(n - k)} \le n^{-k} e^{-ck} e^{pk^2}$,
$$ T_k \le \frac{e^k n^k}{k^k} \, k^{k - 2} p^{k - 1} \, n^{-k} e^{-ck} e^{pk^2} = \frac{y_k^{\,k}}{k^2 p} , \qquad y_k = e^{1 - c} \, p \, e^{pk} . $$ {#eq:gnp-component-bound}

Small components, $2 \le k \le \sqrt{n}$. Here $pk \le (\ln n + c)/\sqrt{n} \to 0$, so $e^{pk} \le 2$ for large $n$ and $y_k \le Bp$ with $B = 2e^{1 - c}$. Then
$$ \sum_{k = 2}^{\sqrt{n}} T_k \le \frac{1}{p} \sum_{k \ge 2} (Bp)^k = \frac{B^2 p}{1 - Bp} \to 0 . $$

Large components, $\sqrt{n} < k \le n/2$. Here $e^{pk} \le e^{c/2} \sqrt{n}$, so $y_k \le n^{-1/3}$ for large $n$, and $1/(k^2 p) \le n$. So the sum is at most $n^2 \, n^{-\sqrt{n}/3} \to 0$.

Hence $\mathbb{P}(\text{connected}) = \mathbb{P}(X = 0) + o(1) \to e^{-e^{-c}}$ by @thm:gnp-isolated-poisson. If $c(n) \to \infty$, compare by monotonicity with a fixed $C$ and let $C \to \infty$. If $c(n) \to -\infty$, use $\mathbb{P}(\text{connected}) \le \mathbb{P}(X = 0)$ in the same way.
:::

So whp a graph that is not connected is a giant component and isolated vertices. In the random graph process, whp the graph becomes connected when its last isolated vertex gets an edge [@bollobas2001].

## Sharp and coarse thresholds

::: definition def:gnp-sharp-threshold (Sharp threshold)
Let $Q = (Q_n)$ be a nontrivial increasing property. A function $p^* = p^*(n)$ with values in $(0, 1)$ is a **sharp threshold** for $Q$ if for every $\varepsilon > 0$:

1. if $p \le (1 - \varepsilon) p^*$, then $\mathbb{P}_p(Q_n) \to 0$;
2. if $p \ge (1 + \varepsilon) p^*$, then $\mathbb{P}_p(Q_n) \to 1$.

A threshold function that is not, up to a constant factor, a sharp threshold is called a [coarse threshold]{.idx}.
:::

::: lean def:gnp-sharp-threshold
:::

::: corollary cor:gnp-connectivity-sharp (Connectivity has a sharp threshold) {lean="none: rests on thm:gnp-connectivity"}
The function $\ln n / n$ is a sharp threshold for connectivity, and also for the property of having no isolated vertex.
:::

::: proof
The values $(1 \pm \varepsilon) \ln n / n$ have $c = \pm \varepsilon \ln n \to \pm \infty$ in @thm:gnp-connectivity, and its proof covers $\mathbb{P}(X = 0)$ too.
:::

The probability of connectivity goes from $0.0006$ to $0.98$ as $c$ goes from $-2$ to $4$, a change of $6/n$ in $p$. The thresholds of an edge (@ex:gnp-has-edge) and of a triangle are coarse.

## Computing components

A disjoint-set structure joins two classes of a partition in nearly constant time.

::: algorithm alg:gnp-components (Components by union-find)
1. start with $n$ classes $\{0\}, \{1\}, \dots, \{n - 1\}$
2. for each edge $\{u, v\}$, join the classes of $u$ and $v$
3. return the sizes of the classes, largest first
:::

At the end the classes are the components. The program `Components` keeps the size of each class at its root.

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

@fig:gnp-connectivity compares @eq:gnp-connectivity with simulations.

::: figure fig:gnp-connectivity {fig=d4-gnp-connectivity width=1}
The probability that $G(n, (\ln n + c)/n)$ is connected against $c$, for $n = 100$, $1000$ and $10\,000$ (400, 400 and 200 runs, seed 2026). The dashed curve is $e^{-e^{-c}}$.
:::

::: remark rem:gnp-gilbert-recursion (Gilbert's exact formula)
Let $C_n$ be the probability that $G(n, p)$ is connected. The component of vertex 1 has $k$ vertices with probability $\binom{n - 1}{k - 1} C_k (1 - p)^{k(n - k)}$. So
$$ C_n = 1 - \sum_{k = 1}^{n - 1} \binom{n - 1}{k - 1} C_k \, (1 - p)^{k(n - k)} , \qquad C_1 = 1 . $$
Gilbert gave this recursion in 1959 [@gilbert1959]. At $p = \ln n / n$ it gives $C_n = 0.3886$, $0.3785$ and $0.3740$ for $n = 100$, $400$ and $1000$.
:::

::: check chk:gnp-connectivity
1. For $n = 10^6$ and $p = (\ln n + 2)/n$, what is the limit probability that $G(n, p)$ is connected?
2. Compute $\mathbb{E}[X^{\underline{2}}]$ for the number $X$ of isolated vertices of $G(n, p)$, and find its limit at $p = \ln n / n$.
3. Use @rem:gnp-gilbert-recursion to find $C_2$ and $C_3$ as polynomials in $p$.
:::
