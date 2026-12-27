---
title: Limits of symplectic maps
---

The derivatives of a uniformly convergent sequence of maps need not converge. This section proves that the symplectic condition survives the limit anyway: a diffeomorphism that is a uniform limit of symplectic diffeomorphisms is symplectic. The proof replaces the derivative by capacities of small ellipsoids, which a uniform limit can see.

## Symplectic homeomorphisms

Let $M$ be a manifold. It is second countable, and it is regular, because it is Hausdorff and locally compact. So by the theorem of Urysohn (@thm:metz-urysohn) there is a distance $d$ on $M$ that gives its topology. A sequence of maps $\varphi_k \colon M \to M$ *converges uniformly on compact sets* to $\varphi$ if
$$ \sup_{x \in C} d(\varphi_k(x), \varphi(x)) \to 0 \qquad \text{for each compact set } C \subseteq M . $$ {#eq:hofr-uniform}

This does not depend on the choice of $d$, if $\varphi$ is continuous. Let $d'$ be another such distance. The set $\varphi(C)$ is compact, so it has a compact neighborhood $C'$. Its distance in $d$ from the complement of the interior of $C'$ is some $r > 0$, so $\varphi_k(C) \subseteq C'$ for large $k$. The identity from $(C', d)$ to $(C', d')$ is uniformly continuous, because $C'$ is compact. So the convergence in $d$ on $C$ gives the convergence in $d'$.

::: definition def:hofr-symplectic-homeomorphism (Symplectic homeomorphism) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega)$ be a symplectic manifold. A homeomorphism $\varphi$ of $M$ is a **symplectic homeomorphism** if there are symplectic diffeomorphisms $\varphi_k$ of $M$ that converge to $\varphi$ uniformly on compact sets.
:::

The shears of @fig:hofr-limit show that the identity is the limit of maps whose derivatives do not converge. @exr:hofr-twist gives a symplectic homeomorphism of the plane that is not differentiable at one point. The theorem of this section concerns the symplectic homeomorphisms that are diffeomorphisms.

## Maps near a linear map

The first lemma compares a map with a linear map $A$ on an ellipsoid. If the two are uniformly close, then each image contains a slightly smaller copy of the other. One inclusion follows from the distance. The other one needs that the map is open, and a connectedness argument.

::: lemma lem:hofr-cover (Maps near a linear map) {lean="none: Mathlib has no symplectic capacities"}
Let $E \subset \mathbb{R}^{2n}$ be an open ellipsoid with the center $0$, let $A$ be an invertible linear map, let $0 < \delta < 1$, and let $K = A((1 - \delta)\overline E)$. There is $\eta > 0$ with the following property. Let $O \supseteq \overline E$ be open, and let $\chi \colon O \to \mathbb{R}^{2n}$ be smooth and injective with an invertible derivative at each point and with $|\chi(z) - Az| < \eta$ for $z \in \overline E$. Then
$$ \chi((1 - \delta)\overline E) \subseteq A(E) \qquad \text{and} \qquad K \subseteq \chi(E) . $$ {#eq:hofr-cover}
:::

::: proof
The set $K$ is compact and lies in the open set $A(E)$. Let $\eta_1 > 0$ be its distance from the complement of $A(E)$. The point $0$ lies in the open set $A((1 - \delta)E) \subseteq K$, so some ball $B^{2n}(\eta_0)$ lies in $K$. Put $\eta = \min(\eta_1, \eta_0)$.

*The first inclusion.* Let $z \in (1 - \delta)\overline E$. Then $Az \in K$ and $|\chi(z) - Az| < \eta_1$. So $\chi(z)$ lies in $A(E)$.

*The second inclusion.* Let $V = \chi(E)$. By the inverse function theorem $\chi$ maps open sets to open sets, so $V$ is open. The set $\chi(\overline E)$ is compact and contains $V$, so the closure of $V$ lies in $\chi(E) \cup \chi(\partial E)$. Let $z \in \partial E$. Then $Az \notin A(E)$, so $Az$ has a distance of at least $\eta_1$ from $K$, and $|\chi(z) - Az| < \eta_1$ gives $\chi(z) \notin K$. So $K$ does not meet $\chi(\partial E)$, and $K \cap \overline V = K \cap V$.

Hence $K \cap V$ is open and closed in $K$. The set $K$ is convex and hence connected. The point $\chi(0)$ lies in $V$, and $|\chi(0)| < \eta_0$ gives $\chi(0) \in K$. So $K \cap V$ is not empty, and $K \cap V = K$.
:::

::: lemma lem:hofr-derivative (The derivative of a limit) {lean="none: Mathlib has no symplectic capacities"}
Let $U \subseteq \mathbb{R}^{2n}$ be open, and let $\varphi_k \colon U \to \mathbb{R}^{2n}$ be symplectic embeddings that converge uniformly on compact subsets of $U$ to a map $\varphi$. Suppose that $\varphi$ is differentiable at $x_0 \in U$ and that its derivative $A$ there is invertible. Then $A^*\omega_0 = \omega_0$ or $A^*\omega_0 = -\omega_0$.
:::

::: proof
The lemma assumes that $A$ is invertible. In @thm:hofr-eliashberg-gromov this holds, because $\varphi$ is a diffeomorphism there.

*Reduction.* The maps $z \mapsto \varphi_k(x_0 + z) - \varphi(x_0)$ are symplectic embeddings of $U - x_0$, and they converge to $z \mapsto \varphi(x_0 + z) - \varphi(x_0)$. So we may assume that $x_0 = 0$ and $\varphi(0) = 0$. Let $c = w_G$, which is a capacity by @prop:hofr-equivalent.

*Rescaling.* Fix an open ellipsoid $E$ with the center $0$ and a number $0 < \delta < 1$. Take $\eta$ from @lem:hofr-cover, and let $|z| \le b$ on $E$. Since $\varphi$ is differentiable at $0$, there is $\lambda > 0$ with $\lambda \cdot 2\overline E \subseteq U$ and
$$ |\varphi(\lambda z) - \lambda Az| < \tfrac13\lambda\eta \qquad \text{for } z \in \overline E . $$ {#eq:hofr-rescale}
Then choose $k$ with $|\varphi_k - \varphi| < \frac13\lambda\eta$ on the compact set $\lambda\overline E$, which contains $0$. On the open set $O = 2E$ let
$$ \chi(z) = \frac{\varphi_k(\lambda z) - \varphi_k(0)}{\lambda} . $$ {#eq:hofr-chi}
This map is injective, and it pulls $\omega_0$ back to $\lambda^{-2} \cdot \lambda^2\omega_0 = \omega_0$. So it is a symplectic embedding, and its derivative is invertible. For $z \in \overline E$ the three estimates give
$$ |\chi(z) - Az| \le \frac{|\varphi_k(\lambda z) - \varphi(\lambda z)| + |\varphi(\lambda z) - \lambda Az| + |\varphi_k(0) - \varphi(0)|}{\lambda} < \eta . $$ {#eq:hofr-chi-close}

*Capacities.* By the first inclusion of @lem:hofr-cover the map $\chi$ puts $(1 - \delta)E$ into $A(E)$. So $(1 - \delta)^2c(E) \le c(A(E))$. By the second inclusion $A((1 - \delta)E) \subseteq \chi(E)$. The set $\chi(E)$ embeds into $E$ by $\chi^{-1}$, which is defined on the open set $\chi(O)$. So $(1 - \delta)^2c(A(E)) \le c(\chi(E)) \le c(E)$. The number $c(E)$ is finite and positive by @prop:hofr-ellipsoid. Let $\delta \to 0$. Then $c(A(E)) = c(E)$.

*The linear theorem.* The set $A(E)$ is again an open ellipsoid with the center $0$. By @cor:hofr-ellipsoid-width the capacity $c$ is the linear width $w_L$ on such ellipsoids. So $w_L(A(E)) = w_L(E)$ for each open ellipsoid $E$ with the center $0$, and @cor:slin-width-rigidity gives $A^*\omega_0 = \pm\omega_0$.
:::

@fig:hofr-derivative shows the two steps. The rescaled maps converge to $A$, and near $A$ the image of an ellipsoid is squeezed between two copies of $A(E)$.

::: figure fig:hofr-derivative {fig=g16-hofr-derivative width=0.95}
(a) The rescaled images $(\varphi(x_0 + \lambda z) - \varphi(x_0))/\lambda$ of the unit circle for the map $\varphi(q, p) = (q + p^2, p)$ at the point $x_0 = (0, \frac12)$, with $\lambda = 1$, $\frac12$ and $\frac18$, dashed, and the image of the circle under the derivative $A$, solid. (b) The boundary of $\chi(E)$, solid, between the boundaries of $A(E)$ and of $A((1 - \delta)E)$, dashed, for a map $\chi$ near $A$ and $\delta = .2$.
:::

## The theorem of Eliashberg and Gromov

::: theorem thm:hofr-eliashberg-gromov (Eliashberg and Gromov) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega)$ be a symplectic manifold, and let $\varphi_k$ be symplectic diffeomorphisms of $M$ that converge uniformly on compact sets to a diffeomorphism $\varphi$. Then $\varphi^*\omega = \omega$. So a symplectic homeomorphism that is a diffeomorphism is symplectic.
:::

::: proof
*Step 1: the form up to a sign.* Let $x_0 \in M$. By @thm:darb-darboux there are Darboux charts $\Phi \colon W \to \mathbb{R}^{2n}$ at $x_0$ and $\Phi' \colon W' \to \mathbb{R}^{2n}$ at $\varphi(x_0)$, with $\Phi(x_0) = 0$. Choose a compact neighborhood $D \subseteq W \cap \varphi^{-1}(W')$ of $x_0$ with $\Phi(D) = \overline{B^{2n}(\rho)}$ for some $\rho > 0$. The set $\varphi(D)$ is compact and lies in $W'$. So it has a compact neighborhood $C' \subseteq W'$, and its distance from the complement of the interior of $C'$ is some $r > 0$.

For large $k$ we have $d(\varphi_k, \varphi) < r$ on $D$, so $\varphi_k(D) \subseteq C' \subseteq W'$. For these $k$ the maps $g_k = \Phi' \circ \varphi_k \circ \Phi^{-1}$ are symplectic embeddings of $B^{2n}(\rho)$ into $\mathbb{R}^{2n}$. The map $\Phi'$ is uniformly continuous on $C'$, so $g_k$ converges uniformly on $\overline{B^{2n}(\rho)}$ to $g = \Phi' \circ \varphi \circ \Phi^{-1}$. The derivative of $g$ at $0$ is invertible. By @lem:hofr-derivative it keeps $\omega_0$ up to a sign. Since $\Phi$ and $\Phi'$ take $\omega$ to $\omega_0$, this says $(\varphi^*\omega)_{x_0} = \pm\omega_{x_0}$.

*Step 2: the sign is locally constant.* Let $M_+$ and $M_-$ be the sets of points where $\varphi^*\omega = \omega$ and where $\varphi^*\omega = -\omega$. Both forms are continuous, so both sets are closed. They are disjoint, because $\omega_x \ne 0$ at each point. By Step 1 they cover $M$. So each of them is open and closed.

*Step 3: the sign is $+$.* Let $\hat M = M \times \mathbb{R}^2$ with the form $\hat\omega = \omega + dq \wedge dp$ and the distance $d((x, v), (y, w)) + |v - w|$. Each compact set of $\hat M$ lies in a product of two compact sets. So the symplectic diffeomorphisms $\varphi_k \times \mathrm{id}$ converge uniformly on compact sets to the diffeomorphism $\varphi \times \mathrm{id}$. Suppose that $x \in M_-$. Then at the point $(x, 0)$
$$ (\varphi \times \mathrm{id})^*\hat\omega = -\omega_x + dq \wedge dp . $$ {#eq:hofr-product-sign}
This is not $\hat\omega$, because $\omega_x \ne 0$, and not $-\hat\omega$, because $dq \wedge dp \ne 0$. This contradicts Step 1 for $\hat M$. So $M_- = \emptyset$, and $\varphi^*\omega = \omega$.
:::

The product trick works because one sign must hold on all of $T_x M \oplus \mathbb{R}^2$ at once. A map that reverses $\omega$ is a limit of nothing symplectic, and $\varphi \times \mathrm{id}$ reverses one factor and keeps the other.

Eliashberg published an argument in 1987. It rests on a structure theorem for wave fronts, which the paper states without a full proof [@eliashberg1987]. Our proof follows the capacity route of Ekeland and Hofer [@ekelandhofer1989], which is the proof in the book of Hofer and Zehnder [@hoferzehnder1994]. The theorem makes symplectic homeomorphisms a natural class. Whether they behave like symplectic diffeomorphisms in other ways is the subject of $C^0$ symplectic topology, which this chapter does not treat.

::: check chk:hofr-rigidity
1. Let $A = \operatorname{diag}(2, \frac12, 1, 1)$ in the coordinates $(q_1, p_1, q_2, p_2)$. Is $A^*\omega_0 = \pm\omega_0$? Compute $w_L(A(B^4(1)))$.
2. Why does Step 3 of the proof fail for $\varphi \times \varphi$ in place of $\varphi \times \mathrm{id}$?
3. Can linear symplectic maps $A_k$ converge uniformly on compact sets to a linear map that is not invertible?
:::
