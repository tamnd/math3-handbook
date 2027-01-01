---
title: The Lie algebra
---

For a Lie group the tangent space at the identity, with the bracket of invariant vector fields, is the Lie algebra. For a group scheme a tangent vector at $e$ is a point over the dual numbers $k[\varepsilon]$, $\varepsilon^2 = 0$, that lies over $e$. We write $\pi \colon k[\varepsilon] \to k$ for the map with $\pi(\varepsilon) = 0$, and $I = I_G$.

## Points over the dual numbers

::: definition def:agsc-lie-algebra (Lie algebra of a group scheme) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Let $G$ be an affine group scheme. The **Lie algebra of the group scheme** $G$ is the kernel
$$ \operatorname{Lie}(G) = \ker\big(G(\pi) \colon G(k[\varepsilon]) \to G(k)\big) . $$
:::

A point $g \in G(k[\varepsilon])$ is a homomorphism $A \to k[\varepsilon]$, and we write it as $g(f) = a(f) + \varepsilon D(f)$. Then $\pi \circ g = a$, so $g$ lies in $\operatorname{Lie}(G)$ exactly when $a(f) = f(e)$ for all $f$. Let $k_e$ be the $A$-module $k$ with $f \cdot c = f(e)c$. A *derivation* $D \colon A \to k_e$ is a $k$-linear map with $D(ff') = f(e)D(f') + D(f)f'(e)$. A $k$-linear *derivation* $X \colon A \to A$ satisfies $X(ff') = fX(f') + X(f)f'$. A derivation $X$ of $A$ is *left invariant* if $\Delta \circ X = (\mathrm{id} \otimes X) \circ \Delta$. For $c \in k$ let $u_c$ be the homomorphism of $k[\varepsilon]$ with $u_c(\varepsilon) = c\varepsilon$.

::: theorem thm:agsc-lie-algebra (The Lie algebra of a group scheme) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Let $G$ be an affine group scheme with $A = \mathcal{O}(G)$.

1. With the product of $G(k[\varepsilon])$ as addition and $c \cdot g = G(u_c)(g)$, the set $\operatorname{Lie}(G)$ is a $k$-vector space. The maps
$$ D \mapsto e + \varepsilon D , \qquad D \mapsto D|_I , \qquad D \mapsto X_D = (\mathrm{id} \otimes D) \circ \Delta $$
are linear isomorphisms from $\operatorname{Der}_k(A, k_e)$ onto $\operatorname{Lie}(G)$, onto $(I/I^2)^*$, and onto the space of left invariant derivations of $A$. Their inverses are $e + \varepsilon D \mapsto D$, $\lambda \mapsto \big(f \mapsto \lambda(f - f(e))\big)$ and $X \mapsto e \circ X$.
2. The commutator of two left invariant derivations is a left invariant derivation. So $\operatorname{Der}_k(A, k_e)$ is a Lie algebra with the bracket
$$ [D, D'] = e \circ [X_D, X_{D'}] = (D \otimes D' - D' \otimes D) \circ \Delta . $$ {#eq:agsc-bracket}
3. The map $X \mapsto 1 + \varepsilon X$ is an isomorphism of Lie algebras from $\mathfrak{gl}_n$, with $[X, Y] = XY - YX$, onto $\operatorname{Lie}(\mathrm{GL}_n)$.
4. A homomorphism $\varphi \colon G \to H$ gives a homomorphism of Lie algebras $d\varphi \colon \operatorname{Lie}(G) \to \operatorname{Lie}(H)$, $D \mapsto D \circ \varphi^*$. If $H \subseteq G$ is a closed subgroup scheme with the ideal $J$, then $\operatorname{Lie}(H)$ is the Lie subalgebra of the $D$ with $D(J) = 0$.
:::

*Plan of the proof.* Points over $e$ are derivations into $k_e$, and the product adds them. The map $\Delta$ moves them to left invariant derivations, whose commutator gives the bracket.

::: proof
*Part 1.* Let $g(f) = f(e) + \varepsilon D(f)$. Then $g(ff') = f(e)f'(e) + \varepsilon\big(f(e)D(f') + D(f)f'(e)\big)$, so $g$ is multiplicative exactly when $D$ is a derivation into $k_e$, and $D \mapsto e + \varepsilon D$ is a bijection onto $\operatorname{Lie}(G)$. Let $\Delta(f) = \sum f_1 \otimes f_2$. By @eq:tnag-group-law the product of $e + \varepsilon D$ and $e + \varepsilon D'$ sends $f$ to
$$ \sum \big(f_1(e) + \varepsilon D(f_1)\big)\big(f_2(e) + \varepsilon D'(f_2)\big) = f(e) + \varepsilon\big(D(f) + D'(f)\big) , $$
since $\sum f_1 f_2(e) = f = \sum f_1(e)f_2$ by the counit laws. Since $\pi \circ u_c = \pi$, the map $G(u_c)$ preserves $\operatorname{Lie}(G)$, and $u_c \circ (e + \varepsilon D) = e + \varepsilon cD$. So the first map is a linear isomorphism.

A derivation $D$ kills $1$, since $D(1) = 2D(1)$, and it kills $I^2$, since $D(ff') = 0$ for $f, f' \in I$. As $A = k1 \oplus I$, the map $D \mapsto D|_I$ into $(I/I^2)^*$ is injective. For $\lambda \in (I/I^2)^*$ put $D_\lambda(f) = \lambda(f - f(e))$. In
$$ ff' - f(e)f'(e) = (f - f(e))(f' - f'(e)) + f(e)(f' - f'(e)) + f'(e)(f - f(e)) $$
the first term lies in $I^2$, so $D_\lambda$ is a derivation with $D_\lambda|_I = \lambda$.

Let $D$ be a derivation into $k_e$. Since $\Delta$ is multiplicative, $X_D(ff') = \sum f_1 f'_1 \big(f_2(e)D(f'_2) + D(f_2)f'_2(e)\big) = fX_D(f') + X_D(f)f'$. Coassociativity gives
$$ \Delta X_D = (\mathrm{id} \otimes \mathrm{id} \otimes D)(\Delta \otimes \mathrm{id})\Delta = (\mathrm{id} \otimes \mathrm{id} \otimes D)(\mathrm{id} \otimes \Delta)\Delta = (\mathrm{id} \otimes X_D)\Delta . $$
So $X_D$ is a left invariant derivation, and $e \circ X_D = (e \otimes D) \circ \Delta = D$. Conversely, for a left invariant derivation $X$ the map $D = e \circ X$ is a derivation into $k_e$, and $X_D = (\mathrm{id} \otimes e)(\mathrm{id} \otimes X)\Delta = (\mathrm{id} \otimes e)\Delta X = X$.

*Part 2.* The commutator $[X, Y] = XY - YX$ of two derivations is a derivation, since in $XY(ff') - YX(ff')$ the terms $X(f)Y(f')$ and $Y(f)X(f')$ cancel. If $X$ and $Y$ are left invariant, then $\Delta XY = (\mathrm{id} \otimes X)\Delta Y = (\mathrm{id} \otimes XY)\Delta$, and the same holds for $YX$, so $[X, Y]$ is left invariant. It is bilinear, alternating and satisfies the Jacobi identity, as for all linear maps, and part 1 transports this bracket to the derivations into $k_e$. Here $e \circ X_D \circ X_{D'} = D \circ (\mathrm{id} \otimes D') \circ \Delta = (D \otimes D') \circ \Delta$, which gives @eq:agsc-bracket.

*Part 3.* Let $A = k[x_{ij}, t]/(t\det(x) - 1)$. Over $k[\varepsilon]$ the matrix $1 + \varepsilon X$ has the inverse $1 - \varepsilon X$, so $X \mapsto 1 + \varepsilon X$ is a bijection onto $\operatorname{Lie}(\mathrm{GL}_n)$, and the derivation $D_X$ of $1 + \varepsilon X$ has $D_X(x_{ij}) = X_{ij}$. The map is linear, since $(1 + \varepsilon X)(1 + \varepsilon Y) = 1 + \varepsilon(X + Y)$ and $u_c(1 + \varepsilon X) = 1 + \varepsilon cX$. A derivation into $k_e$ is fixed by its values on the $x_{ij}$, since $D(t\det(x)) = 0$ gives $D(t) = -D(\det(x))$. By @eq:agsc-bracket and $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$,
$$ [D_X, D_Y](x_{ij}) = \sum_l \big(X_{il}Y_{lj} - Y_{il}X_{lj}\big) = (XY - YX)_{ij} , $$
so $[D_X, D_Y] = D_{XY - YX}$.

*Part 4.* The map $\varphi(k[\varepsilon])$ sends $e + \varepsilon D$ to $(e + \varepsilon D) \circ \varphi^* = e + \varepsilon D\varphi^*$, since $\varphi^*$ respects the counits. So $d\varphi(D) = D \circ \varphi^*$ is linear, and since $\Delta_A \circ \varphi^* = (\varphi^* \otimes \varphi^*) \circ \Delta_B$, @eq:agsc-bracket gives $[D, D'] \circ \varphi^* = [D\varphi^*, D'\varphi^*]$. For a closed subgroup scheme, $\mathcal{O}(H) = A/J$ by @lem:agsc-closed-subgroup, and a derivation of $A/J$ into $k_e$ is a derivation of $A$ that kills $J$. So $d\varphi$ of the inclusion is injective with the image of the $D$ with $D(J) = 0$.
:::

## Examples

::: example ex:agsc-lie-examples (Lie algebras of the classical groups)
1. For $\mathbb{G}_a$ the points are $c\varepsilon$, and for $\mathbb{G}_m$ they are $1 + c\varepsilon$. Both Lie algebras are $k$.
2. For $\mu_n$ the point $1 + c\varepsilon$ lies in $\mu_n$ exactly when $(1 + c\varepsilon)^n = 1 + nc\varepsilon = 1$. So $\operatorname{Lie}(\mu_n) = k$ if $n = 0$ in $k$, that is, if $\operatorname{char} k = p > 0$ and $p \mid n$, and $\operatorname{Lie}(\mu_n) = 0$ otherwise. In particular $\operatorname{Lie}(\mu_p) = k$ in characteristic $p$, while $\mu_p(k) = \{1\}$.
3. For $\alpha_p$ the point $c\varepsilon$ satisfies $(c\varepsilon)^p = 0$ for all $c$, so $\operatorname{Lie}(\alpha_p) = k$.
4. Since $\det(1 + \varepsilon X) = 1 + \varepsilon \operatorname{tr} X$, the Lie algebra of $\mathrm{SL}_n$ is $\mathfrak{sl}_n = \{ X : \operatorname{tr} X = 0 \}$ with the bracket $XY - YX$, by parts 3 and 4.
5. Since $(1 + \varepsilon X)^{\mathsf T}J_n(1 + \varepsilon X) = J_n + \varepsilon(X^{\mathsf T}J_n + J_nX)$, the Lie algebra of $\mathrm{Sp}_{2n}$ is the algebra $\mathfrak{sp}_{2n} = \{ X : X^{\mathsf T}J_n + J_nX = 0 \}$ of A9 (@sec:lalg-classical).
:::

::: example ex:agsc-gm-invariant (The invariant vector field on $\mathbb{G}_m$)
Let $D$ be the derivation of $k[x, x^{-1}]$ into $k_e$ with $D(x) = 1$. Then $X_D(x) = (\mathrm{id} \otimes D)(x \otimes x) = x$. A derivation of $k[x, x^{-1}]$ is fixed by its value on $x$, so $X_D = x\frac{d}{dx}$, the analogue of the invariant field $t\frac{d}{dt}$ on $\mathbb{R}^\times$.
:::

@fig:agsc-tangent shows the fibre of $G(k[\varepsilon]) \to G(k)$ over $e$.

::: figure fig:agsc-tangent {fig=a11-agsc-tangent width=0.85}
The map $G(k[\varepsilon]) \to G(k)$, with a fibre of tangent vectors over each point. The fibre over $e$ is $\operatorname{Lie}(G)$, with the product of $G(k[\varepsilon])$ as addition.
:::

## Computing the dimension

For $A = k[x_1, \dots, x_N]/(f_1, \dots, f_s)$, a derivation into $k_e$ of the polynomial ring is $D(P) = \sum_i \frac{\partial P}{\partial x_i}(e)v_i$ for a vector $v$, and it kills the ideal exactly when it kills each $f_j$, since $D(af_j) = a(e)D(f_j) + f_j(e)D(a) = a(e)D(f_j)$, as $f_j(e) = 0$. So $\operatorname{Lie}(G)$ is the kernel of the Jacobian matrix $\big(\frac{\partial f_j}{\partial x_i}(e)\big)$. The method `LieDim` of `examples/A11/hopf` computes it: $4$ for $\mathrm{GL}_2$, $3$ for $\mathrm{SL}_2$ and $\mathrm{Sp}_2$, $8$ for $\mathrm{SL}_3$ and $10$ for $\mathrm{Sp}_4$, and $1$ for $\mu_n$ exactly when $n = 0$ in $k$.

::: check chk:agsc-lie-algebra
1. Compute the bracket of @eq:agsc-bracket on $\mathcal{O}(\mathbb{G}_a)$ and show that it is $0$.
2. Find the left invariant derivation $X_D$ on $\mathrm{GL}_n$ for the derivation $D_X$ of part 3.
3. Let $\varphi \colon \mathbb{G}_m \to \mathbb{G}_m$ be $x \mapsto x^n$. Find $d\varphi$.
:::
