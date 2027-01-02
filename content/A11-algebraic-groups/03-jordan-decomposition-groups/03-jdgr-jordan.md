---
title: The Jordan decomposition
---

We now split each element $g$ of an algebraic group $G$. The parts come from the parts of the right translation $\rho_g$ on $k[G]$, so they do not depend on an embedding of $G$ in $\mathrm{GL}_n$. The same method splits each element of the Lie algebra $\mathfrak{g}$.

## Left and right translations

For $h \in G$ the left translation $\lambda_h$ and the right translation $\rho_g$ of $k[G]$ commute:

$$(\lambda_h\rho_gf)(x) = (\rho_gf)(h^{-1}x) = f(h^{-1}xg) = (\lambda_hf)(xg) = (\rho_g\lambda_hf)(x).$$

This is the associative law $(h^{-1}x)g = h^{-1}(xg)$ in $G$ (@fig:jdgr-translations). Both maps are algebra automorphisms of $k[G]$, with the inverses $\lambda_{h^{-1}}$ and $\rho_{g^{-1}}$. The right translations are exactly the algebra endomorphisms that commute with all left translations, as the proof below shows.

::: figure fig:jdgr-translations {fig=a11-jdgr-translations width=0.7}
The group of the maps $t \mapsto at + b$ with $a \neq 0$, drawn as the plane of the pairs $(a, b)$, with $(a, b)(c, d) = (ac, ad + b)$. Right multiplication by $g$ and left multiplication by $h^{-1}$ commute, so both paths from $x$ end at $h^{-1}xg$. On functions this says $\lambda_h\rho_g = \rho_g\lambda_h$.
:::

## The theorem

::: theorem thm:jdgr-jordan (Jordan decomposition in an algebraic group) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group and $g \in G$.

1. There are unique elements $g_s, g_u \in G$ such that $\rho(g_s) = \rho(g)_s$ and $\rho(g_u) = \rho(g)_u$ for each rational module $(V, \rho)$ of $G$. They satisfy $g = g_sg_u = g_ug_s$. On $k[G]$ we have $(\rho_g)_s = \rho_{g_s}$ and $(\rho_g)_u = \rho_{g_u}$.
2. Let $\varphi \colon G \to H$ be a homomorphism of algebraic groups. Then $\varphi(g_s) = \varphi(g)_s$ and $\varphi(g_u) = \varphi(g)_u$.
3. Let $G \subseteq \mathrm{GL}_n$ be a closed subgroup. Then $g_s$ and $g_u$ are the parts of the matrix $g$ in @lem:tnag-jordan. In particular, these two matrices lie in $G$.
:::

*Plan of the proof.*

- The right translation $\rho_g$ is a locally finite automorphism of the algebra $k[G]$, by @thm:rphf-finiteness.
- Its parts are algebra automorphisms (@lem:jdgr-algebra-auto), and they commute with all left translations (@lem:jdgr-locally-finite).
- An algebra endomorphism of $k[G]$ that commutes with all left translations is $\rho_h$ for one point $h$; this gives $g_s$ and $g_u$.
- The matrix coefficients of a rational module carry the parts of $\rho(g)$ to the parts of $\rho_g$.

