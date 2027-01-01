---
title: The Lie algebra
---

The tangent space $T_eG$ of G7 (@def:tspc-tangent) carries a bracket, since it is the Lie algebra of a group scheme. We compute it for the classical groups, and we show that its dimension is $\dim G$.

## Dual numbers and tangent vectors

Let $X \subseteq k^N$ be closed, $p \in X$ and $v \in k^N$. For a polynomial $f$ the Taylor expansion and $\varepsilon^2 = 0$ give
$$ f(p + \varepsilon v) = f(p) + \varepsilon \, d_pf(v) \quad \text{in } k[\varepsilon] . $$ {#eq:lnag-taylor}
The same holds for $f = g/h$ with $h(p) \neq 0$, since $1/(a + \varepsilon b) = a^{-1} - \varepsilon ba^{-2}$. So $v \in T_pX$ exactly when $f(p + \varepsilon v) = 0$ for all $f$ in the ideal of $X$. For a morphism $\varphi$ given by such functions, @eq:lnag-taylor shows that $\varphi(p + \varepsilon v) = \varphi(p) + \varepsilon \, d_p\varphi(v)$.

A derivation $D \colon k[G] \to k_e$ extends to the local ring at $e$ by the quotient rule, in exactly one way. So the derivations at $e$ of @thm:tspc-cotangent are the elements of $\operatorname{Der}_k(k[G], k_e)$, and $T_eG \cong \operatorname{Der}_k(k[G], k_e)$. By @thm:agsc-lie-algebra this space is the Lie algebra of the smooth group scheme with the algebra $k[G]$.

::: definition def:lnag-lie-algebra (Lie algebra of an algebraic group) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
The **Lie algebra of an algebraic group** $G$ is $\mathfrak{g} = \operatorname{Lie}(G) = T_eG = \operatorname{Der}_k(k[G], k_e)$, with the bracket @eq:agsc-bracket of the left invariant derivations.
:::

By @thm:agsc-points, $\operatorname{Lie}(G)$ is the Lie algebra of the group scheme of $G$. For a homomorphism $\varphi$ the differential $d\varphi = d_e\varphi$ of @def:tspc-differential is $D \mapsto D \circ \varphi^*$, the map of @thm:agsc-lie-algebra.

## The main theorem

::: theorem thm:lnag-lie-algebra (The Lie algebra of a linear algebraic group) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group.

1. Let $G \subseteq \mathrm{GL}_n$ be closed, with the ideal $J_G \subseteq k[\mathrm{GL}_n]$. Then $\operatorname{Lie}(G)$ is the set of the $X \in \mathfrak{gl}_n$ with $d_1f(X) = 0$ for all $f \in J_G$, that is, with $f(1 + \varepsilon X) = 0$ for all $f \in J_G$. The bracket is $[X, Y] = XY - YX$.
2. $\dim \operatorname{Lie}(G) = \dim G$.
3. A homomorphism $\varphi \colon G \to H$ gives a homomorphism of Lie algebras $d\varphi \colon \operatorname{Lie}(G) \to \operatorname{Lie}(H)$, and $d(\varphi \circ \psi) = d\varphi \circ d\psi$.
4. For a closed subgroup $H \subseteq G$, the differential of the inclusion identifies $\operatorname{Lie}(H)$ with a Lie subalgebra of $\operatorname{Lie}(G)$. It is equal to $\operatorname{Lie}(G)$ exactly when $H^\circ = G^\circ$.
:::

*Plan of the proof.* Parts 1 and 3 restate @thm:agsc-lie-algebra for the group scheme of $G$. For part 2, the smooth points of $G$ form a nonempty open set, and translations move them to $e$. Part 4 compares dimensions by part 2.

::: proof
1. The ideal $J_G$ is the kernel of the map of Hopf algebras $k[\mathrm{GL}_n] \to k[G]$ (@thm:agsc-points), so it is a Hopf ideal, and the group scheme of $G$ is the closed subgroup scheme of $\mathrm{GL}_n$ with the ideal $J_G$ (@prop:tnag-closed). By @thm:agsc-lie-algebra, part 3, $X \in \mathfrak{gl}_n$ gives the point $1 + \varepsilon X$, with the derivation $D_X(f) = d_1f(X)$ by @eq:lnag-taylor, and the bracket $XY - YX$. By part 4 of the same theorem, $\operatorname{Lie}(G)$ is the Lie subalgebra of the $D_X$ with $D_X(J_G) = 0$.
2. The smooth points of $G$ form a nonempty open set by @thm:tspc-smooth-dense. Let $g$ be a smooth point. The map $\lambda \colon x \mapsto g^{-1}x$ is an isomorphism of varieties with $\lambda(g) = e$. It maps the components through $g$ onto the components through $e$, so $\dim_g G = \dim_e G$. By @prop:tspc-chain, applied to $\lambda$ and to its inverse, $d_g\lambda \colon T_gG \to T_eG$ is bijective. So $e$ is a smooth point (@def:tspc-smooth): $\dim T_eG = \dim_e G$. The only component through $e$ is $G^\circ$, so $\dim_e G = \dim G^\circ = \dim G$.
3. By @thm:agsc-points, $\varphi$ is a homomorphism of group schemes. By @thm:agsc-lie-algebra, part 4, $d\varphi(D) = D \circ \varphi^*$ is a homomorphism of Lie algebras. Since $(\varphi \circ \psi)^* = \psi^* \circ \varphi^*$, we get $d(\varphi \circ \psi)(D) = D \circ \psi^* \circ \varphi^* = d\varphi(d\psi(D))$.
4. Let $\iota \colon H \to G$ be the inclusion. Its pullback $\iota^*$ is onto with the kernel $J_H$. So $d\iota(D) = D \circ \iota^*$ is injective, with the image of the $D$ that vanish on $J_H$, a Lie subalgebra by part 3. If $H^\circ = G^\circ$, then $\dim H = \dim G$, and the two Lie algebras have the same dimension by part 2, so they are equal. Conversely, if they are equal, then $\dim H = \dim G$ by part 2. Then $H^\circ \subseteq G^\circ$ are irreducible closed sets of the same dimension, so $H^\circ = G^\circ$.
:::

The proof of part 2 shows that $e$ is a smooth point, and translations then show that each point of $G$ is smooth: a group has no singular points. For the group scheme of @thm:agsc-points this is @prop:agsc-smooth, with $\dim \mathcal{O}(G) = \dim G$.

## The classical groups

::: example ex:lnag-lie-classical (Lie algebras of the classical groups)
By @thm:lnag-lie-algebra, part 1, we compute $\operatorname{Lie}(G)$ from the ideal of $G$.

- $\det(1 + \varepsilon X) = 1 + \varepsilon \operatorname{tr} X$ and $\det - 1 \in J_{\mathrm{SL}_n}$, so $\operatorname{Lie}(\mathrm{SL}_n) \subseteq \mathfrak{sl}_n$, the matrices of trace $0$. Both have dimension $n^2 - 1$ (@exr:vdim-sl and part 2), so $\operatorname{Lie}(\mathrm{SL}_n) = \mathfrak{sl}_n$ in every characteristic (@ex:tspc-sl).
- The ideal of $B_n$ in $k[\mathrm{GL}_n]$ is generated by the $x_{ij}$ with $i > j$, since the quotient $k[x_{ij} : i \le j][1/x_{11} \cdots x_{nn}]$ is a domain. So $\operatorname{Lie}(B_n) = \mathfrak{b}_n$, the upper triangular matrices. In the same way $\operatorname{Lie}(U_n) = \mathfrak{n}_n$, the strictly upper triangular matrices, and $\operatorname{Lie}(D_n)$ is the space of the diagonal matrices (@exr:lnag-lie-diagonal).
- For $\mathrm{GL}_n$ itself the ideal is $0$, and $\operatorname{Lie}(\mathrm{GL}_n) = \mathfrak{gl}_n$.
:::

::: example ex:lnag-lie-b2 (The bracket on $\operatorname{Lie}(B_2)$)
Let $X, Y \in \mathfrak{b}_2$ have the rows $(a, b), (0, d)$ and $(a', b'), (0, d')$. Then
$$ XY - YX = \begin{pmatrix} 0 & (a - d)b' - (a' - d')b \\ 0 & 0 \end{pmatrix} . $$
So $[\mathfrak{b}_2, \mathfrak{b}_2] \subseteq \mathfrak{n}_2$, and for $a \neq d$ the map $\operatorname{ad} X$ maps $\mathfrak{n}_2$ onto itself. This is the Lie algebra form of the fact that $(B_2, B_2) = U_2$ (@exr:lnag-borel-derived).
:::

For the orthogonal and the symplectic groups we do not prove here that the defining equations generate the ideal of the group. Let $\mathrm{O}(q_n)$ also denote the group scheme whose ideal is generated by the coefficients of $q_n(gx) - q_n(x)$. For $g = 1 + \varepsilon X$ we get $q_n(x + \varepsilon Xx) = q_n(x) + \varepsilon \, b(x, Xx)$. So its Lie algebra is
$$ \{ X \in \mathfrak{gl}_n : b(x, Xx) = 0 \text{ for all } x \} . $$ {#eq:lnag-lie-orthogonal}
For $\operatorname{char} k \neq 2$ and the matrix $B$ of $b$ this is $\{ X : X^{\mathsf T}B + BX = 0 \}$, of dimension $n(n - 1)/2$. In the same way the Lie algebra of the group scheme $\mathrm{Sp}_{2m}$ is $\mathfrak{sp}_{2m} = \{ X : X^{\mathsf T}J_m + J_mX = 0 \}$, of dimension $m(2m + 1)$. These are the orthogonal and the symplectic Lie algebras of A9 (@sec:lalg-classical).

The package `examples/A11/lie` computes these dimensions as $n^2$ minus the rank of the matrix of the differentials at $1$ of the equations. Its tests check the following values over $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$.

| $n$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{SL}_n$ | $3$ | $8$ | $15$ | $24$ | $35$ |
| $\mathrm{O}(q_n)$, $p \neq 2$ | $1$ | $3$ | $6$ | $10$ | $15$ |
| $\mathrm{O}(q_n)$, $p = 2$ | $1$ | $4$ | $6$ | $11$ | $15$ |
| $\mathrm{Sp}_n$, $n$ even | $3$ | | $10$ | | $21$ |

In characteristic $0$ the group scheme $\mathrm{O}(q_n)$ is smooth by @thm:agsc-cartier. So its ideal is the ideal of the variety $\mathrm{O}(q_n)$, and $\dim \mathrm{SO}_n = n(n-1)/2$ by @thm:lnag-lie-algebra. The same argument gives $\dim \mathrm{Sp}_{2m} = m(2m + 1)$. For $p = 2$ and $n$ odd the value is $n(n - 1)/2 + 1$, one more than in characteristic $0$. In characteristic $p$ the Lie algebra of the variety lies in @eq:lnag-lie-orthogonal, since its ideal contains the equations. That $\dim \mathrm{SO}_n = n(n-1)/2$ also holds for $p > 1$ is not proved in this chapter.

@fig:lnag-tangent shows part 1 of @thm:lnag-lie-algebra for a slice of $\mathrm{SL}_2$: the tangent directions at $1$ are the matrices of trace $0$.

::: figure fig:lnag-tangent {fig=a11-lnag-tangent width=0.6}
The symmetric matrices with the rows $(w + z, b)$ and $(b, w - z)$ in $\mathrm{SL}_2(\mathbb{R})$ form the surface $S$: $w^2 = 1 + z^2 + b^2$. Its tangent plane at $1$ is $w = 1$, the translate by $1$ of the symmetric matrices of trace $0$.
:::

## The Lie algebra of an intersection

For closed subgroups $H, K \subseteq G$ we have $\operatorname{Lie}(H \cap K) \subseteq \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ by part 4. Equality can fail.

::: example ex:lnag-strict (Two curves with the same tangent)
Let $p > 1$, $G = \mathbb{G}_a^2$ with the coordinates $x, y$, $H = \{(x, x^p)\}$ and $K = \{(x, 0)\}$. Both are closed subgroups, with the ideals $J_H = (y - x^p)$ and $J_K = (y)$. A tangent vector at $0$ is $D = a\,\partial_x + b\,\partial_y$, and $D(y - x^p) = b - px^{p-1}a$ at $0$, which is $b$. So $\operatorname{Lie}(H) = \operatorname{Lie}(K) = k \times 0$. But $H \cap K = \{(x, 0) : x^p = 0\} = \{0\}$, so $\operatorname{Lie}(H \cap K) = 0$ (@fig:lnag-strict). The algebra $k[x, y]/(J_H + J_K) = k[x]/(x^p)$ has the nonzero nilpotent element $x$; Section 2.8 explains the failure with it.
:::

::: figure fig:lnag-strict {fig=a11-lnag-strict width=0.6}
The subgroups $H$: $y = x^p$ and $K$: $y = 0$ of $\mathbb{G}_a^2$, drawn with the exponent $3$. They meet only at $0$, and they have the same tangent line there, so $\operatorname{Lie}(H) = \operatorname{Lie}(K)$.
:::

::: check chk:lnag-lie-algebra
1. Find $\operatorname{Lie}(\mathbb{G}_m)$ for $\mathbb{G}_m = \mathrm{GL}_1$.
2. Let $n \ge 1$. Find $\operatorname{Lie}$ of the finite group $\mu_n = \{ t : t^n = 1 \}$ of points, in every characteristic.
3. Find the Lie algebra of the closed subgroup of the matrices $\operatorname{diag}(t, t^2)$ of $\mathrm{GL}_2$.
:::
