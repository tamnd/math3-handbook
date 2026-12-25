---
title: Projective spaces and Grassmannians
---

## Two ways to see a line

A morphism $T \to \mathbb{P}^n$ is an invertible sheaf $\mathcal{L}$ on $T$ with $n + 1$ sections that generate it, up to isomorphism (@thm:lbd-maps). The sections are a surjective map $q : \mathcal{O}_T^{n + 1} \to \mathcal{L}$. So
$$ \mathbb{P}^n(T) = \{ \text{quotients } \mathcal{O}_T^{n + 1} \to \mathcal{L} \text{ with } \mathcal{L} \text{ invertible} \} , $$ {#eq:fop-projective-space}
where two quotients are equal if they have the same kernel.

Over a field $K$ the point $(a_0 : \dots : a_n)$ gives the map $q(v) = \sum_i a_iv_i$ to $K$. But we think of this point as a line in $K^{n + 1}$, the line through $(a_0, \dots, a_n)$. The two views are dual. The dual map $\mathcal{L}^\vee \to \mathcal{O}_T^{n + 1}$ sends a local generator of $\mathcal{L}^\vee$ to the vector of the sections $s_i$ in the dual basis of $\mathcal{L}$. So $\mathcal{L}^\vee$ is locally the line spanned by a unimodular vector. We use this view, since then the points are subspaces.

::: definition def:fop-grassmannian (Grassmannian functor)
Let $0 \le r \le n$. A submodule $\mathcal{W} \subseteq \mathcal{O}_T^n$ is *locally a direct summand of rank* $r$ if $T$ has an open cover by sets $V$ such that $\mathcal{W}|_V$ is free of rank $r$ and $\mathcal{O}_V^n = \mathcal{W}|_V \oplus \mathcal{W}'$ with a free submodule $\mathcal{W}'$. Let $\operatorname{Gr}(r, n)(T)$ be the set of these submodules. A morphism $g : T' \to T$ sends $\mathcal{W}$ to $g^\ast\mathcal{W}$. The **Grassmannian scheme** $\operatorname{Gr}(r, n)$ is the scheme that represents this functor. It exists by @thm:fop-grassmannian.
:::

::: lean def:fop-grassmannian
:::

The pullback is defined because of the direct sum: $g^\ast\mathcal{O}_T^n = \mathcal{O}_{T'}^n$ is the direct sum of the pullbacks, so $g^\ast\mathcal{W}$ is again a submodule. It is enough to ask that $\mathcal{O}_T^n/\mathcal{W}$ is locally free of rank $n - r$. Then the quotient map splits locally, and $\mathcal{W}$ is locally a direct summand, so it is locally free too (@prop:flt-projective). The $K$-valued points for a field $K$ are the subspaces of dimension $r$ in $K^n$, as in G7 (@def:grsm-variety).

::: pitfall pit:fop-submodule (A free submodule need not be a point)
Let $W = 2\mathbb{Z} \subseteq \mathbb{Z}$. It is free of rank $1$, but the map $W/2W \to \mathbb{Z}/2$ is $0$. So over $\mathbb{F}_2$ the submodule disappears. In the same way $\mathbb{Z}(2, 4)$ is no point of $\operatorname{Gr}(1, 2)(\mathbb{Z})$, but $\mathbb{Z}(1, 2)$ is one.
:::

By the duality above, $\mathbb{P}^n = \operatorname{Gr}(1, n + 1)$ in this convention. Many books, and Mathlib, take locally free quotients of rank $r$ as the points of the Grassmannian. The dictionary is $\mathcal{W} \mapsto \mathcal{O}_T^n/\mathcal{W}$, which changes $r$ into $n - r$.

## The scheme of all planes

For a set $I \subseteq \{ 1, \dots, n \}$ with $r$ elements let $\pi_I : \mathcal{O}_T^n \to \mathcal{O}_T^I$ be the projection to the coordinates in $I$. If $w_1, \dots, w_r$ is a local basis of $\mathcal{W}$, written as the columns of an $n \times r$ matrix, then $p_I(\mathcal{W})$ denotes the determinant of the $r$ rows in $I$. These are the *Plücker coordinates*. Another basis multiplies all of them by the same unit.

::: theorem thm:fop-grassmannian (The Grassmannian is a scheme) {lean="none: Mathlib has no Grassmannian as a scheme"}
Let $0 \le r \le n$.

1. The functor $\operatorname{Gr}(r, n)$ is represented by a scheme over $\mathbb{Z}$. It has an open cover by $\binom{n}{r}$ sets $U_I \cong \mathbb{A}^{r(n - r)}_{\mathbb{Z}}$, one for each $I$.
2. The scheme $\operatorname{Gr}(r, n)$ is smooth of relative dimension $r(n - r)$ and proper over $\operatorname{Spec}\mathbb{Z}$.
3. The rule $\mathcal{W} \mapsto \Lambda^r\mathcal{W}$ is a closed immersion $\operatorname{Gr}(r, n) \to \mathbb{P}^N_{\mathbb{Z}}$ with $N = \binom{n}{r} - 1$, the *Plücker embedding*.
:::

::: proof
1. *Sheaf.* Submodules $\mathcal{W}_i$ of $\mathcal{O}_{T_i}^n$ that agree on the overlaps are the restrictions of exactly one submodule of $\mathcal{O}_T^n$, and to be locally a direct summand is a local condition.

   *Charts.* Let $\operatorname{Gr}_I(T)$ be the set of the $\mathcal{W}$ such that $\pi_I|_{\mathcal{W}} : \mathcal{W} \to \mathcal{O}_T^I$ is an isomorphism. In a local basis this map has a matrix with the determinant $p_I(\mathcal{W})$. So it is an isomorphism exactly over the open set $T_I$ on which $p_I(\mathcal{W})$ is a unit. For $g : T' \to T$ the function $p_I(g^\ast\mathcal{W})$ is the pullback of $p_I(\mathcal{W})$, and it is a unit exactly when $g(T') \subseteq T_I$. So $\operatorname{Gr}_I$ is an open subfunctor.

   Let $\mathcal{W} \in \operatorname{Gr}_I(T)$, and let $I'$ be the complement of $I$. The inverse of $\pi_I|_{\mathcal{W}}$ sends $u \in \mathcal{O}_T^I$ to a vector with the coordinates $u$ in $I$ and $Xu$ in $I'$, for a matrix $X$ of size $(n - r) \times r$ over $\Gamma(T, \mathcal{O}_T)$. So $\mathcal{W}$ is the graph of $X$. Conversely, the graph of each such matrix is free of rank $r$, and $\mathcal{O}_T^{I'}$ is a complement. Hence $\operatorname{Gr}_I(T) = \Gamma(T, \mathcal{O}_T)^{r(n - r)}$, and $\mathbb{A}^{r(n - r)}_{\mathbb{Z}}$ represents $\operatorname{Gr}_I$.

   *Cover.* A subspace of dimension $r$ in $K^n$ has a matrix of rank $r$, so some $p_I$ is not $0$. By @lem:fop-field-test the $\operatorname{Gr}_I$ cover, and @thm:fop-representable gives the scheme.
2. The charts are affine spaces, so the scheme is smooth of relative dimension $r(n - r)$ (@def:smo-smooth). For properness we use @thm:vlc-proper. There are finitely many charts of finite type, and $U_I \cap U_J$ is the set $D(p_J)$ in the affine scheme $U_I$, so it is quasi-compact. Hence $\operatorname{Gr}(r, n)$ is of finite type and quasi-separated. Let $R$ be a [[valuation-ring|valuation ring]] with the field of fractions $K$ and the valuation $v$, and let $W_K \subseteq K^n$ be a subspace of dimension $r$. We need exactly one $W \in \operatorname{Gr}(r, n)(R)$ that spans $W_K$ over $K$.

   *Existence.* Let $M$ be an $n \times r$ matrix whose columns are a basis of $W_K$, with the minors $p_J$. Choose $I$ such that $v(p_I)$ is the least of all $v(p_J)$. Then $p_I \ne 0$. We change the basis and assume that the rows in $I$ form the identity matrix. This replaces $p_J$ by $p_J/p_I \in R$. The entry of $M$ in the row $l \notin I$ and the column $j$ is $\pm p_J/p_I$, where $J$ is $I$ with its $j$-th element replaced by $l$. So $M$ has entries in $R$, and its columns span the graph of a matrix over $R$. This is $W$.

   *Uniqueness.* We show $W = W_K \cap R^n$. The module $W$ is contained in the right side. If $x \in W_K \cap R^n$, then $ax \in W$ for some nonzero $a \in R$. The module $R^n/W$ is isomorphic to a submodule of $R^n$, so it has no torsion. Hence $x \in W$.
3. If $\mathcal{O}_V^n = \mathcal{W} \oplus \mathcal{W}'$, then $\Lambda^r\mathcal{W}$ is a direct summand of $\Lambda^r\mathcal{O}_V^n = \mathcal{O}_V^{N + 1}$. It is free of rank $1$, spanned by the vector of the $p_J(\mathcal{W})$. This is natural in $T$, so we get a morphism to $\operatorname{Gr}(1, N + 1) = \mathbb{P}^N_{\mathbb{Z}}$. To be a closed immersion is a local condition on $\mathbb{P}^N_{\mathbb{Z}}$. The preimage of the standard open set $D_+(p_I)$ is $U_I$, which is affine. So by @thm:fpr-closed-affine it is enough that the homomorphism $\mathbb{Z}[p_J/p_I] \to \mathbb{Z}[x_{lj}]$ to the ring of the chart $U_I$ is surjective. Each entry $x_{lj}$ is $\pm p_J/p_I$ for the set $J$ of part 2, so it is in the image.
:::

So $\operatorname{Gr}(r, n)$ is projective over $\mathbb{Z}$ (@def:prj-projective), and @thm:prj-projective-proper is a second proof that it is proper. A plane over $\mathbb{Q}$ has a reduction modulo every prime number: choose a basis over $\mathbb{Z}_{(p)}$ as in the proof. Over an algebraically closed field the points and the embedding are those of G7 (@thm:grsm-embedding), where the first index is $0$.

::: example ex:fop-gr24 (Planes in a space of dimension 4)
The scheme $\operatorname{Gr}(2, 4)$ has six charts of dimension $4$ (@fig:fop-grassmannian). In the chart $U_{12}$ a plane is spanned by the columns of
$$ \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ a & b \\ c & d \end{pmatrix} , \qquad p_{12} = 1, \quad p_{13} = b, \quad p_{14} = d, \quad p_{23} = -a, \quad p_{24} = -c, \quad p_{34} = ad - bc . $$ {#eq:fop-chart}
So $U_{12} \cap U_{13}$ is the set where the entry $b$ is a unit, and $U_{12} \cap U_{34}$ is the set where the matrix of $a, b, c, d$ is invertible. The coordinates satisfy $p_{12}p_{34} - p_{13}p_{24} + p_{14}p_{23} = 0$.

Over $\mathbb{F}_2$ each chart has $16$ points. A plane in $\mathbb{F}_2^4$ has $6$ bases, and there are $15 \cdot 14$ pairs of independent vectors. So there are $15 \cdot 14/6 = 35$ planes. Over $\mathbb{F}_3$ there are $80 \cdot 78/48 = 130$.
:::

::: figure fig:fop-grassmannian {fig=g13-fop-grassmannian width=0.95}
The six charts of $\operatorname{Gr}(2, 4)$. Over $\mathbb{F}_2$ each has $16$ points. Two charts whose index sets share one number have $8$ common points. Two charts with disjoint index sets have $6$, the invertible matrices of size $2$.
:::

## Projective bundles

A family of vector spaces over $S$ is a locally free sheaf $\mathcal{E}$. We can form the projective space of each fibre, all at once.

::: definition def:fop-projective-bundle (Projective bundle) {lean="none: Mathlib has no projective bundles"}
Let $\mathcal{E}$ be a locally free sheaf of finite rank on $S$. The **projective bundle** $\mathbb{P}(\mathcal{E})$ is the $S$-scheme that represents the functor
$$ (t : T \to S) \mapsto \{ \text{quotients } t^\ast\mathcal{E} \to \mathcal{L} \text{ with } \mathcal{L} \text{ invertible} \} . $$ {#eq:fop-projective-bundle}
:::

It exists. The functor is a Zariski sheaf, since a quotient is given by its kernel. If $\mathcal{E}$ is free of rank $n + 1$ over an open set $S_i$, then over $S_i$ the functor is @eq:fop-projective-space, and $\mathbb{P}^n_{S_i}$ represents it. Now @cor:fop-local-base applies. The identity of $\mathbb{P}(\mathcal{E})$ is a universal quotient, and its line bundle is called $\mathcal{O}(1)$. The Éléments construct the same scheme as the relative $\operatorname{Proj}$ of the symmetric algebra of $\mathcal{E}$.

::: pitfall pit:fop-bundle (Lines or hyperplanes)
Let $s \in S$ be a point with $\kappa(s) = k$ and let $E$ be the fibre of $\mathcal{E}$ at $s$. The $k$-points of $\mathbb{P}(\mathcal{E})$ over $s$ are the quotients $E \to k$ up to factors. These are the hyperplanes in $E$, and the lines in the dual space of $E$. Other books write $\mathbb{P}(\mathcal{E})$ for the bundle of the lines in $\mathcal{E}$, which is our $\mathbb{P}(\mathcal{E}^\vee)$. For $\mathcal{E} = \mathcal{O}_S^{n + 1}$ the standard basis hides the difference.
:::

::: check chk:fop-grassmannian
1. How many charts has $\operatorname{Gr}(2, 5)$, and what is its relative dimension? Which other Grassmannian of subspaces of $K^5$ has the same numbers?
2. Is $\mathbb{Z}(2, 3)$ a point of $\operatorname{Gr}(1, 2)(\mathbb{Z})$? Is $\mathbb{Z}(4, 6)$ one?
3. Let $W_K \subseteq \mathbb{Q}^2$ be spanned by $(4, 6)$. Find the line in $\mathbb{F}_2^2$ to which it reduces.
4. Where does the proof that $\operatorname{Gr}_I$ is open fail if $\mathcal{W}$ is only a submodule and not a direct summand?
:::
