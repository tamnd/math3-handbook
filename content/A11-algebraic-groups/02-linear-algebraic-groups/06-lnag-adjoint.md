---
title: The adjoint representation
---

A group acts on itself by conjugation, and each conjugation fixes $e$. So its differential acts on $\mathfrak{g}$. This gives a rational representation of $G$ on its own Lie algebra.

## Definition and the matrix formula

For $g \in G$ let $\operatorname{Int} g \colon G \to G$ be $x \mapsto gxg^{-1}$. It is an automorphism of the algebraic group $G$.

::: definition def:lnag-adjoint (Adjoint representation) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
For $g \in G$ let $\operatorname{Ad}(g) = d(\operatorname{Int} g) \colon \mathfrak{g} \to \mathfrak{g}$. The map $g \mapsto \operatorname{Ad}(g)$ is the **adjoint representation of a group** $G$.
:::

::: proposition prop:lnag-ad (Properties of the adjoint representation) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group.

1. $\operatorname{Ad} \colon G \to \mathrm{GL}(\mathfrak{g})$ is a rational representation.
2. If $G \subseteq \mathrm{GL}_n$ is closed, then $\operatorname{Ad}(g)X = gXg^{-1}$ for $X \in \mathfrak{g} \subseteq \mathfrak{gl}_n$.
3. $d(\operatorname{Ad}) = \operatorname{ad}$, that is, $d(\operatorname{Ad})(X) = \operatorname{ad} X = [X, \cdot\,]$ for $X \in \mathfrak{g}$.
:::

*Plan of the proof.* Embed $G$ in $\mathrm{GL}_n$ by @prop:lnag-embedding. There $\operatorname{Int} g$ is the restriction of a linear map, so its differential is the same linear map. The coefficients of $gXg^{-1}$ in a basis of $\mathfrak{g}$ are regular functions of $g$, and @eq:lnag-taylor gives their differential.

::: proof
*Part 2.* First let $G = \mathrm{GL}_n$. The map $\operatorname{Int} g$ is the restriction to the open set $\mathrm{GL}_n$ of the linear map $L_g \colon Y \mapsto gYg^{-1}$ of $\mathfrak{gl}_n = k^{n^2}$. The matrix of the differentials of a linear map is the map itself (@eq:tspc-jacobian), so $\operatorname{Ad}(g) = L_g$. For closed $G \subseteq \mathrm{GL}_n$ with the inclusion $\iota$ we have $\iota \circ \operatorname{Int} g = \operatorname{Int} g \circ \iota$. By @thm:lnag-lie-algebra, part 3, $\operatorname{Ad}(g)$ on $\mathfrak{g}$ is the restriction of $L_g$.

*Part 1.* We have $\operatorname{Int}(gh) = \operatorname{Int} g \circ \operatorname{Int} h$, so $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$ by @thm:lnag-lie-algebra, part 3, and $\operatorname{Ad}(g)$ is invertible. By @prop:lnag-embedding and the isomorphism of Lie algebras that an isomorphism gives, we may take $G \subseteq \mathrm{GL}_n$ closed. Let $X_1, \dots, X_d$ be a basis of $\mathfrak{g}$, and choose linear forms $\lambda_i$ on $\mathfrak{gl}_n$ with $\lambda_i(X_j) = \delta_{ij}$. By part 2, the matrix of $\operatorname{Ad}(g)$ has the entries $a_{ij}(g) = \lambda_i(gX_jg^{-1})$. The entries of $g^{-1}$ are polynomials in those of $g$ and $1/\det g$, so $a_{ij} \in k[G]$. Also $1/\det \operatorname{Ad}(g) = \det \operatorname{Ad}(g^{-1})$ is regular. So $\operatorname{Ad}$ is a morphism.

*Part 3.* Let $X \in \mathfrak{g}$. By @eq:lnag-taylor and $(1 + \varepsilon X)^{-1} = 1 - \varepsilon X$,
$$ a_{ij}(1 + \varepsilon X) = \lambda_i\big((1 + \varepsilon X)X_j(1 - \varepsilon X)\big) = \delta_{ij} + \varepsilon \, \lambda_i([X, X_j]) . $$
So $d(\operatorname{Ad})(X)$ has the matrix $(\lambda_i([X, X_j]))$. Since $\mathfrak{g}$ is closed under the bracket, this is the matrix of $\operatorname{ad} X$ on $\mathfrak{g}$.
:::

So the differential of the [[adjoint-representation-group|adjoint representation of the group]] is the [[adjoint-representation|adjoint representation]] of its Lie algebra, as in A9.

::: example ex:lnag-ad-sl2 (The adjoint representation of $\mathrm{SL}_2$)
Take the basis $e = E_{12}$, $h = E_{11} - E_{22}$, $f = E_{21}$ of $\mathfrak{sl}_2$. For $t = \operatorname{diag}(a, a^{-1})$,
$$ \operatorname{Ad}(t)e = a^2e , \qquad \operatorname{Ad}(t)h = h , \qquad \operatorname{Ad}(t)f = a^{-2}f . $$
For $u = 1 + E_{12}$ we have $u^{-1} = 1 - E_{12}$, and $ueu^{-1} = e$, $uhu^{-1} = h - 2e$, $ufu^{-1} = f + h - e$. So in the basis $e, h, f$
$$ \operatorname{Ad}(t) = \begin{pmatrix} a^2 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & a^{-2} \end{pmatrix} , \qquad \operatorname{Ad}(u) = \begin{pmatrix} 1 & -2 & -1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:lnag-ad-sl2}
The package `examples/A11/lie` checks both matrices. For $u_s = 1 + sE_{12}$ the matrix of $\operatorname{Ad}(u_s)$ has the columns $(1, 0, 0)$, $(-2s, 1, 0)$ and $(-s^2, s, 1)$. Its derivative in $s$ at $s = 0$ has the columns $0$, $(-2, 0, 0)$ and $(0, 1, 0)$, which is $\operatorname{ad} e$: $[e, h] = -2e$ and $[e, f] = h$ (@fig:lnag-adjoint).
:::

