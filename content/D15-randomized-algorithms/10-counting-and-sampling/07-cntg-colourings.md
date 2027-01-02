---
title: Counting colourings
---

Chapter 9 gave a sampler for the proper $q$-colourings of a graph with the largest degree $\Delta$ when $q > 2\Delta$ (@thm:mcmc-colourings). Now we turn it into a counter. The chain of sets goes the other way from the chain for matchings. We start from all maps $V \to [q]$, whose number $q^n$ we know, and we add the edges one at a time. Each edge removes some maps, and the share that survives is the ratio that we estimate.

Let $G = (V, E)$ have $n$ vertices and $m \ge 1$ edges $e_1, \dots, e_m$ in a fixed order. As in @sec:cntg-schemes, $G_i$ is the graph on $V$ with the edges $e_1, \dots, e_i$. We write $\Omega_q(H)$ for the set of proper $q$-colourings of a graph $H$, so $\Omega_q(G_0) = [q]^V$ and $\Omega_q(G_m) = \Omega_q(G)$. An edge is one more condition, so $\Omega_q(G_i) \subseteq \Omega_q(G_{i-1})$.

## The ratios

::: proposition prop:cntg-colouring-ratios (The ratios for colourings) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Let $H$ be a graph with the largest degree at most $\Delta$, let $q \ge \Delta + 1$, and let $e = uv$ be an edge of $H$. Then
$$
\frac{|\Omega_q(H)|}{|\Omega_q(H - e)|}
    \ge \frac{q - \Delta}{q - \Delta + 1} \ge \frac12 .
$$
:::

::: proof
Let $B$ be the set of colourings $x \in \Omega_q(H - e)$ with $x(u) = x(v)$. These are exactly the colourings of $H - e$ that are not proper on $H$, so $|\Omega_q(H - e)| = |\Omega_q(H)| + |B|$.

Take $x \in B$. In $H - e$ the vertex $v$ has at most $\Delta - 1$ neighbours, since $u$ is one of its at most $\Delta$ neighbours in $H$. Let $F(x)$ be the set of colours that no neighbour of $v$ in $H - e$ has under $x$ and that differ from $x(u)$. Then $|F(x)| \ge q - (\Delta - 1) - 1 = q - \Delta$. For $c \in F(x)$, let $y$ be $x$ with the colour of $v$ changed to $c$. Then $y$ is proper on $H - e$, as $c$ differs from the colours of the neighbours of $v$ there, and $y(v) = c \ne x(u) = y(u)$. So $y \in \Omega_q(H)$.

This gives a map from the pairs $(x, c)$ with $x \in B$ and $c \in F(x)$ to $\Omega_q(H)$. It is one-to-one. Indeed, $y$ gives back $c = y(v)$, and $x$ is $y$ with the colour of $v$ changed to $y(u)$, since $x(v) = x(u) = y(u)$. There are at least $(q - \Delta)|B|$ pairs, so $(q - \Delta)|B| \le |\Omega_q(H)|$. Hence
$$
|\Omega_q(H - e)| = |\Omega_q(H)| + |B|
    \le \Big(1 + \frac{1}{q - \Delta}\Big) |\Omega_q(H)|
    = \frac{q - \Delta + 1}{q - \Delta} \, |\Omega_q(H)| ,
$$
which is the first inequality. The second holds as $q - \Delta \ge 1$.
:::

@fig:cntg-colourings shows the map of the proof for $C_4$ and $q = 3$. The bound is sharp. For the complete graph $K_{\Delta + 1}$ and the last edge, the ratio equals $(q - \Delta)/(q - \Delta + 1)$ (@exr:cntg-colouring-sharp). The program `TestColouringRatios` checks the proposition on $100$ random graphs with at most $6$ vertices, for $q = \Delta + 1, \Delta + 2, \Delta + 3$, and it checks that $K_{\Delta + 1}$ attains the bound for $1 \le \Delta \le 4$.

::: figure fig:cntg-colourings {fig=d15-cntg-colourings width=0.95}
The proof of @prop:cntg-colouring-ratios for $C_4$ with $q = 3$ and the last edge $e = \{4, 1\}$. The path $1, 2, 3, 4$ has $24$ proper colourings with the colours $a$, $b$, $c$, and $6$ of them give the vertices $1$ and $4$ the same colour. In each of the six pairs, the left graph is one of these $6$, with the missing edge $e$ dotted. The right graph is its image: a colouring of $C_4$ with a new colour at the vertex $4$ (circled), the one colour that differs from the colours of $3$ and $1$. The $6$ images are different, so $|B| = 6 \le 18 = |\Omega_3(C_4)|$, and the ratio is $\frac{18}{24} = \frac34 \ge \frac12$.
:::

