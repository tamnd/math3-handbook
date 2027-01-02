---
title: Products and ε-maps
---

Partitions bound the dimension of a product of compact spaces, and so of the cube. Then a compactum of dimension at most $n$ is a space that maps into polyhedra of dimension at most $n$ with small fibres.

## Products of compact spaces

A product of two covers of order $1$ can have order $3$ (@fig:covd-product). This is why the proof below works with partitions and not with products of covers.

::: figure fig:covd-product {fig=g27-covd-product width=0.9}
(a) Three intervals cover $[0, 1]$ with order $1$. (b) Their products cover the square by nine boxes. The marked point lies in four boxes, so the cover has order $3$, and not $1 + 1 = 2$.
:::

::: proposition prop:covd-product (Products of compact spaces) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $X$ and $Y$ be compact Hausdorff spaces with $\dim X \le n$ and $\dim Y \le m$, where $n, m \ge 0$. Then $\dim (X \times Y) \le n + m$. In particular this holds for compacta.
:::

::: proof
The product is compact (@thm:tcpt-finite-product) and Hausdorff, so it is normal (@thm:sax-compact-normal), and $X$ and $Y$ are normal too. Let $k = n + m + 1$, and let $(A_1, B_1), \dots, (A_k, B_k)$ be pairs of disjoint closed sets of $X \times Y$. By @thm:covd-partitions it is enough to find partitions $L_i$ between $A_i$ and $B_i$ with empty intersection.

Fix $i$ and a point $(x, y) \in A_i$. The open set $(X \times Y) \setminus B_i$ contains $(x, y)$, so it contains a box $G_0 \times H_0$ with $G_0 \ni x$ and $H_0 \ni y$ open. Compact Hausdorff spaces are regular, so part 1 of @prop:sax-regular-nbhd gives open sets $G' \ni x$ and $H' \ni y$ with $\overline{G'} \subseteq G_0$ and $\overline{H'} \subseteq H_0$. The set $A_i$ is compact (@thm:tcpt-closed-subset), so finitely many of the boxes $G' \times H'$ cover it. We write them $G'_{ij} \times H'_{ij}$ for $j = 1, \dots, k_i$, and $G_{ij} \times H_{ij}$ for the boxes $G_0 \times H_0$ that contain their closures.