::: figure fig:lnag-adjoint {fig=a11-lnag-adjoint width=0.9}
Left: $\operatorname{Ad}(t)$ for $a^2 = 2$ maps the unit square in the plane of $e$ and $f$ to a rectangle with the sides $2$ and $1/2$. Right: $\operatorname{Ad}(u)$ maps the unit square in the plane of $e$ and $h$ to the parallelogram with the vertices $0$, $e$, $h - e$ and $h - 2e$.
:::

## Centralizers and normalizers

For $g \in G$ let $\mathfrak{g}^{\operatorname{Ad} g} = \{ X \in \mathfrak{g} : \operatorname{Ad}(g)X = X \}$.

::: proposition prop:lnag-centralizer-lie (Lie algebras of centralizers) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group.

1. For $g \in G$, $\operatorname{Lie} Z_G(g) \subseteq \mathfrak{g}^{\operatorname{Ad} g}$.
2. For a closed subgroup $H$ with $\mathfrak{h} = \operatorname{Lie}(H)$, $\operatorname{Lie} N_G(H) \subseteq \{ X \in \mathfrak{g} : [X, \mathfrak{h}] \subseteq \mathfrak{h} \}$.
3. For a homomorphism $\varphi \colon G \to H$, $\operatorname{Lie}(\ker \varphi) \subseteq \ker d\varphi$.
:::

::: proof
We may take $G \subseteq \mathrm{GL}_n$ closed. Both $Z_G(g)$ and $N_G(H)$ are closed by @prop:lnag-subgroup. We use @prop:tspc-chain and @thm:lnag-lie-algebra, part 4: a morphism that is constant on a closed subgroup $M$ has the differential $0$ on $\operatorname{Lie}(M)$, since a derivation kills the constants.

1. Let $\psi \colon \mathrm{GL}_n \to \mathrm{GL}_n$ be $x \mapsto xgx^{-1}$. It is constant on $Z_G(g)$. By @eq:lnag-taylor, $\psi(1 + \varepsilon X) = (1 + \varepsilon X)g(1 - \varepsilon X) = g + \varepsilon(Xg - gX)$, so $d_1\psi(X) = (X - gXg^{-1})g$. For $X \in \operatorname{Lie} Z_G(g)$ this is $0$, so $gXg^{-1} = X$.
2. Let $N = N_G(H)$. For $x \in N$ the map $\operatorname{Int} x$ maps $H$ into $H$, so $\operatorname{Ad}(x)$ maps $\mathfrak{h}$ into $\mathfrak{h}$. Choose a basis of $\mathfrak{g}$ whose first vectors span $\mathfrak{h}$. The $A \in \mathrm{GL}(\mathfrak{g})$ with $A(\mathfrak{h}) \subseteq \mathfrak{h}$ are the block upper triangular matrices, a closed subgroup $S$. As for $B_n$ in @ex:lnag-lie-classical, its ideal is generated by the entries below the blocks, and $\operatorname{Lie}(S)$ is the space of the $Y$ with $Y(\mathfrak{h}) \subseteq \mathfrak{h}$. The restriction of $\operatorname{Ad}$ is a homomorphism $N \to S$. By part 3 of @prop:lnag-ad its differential maps $X \in \operatorname{Lie}(N)$ to $\operatorname{ad} X$, and this lies in $\operatorname{Lie}(S)$. So $[X, \mathfrak{h}] \subseteq \mathfrak{h}$.
3. The composite of the inclusion $\ker \varphi \to G$ with $\varphi$ is the constant map $e$, with the differential $0$. So $d\varphi$ vanishes on $\operatorname{Lie}(\ker \varphi)$.
:::

The inclusions can be strict. Chapter 4 proves equality in part 1 for semisimple $g$.

::: example ex:lnag-centralizer-char2 (A strict inclusion)
Let $G = \mathrm{SL}_2$ and $u = 1 + E_{12}$. The matrices that commute with $u$ are the $\pm(1 + yE_{12})$, so $\operatorname{Lie} Z_G(u) = ke$. By @eq:lnag-ad-sl2, $\operatorname{Ad}(u) - 1$ has the columns $0$, $(-2, 0, 0)$ and $(-1, 1, 0)$. For $p \neq 2$ its rank is $2$, and $\mathfrak{g}^{\operatorname{Ad} u} = ke$. For $p = 2$ its rank is $1$, and $\mathfrak{g}^{\operatorname{Ad} u} = ke + kh$ has dimension $2$. So in characteristic $2$ the inclusion of part 1 is strict.
:::

::: check chk:lnag-adjoint
1. Show that $\operatorname{Ad}$ is trivial when $G$ is commutative.
2. Let $g = \operatorname{diag}(a, b) \in \mathrm{GL}_2$. Find $\operatorname{Ad}(g)E_{12}$ and $\operatorname{Ad}(g)E_{21}$.
3. Let $p = 2$. Show that $\operatorname{ad} h = 0$ on $\mathfrak{sl}_2$.
:::
