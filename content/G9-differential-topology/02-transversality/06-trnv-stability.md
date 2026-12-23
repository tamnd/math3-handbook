---
title: Maps that stay good
---

Is each map near a good map good again? The answer depends on what "near" means.

## Distances between maps

Take the identity of the circle $S^1 = \mathbb{R}/2\pi\mathbb{Z}$, written $f(x) = x$, and $g_n(x) = x + \tfrac2n \sin nx$. The values of $f$ and $g_n$ differ by at most $2/n$. But $g_n'(x) = 1 + 2 \cos nx$ has zeros, so $g_n$ is not an immersion, however large $n$ is. In @fig:trnv-stability this is picture (b). So we compare the first derivatives as well.

::: figure fig:trnv-stability {fig=g9-trnv-stability width=1.0}
Three maps from an interval to a line, drawn as graphs. (a) The map $f(x) = x$ with a strip around its graph. (b) A map whose graph stays in the strip, but which turns back many times. (c) A map whose slope is near $1$ as well. It is again increasing.
:::

::: definition def:trnv-c1-topology (Distances with derivatives) {lean="none: a definition of this chapter; Mathlib has no such distance for maps between manifolds"}
Let $M$ be compact, and let $N \subseteq \mathbb{R}^K$ be closed as a subset. Choose finitely many charts $\varphi_i \colon V_i \to \mathbb{R}^m$ of $M$ and compact sets $K_i \subseteq V_i$ that cover $M$. For smooth $f, g \colon M \to N$ and $r \geq 0$ let $d_r(f, g)$ be the maximum of
$$ \bigl| \partial^\alpha \bigl( f \circ \varphi_i^{-1} - g \circ \varphi_i^{-1} \bigr)(u) \bigr| \qquad \text{for all } i , \ u \in \varphi_i(K_i) , \ |\alpha| \leq r . $$ {#eq:trnv-distance}
A set $\mathcal{O}$ of smooth maps $M \to N$ is open in the $C^r$ topology if each $f \in \mathcal{O}$ has a $\delta > 0$ such that $d_r(f, g) < \delta$ implies $g \in \mathcal{O}$. It is open in the $C^\infty$ topology if each $f \in \mathcal{O}$ has such an $r$ and such a $\delta$. A class of maps that is open in the $C^1$ topology is a **stable class of maps**.
:::

The open sets do not depend on the choices. For other charts the chain rule writes the new derivatives as combinations of the old ones, of the same or a lower order, with bounded coefficients. Let $e \colon N \to \mathbb{R}^{K'}$ be another closed embedding. With the retraction $\rho$ of @lem:trnv-retraction the map $\Psi = e \circ \rho$ is smooth on the open set $U \supseteq N$. The derivatives of $\Psi$ are uniformly continuous on a compact neighbourhood of $f(M)$ in $U$. So if $d_r(f, g)$ is small, then the derivatives of $\Psi \circ f - \Psi \circ g$ up to the order $r$ are small as well.

Let $F \colon M \times \mathbb{R} \to N$ be smooth. All derivatives of $F$ are uniformly continuous on compact sets, so $d_r(F_t, F_0) \to 0$ for $t \to 0$ and every $r$. Hence, if $F_0$ is in a stable class, then $F_t$ is in it for all small $|t|$.

## The stability theorem

::: theorem thm:trnv-stability (Stable classes of maps) {lean="none: Mathlib has no topology on the smooth maps between manifolds that sees derivatives"}
Let $M$ be a compact manifold without boundary, and let $Z \subseteq N$ be a submanifold that is a closed subset. In the set of the smooth maps $M \to N$ the following classes are open in the $C^1$ topology: the immersions, the submersions, the maps transverse to $Z$, the embeddings, and the diffeomorphisms.
:::

::: proof
*Transverse maps.* Let $f \pitchfork Z$ and $x \in M$. We find a compact neighbourhood $K$ of $x$ and a $\delta > 0$ such that $d_1(f, g) < \delta$ implies that $g$ is transverse to $Z$ at the points of $K$. If $f(x) \notin Z$, take $K$ with $f(K) \cap Z = \emptyset$. The compact set $f(K)$ has a positive distance from the closed set $Z$. If $f(x) \in Z$, take a submersion $\Phi \colon V \to \mathbb{R}^k$ on a neighbourhood $V$ of $f(x)$ with $Z \cap V = \Phi^{-1}(\mathbf{0})$. The rank of $d(\Phi \circ f)$ at $x$ is $k$. So there is a $K$ inside a chart with $f(K) \subseteq V$ on which this rank is $k$ everywhere. If $d_1(f, g)$ is small, then $g(K) \subseteq V$, and $d(\Phi \circ g)$ is near $d(\Phi \circ f)$ uniformly on $K$. So it still has the rank $k$ on $K$, and $g$ is transverse to $Z$ there. Finitely many sets $K$ cover $M$, and the smallest $\delta$ works for $M$.

*Immersions and submersions.* A linear map that is injective, or onto, stays so after a small change. The same argument with compact neighbourhoods applies.

*Embeddings.* Let $f$ be an embedding. If the claim is false, there are $g_j$ with $d_1(f, g_j) \to 0$ that are not embeddings. For large $j$ they are immersions. Since $M$ is compact, an injective immersion is an embedding, so there are $x_j \neq y_j$ with $g_j(x_j) = g_j(y_j)$. After passing to a subsequence, $x_j \to x$ and $y_j \to y$. Then $f(x) = f(y)$, so $x = y$. In a chart around $x$ whose image is a ball, let $u_j = (x_j - y_j)/|x_j - y_j|$. After passing to a subsequence again, $u_j \to u$. Then
$$ \mathbf{0} = \frac{g_j(x_j) - g_j(y_j)}{|x_j - y_j|} = \int_0^1 d(g_j)_{y_j + t(x_j - y_j)}(u_j) \, dt \longrightarrow df_x(u) . $$ {#eq:trnv-difference-quotient}
Since $|u| = 1$ and $df_x$ is injective, this is a contradiction.

*Diffeomorphisms.* Let $f$ be a diffeomorphism. Then $N$ is compact, and the distance of any two of its finitely many components is positive. Let $N_0$ be a component and $M_0 = f^{-1}(N_0)$. If $d_1(f, g)$ is small, then $g$ is an embedding and $g(M_0) \subseteq N_0$. Since $\dim M = \dim N$, the set $g(M_0)$ is open in $N_0$. It is also compact and not empty, so $g(M_0) = N_0$. This holds for each $N_0$, so $g$ is onto.
:::

::: corollary cor:trnv-open-dense (Transverse maps are open and dense) {lean="none: Mathlib has no topology on the smooth maps between manifolds that sees derivatives"}
Let $M$ be compact without boundary and let $Z \subseteq N$ be a submanifold that is a closed subset. The maps transverse to $Z$ are open in the $C^1$ topology, and each smooth $f \colon M \to N$ has such maps at every distance $d_r(f, g) < \delta$.
:::

::: proof
The first part is @thm:trnv-stability. In the proof of @thm:trnv-homotopy, $g = F(\cdot, \mathbf{s})$ for almost every $\mathbf{s}$, and $d_r(F(\cdot, \mathbf{s}), f) \to 0$ for $\mathbf{s} \to \mathbf{0}$.
:::

If the preimage of $Z$ consists of points, then their number stays the same too, as long as all maps on the way are transverse.

::: corollary cor:trnv-constant-count (A constant number of points) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $M$ be compact without boundary, let $Z \subseteq N$ be a submanifold that is a closed subset, and let $\dim M = \operatorname{codim} Z$. Let $H \colon M \times \mathbb{R} \to N$ be smooth, and suppose that $H_t = H(\cdot, t)$ is transverse to $Z$ for each $t \in [0, 1]$. Then $H_t^{-1}(Z)$ is a finite set for $t \in [0, 1]$, and its number of points does not depend on $t$.
:::

::: proof
Let $t_0 \in [0, 1]$. By @thm:trnv-preimage-boundary the set $H_{t_0}^{-1}(Z)$ is a compact manifold of dimension $0$, so it consists of finitely many points $x_1, \dots, x_l$.

*Near $x_i$.* Take a submersion $\Phi$ to $\mathbb{R}^k$ near $H(x_i, t_0)$ whose zeros are the points of $Z$, with $k = \dim M$. By transversality the derivative of $x \mapsto \Phi(H(x, t_0))$ at $x_i$ is onto, so it is invertible. By the implicit function theorem $x_i$ has an open neighbourhood $V_i$, as small as we like, such that $H_t^{-1}(Z)$ has exactly one point in $V_i$ for each $t$ near $t_0$. So we can take the sets $V_i$ disjoint.

*Far from all $x_i$.* The set $L = M \setminus \bigcup V_i$ is compact. Suppose that there are $t_j \to t_0$ and $y_j \in L$ with $H(y_j, t_j) \in Z$. After passing to a subsequence, $y_j \to y \in L$. Then $H(y, t_0) \in Z$, since $Z$ is closed. But $H_{t_0}^{-1}(Z)$ has no point in $L$, a contradiction.

So the number is $l$ for all $t \in [0, 1]$ near $t_0$. A locally constant function on $[0, 1]$ is constant.
:::

In particular, let $M$ and $Z$ be as in the corollary, let $f \colon M \to N$ be transverse to $Z$, and let $d_1(f, g)$ be small. Take the retraction $\rho$ of @lem:trnv-retraction and the step $h$ of @lem:pou-step. All maps $\rho \circ (f + h(t)(g - f))$ are near $f$, so they are transverse to $Z$. Hence $f$ and $g$ have the same number of points in the preimage of $Z$.

If $Z$ is not closed, the transverse maps need not be open. A circle in $\mathbb{R}^2$ that touches the $x$-axis at $(0, 0)$ misses $Z = \{ (t, 0) : t > 0 \}$. But a small shift to the right makes it touch $Z$.

## When M is not compact

For a noncompact $M$ there are two common topologies. In the weak topology, $g$ is near $f$ if the derivatives are near on one compact set. A map that equals the identity of $\mathbb{R}$ on $[-n, n]$ can turn back outside. So immersions are not open in it. One uniform bound on $\mathbb{R}$ is not enough either. The map $f(x) = e^x$ is an embedding, and $g(x) = e^x + \delta \sin x$ has $|g - f| \leq \delta$ and $|g' - f'| \leq \delta$. But $g'(x) = e^x + \delta \cos x$ has zeros far to the left.

The **strong $C^1$ topology** lets the bound vary. Take a locally finite cover of $M$ by compact sets $K_i$ in charts, and numbers $\varepsilon_i > 0$. The maps $g$ that differ from $f$ on $K_i$ by less than $\varepsilon_i$, in values and first derivatives, for all $i$, form a basic neighbourhood of $f$. In this topology all five classes of @thm:trnv-stability are open for each $M$ without boundary [@hirsch1976, Chapters 2 and 3]. For compact $M$ all three notions agree.

::: check chk:trnv-stability
1. Let $f \colon M \to N$ be an immersion of a compact manifold. Is each map $g$ with $d_0(f, g)$ small an immersion?
2. Where does the proof for diffeomorphisms use that $M$ has no boundary? Give a counterexample for the closed disc.
3. Let $M$ be compact and let $f \colon M \to \mathbb{R}$ be a function with the regular value $0$. Does every $g$ with $d_1(f, g)$ small have $0$ as a regular value?
:::
