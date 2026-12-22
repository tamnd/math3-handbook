---
title: Edge and vertex exposure
---

A function of $G(n, p)$ is a function of $N = \binom{n}{2}$ independent indicators, one for each pair of vertices. We reveal these indicators in a fixed order and follow the conditional mean of the function. This gives a martingale that starts at the mean and ends at the value.

## Exposure martingales

Throughout, the pairs of $[n]$ come in the order
$$ \{1, 2\}, \ \{1, 3\}, \ \{2, 3\}, \ \{1, 4\}, \ \{2, 4\}, \ \{3, 4\}, \ \{1, 5\}, \ \dots , $$
by the larger vertex first and then by the smaller one. Call them $e_1, \dots, e_N$. The first $\binom{i}{2}$ pairs are the pairs inside $[i]$. For a graph $G$ on $[n]$ let $I_j(G)$ be 1 if $e_j$ is an edge of $G$ and 0 if not.

::: definition def:expo-exposure (Exposure martingales) {lean="none: the exposure filtrations of `G(n, p)` need the coordinates of `binomialRandom`, not in Mathlib"}
Let $f$ be a real function on the graphs with the vertex set $[n]$, and let $G = G(n, p)$.

1. For $0 \le i \le N$ let $\mathcal{F}_i = \sigma(I_1(G), \dots, I_i(G))$ and $X_i = \mathbb{E}[f(G) \mid \mathcal{F}_i]$. The sequence $X_0, \dots, X_N$ is the **edge exposure martingale** of $f$.
2. For $1 \le i \le n$ let $\mathcal{F}'_i = \mathcal{F}_{\binom{i}{2}}$, the $\sigma$-algebra of the pairs inside $[i]$, and $Y_i = \mathbb{E}[f(G) \mid \mathcal{F}'_i]$. The sequence $Y_1, \dots, Y_n$ is the **vertex exposure martingale** of $f$.
:::

