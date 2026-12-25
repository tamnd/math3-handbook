---
title: The Cheeger inequality
---

@sec:spc-cuts showed that $\lambda_2(L_{\mathrm{sym}})$ bounds every normalized cut from below. A lower bound does not tell us that the eigenvector finds a good cut. This section proves the converse: a set read off the eigenvector has conductance at most $\sqrt{2 \lambda_2}$. Together the two bounds form the Cheeger inequality, which explains why the second eigenvalue measures how well a graph splits.

## Conductance

::: definition def:spc-conductance (Conductance)
Let $W$ be a similarity graph with all degrees positive. The **conductance** of a set $S$ with $\emptyset \ne S \ne V$ is
$$ \varphi(S) = \frac{w(S, \bar S)}{\min(\operatorname{vol} S, \operatorname{vol} \bar S)} , $$
and the conductance of the graph is $\varphi(G) = \min_S \varphi(S)$.
:::

::: lean def:spc-conductance
:::

The conductance is a normalized cut that counts the smaller side only. Since $1 / \min(a, b) \le 1/a + 1/b \le 2 / \min(a, b)$ for $a, b > 0$, we have $\varphi(S) \le \operatorname{Ncut}(S, \bar S) \le 2 \varphi(S)$. For the random walk of @sec:spc-laplacians, $\varphi(S)$ is the probability that one step from the stationary distribution, conditioned to start in the smaller side, leaves it. A small conductance is a bottleneck for the walk [@sinclair1989].

::: lemma lem:spc-cheeger-easy (The easy half)
$\lambda_2(L_{\mathrm{sym}}) \le 2 \varphi(G)$.
:::

::: proof
For each $S$, @thm:spc-ncut-relaxation gives $\lambda_2(L_{\mathrm{sym}}) \le \operatorname{Ncut}(S, \bar S) \le 2 \varphi(S)$. Take $S$ with $\varphi(S) = \varphi(G)$.
:::

::: lean lem:spc-cheeger-easy
:::

## Sweep cuts

The hard half rounds a vector to a set by a threshold. A vector $y$ and a number $t$ give the level set $\{ i : y_i > t \}$. As $t$ falls, the level sets grow one vertex at a time in the order of the entries.

::: proposition prop:spc-sweep (A good level set) {lean="none: Mathlib has no volume or conductance of a vertex set of a weighted graph, and no sweep over the level sets of a vector"}
Let $y \in \mathbb{R}^n$ with $y \ge 0$, $y \ne 0$ and $\operatorname{vol} \{ i : y_i > 0 \} \le \operatorname{vol} V / 2$. Then some level set $S_t = \{ i : y_i^2 > t \}$ with $0 \le t < \max_i y_i^2$ has $\varphi(S_t) \le \sqrt{2 R(y)}$, where $R$ is the Rayleigh quotient of @eq:spc-lambda2.
:::

::: proof
$R$ does not change when $y$ is scaled, so let $\max_i y_i^2 = 1$. For $0 < t < 1$ the set $S_t$ is not empty, and it lies in the support of $y$, so $\min(\operatorname{vol} S_t, \operatorname{vol} \bar S_t) = \operatorname{vol} S_t$. We compare two integrals over $t \in (0, 1)$. Vertex $i$ lies in $S_t$ for $t < y_i^2$, so
$$ \int_0^1 \operatorname{vol} S_t \, dt = \sum_i d_i y_i^2 = y^{\mathsf T} D y . $$
An edge $\{i, j\}$ is cut when $t$ lies between $y_i^2$ and $y_j^2$, so
$$ \int_0^1 w(S_t, \bar S_t) \, dt = \sum_{i < j} w_{ij} \lvert y_i^2 - y_j^2 \rvert = \sum_{i < j} w_{ij} \lvert y_i - y_j \rvert \, (y_i + y_j) . $$
By the Cauchy-Schwarz inequality and $(y_i + y_j)^2 \le 2 y_i^2 + 2 y_j^2$, the last sum is at most
$$ \Big( \sum_{i < j} w_{ij} (y_i - y_j)^2 \Big)^{1/2} \Big( 2 \sum_{i < j} w_{ij} (y_i^2 + y_j^2) \Big)^{1/2} = \sqrt{y^{\mathsf T} L y} \, \sqrt{2 \, y^{\mathsf T} D y} = \sqrt{2 R(y)} \; y^{\mathsf T} D y . $$
So $\int_0^1 \big( w(S_t, \bar S_t) - \sqrt{2 R(y)} \operatorname{vol} S_t \big) \, dt \le 0$. The integrand is constant on each interval between consecutive values $y_i^2$, so it is at most 0 on one such interval. For $t$ there, $w(S_t, \bar S_t) \le \sqrt{2 R(y)} \operatorname{vol} S_t$, which is the claim.
:::

## The inequality

