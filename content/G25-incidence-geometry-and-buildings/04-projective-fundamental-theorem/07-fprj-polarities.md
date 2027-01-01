---
title: Correlations and polarities
---

In this section $V$ is a vector space over $D$ of finite dimension $n$. A subspace of $\mathbf{P}(V)$ is a subspace of $V$ (@prop:vebl-linear-dimension), and we include $0$ and $V$.

::: definition def:fprj-correlation (Correlation and polarity) {lean="none: this library has not stated it yet"}
A **correlation of a projective space** $\mathbf{P}(V)$ is a bijection $\pi$ of the set of subspaces of $V$ onto itself such that $U \subseteq W$ if and only if $\pi(W) \subseteq \pi(U)$. A **polarity of a projective space** is a correlation $\pi$ with $\pi(\pi(U)) = U$ for each $U$. A point $P$ is absolute for $\pi$ if $P \subseteq \pi(P)$.
:::

A correlation reverses inclusion, so it maps $0$ to $V$, points to hyperplanes, and lines to subspaces of codimension $2$. It is the [[projective-duality|duality]] of points and hyperplanes made into a map.

## The dual space

The linear maps $\varphi \colon V \to D$ form the dual space $V^*$. Here $(\varphi + \psi)(x) = \varphi(x) + \psi(x)$ and $(\lambda\varphi)(x) = \lambda\varphi(x)$, so $V^*$ is a left vector space over $D$. A left space over $D$ is a right space over the [[opposite-ring|opposite ring]] $D^{\mathrm{op}}$, with $\varphi \cdot \lambda = \lambda\varphi$ (@prop:lmod-right-is-left). If $e_1, \dots, e_n$ is a basis of $V$, then the coordinate maps $e_1^*, \dots, e_n^*$ form a basis of $V^*$. So $\dim V^* = n$. For a subspace $U$ of $V$ and a subspace $W$ of $V^*$ let
$$ U^{\circ} = \{\varphi \in V^* : \varphi(U) = 0\}, \qquad W^{\circ} = \{x \in V : \varphi(x) = 0 \text{ for all } \varphi \in W\} . $$