Apply @lem:covd-boundaries in $X$ to the finite family of pairs $\overline{G'_{ij}} \subseteq G_{ij}$, over all $i$ and $j$. It gives open sets $P_{ij}$ with $\overline{G'_{ij}} \subseteq P_{ij} \subseteq \overline{P_{ij}} \subseteq G_{ij}$, such that no point of $X$ lies in more than $n$ of the sets $\operatorname{Fr} P_{ij}$. In the same way $Y$ has open sets $Q_{ij}$ with $\overline{H'_{ij}} \subseteq Q_{ij} \subseteq \overline{Q_{ij}} \subseteq H_{ij}$, and no point of $Y$ lies in more than $m$ of the sets $\operatorname{Fr} Q_{ij}$. Put
$$ W_i = \bigcup_{j=1}^{k_i} P_{ij} \times Q_{ij}, \qquad L_i = \operatorname{Fr} W_i . $$
The set $W_i$ is open and contains $A_i$. By @prop:spq-product-closure, $\overline{W_i} = \bigcup_j \overline{P_{ij}} \times \overline{Q_{ij}}$, which lies in $\bigcup_j G_{ij} \times H_{ij}$, so it misses $B_i$. So $L_i$ is a partition between $A_i$ and $B_i$.

The closure of a finite union is the union of the closures, so $\operatorname{Fr} W_i \subseteq \bigcup_j \operatorname{Fr}(P_{ij} \times Q_{ij})$. Also
$$ \operatorname{Fr}(P \times Q) = (\overline{P} \times \overline{Q}) \setminus (P \times Q) \subseteq (\operatorname{Fr} P \times Y) \cup (X \times \operatorname{Fr} Q) . $$
Suppose that $(x, y) \in L_1 \cap \dots \cap L_k$. For each $i$ choose $j(i)$ with $(x, y) \in \operatorname{Fr}(P_{i j(i)} \times Q_{i j(i)})$. Let $I_1$ be the set of $i$ with $x \in \operatorname{Fr} P_{i j(i)}$, and $I_2$ the set of the other $i$, for which $y \in \operatorname{Fr} Q_{i j(i)}$. The sets $\operatorname{Fr} P_{i j(i)}$ with $i \in I_1$ have distinct indices and contain $x$, so $\lvert I_1 \rvert \le n$. In the same way $\lvert I_2 \rvert \le m$. Then $k = \lvert I_1 \rvert + \lvert I_2 \rvert \le n + m$, which is false. So $L_1 \cap \dots \cap L_k = \varnothing$.
:::

The proof uses compactness twice: for the normality of $X \times Y$, and for the finitely many boxes over $A_i$. It does not use a metric. Engelking proves the theorem in the same way [@engelking1978, Theorem 3.2.13].

::: corollary cor:covd-cube (The cube) {lean="none: Mathlib has no covering dimension; not yet tied"}
For each $m \ge 1$, $\dim [0, 1]^m \le m$.
:::

::: proof
By induction on $m$. For $m = 1$ this is @ex:covd-interval. If $\dim [0, 1]^{m-1} \le m - 1$, then $[0, 1]^m = [0, 1]^{m-1} \times [0, 1]$ is a product of compacta, and @prop:covd-product gives $\dim [0, 1]^m \le (m - 1) + 1$.
:::

The chapter on Euclidean spaces proves the equality $\dim [0, 1]^m = m$.

Without compactness the inequality of @prop:covd-product can fail even when the product is normal. Engelking cites an example of Wage: a normal space $Z$ with a normal square, for which the inequality fails with $X = Y = Z$. He then states the following product theorem, with a remark that such proofs are hard [@engelking1978, Section 3.2]. Let $X$ and $Y$ be normal spaces, not both empty. Then $\dim (X \times Y) \le \dim X + \dim Y$ when one of the following holds:

1. $X \times Y$ is normal and one of the factors is compact;
2. $X \times Y$ is normal, one of the factors is metrizable and the other is countably paracompact.

Engelking credits this theorem to Filippov, with part 2 also announced by Pasynkov. We do not prove it.

## Polyhedra

A *polyhedron of dimension at most $n$* is the space $\lvert K \rvert$ of a finite simplicial complex $K$ whose simplices have at most $n + 1$ vertices (@def:pcpt-space). For a finite complex the metric and the weak topology agree (@sec:pcpt-nerves). So $\lvert K \rvert$ is a compactum, as a finite union of closed simplices, each of them compact.

::: lemma lem:covd-polyhedron (Polyhedra) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $K$ be a finite simplicial complex whose simplices have at most $n + 1$ vertices, $n \ge 0$. Then $\dim \lvert K \rvert \le n$.
:::

::: proof
Let $\sigma = \{ v_0, \dots, v_p \}$ be a simplex, so $p \le n$. The map $t \mapsto (t_{v_1}, \dots, t_{v_p})$ is a continuous bijection from the closed simplex $\lvert \sigma \rvert$ onto $D_p = \{ u \in [0, 1]^p : u_1 + \dots + u_p \le 1 \}$, since $t_{v_0} = 1 - \sum_{l \ge 1} t_{v_l}$. The space $\lvert \sigma \rvert$ is compact and $D_p$ is Hausdorff, so the map is a homeomorphism (@thm:tcpt-homeomorphism). The set $D_p$ is closed in $[0, 1]^p$, so $\dim \lvert \sigma \rvert \le p \le n$ by @cor:covd-cube and @prop:covd-closed. For $p = 0$, $\lvert \sigma \rvert$ is a point, of dimension $0$.

Each $\lvert \sigma \rvert$ is compact, so it is closed in the metric space $\lvert K \rvert$, which is normal (@thm:sax-metric-normal). The space $\lvert K \rvert$ is the union of the finitely many sets $\lvert \sigma \rvert$, so @thm:covd-countable-sum gives $\dim \lvert K \rvert \le n$.
:::

## ε-maps

::: definition def:covd-epsilon-map (ε-map) {lean="none: Mathlib has no ε-map; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $(X, d)$ be a metric space, $Y$ a space and $\varepsilon > 0$. A continuous map $f \colon X \to Y$ is an **ε-map** when $\operatorname{diam} f^{-1}(y) < \varepsilon$ for each $y \in Y$.
:::

An ε-map can glue points, but only points closer than $\varepsilon$. A homeomorphism onto its image is an ε-map for each $\varepsilon > 0$.

::: example ex:covd-band (A band over a zigzag)
Let $g \colon [0, 4] \to \mathbb{R}$ be the zigzag $g(s) = \min_{k \in \mathbb{Z}} \lvert s - 2k \rvert$, let $w > 0$, and let $X = \{ (s, u) : 0 \le s \le 4, \ \lvert u - g(s) \rvert \le w \}$, a band around the graph $\Gamma$ of $g$. The map $f(s, u) = (s, g(s))$ sends $X$ onto $\Gamma$ (@fig:covd-epsilon-map), and its fibres are the vertical segments of length $2 w$. So $f$ is an ε-map for each $\varepsilon > 2 w$. The graph $\Gamma$ is homeomorphic to $[0, 4]$, a polyhedron of dimension $1$. A thin band thus has ε-maps into a polyhedron of dimension $1$ for each $\varepsilon > 2 w$. It does not have them for all $\varepsilon > 0$. The band has dimension $2$, as the chapter on Euclidean spaces proves, so by @thm:covd-epsilon-maps there is no such map for some $\varepsilon > 0$.
:::

::: figure fig:covd-epsilon-map {fig=g27-covd-epsilon-map width=0.9}
(a) A band $X$ of width $2 w$ around a zigzag graph $\Gamma$. (b) The vertical projection $f \colon X \to \Gamma$. Each fibre is a vertical segment of length $2 w$, so $f$ is an ε-map for $\varepsilon > 2 w$.
:::

::: theorem thm:covd-epsilon-maps (The theorem on ε-maps) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $X$ be a compactum and $n \ge 0$. Then $\dim X \le n$ exactly when for each $\varepsilon > 0$ there is an ε-map of $X$ into a polyhedron of dimension at most $n$.
:::

::: proof
Let $\dim X \le n$ and $\varepsilon > 0$. If $X = \varnothing$, the empty map into a point will do. Otherwise finitely many balls $B(z, \varepsilon/3)$ cover $X$, since $X$ is compact. Let $\mathcal{V} = (V_1, \dots, V_r)$ be a finite open refinement of order at most $n$ with nonempty members. Its nerve $N(\mathcal{V})$ is finite, and a simplex $\sigma$ has $\bigcap_{s \in \sigma} V_s \ne \varnothing$, so it has at most $n + 1$ vertices. Let $(\varphi_s)$ be a partition of unity dominated by $\mathcal{V}$ (@thm:ury-partition), and $\varphi \colon X \to \lvert N(\mathcal{V}) \rvert$ the canonical map (@def:pcpt-canonical), continuous by part 1 of @thm:pcpt-nerve-map. Let $\varphi(x) = \varphi(x') = t$. Some $t_s > 0$, since the coordinates have sum $1$. By part 3 of @thm:pcpt-nerve-map, $x$ and $x'$ lie in $V_s$, which lies in a ball of radius $\varepsilon/3$, so $d(x, x') < 2\varepsilon/3$. Hence $\operatorname{diam} \varphi^{-1}(t) \le 2\varepsilon/3 < \varepsilon$.

Conversely, assume the condition, and let $(U_1, \dots, U_k)$ be a finite open cover of $X$. A compactum is sequentially compact, so the cover has a Lebesgue number $\lambda > 0$ (@thm:cpt-lebesgue-number): each ball $B(x, \lambda)$ lies in some $U_i$. Let $f \colon X \to P$ be a λ-map into a polyhedron $P$ of dimension at most $n$. As $X$ is compact and $P$ is Hausdorff, $f$ is a closed map (@thm:tcpt-homeomorphism). So $Y = f(X)$ is closed in $P$, and the sets $O_i = Y \setminus f(X \setminus U_i)$ are open in $Y$.

The sets $O_i$ cover $Y$. Let $y \in Y$ and $x \in f^{-1}(y)$. The fibre $f^{-1}(y)$ has diameter less than $\lambda$, so it lies in $B(x, \lambda)$, and so in some $U_i$. Then $y \notin f(X \setminus U_i)$, so $y \in O_i$. Also $f^{-1}(O_i) \subseteq U_i$, since a point $x \notin U_i$ has $f(x) \in f(X \setminus U_i)$.

By @lem:covd-polyhedron and @prop:covd-closed, $\dim Y \le n$. So $(O_i)$ has a finite open refinement $(W_1, \dots, W_r)$ in $Y$ of order at most $n$. The sets $f^{-1}(W_j)$ are open, they cover $X$, and each lies in some $f^{-1}(O_i) \subseteq U_i$. If $x \in f^{-1}(W_j)$ for each $j$ in a set $T$, then $f(x) \in W_j$ for $j \in T$, so $\lvert T \rvert \le n + 1$. So $\dim X \le n$.
:::

::: remark rem:covd-epsilon-where (Where the hypotheses enter)
The metric gives meaning to diameters. Compactness enters three times. The finite subcover by balls makes the nerve a finite complex, and the Lebesgue number turns small fibres into a refinement. The closed map makes the sets $O_i$ open. For normal spaces Engelking proves a form with covers in place of ε [@engelking1978, Theorem 3.2.11]. It says that $\dim X \le n$ exactly when each finite open cover $\mathcal{U}$ has a map $f$ into a polyhedron of dimension at most $n$ with one property. Each point of the polyhedron has a neighbourhood whose preimage lies in a member of $\mathcal{U}$.
:::

::: check chk:covd-epsilon-maps
1. Is a constant map of $[0, 1]$ to a point an ε-map? For which $\varepsilon$?
2. Why does the first half of the proof of @thm:covd-epsilon-maps use balls of radius $\varepsilon/3$ and not $\varepsilon$?
3. In @fig:covd-product, name a point that lies in four of the nine boxes.
:::