::: example ex:cntg-cycle-ratios (The ratios for the cycles $C_5$ and $C_6$)
Take $C_5$ with the vertices $1, \dots, 5$, the edges of the path $12, 23, 34, 45$ first and the edge $51$ last, and $q = 3$. A forest with $c$ trees and $k$ edges has $q^c (q - 1)^k$ proper colourings. To see this, colour a root of each tree freely. Then colour each other vertex with one of the $q - 1$ colours that differ from the colour of its parent. While the graph is a forest, a new edge joins two trees, so it changes $c$ to $c - 1$ and $k$ to $k + 1$, and the ratio is $(q - 1)/q = \frac23$. So the sizes are $243, 162, 108, 72, 48$, and the last edge gives $30$, the number of $3$-colourings of $C_5$. The ratios are $\frac23, \frac23, \frac23, \frac23, \frac{30}{48} = \frac58$. For $C_6$ the last ratio is $\frac{66}{96} = \frac{11}{16}$. Here $\Delta = 2$, and the proposition promises $\frac12$. The program `TestNumbersColourings` computes these numbers by trying all maps.
:::

## The scheme

::: theorem thm:cntg-colourings (Counting colourings) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Let $G$ have $n$ vertices, $m \ge 1$ edges and the largest degree $\Delta$, and let $q > 2\Delta$. Let $0 < \varepsilon \le 1$, and put
$$
\eta = \frac{\varepsilon}{6m} , \qquad
    s = \Big\lceil \frac{1152 \, m}{\varepsilon^2} \Big\rceil , \qquad
    T = \Big\lceil \frac{q - \Delta}{q - 2\Delta} \, n
    \Big(\ln n + \ln \frac1\eta\Big) \Big\rceil .
$$
For each $i = 1, \dots, m$, draw $s$ samples of $\Omega_q(G_{i-1})$, with new random bits for each sample. For $i = 1$ a sample is a uniform map $V \to [q]$. For $i \ge 2$ it is the state of Glauber dynamics on $\Omega_q(G_{i-1})$ after $T$ steps from a greedy colouring of $G_{i-1}$. Let $X_i$ be the share of the samples for $i$ that are proper on the edge $e_i$. Then with probability at least $\frac78$,
$$
(1 - \varepsilon) |\Omega_q(G)| \le q^n X_1 \cdots X_m
    \le (1 + \varepsilon) |\Omega_q(G)| .
$$
The median of $2k + 1 \ge 8 \ln(1/\delta)$ independent runs is an $(\varepsilon, \delta)$ estimate. A run makes at most $msT$ steps of the chain. As $(q - \Delta)/(q - 2\Delta) \le \Delta + 1 \le n$, this is $O(m^2 n^2 \varepsilon^{-2} \ln(nm/\varepsilon))$ steps, and $O(m^2 n \varepsilon^{-2} \ln(nm/\varepsilon))$ steps for fixed $\Delta$. Each step takes $O(q)$ time. So for $q$ at most a polynomial in $n$, the median is a fully polynomial randomized approximation scheme (@def:cntg-fpras).
:::

::: proof
*The chain of sets.* Put $A_j = \Omega_q(G_{m-j})$ for $0 \le j \le m$. These sets are nested, $A_0 \subseteq A_1 \subseteq \dots \subseteq A_m$, with $A_0 = \Omega_q(G)$ and $|A_m| = q^n$. They are not empty: the greedy method colours the vertices one by one with the first colour that no coloured neighbour has, and it never runs out, as $q > \Delta$. For $1 \le j \le m$, the graph $G_{m-j+1}$ is $G_{m-j}$ with the edge $e_{m-j+1}$ added, and its largest degree is at most $\Delta$. So @prop:cntg-colouring-ratios gives
$$
\rho_j = \frac{|A_{j-1}|}{|A_j|}
    = \frac{|\Omega_q(G_{m-j+1})|}{|\Omega_q(G_{m-j})|} \ge \frac12 .
$$