::: theorem thm:spc-cheeger (Cheeger inequality) {lean="none: this library has only the lower bound, not the upper bound"}
Let $W$ be a similarity graph with all degrees positive, and let $\lambda_2 = \lambda_2(L_{\mathrm{sym}})$. Then
$$ \frac{\lambda_2}{2} \le \varphi(G) \le \sqrt{2 \lambda_2} . $$
Moreover, let $g$ be an eigenvector of $L_{\mathrm{rw}}$ for $\lambda_2$ with $g^{\mathsf T} D \mathbf{1} = 0$, and order the vertices so that $g_{v_1} \le \dots \le g_{v_n}$. Then one of the sets $\{v_1, \dots, v_j\}$ with $1 \le j < n$ has conductance at most $\sqrt{2 \lambda_2}$.
:::

::: proof
The left inequality is @lem:spc-cheeger-easy. The right one follows from the second claim, which we now prove.

By @thm:spc-laplacians, part 2, $L g = \lambda_2 D g$, so $R(g) = \lambda_2$. Since $g^{\mathsf T} D \mathbf{1} = 0$ and $g \ne 0$, $g$ is not constant. When $\lambda_2 > 0$ the condition $g^{\mathsf T} D \mathbf{1} = 0$ holds for each eigenvector, since $D^{1/2} g$ and $D^{1/2} \mathbf{1}$ are eigenvectors of $L_{\mathrm{sym}}$ for different eigenvalues. Let $m = g_{v_r}$, the weighted median of $g$, where $r$ is the least index with $\operatorname{vol} \{v_1, \dots, v_r\} \ge \operatorname{vol} V / 2$. Then the sets $\{ i : g_i < m \}$ and $\{ i : g_i > m \}$ both have volume at most $\operatorname{vol} V / 2$.

Put $z = g - m \mathbf{1}$. The numerator of $R$ uses differences only, so it does not change. The denominator grows: $z^{\mathsf T} D z = g^{\mathsf T} D g - 2 m \, g^{\mathsf T} D \mathbf{1} + m^2 \operatorname{vol} V \ge g^{\mathsf T} D g$. So $R(z) \le \lambda_2$, and $z \ne 0$.

Split $z = z^+ - z^-$ with $z^+_i = \max(z_i, 0)$ and $z^-_i = \max(-z_i, 0)$. For each edge,
$$ (z_i - z_j)^2 \ge (z^+_i - z^+_j)^2 + (z^-_i - z^-_j)^2 . $$
When $z_i$ and $z_j$ have the same sign, one term on the right is 0 and the other is the left side. When $z_i > 0 > z_j$, the left side is $(z_i + \lvert z_j \rvert)^2 \ge z_i^2 + z_j^2$, which is the right side. Summing over the edges gives $z^{\mathsf T} L z \ge (z^+)^{\mathsf T} L z^+ + (z^-)^{\mathsf T} L z^-$. The supports of $z^+$ and $z^-$ are disjoint, so $z^{\mathsf T} D z = (z^+)^{\mathsf T} D z^+ + (z^-)^{\mathsf T} D z^-$. For $a_1, a_2 \ge 0$ and $b_1, b_2 > 0$, $(a_1 + a_2) / (b_1 + b_2) \ge \min(a_1 / b_1, a_2 / b_2)$. So one of $z^+$ and $z^-$ is not zero and has Rayleigh quotient at most $R(z) \le \lambda_2$. If one of them is zero, the other equals $\pm z$.

Call this vector $y$. Its support has volume at most $\operatorname{vol} V / 2$, so @prop:spc-sweep applies and gives a level set $S$ with $\varphi(S) \le \sqrt{2 \lambda_2}$. For $y = z^+$ the level sets are $\{ i : g_i > m + \sqrt t \}$, the last vertices in the order. For $y = z^-$ they are $\{ i : g_i < m - \sqrt t \}$, the first vertices. Since $\varphi(S) = \varphi(\bar S)$, in both cases a set $\{v_1, \dots, v_j\}$ has conductance at most $\sqrt{2 \lambda_2}$.
:::

Both sides of the inequality are tight up to constants. For the hypercube $Q_d$ the left side is attained: $\lambda_2 = 2/d$ and $\varphi = 1/d$. For the cycle $C_n$ with $n$ even, $\lambda_2 = 1 - \cos(2\pi/n)$ is about $2 \pi^2 / n^2$, while $\varphi = 2/n$ is about $\sqrt{2 \lambda_2} / \pi$. So the square root cannot be removed (@exr:spc-cheeger-tight).

For a $k$-regular graph without weights, $L_{\mathrm{sym}} = L / k$ and $\operatorname{vol} S = k \lvert S \rvert$. So $\lambda_2(L_{\mathrm{sym}}) = \mu_2 / k$ and $\varphi(G) = h(G) / k$, with the algebraic connectivity $\mu_2$ and the edge expansion $h(G)$ of D3. The theorem becomes $\mu_2 / 2 \le h(G) \le \sqrt{2 k \mu_2}$, which is the $k$-regular case of @thm:gmx-cheeger. Its first half holds for every graph.

