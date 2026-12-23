---
title: The adjoint representation
---

A9 has the map $\operatorname{ad} X = [X, \cdot\,]$ of a Lie algebra (@prop:lalg-adjoint). New here is the map of the group to which it belongs. It turns a question about products in $G$ into linear algebra on $\mathfrak{g}$.

For $g \in G$ let $C_g(h) = ghg^{-1}$. This is an automorphism of $G$, and it fixes $e$.

::: definition def:gliea-adjoint (Adjoint representation of a Lie group) {lean="none: Mathlib has the Lie algebra of a Lie group, but not the adjoint representation"}
The **adjoint representation of a Lie group** $G$ is the map $\operatorname{Ad} \colon G \to GL(\mathfrak{g})$ with $\operatorname{Ad}(g) = d(C_g)_e$.
:::

For a group of matrices, $C_g$ is the restriction of a linear map, so $\operatorname{Ad}(g)X = gXg^{-1}$.

::: example ex:gliea-ad-so3 (Rotations)
Let $R \in SO(3)$ and $\mathbf{w} \in \mathbb{R}^3$. For each $\mathbf{v}$, $R\hat{\mathbf{w}}R^{-1}\mathbf{v} = R(\mathbf{w} \times R^{-1}\mathbf{v}) = (R\mathbf{w}) \times \mathbf{v}$, because $R$ preserves the cross product. So $\operatorname{Ad}(R)\hat{\mathbf{w}} = (R\mathbf{w})^\wedge$. On $\mathfrak{so}(3) = \mathbb{R}^3$, $\operatorname{Ad}(R)$ is $R$ itself. If $\hat{\mathbf{w}}$ generates the turns about an axis, then $\operatorname{Ad}(R)\hat{\mathbf{w}}$ generates the turns about the turned axis (@fig:gliea-adjoint).
:::

::: figure fig:gliea-adjoint {fig=g12-gliea-adjoint width=1.0}
The adjoint representation of $SO(3)$. (a) The vector $\mathbf{w}$ and a circle on which the turns about $\mathbf{w}$ move points. (b) The same after the rotation $R$ by $70^\circ$ about the vertical axis. The vector is $R\mathbf{w}$, and the turns about it are $R \, e^{t\hat{\mathbf{w}}} R^{-1}$.
:::

::: theorem thm:gliea-ad (The derivative of Ad is ad) {lean="none: Mathlib has no adjoint representation of a Lie group"}
Let $G$ be a Lie group.

