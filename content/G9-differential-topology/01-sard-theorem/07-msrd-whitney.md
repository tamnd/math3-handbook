---
title: Every manifold is a closed set in a Euclidean space
---

G4 embedded each compact $n$-manifold in $\mathbb{R}^{2n+1}$ (@thm:pou-whitney). A manifold that is not compact can come back near itself.

::: example ex:msrd-closed-curves (Three curves)
1. The map $t \mapsto (t, \sin t)$ is an embedding of $\mathbb{R}$ in the plane, and the image is closed.
2. The spiral $t \mapsto (e^t\cos t, e^t\sin t)$ is an injective immersion. As $t \to -\infty$ it goes to the origin, so the image is not closed. The map is not proper: the preimage of the closed unit disc is $(-\infty, 0]$.
3. With one more coordinate the spiral becomes $t \mapsto (e^t\cos t, e^t\sin t, t)$. This map is proper, and its image is closed in $\mathbb{R}^3$.
:::

A proper injective immersion is an embedding with a closed image (@thm:sie-proper-embedding). We call it a **closed Whitney embedding** if the target is a Euclidean space. The third curve shows how to make a map proper: we add an [[exhaustion-function|exhaustion function]] as a coordinate. Then we lower the dimension by projections.

## Projections

For a unit vector $a \in S^{N-1}$ let $\pi_a(x) = x - (x \cdot a)a$ be the projection of $\mathbb{R}^N$ to the hyperplane $a^\perp \cong \mathbb{R}^{N-1}$. "Almost every direction" means all $a$ outside a set of measure zero in $S^{N-1}$.

::: lemma lem:msrd-projection (Projections along almost every direction) {lean="none: Mathlib has the embedding of a compact manifold in some Euclidean space, and no projection to a lower dimension"}
Let $M$ be a smooth $n$-manifold and $F \colon M \to \mathbb{R}^N$ an immersion.

1. If $N \geq 2n + 1$, then for almost every direction $a$ the map $\pi_a \circ F$ is an immersion.
2. If $N \geq 2n + 2$ and $F$ is injective, then for almost every direction $a$ the map $\pi_a \circ F$ is an injective immersion.
3. Let $F$ be proper, and suppose that all points of $F(M)$ have a distance of at most $R$ from a line $\mathbb{R}e$ with $|e| = 1$. If $a \neq \pm e$, then $\pi_a \circ F$ is proper, and the points of its image have a distance of at most $R$ from the line spanned by $\pi_a(e)$.
:::

