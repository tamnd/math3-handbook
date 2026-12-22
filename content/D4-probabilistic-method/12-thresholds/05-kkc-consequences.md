---
title: Consequences
---

@cor:kkc-fknp turns a spread measure into a threshold. For a property whose minimal elements have $\ell$ points, a $\tau$-spread measure on them gives $p_c \le 16 \, \tau \big( \lfloor \log_2 \ell \rfloor + 1 \big)$. In this section the measure is always the uniform random copy of the structure, and the work is to bound $\mathbb{P}(T \subseteq S)$ for a random copy $S$. One estimate on falling factorials does most of it.

::: lemma lem:kkc-falling (A bound on falling factorials)
For integers $0 \le s \le m$ with $m \ge 1$, we have $m^{\underline{s}} = m (m - 1) \cdots (m - s + 1) \ge (m/e)^s$.
:::

::: proof
The logarithm $\ln x$ increases, so $\ln j \ge \int_{j-1}^{j} \ln x \, dx$ for each $j \ge 1$. Summing over $j = m - s + 1, \dots, m$,
$$ \ln m^{\underline{s}} \ge \int_{m-s}^{m} \ln x \, dx = m \ln m - (m - s) \ln (m - s) - s , $$
with $0 \ln 0 = 0$. Since $\ln (m - s) \le \ln m$, the right side is at least $m \ln m - (m - s) \ln m - s = s \ln m - s$.
:::

::: lean lem:kkc-falling
:::

## Hamilton cycles

::: theorem thm:kkc-hamilton (Hamilton cycles) {lean="none: rests on cor:kkc-fknp"}
Let $n \ge 3$, and let $\mathcal{F}$ be the up-set of the graphs on $[n]$ with a Hamilton cycle. Then
$$ p_c(\mathcal{F}) \le \frac{32 e \big( \lfloor \log_2 n \rfloor + 1 \big)}{n - 1} . $$
:::

::: proof
The minimal elements are the $(n - 1)!/2$ Hamilton cycles of $K_n$, each with $n$ edges, so $\ell = n$. Let $C$ be a uniform random Hamilton cycle, as a set of edges. We show that its law is $\tau$-spread with $\tau = 2e/(n - 1)$. Then @cor:kkc-fknp gives the theorem.

Let $T$ be a set of $s$ edges. If $s = n$, then $T \subseteq C$ forces $T = C$, and $\mathbb{P}(T \subseteq C) \le 2/(n - 1)!$. By @lem:kkc-falling, $(n - 1)! \ge \big( (n - 1)/e \big)^{n-1}$, so this is at most $2 e^{n-1} / (n - 1)^{n-1}$, which is below $\tau^n = 2^n e^n / (n - 1)^n$ since $2(n - 1) < 2^n e$.

For $s = 0$ the bound is $1 \le 1$. Now let $1 \le s \le n - 1$. If $T$ lies in a Hamilton cycle, then $T$ is a *linear forest*: a disjoint union of $c \ge 1$ paths, with no vertex of degree $3$ or more and no cycle. These paths cover $s + c$ vertices. Contract each path to a single unit. The $n - s - c$ other vertices are units too, so there are $n - s$ units. A Hamilton cycle that contains $T$ is a cyclic order of the units, with a direction for each path. There are $(n - s - 1)!/2$ cyclic orders up to reversal and $2^c$ choices of directions, so $2^{c-1} (n - s - 1)!$ cycles contain $T$. The formula also holds when $n - s \le 2$, as a direct count shows. Hence, with $c \le s$ and @lem:kkc-falling for $m = n - 1$,
$$ \mathbb{P}(T \subseteq C) = \frac{2^{c-1} (n - s - 1)!}{(n - 1)!/2} = \frac{2^c}{(n - 1)^{\underline{s}}} \le \frac{2^s e^s}{(n - 1)^s} = \tau^s . $$
If $T$ is not a linear forest and $s < n$, then $\mathbb{P}(T \subseteq C) = 0$.
:::