## The sweep

The proof gives an algorithm, the **sweep cut**. It needs $g = D^{-1/2} u$, where $u$ is an eigenvector of $L_{\mathrm{sym}}$, and the conductance of each set $\{v_1, \dots, v_j\}$.

::: algorithm alg:spc-sweep (Sweep cut)
1. $u \leftarrow$ an eigenvector of $L_{\mathrm{sym}}$ for $\lambda_2$, and $g_i \leftarrow u_i / \sqrt{d_i}$
2. order the vertices so that $g_{v_1} \le \dots \le g_{v_n}$
3. $\mathit{cut} \leftarrow 0$, $\mathit{vol} \leftarrow 0$
4. for $j = 1, \dots, n - 1$:
5. | $\mathit{cut} \leftarrow \mathit{cut} + d_{v_j} - 2 w(v_j, \{v_1, \dots, v_{j - 1}\})$, $\mathit{vol} \leftarrow \mathit{vol} + d_{v_j}$
6. | $\varphi_j \leftarrow \mathit{cut} / \min(\mathit{vol}, \operatorname{vol} V - \mathit{vol})$
7. return the set $\{v_1, \dots, v_j\}$ of least $\varphi_j$
:::

Line 5 adds $v_j$ to the set. Its edges to the set stop being cut, and its other edges start to be cut. Each edge is read twice, so lines 3 to 7 cost $O(n + \lvert E \rvert)$ operations after the sort. The function `Sweep` of the package `spectral` does lines 2 to 7.

```go file=examples/C5/spectral/cuts.go region=spc-sweep
in := make([]bool, g.N)
cut, vol := 0.0, 0.0
phi = make([]float64, g.N-1)
for j, v := range order[:g.N-1] {
    inside := 0.0
    for t, u := range g.Nbr[v] {
        if in[u] {
            inside += g.Wt[v][t]
        }
    }
    in[v] = true
    cut += d[v] - 2*inside
    vol += d[v]
    phi[j] = cut / math.Min(vol, total-vol)
    if phi[j] < phi[best] {
        best = j
    }
}
```

@fig:spc-cheeger runs the sweep on the karate club and on 100 random graphs. On the club the best sweep set has 18 members, the 17 members of the officer's club and member 9, and conductance $10/76 = 0.1316$. The bounds of the theorem are $\lambda_2 / 2 = 0.0661$ and $\sqrt{2 \lambda_2} = 0.5143$. The sweep set beats the split by the sign, with conductance $0.1515$, and the split that the members chose, with $0.1467$. On the graph of @fig:spc-cuts the sweep finds the two groups, with conductance $1/11 = \varphi(G)$.

::: figure fig:spc-cheeger {fig=c5-spc-cheeger width=0.95}
Left: the conductance of the sets $\{v_1, \dots, v_j\}$ of the sweep on the karate club, with the least value $0.1316$ at the set of 18 members, and the Cheeger bounds $0.0661$ and $0.5143$ as dashed lines. Right: 100 simulated connected graphs on 10 vertices, each pair joined with probability 0.4 by an edge of weight uniform on $[0.1, 1]$ (seed 20261909). The conductance $\varphi(G)$ (filled) and that of the best sweep set (hollow) against $\lambda_2$, between the curves $\lambda / 2$ and $\sqrt{2 \lambda}$. The sweep finds $\varphi(G)$ in 62 graphs and is at most $1.5055$ times $\varphi(G)$ in all of them.
:::

The random graphs stay well inside the bounds. The least ratio of $\varphi(G)$ to $\lambda_2 / 2$ among them is $1.1385$, and the sweep is far below $\sqrt{2 \lambda_2}$. The theorem is a worst case bound. On the graphs where clustering is used, the sweep is often close to the best set, and it costs one eigenvector and one sort, while the search for $\varphi(G)$ is NP-hard.

This chapter did not treat three questions: how to choose the graph from theory, how spectral clustering behaves as the number of points grows, and how the Cheeger inequality extends to $k$ groups. The tutorial of von Luxburg [@vonluxburg2007] surveys the first two. The book of Chung [@chung1997] treats the conductance and the eigenvalues of graphs in depth.

::: check chk:spc-cheeger
1. Show that $\varphi(S) \le \operatorname{Ncut}(S, \bar S) \le 2 \varphi(S)$.
2. Why must the proof of @thm:spc-cheeger shift $g$ by the weighted median $m$ before it splits it into $z^+$ and $z^-$?
3. A graph has $\lambda_2(L_{\mathrm{sym}}) = 0.02$. What does the Cheeger inequality say about $\varphi(G)$?
:::