::: proof
1. For $n = 0$ each map is an immersion. Let $n \geq 1$. The smooth function $|dF(v)|^2$ on the tangent bundle $TM$ has the regular value $1$, since its derivative along the ray through $v$ is $2$ there. So the vectors with $|dF(v)| = 1$ form a manifold $T^1$ of dimension $2n - 1$ (@thm:tgt-tangent-bundle, @thm:sie-regular-level-set). The kernel of $\pi_a$ is $\mathbb{R}a$. So $\pi_a \circ F$ is an immersion if $a$ is not in the image of the map $T^1 \to S^{N-1}$, $v \mapsto dF(v)$. Because $2n - 1 < N - 1$, this image has measure zero (@prop:pou-mini-sard).
2. The map $\pi_a \circ F$ is injective if $a$ is not in the image of
$$ \{ (p, q) \in M \times M : p \neq q \} \to S^{N-1} , \qquad (p, q) \mapsto \frac{F(p) - F(q)}{|F(p) - F(q)|} . $$ {#eq:msrd-secants}
The domain has dimension $2n < N - 1$. So the image has measure zero.
3. Write $F(p) = s(p)e + w(p)$ with $w(p) \perp e$ and $|w(p)| \leq R$. Then $\pi_a(F(p)) = s(p)\pi_a(e) + \pi_a(w(p))$, and a projection does not increase lengths. This gives the claim on the distance. It also gives $|\pi_a(F(p))| \geq |s(p)| \, |\pi_a(e)| - R$, where $|\pi_a(e)| > 0$ because $a \neq \pm e$. So the preimage of a compact set under $\pi_a \circ F$ is closed, and $s$ is bounded on it. Then $F$ is bounded on it too. Since $F$ is proper, the preimage is compact.
:::

@fig:msrd-projection shows the directions for a knot in $\mathbb{R}^3$. Here $n = 1$ and $N = 3$, so part 1 applies and part 2 does not. The secants fill a region of the sphere.

::: figure fig:msrd-projection {fig=g9-msrd-projection width=0.95}
(a) A knot in space. (b) The front half of the sphere of the directions. The curves are the directions of the tangent lines, and the dots are directions of secants. Projections along the first are not immersions, and projections along the second have double points.
:::

## The theorem

::: theorem thm:msrd-whitney (Whitney's embedding theorem) {lean="none: Mathlib has the embedding of a compact manifold in some Euclidean space only (exists_embedding_euclidean_of_compact)"}
Let $M$ be a smooth $n$-manifold, compact or not. Then there is a smooth embedding of $M$ in $\mathbb{R}^{2n+1}$ with a closed image, and an immersion of $M$ in $\mathbb{R}^{2n}$.
:::

::: proof
We cut $M$ into compact layers and embed each layer. The even layers and the odd layers get separate coordinates, and an exhaustion function is one more coordinate. At the end we project.

Let $M \neq \varnothing$, and let $\rho \colon M \to [1, \infty)$ be a smooth exhaustion function (@prop:pou-exhaustion). For $j = 1, 2, \dots$ the layer $L_j = \rho^{-1}([j, j+1])$ is compact, and the layers cover $M$. Let $W_j$ be the open set of the points with $j - \frac13 < \rho < j + \frac43$.

*One layer.* Take finitely many charts $(U_i, \varphi_i)$ and open sets $O_i$ with $\bar{O}_i \subseteq U_i$ such that the sets $O_i$ cover $L_j$. Let $\beta_i$ be a bump function that is $1$ on $\bar{O}_i$ and has its support in $U_i$. As in @eq:pou-compact-embedding let $F_j \colon M \to \mathbb{R}^{N_j}$ be the map with the components $\beta_i\varphi_i$ and $\beta_i$ for all $i$. Let $V_j \supseteq L_j$ be the union of the sets $O_i$. Then $F_j$ is an injective immersion on $V_j$. For the proof let $p, q \in V_j$ with $F_j(p) = F_j(q)$ and $p \in O_i$. Then $\beta_i(q) = \beta_i(p) = 1$, so $q \in U_i$ and $\varphi_i(q) = \varphi_i(p)$. Hence $q = p$. Near $p$ the component $\beta_i\varphi_i$ is $\varphi_i$, so $dF_j$ is injective at $p$.

If $N_j \geq 2n + 2$, we apply part 2 of @lem:msrd-projection to the manifold $V_j$. We repeat this until the target is $\mathbb{R}^{2n+1}$. If $N_j < 2n + 1$, we add coordinates $0$. In both cases we get a smooth map $G_j \colon M \to \mathbb{R}^{2n+1}$ that is an injective immersion on $V_j$.

*All layers.* Let $\chi_j$ be a bump function that is $1$ on $\rho^{-1}([j - \frac16, j + \frac76])$ and has its support in $W_j$ (@prop:pou-cutoff). The support is compact. So we may multiply $G_j$ by a positive constant such that $|\chi_j G_j| \leq 1$. Two sets $W_i$ and $W_j$ are disjoint if $|i - j| \geq 2$. So the sums
$$ F = \Bigl( \sum_{j \text{ even}} \chi_j G_j , \ \sum_{j \text{ odd}} \chi_j G_j , \ \rho \Bigr) \colon M \to \mathbb{R}^{2n+1} \times \mathbb{R}^{2n+1} \times \mathbb{R} $$ {#eq:msrd-layers}
have at most one term that is not $0$ at each point. Near each point $\rho$ is bounded, so only finitely many terms count there, and $F$ is smooth.

*$F$ is an injective immersion.* Let $F(p) = F(q)$. Then $\rho(p) = \rho(q)$ lies in some $[j, j+1]$, so $p, q \in L_j$. On $L_j$ we have $\chi_j = 1$. The other terms with the same parity are $0$ on $W_j \supseteq L_j$. So one of the two sums is $G_j$ on $L_j$. Hence $G_j(p) = G_j(q)$ and $p = q$. The function $\chi_j$ is $1$ also near $L_j$. So the same sum is $G_j$ near $p$, and $dF_p$ is injective.

*$F$ is proper.* A compact set of the target lies in the set where the last coordinate is at most some $R$. Its preimage is a closed subset of the compact set $\rho \leq R$.

*Down to $2n + 1$.* The first two parts of $F$ have norm at most $1$. So $F(M)$ stays within the distance $2$ of the last coordinate axis. While the target has a dimension $N \geq 2n + 2$, almost every direction $a$ satisfies all three parts of @lem:msrd-projection, because the two points $\pm e$ have measure zero in $S^{N-1}$. The new map is again a proper injective immersion, and its image stays near a line. We stop in $\mathbb{R}^{2n+1}$. By @thm:sie-proper-embedding the last map is an embedding with a closed image. One more projection, by part 1, gives an immersion in $\mathbb{R}^{2n}$.
:::

The proof includes $n = 0$ and manifolds with infinitely many components. Without the condition $a \neq \pm e$ the third property can be lost: the last axis in $\mathbb{R}^3$ is the image of the proper map $t \mapsto (0, 0, t)$, and its projection along itself is one point. The third curve in @ex:msrd-closed-curves does not stay near this axis, but it loses the same property: its projection along the last axis is the spiral, which is not proper.

Chapter 2 uses the theorem to replace continuous maps by smooth ones. The number $2n + 1$ is not the best possible. Whitney proved that each smooth $n$-manifold with $n \geq 1$ embeds in $\mathbb{R}^{2n}$ [@whitney1944]. For this he removes double points of an immersion, and Section 9.4 proves the trick behind this step.

::: check chk:msrd-whitney
1. Show that the image of a smooth embedding $F \colon M \to \mathbb{R}^N$ is closed exactly when $F$ is proper.
2. Which closed embedding of the open unit disc in $\mathbb{R}^3$ do you get from the inclusion in $\mathbb{R}^2$ and an exhaustion function?
3. Why are two families of layers enough? What would go wrong with one family?
4. Where does the proof of @thm:msrd-whitney use that $M$ is second countable?
:::
