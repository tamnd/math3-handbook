---
title: Linear algebraic groups
---

Section 1.7 defined an affine algebraic group as an affine variety with a group law given by polynomial maps. We give it the name that the rest of the book uses, and we show that it always lies in some $\mathrm{GL}_n$.

## Definitions

::: definition def:lnag-linear-algebraic-group (Linear algebraic group) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
A **linear algebraic group** over $k$ is an affine variety $G$ with a group law such that the multiplication $m \colon G \times G \to G$ and the inversion $i \colon G \to G$ are morphisms. We call it an algebraic group, or a group.
:::

By @thm:agsc-points a linear algebraic group is the group of points of a smooth algebraic group scheme over $k$, unique up to isomorphism, with $\mathcal{O}(G) = k[G]$. We say this once. From now on we use the variety, and we write "group scheme" only in Sections 2.5 and 2.8.

The product $G \times G$ is the product variety of G7, with $k[G \times G] = k[G] \otimes k[G]$ (@prop:avar-product-ring). The pullback $\Delta = m^*$ is the comultiplication. For $f \in k[G]$ write $\Delta(f) = \sum_l f_l \otimes f'_l$; then $f(xy) = \sum_l f_l(x)f'_l(y)$.

::: definition def:lnag-homomorphism (Homomorphism of algebraic groups) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
A **homomorphism of algebraic groups** $\varphi \colon G \to H$ is a group homomorphism that is a morphism of varieties. It is an isomorphism when it has an inverse that is a homomorphism of algebraic groups.
:::

::: definition def:lnag-rational-module (Rational module) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
A **rational module** of $G$ is a finite-dimensional vector space $V$ with a homomorphism of algebraic groups $\rho \colon G \to \mathrm{GL}(V)$. We also call $\rho$ a rational representation.
:::