The bound has the right order. A Hamilton cycle needs each vertex to have degree at least $2$, so as for perfect matchings, $p_c(\mathcal{F}) > \ln n / n$ for large $n$. The true value is $(\ln n + \ln \ln n + O(1))/n$ by @prop:gnp-hamilton. The constant $32e$ is far from $1$, as @fig:kkc-hamilton shows, but the proof used nothing about Hamilton cycles except a count. The expectation threshold is of order $1/n$: the pairs of edges at the vertex $1$ form a cover of cost $\binom{n-1}{2} p^2$, so $q(\mathcal{F}) \ge 1/\sqrt{(n - 1)(n - 2)} > 1/(n - 1)$, and @prop:kkc-spread-bound gives $q(\mathcal{F}) < 2e/(n - 1)$.

::: figure fig:kkc-hamilton {fig=d4-kkc-hamilton width=1}
Hamilton cycles in $G(n, p)$, with $n p$ against $n$ on logarithmic axes. The top curve is the bound of @thm:kkc-hamilton times $n$. The dashed curve is the limit form $\ln n + \ln \ln n - \ln \ln 2$ of $n \, p_c$ from @prop:gnp-hamilton, and the lowest curve is $\ln n$. At $n = 100$ the bound is $615$ and the limit form is $6.50$. At $n = 10^6$ they are $1740$ and $16.8$. The two upper curves keep a bounded ratio.
:::

## Perfect matchings in hypergraphs

The opening asked for the threshold of a perfect matching in a random $3$-uniform hypergraph. The same method answers it up to a constant factor, for each uniformity $k$.

::: theorem thm:kkc-hypergraph-matching (Perfect matchings of uniform hypergraphs) {lean="none: rests on cor:kkc-fknp"}
Let $k \ge 2$ and let $n \ge k$ be a multiple of $k$. Let $\mathcal{F}$ be the up-set of the $k$-uniform hypergraphs on $[n]$ with a perfect matching, on the set $X$ of the $\binom{n}{k}$ subsets of size $k$. Then
$$ p_c(\mathcal{F}) \le 16 \Big( \frac{e k}{n} \Big)^{k-1} \Big( \Big\lfloor \log_2 \frac{n}{k} \Big\rfloor + 1 \Big) . $$
:::

::: proof
Let $\Phi(n)$ be the number of perfect matchings of the complete $k$-uniform hypergraph on $n$ vertices. The edge of a perfect matching that contains the vertex $1$ can be chosen in $\binom{n-1}{k-1}$ ways, and the rest is a perfect matching of the other $n - k$ vertices. So $\Phi(n) = \binom{n-1}{k-1} \Phi(n - k)$. Each perfect matching has $\ell = n/k$ edges.

Let $M$ be a uniform random perfect matching, and $T$ a set of $s$ edges. If $T$ is not a matching, $\mathbb{P}(T \subseteq M) = 0$. If it is, the perfect matchings that contain $T$ are the perfect matchings of the other $n - ks$ vertices. With $m_j = n - jk$,
$$ \mathbb{P}(T \subseteq M) = \frac{\Phi(n - ks)}{\Phi(n)} = \prod_{j=0}^{s-1} \binom{m_j - 1}{k - 1}^{-1} . $$
From $\binom{m}{k} \ge (m/k)^k$ we get $\binom{m - 1}{k - 1} = \frac{k}{m} \binom{m}{k} \ge (m/k)^{k-1}$. So each factor is at most $(k/m_j)^{k-1}$, and
$$ \mathbb{P}(T \subseteq M) \le \Big( \prod_{j=0}^{s-1} \frac{k}{n - jk} \Big)^{k-1} = \Big( \frac{1}{(n/k)^{\underline{s}}} \Big)^{k-1} \le \Big( \frac{e k}{n} \Big)^{(k-1)s} , $$
by @lem:kkc-falling with $m = n/k$. So the law of $M$ is $\tau$-spread with $\tau = (ek/n)^{k-1}$, and @cor:kkc-fknp gives the bound.
:::

For $k = 3$ the bound is of order $\ln n / n^2$, the order that the opening found from the isolated vertices. For $k = 2$ it gives $p_c \le 32 e \big( \lfloor \log_2 (n/2) \rfloor + 1 \big)/n$ for the perfect matchings of $G(n, p)$. Johansson, Kahn and Vu proved more.