::: lemma lem:fprj-annihilator (Annihilators) {lean="none: Mathlib has Submodule.dualAnnihilator for modules over a commutative ring; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
We have $\dim U^{\circ} = n - \dim U$ and $\dim W^{\circ} = n - \dim W$. The map $U \mapsto U^{\circ}$ is a bijection from the subspaces of $V$ onto the subspaces of $V^*$, its inverse is $W \mapsto W^{\circ}$, and both maps reverse inclusion.
:::

::: proof
*The first formula.* Let $e_1, \dots, e_k$ be a basis of $U$, and extend it to a basis $e_1, \dots, e_n$ of $V$ (@thm:vebl-basis). Then $\sum_i \lambda_ie_i^*$ vanishes on $U$ if and only if $\lambda_1 = \dots = \lambda_k = 0$. So $U^{\circ}$ has the basis $e_{k+1}^*, \dots, e_n^*$.

*The second formula.* Let $\varphi_1, \dots, \varphi_m$ be a basis of $W$, and let $\Phi(x) = (\varphi_1(x), \dots, \varphi_m(x))$. This is a linear map $V \to D^m$ with kernel $W^{\circ}$. Suppose that its image $I$ is not $D^m$. By the first formula for $D^m$, some nonzero row $(\lambda_1, \dots, \lambda_m)$ vanishes on $I$. Then $\sum_i \lambda_i\varphi_i(x) = 0$ for all $x$, which is false, since the $\varphi_i$ are independent. So $\Phi$ is onto, and $\dim W^{\circ} = n - m$.

*The bijection.* We have $U \subseteq (U^{\circ})^{\circ}$, and both spaces have dimension $\dim U$ by the two formulas. So they are equal. In the same way $(W^{\circ})^{\circ} = W$. Both maps reverse inclusion by their definitions.
:::

For a correlation $\pi$, the map $U \mapsto \pi(U)^{\circ}$ keeps inclusion, so the fundamental theorem applies to it.

## Sesquilinear forms

An anti-automorphism of $D$ is a bijection $\sigma \colon D \to D$ with $\sigma(\alpha + \beta) = \sigma(\alpha) + \sigma(\beta)$ and $\sigma(\alpha\beta) = \sigma(\beta)\sigma(\alpha)$. The same map is an isomorphism from $D$ onto $D^{\mathrm{op}}$. If $D$ is a field, it is an automorphism. On the quaternions, $\alpha \mapsto \bar\alpha$ is an anti-automorphism.

A sesquilinear form for an anti-automorphism $\sigma$ is a map $B \colon V \times V \to D$ that is additive in each place and has
$$ B(x\alpha, y\beta) = \sigma(\alpha)\,B(x, y)\,\beta . $$
For $\sigma = 1$ over a field this is a [[bilinear-form|bilinear form]]. For a subspace $U$ let $U^{\perp} = \{y \in V : B(x, y) = 0 \text{ for all } x \in U\}$. The form is nondegenerate if no $x \ne 0$ has $B(x, V) = 0$. On $D^n$, with $G_{ij} = B(e_i, e_j)$, we have $B(x, y) = \sum_{i,j} \sigma(x_i)G_{ij}y_j$.

Let $h(x) = B(x, \cdot)$. Then $h(x) \in V^*$ and $h(x\alpha) = \sigma(\alpha)h(x)$. So $h$ is a $\sigma$-semilinear map from $V$ to the right $D^{\mathrm{op}}$-space $V^*$. Its kernel is $\{x : B(x, V) = 0\}$, and $V^{\perp} = h(V)^{\circ}$. If $B$ is nondegenerate, then $h$ is injective, so $\dim h(V) = n$, $h(V) = V^*$, and $V^{\perp} = 0$.

::: theorem thm:fprj-correlation (Correlations come from forms) {lean="none: this library has not stated it yet"}
Let $n = \dim V$.

1. If $B$ is a nondegenerate sesquilinear form on $V$, then $U \mapsto U^{\perp}$ is a correlation of $\mathbf{P}(V)$, and $\dim U^{\perp} = n - \dim U$.
2. If $n \ge 3$, then each correlation of $\mathbf{P}(V)$ is $U \mapsto U^{\perp}$ for a nondegenerate sesquilinear form $B$.
3. If $n \ge 2$ and $B$ and $B'$ give the same correlation, then $B' = \lambda B$ for some $\lambda \in D^{\times}$. The form $\lambda B$ is sesquilinear for $\alpha \mapsto \lambda\sigma(\alpha)\lambda^{-1}$.
4. The correlation of $B$ is a polarity if and only if $B$ is reflexive, that is, $B(x, y) = 0$ holds if and only if $B(y, x) = 0$.
:::

::: proof
*Part 1.* By the paragraph before the theorem, $h$ is a bijection $V \to V^*$, and $h$ and $h^{-1}$ keep the dimensions of subspaces. We have $U^{\perp} = h(U)^{\circ}$. So $U \mapsto U^{\perp}$ is the composite of $U \mapsto h(U)$, which keeps inclusion, and of the annihilator, which reverses it. Both are bijections, and $\dim U^{\perp} = n - \dim U$ by @lem:fprj-annihilator.

*Part 2.* Let $\pi$ be a correlation, and let $\psi(U) = \pi(U)^{\circ}$. Then $\psi$ is a bijection from the subspaces of $V$ onto those of $V^*$ that keeps inclusion. So it keeps the chains $0 \subset U_1 \subset \dots \subset U_k$ of maximal length, and $\dim \psi(U) = \dim U$. It also keeps the sum $P + Q$ of two points, the smallest subspace that contains both. So $\psi$ maps points to points and each line onto a line. The right $D^{\mathrm{op}}$-space $V^*$ has dimension $n \ge 3$. By part 1 of @thm:fprj-fundamental there are an isomorphism $\sigma \colon D \to D^{\mathrm{op}}$ and a bijective $\sigma$-semilinear $h \colon V \to V^*$ with $\psi[x] = [h(x)]$. As a map $D \to D$, $\sigma$ is an anti-automorphism, and $h(x\alpha) = \sigma(\alpha)h(x)$. Let $B(x, y) = h(x)(y)$. This form is sesquilinear, and it is nondegenerate since $h$ is injective. For a point $[x]$ we get $\pi[x] = \psi[x]^{\circ} = \{y : B(x, y) = 0\} = [x]^{\perp}$. Since $U$ is the smallest subspace that contains its points and $\pi$ reverses inclusion, $\pi(U)$ is the intersection of the $\pi[x] = [x]^{\perp}$ with $x \in U$. This is $U^{\perp}$.

*Part 3.* The two forms give maps $h$ and $h'$ with $[h(x)]^{\circ} = [x]^{\perp} = [h'(x)]^{\circ}$. By @lem:fprj-annihilator, $[h(x)] = [h'(x)]$ for each $x \ne 0$. By part 2 of @thm:fprj-fundamental, $h'(x) = h(x) \cdot \lambda = \lambda h(x)$ for some $\lambda \in D^{\times}$. So $B'(x, y) = \lambda B(x, y)$. Then $\lambda B(x\alpha, y\beta) = \lambda\sigma(\alpha)\lambda^{-1}\,\lambda B(x, y)\,\beta$.

*Part 4.* Let $B$ be reflexive and let $U$ be a subspace. Each $x \in U$ has $B(y, x) = 0$ for all $y \in U^{\perp}$, so $U \subseteq (U^{\perp})^{\perp}$. By part 1 both have dimension $\dim U$, so they are equal. Now let $\pi$ be a polarity, and let $B(x, y) = 0$ with $x, y \ne 0$. Then $[y] \subseteq [x]^{\perp} = \pi[x]$. So $[x] = \pi(\pi[x]) \subseteq \pi[y] = [y]^{\perp}$, and $B(y, x) = 0$.
:::

## The theorem of Birkhoff and von Neumann

A sesquilinear form is Hermitian if $B(y, x) = \sigma(B(x, y))$ for all $x$, $y$. For $\sigma = 1$ a Hermitian form is a symmetric bilinear form, and for $\sigma \ne 1$ over a field it is a [[hermitian-form|Hermitian form]] in the usual sense. A form is alternating if $B(x, x) = 0$ for all $x$. Hermitian and alternating forms are reflexive. The theorem says that, up to a factor, there are no other nondegenerate reflexive forms.

::: theorem thm:fprj-birkhoff-von-neumann (Reflexive forms) {lean="none: this library has not stated it yet"}
Let $2 \le \dim V < \infty$, and let $B$ be a nondegenerate reflexive sesquilinear form on $V$ for the anti-automorphism $\sigma$.

1. If $B(x, x) = 0$ for all $x$, then $D$ is a field, $\sigma = 1$, $B$ is an alternating bilinear form, and $\dim V$ is even.
2. If $\delta = B(x_0, x_0) \ne 0$ for some $x_0$, then $B' = \delta^{-1}B$ is a Hermitian form for the anti-automorphism $\sigma'(\alpha) = \delta^{-1}\sigma(\alpha)\delta$, and $\sigma'^2 = 1$.
:::

This is the **Birkhoff-von Neumann theorem on polarities**. With @thm:fprj-correlation it says: for $\dim V \ge 3$ each polarity of $\mathbf{P}(V)$ is $U \mapsto U^{\perp}$ for an alternating form or for a Hermitian form.

::: proof
*One factor.* Let $h(x) = B(x, \cdot)$ and $\tilde h(x) = \sigma^{-1}(B(\cdot, x))$. Since $\sigma^{-1}$ reverses products, $\tilde h(x)(y\beta) = \sigma^{-1}(\sigma(\beta)B(y, x)) = \tilde h(x)(y)\beta$. So $\tilde h(x) \in V^*$. In the same way $\tilde h(x\alpha) = \sigma^{-1}(\alpha)\tilde h(x)$, so $\tilde h$ is $\sigma^{-1}$-semilinear into the $D^{\mathrm{op}}$-space $V^*$. Its kernel is $V^{\perp} = 0$. Since $B$ is reflexive, $h(x)$ and $\tilde h(x)$ have the same kernel $[x]^{\perp}$, so $[h(x)] = [\tilde h(x)]$ by @lem:fprj-annihilator. By part 2 of @thm:fprj-fundamental there is $c \in D^{\times}$ with $\tilde h(x) = c\,h(x)$ for all $x$. So $\sigma^{-1}(B(y, x)) = cB(x, y)$, and with $\varepsilon = \sigma(c)$,
$$ B(y, x) = \sigma(B(x, y))\,\varepsilon \quad \text{for all } x, y \in V . $$ {#eq:fprj-epsilon}

*Part 1.* From $0 = B(x + y, x + y)$ we get $B(y, x) = -B(x, y)$. Since $B$ is nondegenerate, there are $x$, $y$ with $B(x, y) = 1$, and then $B(y, x) = -1$. For $\alpha, \beta \in D$ we get $-\sigma(\beta)\alpha = B(y\beta, x\alpha) = -B(x\alpha, y\beta) = -\sigma(\alpha)\beta$. With $\beta = 1$ this gives $\sigma(\alpha) = \alpha$. So $\alpha\beta = \sigma(\alpha\beta) = \sigma(\beta)\sigma(\alpha) = \beta\alpha$, and $D$ is a field. Now $B$ is a nondegenerate alternating bilinear form, and $\dim V$ is even by @thm:form-symplectic-basis.

*Part 2.* With $x = y = x_0$, @eq:fprj-epsilon gives $\delta = \sigma(\delta)\varepsilon$, so $\varepsilon = \sigma(\delta)^{-1}\delta$. The map $\sigma'$ is an anti-automorphism, and $B'(x\alpha, y\beta) = \delta^{-1}\sigma(\alpha)\delta\,\delta^{-1}B(x, y)\,\beta = \sigma'(\alpha)B'(x, y)\beta$. By @eq:fprj-epsilon,
$$ B'(y, x) = \delta^{-1}\sigma(B(x, y))\,\sigma(\delta)^{-1}\delta = \delta^{-1}\sigma(\delta^{-1}B(x, y))\,\delta = \sigma'(B'(x, y)) . $$
So $B'$ is Hermitian. We use this twice and get $B'(x, y) = \sigma'^2(B'(x, y))$. Since $B'(x_0, x_0\alpha) = \alpha$, this gives $\sigma'^2(\alpha) = \alpha$ for all $\alpha$.
:::

The proof does not divide by $2$. In characteristic $2$ an alternating form is also symmetric, since $-1 = 1$.

@fig:fprj-polarity shows two polarities. In the real plane the form $x_1y_1 + x_2y_2 - x_3y_3$ maps the point $(p, q)$ of the chart $x_3 = 1$ to the line $px + qy = 1$. The absolute points form the circle $x^2 + y^2 = 1$.

::: figure fig:fprj-polarity {fig=g25-fprj-polarity width=0.95}
Left: the polarity of the real plane for the circle $x^2 + y^2 = 1$. A point $P$ outside the circle goes to the line through the two points of contact of the tangents from $P$. A point $Q$ inside goes to a line that misses the circle. Right: for an alternating form on $F^4$ over a field $F$, each point $P$ of $\mathbf{P}^3(F)$ lies on its polar plane $P^{\perp}$. If $Q \ne P$ is a point of $P^{\perp}$, then $P$ is a point of $Q^{\perp}$, and the two planes meet in the line $PQ$.
:::

::: example ex:fprj-polarity-small (Small polarities)
Over $\mathbb{F}_2$ let $B(x, y) = x_1y_1 + x_2y_2 + x_3y_3$. Then $B(x, x) = (x_1 + x_2 + x_3)^2$, so the absolute points are the three points of the line $x_1 + x_2 + x_3 = 0$. Over $\mathbb{F}_4$ let $\sigma(\alpha) = \alpha^2$ and $B(x, y) = \sum_i x_i^2y_i$. This form is Hermitian, and the absolute points are the solutions of $x_1^3 + x_2^3 + x_3^3 = 0$. The program finds $9$ of them. Over $\mathbb{F}_q$ the form $x_1y_2 - x_2y_1 + x_3y_4 - x_4y_3$ is alternating, so all points of $\mathbf{P}^3(\mathbb{F}_q)$ are absolute: $15$ for $q = 2$ and $40$ for $q = 3$.
:::

::: check chk:fprj-polarities
1. For the form $x_1y_1 + x_2y_2 + x_3y_3$ over $\mathbb{F}_2$, find the polar line of $[1 : 1 : 1]$. Is the point absolute?
2. Why does no polarity of $\mathbf{P}^2(D)$ come from an alternating form?
3. Over $\mathbb{C}$ let $B(x, y) = \sum_i \bar x_iy_i$. Is $B$ Hermitian, and does its polarity have absolute points?
:::