1. $\operatorname{Ad} \colon G \to GL(\mathfrak{g})$ is a homomorphism of Lie groups, and each $\operatorname{Ad}(g)$ is an automorphism of the Lie algebra $\mathfrak{g}$.
2. The differential of $\operatorname{Ad}$ at $e$ is $\operatorname{ad}$. This means that for $X, Y \in \mathfrak{g}$
$$ \frac{d}{dt}\Big|_{t=0} \operatorname{Ad}(\exp tX) \, Y = [X, Y] . $$ {#eq:gliea-ad}
3. For $g \in G$ and $X \in \mathfrak{g}$,
$$ \operatorname{Ad}(\exp X) = e^{\operatorname{ad} X} , \qquad g \, (\exp X) \, g^{-1} = \exp(\operatorname{Ad}(g)X) . $$ {#eq:gliea-ad-exp}
:::

::: proof
1. Since $C_{gh} = C_gC_h$, the chain rule gives $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$. The map $c(g, h) = ghg^{-1}$ is smooth on $G \times G$. By @prop:tgt-global-differential its global differential is smooth. At the vector $(0, X)$ over $(g, e)$ it has the value $\operatorname{Ad}(g)X$. So $\operatorname{Ad}(g)X$ depends smoothly on $g$. By @thm:lgp-homomorphism, applied to $C_g$, $\operatorname{Ad}(g)$ respects brackets.
2. By @thm:lgp-exponential the flow of $X^L$ is $\theta_t(g) = g\exp(tX)$. So $\theta_{-t}$ is the right translation by $\exp(-tX)$. The field $Y^L$ has at $\exp(tX)$ the value $d(L_{\exp tX})_eY$. The composite of the two translations is $h \mapsto \exp(tX) \, h \exp(-tX)$. Therefore
$$ d(\theta_{-t})\big( Y^L_{\exp tX} \big) = d(C_{\exp tX})_eY = \operatorname{Ad}(\exp tX)Y . $$
By @prop:vff-lie-derivative at $p = e$, the derivative of the left side at $t = 0$ is $[X^L, Y^L](e) = [X, Y]$.
3. Apply part 1 of @thm:lgp-homomorphism to the homomorphisms $\operatorname{Ad}$ and $C_g$. The exponential map of $GL(\mathfrak{g})$ is the series of matrices.
:::

For matrices, part 2 is the derivative of $e^{tX}Ye^{-tX}$, which is $XY - YX$. Let $\mathfrak{z}(\mathfrak{g}) = \{ X : [X, Y] = 0 \text{ for all } Y \}$ be the center of $\mathfrak{g}$.

::: corollary cor:gliea-center (Center and Lie algebra) {lean="none: the proof needs the adjoint representation of a Lie group, which Mathlib does not have"}
Let $G$ be a connected Lie group.

1. $\ker \operatorname{Ad} = Z(G)$. So $Z(G)$ is a closed embedded submanifold and a Lie group, with the Lie algebra $\mathfrak{z}(\mathfrak{g})$.
2. $G$ is abelian exactly if $\mathfrak{g}$ is abelian.
:::

::: proof
If $g \in Z(G)$, then $C_g$ is the identity, and $\operatorname{Ad}(g) = I$. Conversely, let $\operatorname{Ad}(g) = I$. Then $C_g$ and the identity of $G$ are homomorphisms with the same differential at $e$. Since $G$ is connected, they are equal by @thm:lgp-homomorphism, and $g \in Z(G)$. The rest of part 1 is @prop:gliea-constant-rank for $\operatorname{Ad}$, since the kernel of $\operatorname{ad}$ is $\mathfrak{z}(\mathfrak{g})$.

If $G$ is abelian, then $\mathfrak{z}(\mathfrak{g}) = \mathfrak{g}$ by part 1. If $\mathfrak{g}$ is abelian, then $Z(G)$ has the dimension of $G$, so it is an open subgroup. By part 2 of @prop:gliea-components it is $G$.
:::

::: pitfall pit:gliea-ad-not-connected
Without connectedness both parts fail. Each finite group has the Lie algebra $0$, which is abelian, and $\ker \operatorname{Ad}$ is then the whole group. In $O(2)$ the kernel of $\operatorname{Ad}$ is $SO(2)$, and the center is $\{I, -I\}$ (@exr:gliea-ker-ad).
:::

::: example ex:gliea-ad-affine (The maps $ax + b$)
Write $(x, y)$ for $xv_1 + yv_2$, the matrix with the first row $(x, y)$ and the second row $0$. Then
$$ \begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix} \begin{pmatrix} x & y \\ 0 & 0 \end{pmatrix} \begin{pmatrix} a^{-1} & -a^{-1}b \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} x & ay - bx \\ 0 & 0 \end{pmatrix} . $$
So $\operatorname{Ad}(a, b)(x, y) = (x, ay - bx)$. The kernel of $\operatorname{Ad}$ is $\{e\}$, and so is the center. The eigenvalues of $\operatorname{Ad}(a, b)$ are $1$ and $a$. So $\operatorname{Ad}$ has determinants different from $1$, and Chapter 5 shows what this means for areas in the group.
:::

::: check chk:gliea-adjoint
1. Derive $\operatorname{ad}(x, y)(x', y') = (0, xy' - yx')$ from @ex:gliea-ad-affine.
2. Let $X \in \mathfrak{g}$ and $g = \exp X$. Show that $\operatorname{Ad}(g)X = X$.
3. The group $SU(2)$ acts on $\mathfrak{su}(2)$ by $\operatorname{Ad}$. What is the kernel?
:::