*The samplers.* The samples for $i$ are samples of $A_{m-i+1}$, and a sample lies in $A_{m-i}$ exactly when it is proper on $e_i$. For $i = 1$ the sample is exactly uniform on $A_m$. For $i \ge 2$ the graph $G_{i-1}$ has at least one edge, so its largest degree $\Delta'$ satisfies $1 \le \Delta' \le \Delta$, and $q > 2\Delta \ge 2\Delta'$. The function $t \mapsto (q - t)/(q - 2t)$ has the derivative $q/(q - 2t)^2 > 0$ on $[0, q/2)$, so it increases there, and $(q - \Delta')/(q - 2\Delta') \le (q - \Delta)/(q - 2\Delta)$. So @thm:mcmc-colourings for $G_{i-1}$ gives $t_{\mathrm{mix}}(\eta) \le T$. As $d(t)$ does not increase in $t$ (@def:mixt-mixing-time), $d(T) \le \eta$. Since $d(T)$ is the largest distance over all starting states, the law of the state after $T$ steps from the greedy colouring lies within $\eta$ of the uniform law on $A_{m-i+1}$.

*The estimate.* Write $X'_j = X_{m-j+1}$, the share of the samples for $A_j$ that lie in $A_{j-1}$. All $ms$ samples use independent bits. So @thm:cntg-jvv-counting with $\ell = m$ applies, and its first form says that with probability at least $\frac78$,
$$
(1 - \varepsilon)|A_0| \le |A_m| \, X'_1 \cdots X'_m
    \le (1 + \varepsilon)|A_0| .
$$
Here $|A_m| \, X'_1 \cdots X'_m = q^n X_1 \cdots X_m$ and $|A_0| = |\Omega_q(G)|$. The statement on the median is the last sentence of the same theorem.

*The time.* There are $m$ values of $i$ and $s$ samples for each, and each sample takes at most $T$ steps. A step picks a vertex, reads the colours of its at most $\Delta$ neighbours and picks one of at most $q$ colours, in $O(q)$ time, as $\Delta < q$. The greedy colourings and the tests on $e_i$ take $O(mn + ms)$ more time. With $s = O(m/\varepsilon^2)$ and $T = O(n \ln(nm/\varepsilon))$ for fixed $\Delta$, since $(q - \Delta)/(q - 2\Delta) \le \Delta + 1$, the bound follows. It is a polynomial in $n$, $m$ and $1/\varepsilon$, and the median multiplies it by $O(\ln(1/\delta))$.
:::

For connected graphs and with $\Delta$ and $q$ fixed, Jerrum proves the same order, a running time of at most $c \, n m^2 \varepsilon^{-2} \max\{\ln(m/\varepsilon), 1\}$ for a constant $c$ when $q \ge 2\Delta + 1$ [@jerrum2003, Corollary 4.6]. A connected graph has $n \le m + 1$, so $\ln(nm/\varepsilon) = O(\ln(m/\varepsilon))$ there.

```go file=examples/D15/counting/colour.go region=colour-estimate
// ProductColourings estimates the number of proper q-colourings of g as q^N
// times the product of the sample means. For each i it draws s colourings of
// G_{i-1} and counts those that are proper on the edge e_i. If chain is true,
// a sample of G_{i-1} with i >= 2 is the state of Glauber dynamics after T
// steps from the greedy colouring, with T the bound of thm:mcmc-colourings
// for the tolerance tol and the largest degree of g; the sample of G_0 is a
// uniform map. If chain is false, the samples are exactly uniform, by
// rejection from uniform maps.
func ProductColourings(g *Graph, q, s int, tol float64, chain bool,
    rng *rand.Rand) float64 {
    est := math.Pow(float64(q), float64(g.N))
    x := make([]int, g.N)
    for i := 1; i <= len(g.Edges); i++ {
        h := g.Prefix(i - 1)
        e := g.Edges[i-1]
        t := 0
        if chain && i >= 2 {
            t = MixingBound(g.N, g.MaxDegree(), q, tol)
        }
        start := Greedy(h, q)
        hit := 0
        for k := 0; k < s; k++ {
            if chain && i >= 2 {
                copy(x, start)
                for j := 0; j < t; j++ {
                    GlauberStep(h, q, x, rng)
                }
            } else {
                for {
                    for v := range x {
                        x[v] = rng.IntN(q)
                    }
                    if proper(h, x) {
                        break
                    }
                }
            }
            if x[e[0]] != x[e[1]] {
                hit++
            }
        }
        est *= float64(hit) / float64(s)
    }
    return est
}

```

::: example ex:cntg-c6-colourings (The five-colourings of the cycle with six vertices)
For $C_6$ with $q = 5$ we have $n = m = 6$ and $\Delta = 2$, and $|\Omega_5(C_6)| = 4^6 + 4 = 4100$. Take $\varepsilon = \frac12$. Then $\eta = \frac{1}{72}$, $s = \lceil 1152 \cdot 6 \cdot 4 \rceil = 27648$, and
$$
T = \Big\lceil \frac{3}{1} \cdot 6 \cdot (\ln 6 + \ln 72) \Big\rceil
    = \lceil 18 \ln 432 \rceil = \lceil 109.23 \rceil = 110 .
$$
The program `TestNumbersColourings` runs the estimator $10$ times with the generator `rand.NewPCG(2026, 80)`. The mean of the $10$ estimates is $4096.7$, with the $95\%$ interval $4096.7 \pm 16.3$ of the normal approximation, and the largest relative error is $0.0115$. The theorem promises the error $\frac12$ with probability $\frac78$. The constants of the proof are generous, both in $s$ and in $T$: Chapter 9 found $t_{\mathrm{mix}}(\frac14) = 17$ for this chain (@ex:mcmc-c6-five).
:::

::: pitfall pit:cntg-colouring-degree (The degree of the subgraphs)
The samplers run on the graphs $G_{i-1}$, not on $G$. A mixing bound for $G$ itself says nothing about them, since a chain on fewer edges is a different chain. The proof uses two facts: the largest degree of $G_{i-1}$ is at most $\Delta$, and the bound of @thm:mcmc-colourings grows with the degree. The second fact needs a short computation. Without it, one would need a separate bound for each $G_{i-1}$.
:::

::: check chk:cntg-colourings

1. Take the path $P_3$ with the edges $12$ and $23$, and $q = 3$. Give $|\Omega_3(G_0)|$, $|\Omega_3(G_1)|$ and $|\Omega_3(G_2)|$, and the two ratios. Compare them with the bound of @prop:cntg-colouring-ratios.
2. The ratios need only $q > \Delta$. Where does the proof of @thm:cntg-colourings use $q > 2\Delta$?
:::