Both are an **exposure martingale** of $f$. The space is finite, so the conditional means are averages (P1, @def:conditional-expectation). For $a \in \{0, 1\}^i$ let $g_i(a)$ be the mean of $f$ over $G(n, p)$ given $I_j(G) = a_j$ for $j \le i$:
$$ g_i(a) = \sum_{b \in \{0, 1\}^{N - i}} f(G_{a b}) \, p^{|b|} (1 - p)^{N - i - |b|} , $$ {#eq:expo-average}
where $G_{ab}$ is the graph with the indicators $a_1, \dots, a_i, b_1, \dots, b_{N - i}$ and $|b|$ is the number of ones in $b$. Then $X_i = g_i(I_1(G), \dots, I_i(G))$, and $Y_i = X_{\binom{i}{2}}$.

::: proposition prop:expo-doob-exposure (Exposure martingales are Doob martingales) {lean="none: rests on def:expo-exposure"}
Let $f$ and $G$ be as in @def:expo-exposure.

1. $(X_i)$ is a martingale for the filtration $(\mathcal{F}_i)$, with $X_0 = \mathbb{E}[f(G)]$ and $X_N = f(G)$.
2. $(Y_i)$ is a martingale for $(\mathcal{F}'_i)$, with $Y_1 = \mathbb{E}[f(G)]$ and $Y_n = f(G)$.
3. If $|f(H) - f(H')| \le 1$ whenever $H$ and $H'$ differ in exactly one pair, then $|X_i - X_{i-1}| \le 1$ for $1 \le i \le N$. If $|f(H) - f(H')| \le 1$ whenever $H$ and $H'$ differ only in pairs that contain one vertex, then $|Y_i - Y_{i-1}| \le 1$ for $2 \le i \le n$.
:::

::: proof
1. The $\sigma$-algebras $\mathcal{F}_i$ increase, so they form a filtration (P3, @def:mart-filtration). $X_i$ is the conditional mean of the bounded variable $f(G)$ given $\mathcal{F}_i$, so $(X_i)$ is the Doob martingale of part 4 of P3, @prop:mart-examples. The $\sigma$-algebra $\mathcal{F}_0$ is trivial, so $X_0 = \mathbb{E}[f(G)]$. The indicators of all pairs determine $G$, so $X_N = f(G)$.

2. $(\mathcal{F}'_i)$ is a subsequence of $(\mathcal{F}_i)$, so the same argument applies. There is no pair inside $[1]$, so $\mathcal{F}'_1$ is trivial.

3. By @eq:expo-average and the independence of the indicators, $g_{i-1}(a) = (1 - p) \, g_i(a, 0) + p \, g_i(a, 1)$. Each graph $G_{a0b}$ differs from $G_{a1b}$ only in the pair $e_i$, so $|g_i(a, 1) - g_i(a, 0)| \le 1$. Hence $X_i - X_{i-1}$ equals $p (g_i(a, 0) - g_i(a, 1))$ or $(1 - p)(g_i(a, 1) - g_i(a, 0))$, and its absolute value is at most 1. For the vertex exposure, let $k = \binom{i - 1}{2}$ and $r = i - 1$, the number of pairs $\{j, i\}$ with $j < i$. In the same way $g_k(a)$ is a weighted mean of the values $g_{k + r}(a, c)$ over $c \in \{0, 1\}^r$. Two such values differ by at most 1, since the graphs differ only in pairs at the vertex $i$. So $Y_i = g_{k + r}(a, c)$ lies within 1 of their mean $Y_{i-1}$.
:::

::: example ex:expo-clique-four (The clique number on four vertices)
Let $\omega(G)$ be the clique number of $G$, the largest size of a clique, and let $G = G(4, 1/2)$. Of the 64 graphs on $[4]$, 1 has $\omega = 1$, 40 have $\omega = 2$, 22 have $\omega = 3$ and 1 has $\omega = 4$. So $X_0 = \mathbb{E}[\omega(G)] = 151/64 \approx 2.36$. If $\{1, 2\}$ is an edge, then 32 graphs remain, and $X_1 = 81/32$. Adding or deleting one edge changes $\omega$ by at most 1, so each step has size at most 1. @fig:expo-exposure shows the whole tree of conditional means.
:::

::: figure fig:expo-exposure {fig=d4-expo-exposure width=1}
The edge exposure martingale of the clique number of $G(4, 1/2)$. Each conditional mean is the average of its two children. The marked path follows the graph with the edges $\{1, 2\}, \{1, 3\}, \{1, 4\}, \{3, 4\}$ (seed 7): $151/64, 81/32, 11/4, 19/8, 11/4, 5/2, 3$.
:::

The averages of @eq:expo-average give an algorithm for small graphs.

::: algorithm alg:expo-exposure-path (The path of an exposure martingale)
1. for each $x \in \{0, 1\}^N$, let $a[x] = f(G_x)$, where $G_x$ has the edge $e_j$ when $x_j = 1$
2. let $X_N = a[x^*]$, where $x^*$ holds the indicators of the given graph
3. for $k = N, N - 1, \dots, 1$: replace each $a[x]$, with $x$ indexed by its first $k - 1$ indicators, by $(1 - p) \, a[x, 0] + p \, a[x, 1]$, and let $X_{k-1}$ be the value at the first $k - 1$ indicators of $x^*$
4. return $X_0, \dots, X_N$
:::

The program needs $2^N$ values, so it stops at $n = 7$, with $N = 21$.

```go file=examples/D4/martingale/martingale.go region=exposure
// ExposurePath gives the edge exposure martingale X_0, ..., X_m of f for G(n, p) along the graph g, where n = g.N,
// m = C(n, 2) and the edges come in the order of Edges: X_i is the mean of f over G(n, p) given that the first i
// edges agree with g. The vertex exposure martingale at vertex i is X_{C(i, 2)}. It needs n <= MaxExposure and 0 <= p <= 1.
func ExposurePath(g Graph, p float64, f func(Graph) float64) ([]float64, error) {
    if g.N < 0 || g.N > MaxExposure {
        return nil, ErrSize
    }
    if !(p >= 0 && p <= 1) {
        return nil, ErrProb
    }
    edges := Edges(g.N)
    m := len(edges)
    // a[x] is f of the graph in which edge j is present when bit j of x is set.
    a := make([]float64, 1<<uint(m))
    h, _ := NewGraph(g.N)
    for x := range a {
        for v := range h.Adj {
            h.Adj[v] = 0
        }
        for j, e := range edges {
            if x>>uint(j)&1 == 1 {
                h.Toggle(e[0], e[1])
            }
        }
        a[x] = f(h)
    }
    // own holds the edges of g as a bit set in the same order.
    own := 0
    for j, e := range edges {
        if g.HasEdge(e[0], e[1]) {
            own |= 1 << uint(j)
        }
    }
    path := make([]float64, m+1)
    path[m] = a[own]
    for k := m - 1; k >= 0; k-- {
        // Average out edge k: then a[x] for x < 2^k is the mean given the edges 0, ..., k-1 of x.
        half := 1 << uint(k)
        for x := 0; x < half; x++ {
            a[x] = (1-p)*a[x] + p*a[x+half]
        }
        path[k] = a[own&(half-1)]
    }
    return path, nil
}
```

The test `TestExposurePath` runs it for the clique number on $G(4, 1/2)$. It checks that the path starts at the mean, ends at $\omega$, and moves by at most 1 at each step. It also checks the exact path of @fig:expo-exposure.

## Lipschitz functions of graphs

Part 3 of @prop:expo-doob-exposure suggests a name for the two conditions.

::: definition def:expo-lipschitz (Edge and vertex Lipschitz functions)
Let $f$ be a real function on the graphs with the vertex set $[n]$.

1. $f$ is an **edge Lipschitz function** if $|f(H) - f(H')| \le 1$ for all graphs $H$ and $H'$ that differ in exactly one pair.
2. $f$ is a **vertex Lipschitz function** if $|f(H) - f(H')| \le 1$ for all graphs $H$ and $H'$ that agree on every pair that does not contain a vertex $v$, for some $v \in [n]$.
:::

::: lean def:expo-lipschitz
:::

A vertex Lipschitz function is edge Lipschitz, since a pair contains a vertex. The number of edges is edge Lipschitz but not vertex Lipschitz for $n \ge 3$. The chromatic number is vertex Lipschitz: if $H$ and $H'$ agree off the vertex $v$, color $H' - v$ as $H - v$ and give $v$ a new color, so $\chi(H') \le \chi(H - v) + 1 \le \chi(H) + 1$. The same argument applies to the clique number and the independence number. These are [[lipschitz-map|Lipschitz maps]] with the constant 1 (N3, @def:mcont-lipschitz) for the distance that counts the pairs or the vertices in which two graphs differ.

## The bounded differences inequality

The next theorem is the main tool of the chapter.

::: theorem thm:expo-bounded-differences (The bounded differences inequality) {lean="none: McDiarmid's inequality is not in Mathlib; the martingale proof is long"}
Let $\xi_1, \dots, \xi_N$ be independent random variables, where $\xi_k$ takes values in a finite set $\Omega_k$. Let $f \colon \Omega_1 \times \cdots \times \Omega_N \to \mathbb{R}$, and let $c_1, \dots, c_N \ge 0$ satisfy $|f(x) - f(x')| \le c_k$ whenever $x$ and $x'$ differ only in the coordinate $k$. Let $C = \sum_{k=1}^N c_k^2 > 0$ and $Z = f(\xi_1, \dots, \xi_N)$. Then for each $t > 0$,
$$ \mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-2t^2/C} \qquad \text{and} \qquad \mathbb{P}(Z - \mathbb{E}Z \le -t) \le e^{-2t^2/C} . $$ {#eq:expo-bounded-differences}
:::

::: proof
For $0 \le k \le N$ and $x_j \in \Omega_j$ let $g_k(x_1, \dots, x_k) = \mathbb{E}[f(x_1, \dots, x_k, \xi_{k+1}, \dots, \xi_N)]$, a finite sum. Let $M_k = g_k(\xi_1, \dots, \xi_k)$. Then $M_0 = \mathbb{E}Z$ and $M_N = Z$, and $(M_k)$ is the Doob martingale of $Z$ for $\sigma(\xi_1, \dots, \xi_k)$.

Fix $k \ge 1$ and $y = (x_1, \dots, x_{k-1})$. By the independence of $\xi_k$ from the other variables, $g_{k-1}(y) = \mathbb{E}[g_k(y, \xi_k)]$. Let $h(\omega) = g_k(y, \omega) - g_{k-1}(y)$ for $\omega \in \Omega_k$. Then $\mathbb{E}[h(\xi_k)] = 0$. For $\omega, \omega' \in \Omega_k$ the difference $g_k(y, \omega) - g_k(y, \omega')$ is a mean of differences of $f$ at points that differ only in the coordinate $k$, so $|h(\omega) - h(\omega')| \le c_k$. So $h(\xi_k)$ lies in the interval $[a, a + c_k]$ with $a = \min h$, and Hoeffding's lemma (P1, @lem:lln-hoeffding-lemma) gives
$$ \mathbb{E}\big[ e^{s h(\xi_k)} \big] \le e^{s^2 c_k^2/8} \qquad \text{for } s \in \mathbb{R} . $$
Given $(\xi_1, \dots, \xi_{k-1}) = y$, the step $M_k - M_{k-1}$ equals $h(\xi_k)$, and $\xi_k$ keeps its law. Summing over $y$,
$$ \mathbb{E}\big[ e^{s (M_k - M_0)} \big] = \sum_y \mathbb{P}\big( (\xi_1, \dots, \xi_{k-1}) = y \big) \, e^{s (g_{k-1}(y) - M_0)} \, \mathbb{E}\big[ e^{s h(\xi_k)} \big] \le e^{s^2 c_k^2/8} \, \mathbb{E}\big[ e^{s (M_{k-1} - M_0)} \big] . $$
By induction on $k$, $\mathbb{E}[e^{s(Z - \mathbb{E}Z)}] \le e^{s^2 C/8}$. For $s > 0$ Markov's inequality (P1, @thm:markov-inequality) gives $\mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-st + s^2 C/8}$. The choice $s = 4t/C$ gives $e^{-2t^2/C}$. For the lower tail apply this to $-f$, which has the same constants.
:::

For a sum of independent variables with finitely many values, $\xi_k \in [a_k, b_k]$, the theorem gives Hoeffding's inequality (P1, @thm:hoeffding), with $c_k = b_k - a_k$. Part 2 of P3, @prop:mart-azuma gives the exponent $-t^2/(2C)$, four times smaller, since it bounds each step by $|D_k| \le c_k$ and not by an interval of length $c_k$. P3, @exr:mart-mcdiarmid outlines the same improvement. The theorem also holds for variables in arbitrary measurable spaces [@mcdiarmid1989].

For a function of $G(n, p)$ there are two natural choices of the coordinates.

::: corollary cor:expo-graph-lipschitz (Lipschitz functions of random graphs) {lean="none: rests on thm:expo-bounded-differences"}
Let $G = G(n, p)$ with $n \ge 2$, let $N = \binom{n}{2}$, and let $\lambda > 0$.

1. If $f$ is edge Lipschitz, then $\mathbb{P}\big( f(G) - \mathbb{E}f(G) \ge \lambda \sqrt{N} \big) \le e^{-2\lambda^2}$.
2. If $f$ is vertex Lipschitz, then $\mathbb{P}\big( f(G) - \mathbb{E}f(G) \ge \lambda \sqrt{n - 1} \big) \le e^{-2\lambda^2}$.

The same bounds hold for $\mathbb{P}(f(G) - \mathbb{E}f(G) \le -\lambda \sqrt{N})$ and $\mathbb{P}(f(G) - \mathbb{E}f(G) \le -\lambda \sqrt{n - 1})$.
:::

::: proof
1. Take the $N$ indicators $I_j(G)$ as the variables, with $\Omega_j = \{0, 1\}$ and $c_j = 1$. Then $C = N$, and @thm:expo-bounded-differences with $t = \lambda \sqrt{N}$ gives the bound.
2. For $k = 2, \dots, n$ let $\xi_k$ be the vector of the indicators of the pairs $\{j, k\}$ with $j < k$, with values in $\Omega_k = \{0, 1\}^{k - 1}$. These $n - 1$ vectors are independent, since they use disjoint sets of pairs, and together they determine $G$. A change of $\xi_k$ changes only pairs at the vertex $k$, so $c_k = 1$, $C = n - 1$, and $t = \lambda \sqrt{n - 1}$ gives the bound.
:::

The martingales of the two proofs are the edge and the vertex exposure martingales of $f$. The vertex form gives a window of the size $\sqrt{n}$ in place of $n$, but it needs the stronger condition.

::: example ex:expo-triangles (The number of triangles)
Let $T$ be the number of triangles of $G(30, 1/2)$. Then $\mathbb{E}T = \binom{30}{3}/8 = 507.5$, and a pair lies in 28 triangles, so a change of one pair changes $T$ by at most 28. So $T/28$ is edge Lipschitz, and part 1 of @cor:expo-graph-lipschitz with both tails gives
$$ \mathbb{P}(|T - 507.5| \ge 28 s) \le 2 e^{-2 s^2/435} \qquad \text{for } s > 0 . $$
The bound is below 1 only for $s > 12.2$, and below 0.05 only for $s > 28.3$. The variance of $T$ is $5582.5$, so its standard deviation is about $74.7$, or $2.67$ in units of 28. @fig:expo-bounded compares the bound with samples.
:::

::: figure fig:expo-bounded {fig=d4-expo-bounded width=1}
The number $T$ of triangles of $G(30, 1/2)$: the fraction of 2000 samples (seed 8) with $|T - 507.5| \ge 28 s$, against the bound $\min(1, 2e^{-2s^2/435})$ of @ex:expo-triangles. The observed fraction is 0.4585 at $s = 2$ and 0.1285 at $s = 4$.
:::

The bound has the right Gaussian shape but the wrong scale, since the theorem pays for the worst pair.

::: check chk:expo-exposure
1. Find $X_1$ in @ex:expo-clique-four when $\{1, 2\}$ is not an edge.
2. Is the number of isolated vertices of a graph edge Lipschitz? Is it vertex Lipschitz?
3. What does @thm:expo-bounded-differences give for the number of heads in 100 tosses of a fair coin, for $t = 15$?
:::
