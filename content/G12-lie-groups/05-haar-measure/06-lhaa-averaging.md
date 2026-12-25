---
title: Averages over a compact group
---

A compact group has a Haar measure of total mass $1$, and it is invariant from both sides. So we can take the mean of a function over the group. For a finite group this is a finite sum divided by the number of elements.

Let $V$ be a real or complex vector space of finite dimension, and let $\rho \colon G \to GL(V)$ be a continuous homomorphism. By @thm:gexp-continuous-smooth it is smooth. We call it a representation of $G$ on $V$. A subspace $W$ is invariant if $\rho(g)W \subseteq W$ for all $g \in G$. The integral of a continuous function with values in $V$ is taken in each coordinate. In the complex case a scalar product is Hermitian.

::: theorem thm:lhaa-averaging (The invariant scalar product) {lean="none: the proof is long and is left to a later pass"}
Let $\rho$ be a representation of a compact Lie group $G$ on $V$. Then there is a [[inner-product|scalar product]] on $V$ with
$$ \langle \rho(g)v, \rho(g)w \rangle = \langle v, w \rangle \qquad \text{for all } g \in G , \; v, w \in V . $$
:::

::: proof
Take any scalar product $(\ ,\ )$ on $V$ and put
$$ \langle v, w \rangle = \int_G \big( \rho(x)v, \rho(x)w \big) \, dx . $$ {#eq:lhaa-average}
The integrand is continuous on the compact set $G$. The integral is linear in the same places as $(\ ,\ )$, and for $v \ne 0$ the integrand of $\langle v, v \rangle$ is positive everywhere, so $\langle v, v \rangle > 0$. If we replace $v, w$ by $\rho(g)v, \rho(g)w$, then $\rho(x)$ becomes $\rho(xg)$. The integral stays the same, because $\mu_G$ is right-invariant.
:::

::: corollary cor:lhaa-complete-reducibility (Complete reducibility) {lean="none: the proof needs the invariant scalar product, which this library has not stated yet"}
Let $\rho$ be a representation of a compact Lie group on $V$. Each invariant subspace $W$ has an invariant complement. So $V$ is a direct sum of invariant subspaces that are irreducible, which means that they are not $0$ and contain no invariant subspace except $0$ and themselves.
:::

::: proof
Let $W^\perp$ be the orthogonal complement for an invariant scalar product. If $w' \in W^\perp$ and $w \in W$, then $\langle \rho(g)w', w \rangle = \langle w', \rho(g^{-1})w \rangle = 0$. So $W^\perp$ is invariant. The second claim follows by induction on $\dim V$.
:::

For the group $\mathbb{R}$, which is not compact, this is false. In the representation $t \mapsto \begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$ the line $\mathbb{R}\mathbf{e}_1$ is invariant, and it has no invariant complement.

::: proposition prop:lhaa-orthogonal (Compact groups of matrices) {lean="none: the proof needs the invariant scalar product, which this library has not stated yet"}
Let $K$ be a compact subgroup of $GL(n, \mathbb{R})$. Then there is an $A \in GL(n, \mathbb{R})$ with $AKA^{-1} \subseteq O(n)$. A compact subgroup of $GL(n, \mathbb{C})$ is conjugate to a subgroup of $U(n)$.
:::

::: proof
$K$ is closed, so it is a Lie group. An invariant scalar product on $\mathbb{R}^n$ has the form $\langle v, w \rangle = v^{\mathsf{T}}Sw$ with $S$ symmetric and positive definite. Write $S = A^{\mathsf{T}}A$ with $A$ invertible. Then $|Av|^2 = \langle v, v \rangle$, so for $k \in K$ we have $|AkA^{-1}v|^2 = \langle kA^{-1}v, kA^{-1}v \rangle = \langle A^{-1}v, A^{-1}v \rangle = |v|^2$. So $AkA^{-1}$ is orthogonal. The complex case is the same with $A^*$.
:::

@fig:lhaa-average shows the average for a group of three rotations. We draw a scalar product by its unit ellipse $\langle v, v \rangle = 1$.

::: figure fig:lhaa-average {fig=g12-lhaa-average width=0.62}
The unit ellipse of the scalar product $\frac14x_1y_1 + x_2y_2$ and its images under the rotations by $120^\circ$ and $240^\circ$. The mean of the three scalar products is $\frac58(x_1y_1 + x_2y_2)$. Its unit curve is the circle of radius $\sqrt{8/5} \approx 1.265$.
:::

We can average vectors too. For $v \in V$ let $Pv = \int_G \rho(x)v \, dx$. Then $\rho(g)Pv = Pv$ by the left invariance, and $Pv = v$ if all $\rho(g)$ fix $v$. So $P$ is a projection of $V$ onto the subspace $V^G$ of the vectors that $G$ fixes. The trace of a projection is the dimension of its image, so
$$ \int_G \operatorname{tr}\rho(x) \, dx = \dim V^G . $$ {#eq:lhaa-trace}

::: example ex:lhaa-trace (The mean of the squared trace)
Let $SO(3)$ act on the real $3 \times 3$ matrices by $\rho(g)B = gBg^{-1}$. In the basis of the matrix units the trace of $\rho(g)$ is $\sum_{i,j} g_{ii}(g^{-1})_{jj} = (\operatorname{tr} g)^2$, because $\operatorname{tr} g^{-1} = \operatorname{tr} g$. A matrix $B$ is fixed exactly if it commutes with all rotations. Then it commutes with the turns by $180^\circ$ about the axes, so it is diagonal, and with the turns by $90^\circ$, so it is $cI$. Hence the mean of $(\operatorname{tr} g)^2$ is $1$.
:::

## The Lie algebra of a compact group

The adjoint representation of a compact group has an invariant scalar product.

::: definition def:lhaa-compact-algebra (Compact Lie algebra)
A real Lie algebra $\mathfrak{g}$ of finite dimension is a **compact Lie algebra** if it has a scalar product with
$$ \langle [X, Y], Z \rangle = -\langle Y, [X, Z] \rangle \qquad \text{for all } X, Y, Z \in \mathfrak{g} . $$ {#eq:lhaa-invariant}
:::

::: lean def:lhaa-compact-algebra
:::

Such a scalar product is called invariant, as in @def:kill-invariant. The condition says that each $\operatorname{ad} X$ is skew-symmetric.

::: theorem thm:lhaa-compact-algebra (Compact Lie algebras) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Let $\mathfrak{g}$ be a real Lie algebra of finite dimension. The following are equivalent:

1. $\mathfrak{g}$ is a compact Lie algebra.
2. $\mathfrak{g} = \mathfrak{z}(\mathfrak{g}) \oplus \mathfrak{s}$ with the center $\mathfrak{z}(\mathfrak{g})$ and an [[lie-ideal|ideal]] $\mathfrak{s}$ whose Killing form is negative definite.
3. $\mathfrak{g}$ is the Lie algebra of a compact Lie group.

In this case $\mathfrak{s} = [\mathfrak{g}, \mathfrak{g}]$.
:::

::: proof
*From 3 to 1.* Take a scalar product that is invariant under $\operatorname{Ad}(G)$. Differentiate $\langle \operatorname{Ad}(\exp tX)Y, \operatorname{Ad}(\exp tX)Z \rangle = \langle Y, Z \rangle$ at $t = 0$. By @eq:gliea-ad this is @eq:lhaa-invariant.

*From 1 to 2.* Let $\mathfrak{s}$ be the orthogonal complement of $\mathfrak{z}(\mathfrak{g})$. It is an ideal: for $Y \in \mathfrak{s}$ and $Z$ in the center $\langle [X, Y], Z \rangle = -\langle Y, [X, Z] \rangle = 0$. Let $X \in \mathfrak{g}$, and let $e_1, \dots, e_n$ be an orthonormal basis of $\mathfrak{g}$. As $\operatorname{ad} X$ is skew-symmetric,
$$ \kappa(X, X) = \operatorname{tr}(\operatorname{ad} X)^2 = -\sum_i |[X, e_i]|^2 \le 0 , $$ {#eq:lhaa-killing-negative}
and this is $0$ only if $X$ is in the center. So $\kappa$ is negative definite on $\mathfrak{s}$. For $X \in \mathfrak{s}$ the map $\operatorname{ad} X$ is $0$ on the center and preserves $\mathfrak{s}$. So $\kappa$ on $\mathfrak{s}$ is the Killing form of $\mathfrak{s}$.

*From 2 to 3.* Let $k = \dim\mathfrak{z}(\mathfrak{g})$. The torus $T^k$ is compact with the Lie algebra $\mathbb{R}^k$. Let $\kappa$ be the Killing form of $\mathfrak{s}$, and let $K = \operatorname{Aut}(\mathfrak{s})$ be the group of the automorphisms of the Lie algebra $\mathfrak{s}$. It is a closed subgroup of $GL(\mathfrak{s})$. By @prop:kill-iso it lies in the orthogonal group of the scalar product $-\kappa$, so it is compact. By @eq:gsub-algebra its Lie algebra consists of the linear maps $D$ of $\mathfrak{s}$ with $e^{tD} \in K$ for all $t$. The derivative of $e^{tD}[Y, Z] = [e^{tD}Y, e^{tD}Z]$ at $t = 0$ shows that such a $D$ is a [[lie-derivation|derivation]]. If $\mathfrak{s} \ne 0$, then it is semisimple by @thm:kill-cartan-semisimple. So $D = \operatorname{ad} X$ with $X \in \mathfrak{s}$ by @thm:kill-derivations-inner. Conversely, if $D$ is a derivation, then $e^{-tD}[e^{tD}Y, e^{tD}Z]$ has the derivative $0$, so it is $[Y, Z]$ and $e^{tD} \in K$. The center of $\mathfrak{s}$ is $0$, so the Lie algebra of $K$ is $\operatorname{ad}\mathfrak{s} \cong \mathfrak{s}$. Hence $T^k \times K$ is a compact group with the Lie algebra $\mathfrak{g}$.

*The last claim.* $[\mathfrak{g}, \mathfrak{g}] = [\mathfrak{s}, \mathfrak{s}]$, and this is $\mathfrak{s}$, because $\mathfrak{s}$ is a sum of simple ideals $L_i = [L_i, L_i]$ (@thm:kill-simple-ideals).
:::

So $\mathfrak{u}(n)$ is compact, with the center $i\mathbb{R}I$ and $\mathfrak{s} = \mathfrak{su}(n)$. The algebra $\mathfrak{sl}(2, \mathbb{R})$ is not compact, because its Killing form has both signs.

::: pitfall pit:lhaa-compact-algebra
A Lie group with a compact Lie algebra need not be compact. The group $\mathbb{R}$ has the same algebra as the circle.
:::

::: check chk:lhaa-averaging
1. Where does the proof of @thm:lhaa-averaging use that $G$ is compact? Name two places.
2. Find the mean of $gBg^{-1}$ over $g \in SO(3)$ for a real $3 \times 3$ matrix $B$.
3. Is the Lie algebra of the group of the maps $ax + b$ compact?
:::
