---
title: Symplectic capacities
---

This section defines capacities on the subsets of $\mathbb{R}^{2n}$. It shows that they exist exactly because of the theorem of Gromov, that two of them bound all others, and that all of them agree on ellipsoids.

## The definition

Symplectic maps in this section are defined on open sets, and the sets that we measure are arbitrary. So we first say what it means that one set fits into another.

::: definition def:hofr-embeds (Symplectic embedding of a set) {lean="none: Mathlib has no symplectic embeddings"}
Let $A, B \subseteq \mathbb{R}^{2n}$. The set $A$ *embeds symplectically* into $B$ if there are an open set $U \supseteq A$ and a symplectic embedding $\varphi \colon U \to \mathbb{R}^{2n}$, as in @def:nsqz-embedding, with $\varphi(A) \subseteq B$.
:::

If $A \subseteq B$, then $A$ embeds into $B$ by the identity of $\mathbb{R}^{2n}$. The relation is transitive. Let $\varphi \colon U \to \mathbb{R}^{2n}$ put $A$ into $B$, and let $\psi \colon V \to \mathbb{R}^{2n}$ put $B$ into $C$. Then $\psi \circ \varphi$ is defined on the open set $U \cap \varphi^{-1}(V)$, which contains $A$, and it is injective and symplectic. For an open set $A$ we may take $U = A$.

::: definition def:hofr-capacity (Symplectic capacity) {lean="none: Mathlib has no symplectic embeddings"}
A **symplectic capacity** on $\mathbb{R}^{2n}$ is a map $c$ from the subsets of $\mathbb{R}^{2n}$ to $[0, \infty]$ with the following three properties.

1. *Monotone.* If $A$ embeds symplectically into $B$, then $c(A) \le c(B)$.
2. *Conformal.* $c(\lambda A) = \lambda^2c(A)$ for each $\lambda > 0$.
3. *Normalized.* $c(B^{2n}(1)) = c(Z(1)) = \pi$.
:::

Two sets that a symplectic embedding takes onto each other embed into each other, so they have the same capacity. Translations and linear symplectic maps are symplectic embeddings of $\mathbb{R}^{2n}$, so they keep each capacity. By the second rule $c(B^{2n}(r)) = c(Z(r)) = \pi r^2$. So a capacity measures a set by the area of a disc.

## The smallest and the largest capacity