Choose a basis $v_1, \dots, v_n$ of $V$ and write $\rho(g) = (c_{ij}(g))$. Then each $c_{ij}$ lies in $k[G]$, and
$$ \rho_V(v_j) = \sum_i v_i \otimes c_{ij} $$ {#eq:lnag-comodule}
defines a linear map $\rho_V \colon V \to V \otimes k[G]$ with $g \cdot v_j = \sum_i c_{ij}(g)v_i$. By @thm:agsc-points, $\rho$ is a homomorphism of group schemes, and by @thm:tnag-comodules the map $\rho_V$ makes $V$ a right [[comodule]] of $k[G]$. Conversely each comodule of finite dimension comes from exactly one rational module.

A closed subgroup $H$ of an algebraic group $G$ is again an algebraic group, since the restrictions of $m$ and $i$ to $H \times H$ and $H$ are morphisms. The groups $\mathrm{GL}_n$, $\mathrm{SL}_n$, the diagonal group $D_n$, the upper triangular group $B_n$ and its subgroup $U_n$ with $1$ on the diagonal are algebraic groups. So are $\mathbb{G}_a = k$ and $\mathbb{G}_m = k^\times$. Section 2.3 adds the orthogonal and the symplectic groups.

## Closed subgroups

The maps $x \mapsto gx$, $x \mapsto xg$, $x \mapsto gxg^{-1}$ and $x \mapsto x^{-1}$ are isomorphisms of the variety $G$ onto itself, since their inverses are maps of the same kind. So they map closed sets to closed sets, and the closure of the image of a set is the image of its closure.

::: proposition prop:lnag-subgroup (Closures of subgroups) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group and $H$ a subgroup of $G$.

1. The closure $\overline{H}$ is a closed subgroup of $G$.
2. If $H$ is commutative, then $\overline{H}$ is commutative.
3. If $H$ is normal in $G$, then $\overline{H}$ is normal in $G$.
4. For each subset $S \subseteq G$ the centralizer $Z_G(S)$ is closed. If $H$ is closed, then the normalizer $N_G(H)$ is closed.
:::

*Plan of the proof.* Each map in the list above is a homeomorphism, so it commutes with closure. A statement that holds on $H$ and is a closed condition holds on $\overline{H}$, one variable at a time.

::: proof
1. Inversion gives $\overline{H}^{-1} = \overline{H^{-1}} = \overline{H}$. For $h \in H$ we have $h\overline{H} = \overline{hH} = \overline{H}$, so $H\overline{H} \subseteq \overline{H}$. For $x \in \overline{H}$ this gives $Hx \subseteq \overline{H}$, so $\overline{H}x = \overline{Hx} \subseteq \overline{H}$. Hence $\overline{H}\,\overline{H} \subseteq \overline{H}$.
2. For $h \in G$ the map $x \mapsto hxh^{-1}x^{-1}$ is a morphism, so the set where it takes the value $e$ is closed. For $h \in H$ this set contains $H$, so it contains $\overline{H}$. So each $x \in \overline{H}$ commutes with each $h \in H$. For such $x$ the set of the $y$ that commute with $x$ is closed and contains $H$, so it contains $\overline{H}$.
3. For $g \in G$ we have $g\overline{H}g^{-1} = \overline{gHg^{-1}} = \overline{H}$.
4. For $s \in G$ the set of the $x$ with $xsx^{-1}s^{-1} = e$ is closed, and $Z_G(S)$ is the intersection of these sets over $s \in S$. For $h \in H$ the set of the $x$ with $xhx^{-1} \in H$ is the preimage of $H$ under a morphism, so it is closed. The intersection of these sets over $h \in H$ is the closed set $T$ of the $x$ with $xHx^{-1} \subseteq H$. An element lies in $N_G(H)$ exactly when it lies in $T$ and its inverse lies in $T$, so $N_G(H) = T \cap i(T)$ is closed.
:::

## Embedding in the general linear group

For $g \in G$ the right translation $\rho_g$ on $k[G]$ is $(\rho_gf)(x) = f(xg)$. We have $\rho_{gh} = \rho_g\rho_h$, since $(\rho_g\rho_hf)(x) = (\rho_hf)(xg) = f(xgh)$.

::: proposition prop:lnag-embedding (Each group is linear) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group. There are a rational module $V$ and a homomorphism $r \colon G \to \mathrm{GL}(V)$ such that $r(G)$ is a closed subgroup of $\mathrm{GL}(V)$ and $r$ is an isomorphism of algebraic groups from $G$ onto $r(G)$.
:::

*Plan of the proof.* Take a finite-dimensional space $V$ of functions that is stable under right translations and contains generators of $k[G]$. The matrix coefficients of $G$ on $V$ generate $k[G]$. So the pullback of $r$ is onto, and its kernel cuts out the image.

::: proof
*The space $V$.* Let $f_1, \dots, f_s$ generate the algebra $k[G]$. The algebra $k[G]$ is a right comodule of itself by $\Delta$. By @thm:rphf-finiteness each $f_j$ lies in a finite-dimensional subspace $W_j$ with $\Delta(W_j) \subseteq W_j \otimes k[G]$. Let $V = W_1 + \dots + W_s$, with a basis $v_1, \dots, v_n$. Each element of $V \otimes k[G]$ is $\sum_i v_i \otimes a_i$ with unique $a_i \in k[G]$, so there are unique $c_{ij} \in k[G]$ with
$$ \Delta(v_j) = \sum_i v_i \otimes c_{ij} , \qquad v_j(xg) = \sum_i v_i(x)c_{ij}(g) . $$ {#eq:lnag-coefficients}

*The homomorphism.* By @eq:lnag-coefficients, $\rho_gv_j = \sum_i c_{ij}(g)v_i$, so $\rho_g$ maps $V$ into $V$. Since $\rho_g\rho_{g^{-1}} = \rho_e = \mathrm{id}$, the restriction $r(g)$ of $\rho_g$ to $V$ lies in $\mathrm{GL}(V)$, and $r$ is a group homomorphism. In the basis $(v_i)$ we have $r(g) = (c_{ij}(g))$ and $\det r(g)^{-1} = \det(c_{ij}(g^{-1}))$. So the pullback $r^*$ maps $x_{ij}$ to $c_{ij}$ and $1/\det$ to $\det(c_{ij}) \circ i$, and $r$ is a homomorphism of algebraic groups.

*The pullback is onto.* Put $x = e$ in @eq:lnag-coefficients. Then $v_j = \sum_i v_i(e)c_{ij}$, so $V$ lies in the image of $r^*$. Since $V$ contains the generators $f_j$, the homomorphism $r^* \colon k[\mathrm{GL}(V)] \to k[G]$ is onto.

*The image.* Let $J = \ker r^*$, and let $Z \subseteq \mathrm{GL}(V)$ be the closed set of the common zeros of $J$. Then $r^*$ induces an isomorphism $k[\mathrm{GL}(V)]/J \cong k[G]$. Since $k[G]$ has no nonzero nilpotent elements, $J$ is a radical ideal, so $J$ is the ideal of $Z$ by the Nullstellensatz, and $k[Z] = k[\mathrm{GL}(V)]/J$. Let $\bar r^* \colon k[Z] \to k[G]$ be the induced isomorphism. The points of $Z$ are the homomorphisms $k[Z] \to k$, and those of $G$ are the homomorphisms $k[G] \to k$ (Section 1.7). The map $\bar r^*$ matches them, and it sends the point $g$ of $G$ to $g \circ r^* = r(g)$. So $r$ is a bijection from $G$ onto $Z$. Its pullback $\bar r^*$ is an isomorphism, so $r \colon G \to Z$ is an isomorphism of varieties by @thm:avar-pullback. Thus $r(G) = Z$ is closed, and it is a subgroup since $r$ is a homomorphism.
:::

::: example ex:lnag-embedding-ga (The additive and the multiplicative group)
For $\mathbb{G}_a$ we have $k[\mathbb{G}_a] = k[x]$ and $\Delta(x) = x \otimes 1 + 1 \otimes x$. Take $V = k1 + kx$ with $v_1 = 1$ and $v_2 = x$. Then $\Delta(v_1) = v_1 \otimes 1$ and $\Delta(v_2) = v_1 \otimes x + v_2 \otimes 1$. So $c_{11} = c_{22} = 1$, $c_{21} = 0$ and $c_{12} = x$, and $r(g)$ has the rows $(1, g)$ and $(0, 1)$. The image is $U_2$.

For $\mathbb{G}_m$ we have $k[\mathbb{G}_m] = k[x, x^{-1}]$ and $\Delta(x^{\pm 1}) = x^{\pm 1} \otimes x^{\pm 1}$. With $V = kx + kx^{-1}$ we get $r(g) = \operatorname{diag}(g, g^{-1})$, and the image is the diagonal subgroup of $\mathrm{SL}_2$.
:::

::: check chk:lnag-definition
1. Show that the map $\mathbb{G}_a \to U_2$ of @ex:lnag-embedding-ga is an isomorphism of algebraic groups. Give its inverse.
2. Let $\operatorname{char} k = p > 1$. Show that $F(x) = x^p$ is a homomorphism of algebraic groups $\mathbb{G}_a \to \mathbb{G}_a$, and that it is bijective.
3. Let $\operatorname{char} k = 0$. Find the closure of the subgroup $\mathbb{Z} \cdot 1$ of $\mathbb{G}_a$.
:::
