---
title: Coordinates
---

The exponential map gives charts of $G$ that fit the product. In a basis $E_1, \dots, E_n$ of $\mathfrak{g}$, the numbers $(x_1, \dots, x_n)$ are the **coordinates of the first kind** of $\exp(x_1 E_1 + \dots + x_n E_n)$, and the **coordinates of the second kind** of $\exp(x_1 E_1) \exp(x_2 E_2) \cdots \exp(x_n E_n)$. In general both are coordinates only near $e$.

::: proposition prop:gexp-coordinates (Coordinates of the first and second kind) {lean="none: Mathlib has no exponential map of a Lie group"}
Let $\mathfrak{g} = V_1 \oplus \dots \oplus V_k$ as a vector space. Then the map $\Psi(X_1 + \dots + X_k) = \exp X_1 \exp X_2 \cdots \exp X_k$ with $X_i \in V_i$ is a diffeomorphism from a neighborhood of $0$ onto a neighborhood of $e$. The case $k = 1$ gives coordinates of the first kind, and $k = n$ those of the second kind.
:::

::: proof
The map $\Psi$ is smooth. The velocity of $\exp(tX_1) \cdots \exp(tX_k)$ at $t = 0$ is $X_1 + \dots + X_k$. So $d\Psi_0$ is the identity, and the inverse function theorem applies (@thm:tgt-inverse-function).
:::

::: example ex:gexp-euler (Turns about the three axes)
In $SO(3)$ take $\Psi(x, y, z) = \exp(x\hat{\mathbf{e}}_1) \exp(y\hat{\mathbf{e}}_2) \exp(z\hat{\mathbf{e}}_3)$. By @lem:gexp-left-velocity the left velocities of the three coordinate curves are $R_z^{-1} R_y^{-1} \mathbf{e}_1$, $R_z^{-1} \mathbf{e}_2$ and $\mathbf{e}_3$, where $R_y$ and $R_z$ are the second and the third turn. Their determinant is $\det(R_y^{-1} \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3) = \cos y$. So the coordinates of the second kind fail at $y = \pm 90^\circ$, where the first and the third axis become parallel.
:::

In the Heisenberg algebra with $[X, Y] = Z$ and $Z$ central, the formula $X * Y = X + Y + \frac{1}{2} [X, Y]$ gives the change between the two kinds:
$$ \exp(xX) \exp(yY) \exp(zZ) = \exp\big( xX + yY + (z + \tfrac{1}{2} xy) Z \big) . $$ {#eq:gexp-heisenberg-kinds}

## Each Lie group is analytic

A map between open sets of $\mathbb{R}^m$ and $\mathbb{R}^n$ is real [[analytic-function|analytic]] if near each point its components are convergent power series in the coordinates. Sums, products and composites of analytic maps are analytic, and so is the local inverse in the inverse function theorem. The map $(X, Y) \mapsto X * Y$ is analytic near $(0, 0)$. To see it, take the norm $|\sum x_i E_i| = K \sum |x_i|$ with $K$ so large that $C = 1$ works for the brackets with all structure constants replaced by their absolute values. Then the proof of @thm:gexp-dynkin also bounds the sum of the absolute values of all monomials in the coordinates of $X$ and $Y$.

::: proposition prop:gexp-analytic (The analytic structure) {lean="none: the proof needs the Baker, Campbell and Hausdorff formula, which Mathlib does not have"}
There is a ball $B$ around $0$ in $\mathfrak{g}$ such that the charts $g \exp X \mapsto X$ on the sets $g \exp B$, with $g \in G$, have analytic transition maps. In these charts the product and the inverse of $G$ are analytic, and so is each homomorphism of Lie groups.
:::

::: proof
Let $B'$ be a ball on which $\exp$ is a diffeomorphism onto an open set. Choose $B$ so small that $(X * Y) * Z$ is defined, analytic and in $B'$ for $X, Y, Z \in B$.

*Transition maps.* Let $g \exp X = h \exp Y$ with $X, Y \in B$, and let $g \exp X_0 = h \exp Y_0$ be a fixed point of the same kind. Then $h^{-1} g = \exp Y_0 \exp(-X_0)$. So $\exp Y = \exp Y_0 \exp(-X_0) \exp X$. As $\exp$ is injective on $B'$, $Y = \big( Y_0 * (-X_0) \big) * X$, which is analytic in $X$.

*Operations.* Near a point $(g_0, h_0)$ of $G \times G$ we have
$$ (g_0 \exp X)(h_0 \exp Y) = g_0 h_0 \exp\big( (\operatorname{Ad}(h_0^{-1}) X) * Y \big) , \qquad (g_0 \exp X)^{-1} = g_0^{-1} \exp\big( {-\operatorname{Ad}(g_0) X} \big) . $$
The first is analytic in $(X, Y)$ near $(0, 0)$, and the second is linear. For a homomorphism $F$, $F(g_0 \exp X) = F(g_0) \exp(dF_e X)$ is linear in the charts.
:::

So each Lie group is a real analytic manifold with analytic operations, although the definition asks only for smooth ones.

::: check chk:gexp-coordinates
1. Use @eq:gexp-heisenberg-kinds to write $\exp(X + Y)$ in coordinates of the second kind.
2. Which coordinates of $SO(3)$ in @ex:gexp-euler belong to a turn by $90^\circ$ about the $y$ axis? Why are they not coordinates there?
:::