::: proposition prop:kkc-jkv (Shamir's problem, stated) {lean="none: a cited result, stated without proof in the book"}
For each $k \ge 2$ there is a constant $C_k$ as follows. Let $p = C_k \ln n / n^{k-1}$, and let $n \to \infty$ through the multiples of $k$. Then the random $k$-uniform hypergraph on $[n]$ has a perfect matching with probability tending to $1$ [@johanssonkahnvu2008].
:::

@thm:kkc-hypergraph-matching bounds $p_c$, where the probability is $1/2$. With @thm:gnp-bollobas-thomason it gives a perfect matching whp when $p \, n^{k-1} / \ln n \to \infty$. Johansson, Kahn and Vu reach probability near $1$ at a constant multiple of $\ln n / n^{k-1}$.

## Spanning trees of bounded degree

Let $Y$ be a tree on $[n]$ with $n \ge 2$ and largest degree $\Delta$. A *copy* of $Y$ is the edge set $\sigma(Y) = \{ \sigma(u) \sigma(v) : uv \in Y \}$ for a permutation $\sigma$ of $[n]$. Let $\mathcal{F}$ be the up-set of the graphs on $[n]$ that contain a copy of $Y$. Its minimal elements are the copies, each with $\ell = n - 1$ edges.

::: proposition prop:kkc-spanning-tree (Spanning trees) {lean="none: rests on cor:kkc-fknp"}
For a tree $Y$ on $[n]$ with $n \ge 2$ and largest degree $\Delta$,
$$ p_c(\mathcal{F}) \le \frac{16 e^2 \Delta \big( \lfloor \log_2 (n - 1) \rfloor + 1 \big)}{n} . $$
:::

::: proof
Let $\sigma$ be a uniform random permutation and $S = \sigma(Y)$. Its law is a probability measure on the copies. Let $T$ be a set of $s \ge 1$ edges. If $T$ has a cycle, then $\mathbb{P}(T \subseteq S) = 0$. Otherwise $T$ is a forest. Let $c$ be the number of its components with an edge, and $V(T)$ its set of $s + c$ vertices.

The event $T \subseteq \sigma(Y)$ says that $\varphi = \sigma^{-1}$, restricted to $V(T)$, maps each edge of $T$ to an edge of $Y$. We count such maps. In each component of $T$, pick a root and list the vertices so that each one after the root has a neighbor earlier in the list. The root has at most $n$ images. Each later vertex must map to a neighbor of the image of that earlier neighbor, so it has at most $\Delta$ images. A component with $v$ vertices has $v - 1$ edges, so there are at most $n^c \Delta^s$ such maps. Each injective map from $V(T)$ to $[n]$ is the restriction of $\sigma^{-1}$ with probability $1 / n^{\underline{s+c}}$. By @lem:kkc-falling, and with $c \le s$,
$$ \mathbb{P}(T \subseteq S) \le \frac{n^c \Delta^s}{n^{\underline{s+c}}} \le \frac{n^c \Delta^s e^{s+c}}{n^{s+c}} = \Big( \frac{e \Delta}{n} \Big)^s e^c \le \Big( \frac{e^2 \Delta}{n} \Big)^s . $$
So the law of $S$ is $\tau$-spread with $\tau = e^2 \Delta / n$, and @cor:kkc-fknp gives the bound.
:::

For a path, $\Delta = 2$, and the bound is of order $\ln n / n$, the right order since a graph with a spanning path has no isolated vertex. For a star, $\Delta = n - 1$, and the bound is useless, as it should be: the star needs a vertex of degree $n - 1$, which appears only for $p$ near $1$. Montgomery proved the bound of the right order in the bounded case, which Kahn had conjectured.

::: proposition prop:kkc-montgomery (Spanning trees, stated) {lean="none: a cited result, stated without proof in the book"}
For each $\Delta$ there is a constant $C_\Delta$ as follows. For each $n$, let $Y_n$ be a tree on $[n]$ with largest degree at most $\Delta$. Then the random graph $G(n, C_\Delta \ln n / n)$ contains a copy of $Y_n$ with probability tending to $1$ [@montgomery2019].
:::

::: check chk:kkc-consequences
1. For $n = 4$, count the Hamilton cycles of $K_4$ that contain a fixed edge, and compare with the formula $2^{c-1} (n - s - 1)!$.
2. What does @thm:kkc-hypergraph-matching give for $k = 2$ and $n = 4$, and is it useful?
3. Why does the proof of @prop:kkc-spanning-tree need $c \le s$?
:::