::: proof
*Step 1: $\rho_g$ is locally finite.* The map $\rho_g$ is an algebra homomorphism, since $(\rho_g(ff'))(x) = f(xg)f'(xg)$, and it is bijective with the inverse $\rho_{g^{-1}}$. Let $f \in k[G]$. By @thm:rphf-finiteness, $f$ lies in a finite-dimensional subspace $W$ with $\Delta(W) \subseteq W \otimes k[G]$. Choose a basis $w_1, \dots, w_m$ of $W$. For $w \in W$ write $\Delta(w) = \sum_i w_i \otimes a_i$. Then $(\rho_gw)(x) = w(xg) = \sum_i w_i(x)a_i(g)$, so $\rho_gw = \sum_i a_i(g)w_i \in W$. Hence $\sigma = \rho_g$ is a locally finite algebra automorphism. By @lem:jdgr-algebra-auto, $\sigma_s$ and $\sigma_u$ are algebra automorphisms of $k[G]$.

*Step 2: the parts commute with left translations.* Let $h \in G$. The map $\psi = \lambda_h$ is linear and $\psi\sigma = \sigma\psi$. By @lem:jdgr-locally-finite, parts 2 and 4, with $\tau = \sigma$, we get $\lambda_h\sigma_s = \sigma_s\lambda_h$ and $\lambda_h\sigma_u = \sigma_u\lambda_h$.

*Step 3: such an automorphism is a right translation.* Let $\alpha$ be an algebra endomorphism of $k[G]$ that commutes with all $\lambda_x$. The map $f \mapsto (\alpha f)(e)$ is an algebra homomorphism $k[G] \to k$. By @thm:avar-pullback for the maps from a point to $G$, it is the evaluation at exactly one point $h \in G$, so $(\alpha f)(e) = f(h)$ for all $f$. For $F \in k[G]$ and $x \in G$ we have $(\lambda_{x^{-1}}F)(e) = F(x)$. So

$$(\alpha f)(x) = (\lambda_{x^{-1}}\alpha f)(e) = (\alpha\lambda_{x^{-1}}f)(e) = (\lambda_{x^{-1}}f)(h) = f(xh) = (\rho_hf)(x).$$

Hence $\alpha = \rho_h$. The point $h$ is unique: if $\rho_h = \rho_{h'}$, then $f(h) = f(h')$ for all $f$ (put $x = e$), and the functions separate the points of the affine variety $G$, so $h = h'$. Apply this to $\sigma_s$ and $\sigma_u$. We get unique points $g_s$ and $g_u$ with $\sigma_s = \rho_{g_s}$ and $\sigma_u = \rho_{g_u}$. Then $\rho_g = \sigma_s\sigma_u = \rho_{g_s}\rho_{g_u} = \rho_{g_sg_u}$, so $g = g_sg_u$, and in the same way $g = g_ug_s$.

*Step 4: rational modules.* Let $(V, \rho)$ be a rational module, let $\alpha \in V^*$, and define $\psi_\alpha \colon V \to k[G]$ by $\psi_\alpha(v)(x) = \alpha(\rho(x)v)$. In a basis, $\psi_\alpha(v)$ is a linear combination of the matrix coefficients $c_{ij}$, so it lies in $k[G]$. For $v \in V$ and $x \in G$,

$$\psi_\alpha(\rho(g)v)(x) = \alpha(\rho(xg)v) = \psi_\alpha(v)(xg) = (\rho_g\psi_\alpha(v))(x),$$

so $\psi_\alpha\rho(g) = \rho_g\psi_\alpha$. The space $V$ has finite dimension, so $\rho(g)$ is locally finite, and its parts are those of @lem:tnag-jordan by @lem:jdgr-locally-finite, part 4. By part 2 of the same lemma, $\psi_\alpha\rho(g)_s = \rho_{g_s}\psi_\alpha$. At the point $x = e$ this gives

$$\alpha(\rho(g)_sv) = \psi_\alpha(v)(g_s) = \alpha(\rho(g_s)v).$$

This holds for all $\alpha \in V^*$ and $v \in V$, so $\rho(g)_s = \rho(g_s)$. In the same way $\rho(g)_u = \rho(g_u)$. This proves the existence in part 1.

*Uniqueness.* By @prop:lnag-embedding there is a rational module $(V, r)$ with $r$ injective. If $g'$ is an element with $r(g') = r(g)_s$, then $r(g') = r(g_s)$, so $g' = g_s$. The same holds for $g_u$.

*Part 2.* Let $(V, r)$ be a rational module of $H$ with $r$ injective. Then $(V, r \circ \varphi)$ is a rational module of $G$. Part 1 for $G$ gives $r(\varphi(g_s)) = (r(\varphi(g)))_s$, and part 1 for $H$ at the element $\varphi(g)$ gives $r(\varphi(g)_s) = (r(\varphi(g)))_s$. Since $r$ is injective, $\varphi(g_s) = \varphi(g)_s$. The same argument works for the unipotent parts.

*Part 3.* The inclusion $G \to \mathrm{GL}_n$ is a rational representation on $k^n$. By part 1, its value $g_s$ at $g_s$ is the semisimple part of the matrix $g$, and the same holds for $g_u$.
:::

Part 3 is the practical form: to split an element of a closed subgroup of $\mathrm{GL}_n$, split the matrix with the methods of A2 and F14. The theorem says that the two factors land in the subgroup, and that another embedding of $G$ gives the same two elements.

Milne proves the theorem by another route [@milne2015a, Theorem 11.17]. He takes a family of operators, one for each representation. If the family is compatible with tensor products and with $G$-equivariant maps, and is the identity on the trivial representation, then it comes from one element of $G$ [@milne2015a, Theorem 11.2]. Our Step 3 is the special case of the regular representation $k[G]$.

::: definition def:jdgr-semisimple-unipotent (Semisimple and unipotent elements) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
The product $g = g_sg_u$ of @thm:jdgr-jordan is the **Jordan decomposition in an algebraic group**, and $g_s$ and $g_u$ are the *semisimple part* and the *unipotent part* of $g$. An element $g \in G$ is a **semisimple element** when $g = g_s$, and a **unipotent element** when $g = g_u$. We write $G_s$ and $G_u$ for the sets of the semisimple and of the unipotent elements of $G$.
:::

The theorem gives the first properties at once.

- An element $g$ is semisimple exactly when $r(g)$ is diagonalizable for one injective rational representation $r$, and then $\rho(g)$ is diagonalizable for each rational representation $\rho$. The same holds for unipotent elements and unipotent matrices.
- The part $g_s$ is semisimple: $r((g_s)_s) = r(g_s)_s = r(g_s)$, since $r(g_s)$ is diagonalizable, and $r$ is injective. In the same way $g_u$ is unipotent.
- Only $e$ is both semisimple and unipotent: then $g = g_sg_u = g^2$, so $g = e$.
- A homomorphism maps semisimple elements to semisimple elements and unipotent elements to unipotent elements. For $x \in G$ the conjugation $\operatorname{Int} x$ is an automorphism, so $(xgx^{-1})_s = xg_sx^{-1}$. Hence $G_s$ and $G_u$ are unions of conjugacy classes.
- If $h \in G$ commutes with $g$, then $h$ commutes with $g_s$ and $g_u$. Indeed, $r(h)$ commutes with $r(g)$, so it commutes with $r(g)_s$, which is a polynomial in $r(g)$.

::: example ex:jdgr-gl2 (An element of $\mathrm{GL}_2$)
Let $\operatorname{char} k \neq 2$ and let $g$ be the matrix with the rows $(3, 1)$ and $(-1, 1)$. Its trace is $4$ and its determinant is $4 \neq 0$, so its characteristic polynomial is $t^2 - 4t + 4 = (t - 2)^2$. The semisimple part is the scalar matrix $g_s = 2 \cdot 1$, since the only eigenvalue is $2$. The unipotent part is $g_u = \frac{1}{2}g$, with the rows $(\frac{3}{2}, \frac{1}{2})$ and $(-\frac{1}{2}, \frac{1}{2})$. The matrix $g_u - 1$ has the rows $(\frac{1}{2}, \frac{1}{2})$ and $(-\frac{1}{2}, -\frac{1}{2})$, and its square is $0$. In characteristic $2$ the determinant is $4 = 0$, and $g$ is not invertible.
:::

::: example ex:jdgr-borel (The upper triangular group $B_2$)
Let $g \in B_2$ have the rows $(a, b)$ and $(0, d)$.

- If $a \neq d$, then $g$ has two different eigenvalues, so it is diagonalizable. Hence $g_s = g$ and $g_u = 1$, also when $b \neq 0$. The semisimple part is not the diagonal part $\operatorname{diag}(a, d)$, unless $b = 0$.
- If $a = d$, then $g_s = a \cdot 1$, and $g_u = a^{-1}g$ has the rows $(1, b/a)$ and $(0, 1)$.

So the map $g \mapsto g_s$ is not a morphism on $B_2$. If it were, the set of the $g$ with $g_s = g$ would be closed. It contains the dense open set $\{a \neq d\}$ of the irreducible variety $B_2$, so it would be all of $B_2$. But $1 + E_{12}$ has the semisimple part $1$. Section 3.5 shows that for commutative groups the map $g \mapsto g_s$ is a morphism.
:::

## The Lie algebra

Let $\mathfrak{g} = \operatorname{Lie}(G) = \operatorname{Der}_k(k[G], k_e)$. For $X \in \mathfrak{g}$ let $\widetilde{X} = (\mathrm{id} \otimes X) \circ \Delta$ be the left invariant derivation of $k[G]$ of @thm:agsc-lie-algebra, part 1; so $X = e \circ \widetilde{X}$. For $\mathrm{GL}_n$ we identify $\operatorname{Lie}(\mathrm{GL}_n)$ with $\mathfrak{gl}_n$, so that a matrix $X$ is the derivation with $X(x_{ij}) = X_{ij}$. For a rational module $(V, \rho)$ the differential $d\rho$ maps $\mathfrak{g}$ to $\mathfrak{gl}(V)$.

::: proposition prop:jdgr-lie (Jordan decomposition in the Lie algebra) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Let $G$ be an algebraic group and $X \in \mathfrak{g}$.

1. There are unique $X_s, X_n \in \mathfrak{g}$ such that $d\rho(X_s) = d\rho(X)_s$ and $d\rho(X_n) = d\rho(X)_n$ for each rational module $(V, \rho)$. They satisfy $X = X_s + X_n$ and $[X_s, X_n] = 0$. On $k[G]$ we have $\widetilde{X}_s = \widetilde{X_s}$ and $\widetilde{X}_n = \widetilde{X_n}$.
2. Let $\varphi \colon G \to H$ be a homomorphism. Then $d\varphi(X_s) = d\varphi(X)_s$ and $d\varphi(X_n) = d\varphi(X)_n$.
3. Let $G \subseteq \mathrm{GL}_n$ be closed. Then $X_s$ and $X_n$ are the parts of the matrix $X$ in @thm:minp-jordan-chevalley. In particular, these two matrices lie in $\mathfrak{g}$.
:::

::: proof
*The parts of $\widetilde{X}$.* Let $W$ and $w_1, \dots, w_m$ be as in Step 1 of the proof of @thm:jdgr-jordan. For $w \in W$ with $\Delta(w) = \sum_i w_i \otimes a_i$ we get $\widetilde{X}w = \sum_i X(a_i)w_i \in W$. So $\widetilde{X}$ is a locally finite derivation, and by @lem:jdgr-algebra-auto, part 2, its parts $\widetilde{X}_s$ and $\widetilde{X}_n$ are derivations.

*They are left invariant.* Let $A = k[G]$, $B = A \otimes A$ and $\tau = \mathrm{id} \otimes \widetilde{X}$. For the generalized eigenspaces $A_\lambda$ of $\widetilde{X}$ we have $B = \bigoplus_\lambda A \otimes A_\lambda$. An element $\sum_j a_j \otimes b_j$ of $B$ lies in the finite-dimensional $\tau$-stable space spanned by the $a_j \otimes w$ with $w$ in a finite-dimensional $\widetilde{X}$-stable space that contains all $b_j$. So $\tau$ is locally finite. The operator $\mathrm{id} \otimes \widetilde{X}_s$ is $\lambda$ on $A \otimes A_\lambda$, so it is semisimple. The operator $\mathrm{id} \otimes \widetilde{X}_n$ is locally nilpotent, since $(\mathrm{id} \otimes \widetilde{X}_n)^m(a \otimes b) = a \otimes \widetilde{X}_n^mb$. The two commute, and their sum is $\tau$. By @lem:jdgr-locally-finite, part 1, they are the parts of $\tau$. Left invariance says $\Delta\widetilde{X} = \tau\Delta$. Part 2 of the same lemma, with $\psi = \Delta$, gives $\Delta\widetilde{X}_s = (\mathrm{id} \otimes \widetilde{X}_s)\Delta$. So $\widetilde{X}_s$ is left invariant, and so is $\widetilde{X}_n$.

*The elements $X_s$ and $X_n$.* Put $X_s = e \circ \widetilde{X}_s$ and $X_n = e \circ \widetilde{X}_n$. By @thm:agsc-lie-algebra, part 1, these lie in $\mathfrak{g}$, and $\widetilde{X_s} = \widetilde{X}_s$ and $\widetilde{X_n} = \widetilde{X}_n$. Then $X = e \circ \widetilde{X} = X_s + X_n$. By @eq:agsc-bracket, $[X_s, X_n] = e \circ [\widetilde{X}_s, \widetilde{X}_n] = 0$, since the parts of $\widetilde{X}$ commute.

*Part 2.* Let $Y = d\varphi(X) = X \circ \varphi^*$, and let $\widetilde{Y} = (\mathrm{id} \otimes Y) \circ \Delta_H$. Since $\varphi$ is a homomorphism, $(\varphi^* \otimes \varphi^*) \circ \Delta_H = \Delta_G \circ \varphi^*$. So

$$\varphi^* \circ \widetilde{Y} = (\varphi^* \otimes X\varphi^*) \circ \Delta_H = (\mathrm{id} \otimes X) \circ (\varphi^* \otimes \varphi^*) \circ \Delta_H = \widetilde{X} \circ \varphi^*.$$

By @lem:jdgr-locally-finite, part 2, with $\psi = \varphi^*$, we get $\varphi^* \circ \widetilde{Y}_s = \widetilde{X}_s \circ \varphi^*$. Compose with $e$, and use $e \circ \varphi^* = e$. The left side gives $e \circ \widetilde{Y}_s = Y_s$, and the right side gives $X_s \circ \varphi^* = d\varphi(X_s)$. So $d\varphi(X_s) = d\varphi(X)_s$, and the same holds for the nilpotent parts.

*The group $\mathrm{GL}_n$.* Let $X \in \mathfrak{gl}_n$. Since $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$, we get $\widetilde{X}(x_{ij}) = \sum_l X_{lj}x_{il}$. So the space $W_i$ spanned by $x_{i1}, \dots, x_{in}$ is $\widetilde{X}$-stable, and in this basis $\widetilde{X}|_{W_i}$ has the matrix $X$. By @lem:jdgr-locally-finite, part 3, $\widetilde{X}_s|_{W_i}$ has the matrix $X_s$ of A2, so $\widetilde{X}_s(x_{ij}) = \sum_l (X_s)_{lj}x_{il}$. At $e$ this is $(X_s)_{ij}$. A derivation into $k_e$ is fixed by its values on the $x_{ij}$, so the element $e \circ \widetilde{X}_s$ of $\mathfrak{gl}_n$ is the matrix $X_s$. So in $\mathfrak{gl}_n$ the parts of this proof are the parts of A2, and the same holds for $\mathfrak{gl}(V)$.

*Part 1 and part 3.* Let $(V, \rho)$ be a rational module. Part 2 for $\rho \colon G \to \mathrm{GL}(V)$ and the case of $\mathrm{GL}(V)$ give $d\rho(X_s) = d\rho(X)_s$ in the sense of A2. For uniqueness, let $(V, r)$ be a rational module with $r$ injective (@prop:lnag-embedding). Then $r$ is an isomorphism onto the closed subgroup $r(G)$, so $dr$ is injective by @thm:lnag-lie-algebra, parts 3 and 4. If $dr(X') = dr(X)_s$, then $dr(X') = dr(X_s)$, so $X' = X_s$. For part 3, apply part 1 to the inclusion $G \to \mathrm{GL}_n$, whose differential is injective by @thm:lnag-lie-algebra, part 4.
:::

For instance, in $\mathfrak{sl}_2$ the matrix $X = E_{12}$ is nilpotent, and the matrix $\operatorname{diag}(1, -1)$ is semisimple. In $\mathfrak{b}_2$, the Lie algebra of $B_2$, the matrix with the rows $(a, b)$ and $(0, d)$ is semisimple when $a \neq d$, as in @ex:jdgr-borel.

::: check chk:jdgr-jordan
1. Find the semisimple and the unipotent part of the matrix with the rows $(-1, 1)$ and $(0, -1)$, in each characteristic.
2. Show that $t \mapsto$ the matrix with the rows $(t, t - 1)$ and $(0, 1)$ is a homomorphism $\mathbb{G}_m \to \mathrm{GL}_2$. Check directly that each of its values is semisimple, as @thm:jdgr-jordan predicts.
3. Let $x, g \in G$. Show that $(xgx^{-1})_u = xg_ux^{-1}$.
:::