::: definition def:hofr-gromov-width (Gromov width and cylindrical capacity) {lean="none: Mathlib has no symplectic embeddings"}
For $A \subseteq \mathbb{R}^{2n}$ the **Gromov width** and the *cylindrical capacity* are
$$ w_G(A) = \sup\{ \pi r^2 : B^{2n}(r) \text{ embeds into } A \} , \qquad c_Z(A) = \inf\{ \pi R^2 : A \text{ embeds into } Z(R) \} , $$ {#eq:hofr-width}
with $\sup \emptyset = 0$ and $\inf \emptyset = \infty$.
:::

The same formula defines the Gromov width of a symplectic manifold $(M, \omega)$ of dimension $2n$, with the embeddings $B^{2n}(r) \to M$ of @def:nsqz-embedding. This is the largest ball in $M$ that Chapter 7 asked for.

::: proposition prop:hofr-equivalent (Capacities exist) {lean="none: Mathlib has no symplectic embeddings"}
The Gromov width and the cylindrical capacity are symplectic capacities on $\mathbb{R}^{2n}$. Conversely, if some symplectic capacity on $\mathbb{R}^{2n}$ exists, then @thm:nsqz-gromov holds in $\mathbb{R}^{2n}$.
:::

::: proof
*Monotone.* Let $A$ embed into $B$. If $B^{2n}(r)$ embeds into $A$, then it embeds into $B$, because the relation is transitive. So $w_G(A) \le w_G(B)$. If $B$ embeds into $Z(R)$, then $A$ embeds into $Z(R)$. So $c_Z(A) \le c_Z(B)$.

*Conformal.* Let $\lambda > 0$ and let $\varphi \colon U \to \mathbb{R}^{2n}$ be a symplectic embedding. Then $\varphi_\lambda(z) = \lambda\varphi(z/\lambda)$ is a symplectic embedding of $\lambda U$, because $\omega_0$ is multiplied by $\lambda^{-2}$ and then by $\lambda^2$. If $\varphi$ puts $B^{2n}(r)$ into $A$, then $\varphi_\lambda$ puts $B^{2n}(\lambda r)$ into $\lambda A$. If $\varphi$ puts $A$ into $Z(R)$, then $\varphi_\lambda$ puts $\lambda A$ into $Z(\lambda R)$. With $1/\lambda$ in place of $\lambda$ this gives the inverse inequalities.

*Normalized.* The ball $B^{2n}(1)$ lies in itself and in $Z(1)$, so $w_G(Z(1)) \ge w_G(B^{2n}(1)) \ge \pi$. If $B^{2n}(r)$ embeds into $Z(1)$, then $r \le 1$ by @thm:nsqz-gromov. So $w_G(Z(1)) \le \pi$. In the same way $c_Z(B^{2n}(1)) \le c_Z(Z(1)) \le \pi$, and if $B^{2n}(1)$ embeds into $Z(R)$, then $1 \le R$ by @thm:nsqz-gromov. So $c_Z(B^{2n}(1)) \ge \pi$.

*Conversely.* Let $c$ be a capacity, and let $B^{2n}(r)$ embed into $Z(R)$. Then $\pi r^2 = c(B^{2n}(r)) \le c(Z(R)) = \pi R^2$, so $r \le R$.
:::

So the existence of capacities and the non-squeezing theorem are the same statement. The rules of a capacity need the theorem only for the normalization. Without it, the Gromov width could give the value $\pi$ to the ball and a larger value to the cylinder.

::: proposition prop:hofr-extremal (The extreme capacities) {lean="none: Mathlib has no symplectic embeddings"}
Let $c$ be a symplectic capacity on $\mathbb{R}^{2n}$. Then $w_G(A) \le c(A) \le c_Z(A)$ for each $A \subseteq \mathbb{R}^{2n}$.
:::

::: proof
If $B^{2n}(r)$ embeds into $A$, then $\pi r^2 = c(B^{2n}(r)) \le c(A)$. The supremum over these $r$ gives $w_G(A) \le c(A)$, also if there is no such $r$. If $A$ embeds into $Z(R)$, then $c(A) \le c(Z(R)) = \pi R^2$. The infimum over these $R$ gives $c(A) \le c_Z(A)$, also if there is no such $R$.
:::

## Ellipsoids and polydiscs

For $a_1, \dots, a_n > 0$ let $E(a_1, \dots, a_n)$ be the ellipsoid of @eq:slin-ellipsoid, and let
$$ P(a_1, \dots, a_n) = \{ z \in \mathbb{C}^n : \pi|z_j|^2 < a_j \text{ for } j = 1, \dots, n \} $$ {#eq:hofr-polydisc}
be the *polydisc*, the product of discs with the areas $a_j$.

::: proposition prop:hofr-ellipsoid (Capacities of ellipsoids) {lean="none: Mathlib has no symplectic embeddings"}
Let $c$ be a symplectic capacity on $\mathbb{R}^{2n}$, and let $a_1, \dots, a_n > 0$ with the smallest number $a_k$. Then $c$ has the value $a_k$ on $E(a_1, \dots, a_n)$, on $P(a_1, \dots, a_n)$ and on their closures.
:::

::: proof
Let $\pi r^2 = a_k$. For $z \in B^{2n}(r)$ we have $\sum_j \pi|z_j|^2/a_j \le \pi|z|^2/a_k < 1$. So
$$ B^{2n}(r) \subseteq E(a) \subseteq P(a) \subseteq \{ \pi|z_k|^2 < a_k \} . $$ {#eq:hofr-ellipsoid-chain}
The last set is the image of $Z(r)$ under the linear symplectic map that exchanges the pairs $(q_1, p_1)$ and $(q_k, p_k)$. By the monotone rule $a_k = c(B^{2n}(r)) \le c(E(a)) \le c(P(a)) \le c(Z(r)) = a_k$.

For the closures let $\delta > 0$. Then $E(a) \subseteq \overline{E(a)} \subseteq E((1 + \delta)a)$, and the same holds for $P$. So $a_k \le c(\overline{E(a)}) \le (1 + \delta)a_k$ by the first part. Let $\delta \to 0$.
:::

::: corollary cor:hofr-ellipsoid-width (All capacities agree on ellipsoids) {lean="none: rests on the theorem of Williamson"}
Let $Q$ be a positive definite quadratic form on $\mathbb{R}^{2n}$, let $v \in \mathbb{R}^{2n}$, and let $E = \{ Q(z - v) < 1 \}$. Let $r_1$ be the smallest number of @thm:slin-williamson for $Q$. Then $c(E) = \pi r_1^2 = w_L(E)$ for each symplectic capacity $c$.
:::

::: proof
Let $P \in \operatorname{Sp}(2n)$ be the matrix of @thm:slin-williamson. The symplectic map $z \mapsto P^{-1}(z - v)$ takes $E$ onto $\{ Q(Pz) < 1 \} = E(\pi r_1^2, \dots, \pi r_n^2)$. So $c(E) = \pi r_1^2$ by @prop:hofr-ellipsoid. By @thm:slin-width-ellipsoid also $w_L(E) = \pi r_1^2$.
:::

So on ellipsoids the linear width of Chapter 1 is the value of every capacity. This answers the question of @sec:hofr-opening. For the ellipsoid $E(a, b)$ with $a \le b$ the common value is $a$, and by @sec:cntc-weinstein this is also the shortest period of a closed Reeb orbit on its boundary. @sec:hofr-hofer-zehnder explains this coincidence with one capacity that is built from closed orbits.

::: example ex:hofr-ellipsoid-2-12 (An ellipsoid in a ball)
Let $E = E(2, 12) \subset \mathbb{R}^4$. Every capacity gives $c(E) = 2$. Suppose that $E$ embeds into $B^4(r)$. The volume of $E(a, b)$ is $ab/2$, so the volume gives $(\pi r^2)^2 \ge 24$, or $\pi r^2 \ge 4.899$. The capacities give only $\pi r^2 \ge 2$. The inclusion $E \subseteq B^4(r)$ holds exactly if $\pi r^2 \ge 12$. @sec:hofr-staircase shows that the infimum of $\pi r^2$ over the balls into which $E$ embeds is $5$. So for this question the volume is better than every capacity, and neither of them gives the answer.
:::

@fig:hofr-ellipsoid draws these sets by the two areas $u_j = \pi|z_j|^2$. In this picture an ellipsoid is a triangle, a polydisc is a rectangle, and the capacity of both is the shorter side.

::: figure fig:hofr-ellipsoid {fig=g16-hofr-ellipsoid width=0.95}
Sets of $\mathbb{R}^4$ drawn by the areas $u_1 = \pi|z_1|^2$ and $u_2 = \pi|z_2|^2$. (a) The ellipsoid $E(2, 12)$, the ball $B^4(r)$ with $\pi r^2 = 2$ inside it, dashed, and the cylinder $\{ u_1 < 2 \}$ around it, gray. (b) The polydisc $P(1, 1)$, the ball with $\pi r^2 = 1$ inside it, dashed, and the ball with $\pi r^2 = 2$ around it.
:::

::: check chk:hofr-capacities
1. Compute $w_G$ and $c_Z$ of the polydisc $P(3, 5, 2)$ in $\mathbb{R}^6$.
2. Show that $c(\{ 0 \}) = 0$ for each capacity $c$.
3. Let $c$ be a capacity on $\mathbb{R}^4$. Find $c(\{ \pi|z_1|^2 + \frac14\pi|z_2|^2 < 3 \})$.
:::
