---
title: The differential
---

## A linear map for a morphism

Let $\varphi : X \to Y$ be a morphism of quasi-projective varieties with $\varphi(p) = q$. The pullback $\varphi^* : \mathcal{O}_{Y,q} \to \mathcal{O}_{X,p}$ takes functions that vanish at $q$ to functions that vanish at $p$. So it takes $\mathfrak{m}_q$ into $\mathfrak{m}_p$ and $\mathfrak{m}_q^2$ into $\mathfrak{m}_p^2$, and it gives a linear map $\mathfrak{m}_q/\mathfrak{m}_q^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2$.

::: definition def:tspc-differential (Differential) {lean="none: this library has only the matrix of partial derivatives as a linear map, not the map between the tangent spaces of the varieties"}
The **differential of a morphism** $\varphi : X \to Y$ at $p$ is the linear map $d_p\varphi : T_pX \to T_{\varphi(p)}Y$ that is dual to the map $\mathfrak{m}_{\varphi(p)}/\mathfrak{m}_{\varphi(p)}^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2$ of $\varphi^*$. For derivations it is $D \mapsto D \circ \varphi^*$.
:::

In coordinates we get the usual matrix. Let $X \subseteq \mathbb{A}^m$ and $Y \subseteq \mathbb{A}^n$ be affine, and let $\varphi = (\varphi_1, \dots, \varphi_n)$ with polynomials $\varphi_j$. The derivation $D_v$ takes the pullback $\varphi_j$ of the coordinate $y_j$ to $d_p\varphi_j(v)$. So
$$ d_p\varphi(v) = \big( d_p\varphi_1(v), \dots, d_p\varphi_n(v) \big) = \left( \frac{\partial \varphi_j}{\partial x_i}(p) \right) v . $$ {#eq:tspc-jacobian}
The definition shows that this vector lies in $T_{\varphi(p)}Y$, and that another choice of the polynomials $\varphi_j$ gives the same map on $T_pX$. For $Y = \mathbb{A}^1$ and a polynomial $f$ we get $d_pf$ from @eq:tspc-linear-part again.

::: proposition prop:tspc-chain (Chain rule) {lean="none: the Lean files define the differential of a list of polynomials, but Mathlib has no differential of a morphism of varieties on tangent spaces, which the chain rule needs"}
Let $\varphi : X \to Y$ and $\psi : Y \to Z$ be morphisms and $p \in X$. Then
$$ d_p(\psi \circ \varphi) = d_{\varphi(p)}\psi \circ d_p\varphi . $$
The differential of the identity of $X$ is the identity of $T_pX$. If $\varphi$ is an isomorphism, then $d_p\varphi$ is an isomorphism. The differential of a constant map is $0$.
:::

The proof is short, and it is @exr:tspc-chain. For the inclusion of a closed subset the differential is the inclusion $T_pY \subseteq T_pX$ of the last section.

::: proposition prop:tspc-product (Tangent space of a product) {lean="none: Mathlib has no product of affine varieties with its ideal, so the tangent space of a product has no statement there"}
Let $p \in X$ and $q \in Y$. The differentials of the two projections give an isomorphism
$$ T_{(p,q)}(X \times Y) \cong T_pX \times T_qY . $$
:::

For $X \subseteq \mathbb{A}^m$ and $Y \subseteq \mathbb{A}^n$ this isomorphism is an equality of subspaces of $k^{m + n}$. The proof is @exr:tspc-product.

## Fibres

Let $F = \varphi^{-1}(q)$ be the fibre through $p$. On $F$ the map is constant. What does its differential do to $T_pF$?

::: proposition prop:tspc-fibre (Tangent space of a fibre) {lean="none: Mathlib has no differential of a morphism of varieties and no ideal of a fibre, so this inclusion has no statement there"}
Let $\varphi : X \to Y$ be a morphism, $p \in X$ and $F = \varphi^{-1}(\varphi(p))$. Then $T_pF \subseteq \ker d_p\varphi$.
:::

::: proof
Let $i : F \to X$ be the inclusion. The map $\varphi \circ i$ is constant. So by @prop:tspc-chain its differential $d_p\varphi \circ d_pi$ is $0$, and the image of the inclusion $d_pi$ is $T_pF$.
:::

The two spaces need not be equal. The fibre is a variety, so all functions that vanish on it belong to its ideal, not only the pullbacks of functions on $Y$.

::: example ex:tspc-fibre (Fibres and kernels)
- Let $\varphi : \mathbb{A}^1 \to \mathbb{A}^1$, $t \mapsto t^2$. The fibre over $0$ is the point $0$, so $T_0F = 0$. The matrix of $d_0\varphi$ is $(2t)$ at $t = 0$, which is $0$. So the kernel is $k$.
- Let $\operatorname{char} k = p > 0$. The Frobenius map $\mathbb{A}^1 \to \mathbb{A}^1$, $t \mapsto t^p$, is a bijection. All its fibres are points. But $d(t^p) = pt^{p - 1} = 0$, so its differential is $0$ at every point. This is another proof that it is not an isomorphism (compare @ex:avar-frobenius).
- Let $\varphi : \mathbb{A}^2 \to \mathbb{A}^1$, $(x, y) \mapsto xy$. The fibre over $0$ is the union of the two axes. At the origin its tangent space is $k^2$, and $d_0\varphi = 0$. Here the two spaces are equal.
:::

In characteristic $0$ the first case is special: over a general point $q$ the fibre and the kernel agree (@thm:tspc-generic-smooth).

The differential also tells how a curve is parametrized. Let $\operatorname{char} k \ne 2$. The map $t \mapsto (t^2 - 1, t^3 - t)$ goes onto the node $y^2 = x^2 + x^3$, and both $t = 1$ and $t = -1$ go to the origin. Its differential at $t$ is the column $(2t, 3t^2 - 1)$. At $t = 1$ this is $(2, 2)$, and at $t = -1$ it is $(-2, 2)$. These are the directions of the two crossing arcs in @ex:tspc-orders, and together they span $T_0X = k^2$.

::: check chk:tspc-differential
1. Find the differential of $\mathbb{A}^2 \to \mathbb{A}^2$, $(x, y) \mapsto (x, xy)$, at every point. Compare its kernel with the tangent space of the fibre.
2. Let $\varphi : X \to Y$ be a morphism and $p \in X$ such that $d_p\varphi$ is not injective. Can $\varphi$ be an isomorphism onto a closed subset of $Y$?
3. The map $\mathrm{SL}_n(k) \to \mathrm{SL}_n(k)$, $A \mapsto A^2$, has a differential at the identity matrix $E$. Find it.
:::
