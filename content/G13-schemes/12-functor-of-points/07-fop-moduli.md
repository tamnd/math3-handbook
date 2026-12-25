---
title: Families as a functor
---

## Points on a line

What is a family of $n$ points on a line? Two points can come together, so sets are not enough. We take closed subschemes that stay of degree $n$. For a scheme $T$ let $F_n(T)$ be the set of the closed subschemes $Z \subseteq \mathbb{A}^1_T$ such that $\pi : Z \to T$ is finite and $\pi_\ast\mathcal{O}_Z$ is locally free of rank $n$. A base change keeps these conditions, so $F_n$ is a functor.

::: proposition prop:fop-points-on-line (Points on a line are polynomials) {lean="none: the proof is long and is left to a later pass"}
For every ring $A$ each element of $F_n(\operatorname{Spec} A)$ is $\operatorname{Spec} A[x]/(f)$ for exactly one monic polynomial
$$ f = x^n - c_1x^{n - 1} + c_2x^{n - 2} - \dots + (-1)^nc_n . $$ {#eq:fop-monic}
So $\mathbb{A}^n$ with the coordinates $c_1, \dots, c_n$ represents $F_n$.
:::

::: proof
If $f$ is monic of degree $n$, then $A[x]/(f)$ is free with the basis $1, x, \dots, x^{n - 1}$, by division with remainder. So it gives an element of $F_n(\operatorname{Spec} A)$.

Conversely, let $Z = \operatorname{Spec} B$ with $B = A[x]/J$ be an element. Consider the map $\varphi : A^n \to B$, $(a_i) \mapsto \sum_{i < n} a_ix^i$, and a prime $\mathfrak{p}$ of $A$ with residue field $\kappa$. The ring $B \otimes_A \kappa$ is a quotient of $\kappa[x]$ of dimension $n$, so it is $\kappa[x]/(g)$ with $\deg g = n$. Hence $\varphi \otimes \kappa$ is onto. The cokernel of $\varphi$ is finitely generated, and by Nakayama's lemma its localization at each $\mathfrak{p}$ is $0$. So $\varphi$ is onto. Locally on $\operatorname{Spec} A$ the module $B$ is free of rank $n$, and $\varphi$ is a square matrix $M$. Since $\varphi$ is onto, there is a matrix $N$ with $MN = 1$. So $\det M$ is a unit, and $\varphi$ is an isomorphism.

Therefore $x^n$ is in $B$ exactly one combination of $1, \dots, x^{n - 1}$ with coefficients in $A$. This gives exactly one monic $f \in J$ of degree $n$. The map $A[x]/(f) \to B$ sends a basis to a basis. So it is an isomorphism, and $J = (f)$.

A homomorphism $A \to A'$ sends $f$ to the polynomial of the pullback of $Z$. For any $T$ the polynomials on the affine open sets agree on smaller ones, because they are unique. So they glue to $n$ functions $c_1, \dots, c_n$ on $T$, that is, to a morphism $T \to \mathbb{A}^n$.
:::

The proof needs no Noetherian ring. For points $a_1, \dots, a_n \in A$ and $f = \prod (x - a_i)$ the number $c_i$ is the $i$-th [[elementary-symmetric-polynomial|elementary symmetric polynomial]] of the $a_j$. So the order of the points does not matter, and the coordinates forget it. @fig:fop-line-points shows a family of three points.

::: figure fig:fop-line-points {fig=g13-fop-line-points width=0.95}
Three points with the sum $0$ move on a line and meet at the time $t = 0$. Right: the polynomial $x^3 + c_2x - c_3$ of the three points as a point of the plane $c_1 = 0$ in $\mathbb{A}^3$. On the curve $4c_2^3 + 27c_3^2 = 0$ two of the points are equal.
:::

::: example ex:fop-two-points (Two points)
For $n = 2$ we write $f = x^2 - sx + p$ with the sum $s$ and the product $p$. The two points are equal on the curve $s^2 = 4p$. Over $k[\varepsilon]$ the double point $x^2 = 0$ has many small motions. For $f = x^2 - \varepsilon x$ one point stays and the other one moves with speed $1$, since $f = x(x - \varepsilon)$. For $f = x^2 - \varepsilon$ the sum does not change, and no $a \in k[\varepsilon]$ has $f(a) = 0$. The tangent space of $\mathbb{A}^2$ at this point has dimension $2$.
:::

## The Hilbert functor

The same question makes sense for subschemes of any space.

::: definition def:fop-hilbert (Hilbert functor) {lean="none: Mathlib has no Hilbert functor"}
Let $X$ be an $S$-scheme. The **Hilbert functor** of $X$ over $S$ sends an $S$-scheme $T$ to the set of the closed subschemes $Z \subseteq X_T$ that are flat, proper and of finite presentation over $T$, with the pullback of subschemes.
:::

Flatness is what keeps the fibres $Z_t$ together, as we saw in Chapter 11. For a closed subscheme of $\mathbb{P}^n_T$ that is flat over a locally Noetherian $T$, the Hilbert polynomial of the fibres is locally constant (@thm:flm-hilbert). So the functor falls into parts, one for each polynomial.

::: theorem thm:fop-hilbert (Grothendieck, Hilbert schemes) {lean="none: stated here, not proved"}
Let $S$ be a Noetherian scheme and $X$ a closed subscheme of $\mathbb{P}^n_S$. On locally Noetherian $S$-schemes the Hilbert functor of $X$ over $S$ is represented by a disjoint union of schemes $\operatorname{Hilb}^P$, one for each Hilbert polynomial $P$. Each $\operatorname{Hilb}^P$ is projective over $S$.
:::

This is proved in [@grothendieck1961b, Section 3], and [@fantechi2005] has a proof with all details. The scheme is the *Hilbert scheme* of $X$. For linear subspaces of $\mathbb{P}^{n - 1}$ of dimension $r - 1$ it is the Grassmannian. For $P = 1$ it is $X$ itself, because a family of one point is a section.

## Line bundles have no such space

Line bundles on $X_T$ look like a similar example. But the first test of @thm:fop-representable fails.

::: proposition prop:fop-pic (The functor of line bundles is not a sheaf) {lean="none: the statement uses the Picard group of a scheme, which Mathlib does not have"}
Let $X$ be a nonempty scheme over a field $k$. The functor $T \mapsto \operatorname{Pic}(X_T)$ on $k$-schemes is not a Zariski sheaf. So no scheme represents it.
:::

::: proof
Let $T = \mathbb{P}^1_k$ with its cover $T = U_0 \cup U_1$, and $\mathcal{L} = q^\ast\mathcal{O}(1)$ for the projection $q : X_T \to T$. The restriction of $\mathcal{O}(1)$ to $U_i$ is trivial. So $\mathcal{L}$ and $\mathcal{O}_{X_T}$ have the same restrictions to $X_{U_0}$ and to $X_{U_1}$, up to isomorphism. We show that they are not isomorphic. Choose a point of $X$, and let $K$ be its residue field. It gives a morphism $\mathbb{P}^1_K \to X_T$ over $T$. The pullback of $\mathcal{L}$ is $\mathcal{O}(1)$ on $\mathbb{P}^1_K$, and this sheaf is not trivial by @cor:lbd-pic-pn. So $\mathcal{L}$ is not trivial.
:::

What went wrong? A line bundle has automorphisms, the units. We can glue trivial bundles with them and get a bundle that is not trivial. A common repair removes the bundles that come from $T$. If $X$ is projective and flat over a locally Noetherian scheme $S$, with integral geometric fibres and a section $S \to X$, then a scheme represents $T \mapsto \operatorname{Pic}(X_T)/\operatorname{Pic}(T)$ on locally Noetherian $S$-schemes. It is the *Picard scheme*, and Kleiman's part of [@fantechi2005] has the proof. For curves it falls into parts by the degree. In a flat projective family of curves over a locally Noetherian base the degree of a line bundle on the fibres is locally constant, because the Hilbert polynomials of $\mathcal{L}$ and $\mathcal{O}$ are [@hartshorne1977, Section III.9].

## Moduli

::: definition def:fop-moduli (Fine moduli space)
Let $F$ be a functor that sends a scheme $T$ to the set of the isomorphism classes of families over $T$ of some kind of objects. A scheme $M$ with an isomorphism $h_M \cong F$ is a **fine moduli space** for these objects. The family over $M$ that belongs to $\operatorname{id}_M$ is the *universal family*.
:::

::: lean def:fop-moduli
:::

By the Yoneda lemma each family over $T$ is the pullback of the universal family along exactly one morphism $T \to M$. Grassmannians, projective spaces and Hilbert schemes are fine moduli spaces. Their objects are subobjects of a fixed object, or quotients, and such objects have no automorphisms.

::: example ex:fop-no-moduli (Curves of genus 0)
Let $F(T)$ be the set of the isomorphism classes of smooth projective $T$-schemes whose geometric fibres are isomorphic to $\mathbb{P}^1$. Suppose that a scheme $M$ represents $F$. By @prop:schm-points an element of $M(\mathbb{R})$ is a point $x$ with a homomorphism $\kappa(x) \to \mathbb{R}$. So the map $M(\mathbb{R}) \to M(\mathbb{C})$ is injective. But the conic $x^2 + y^2 + z^2 = 0$ and $\mathbb{P}^1_{\mathbb{R}}$ are not isomorphic over $\mathbb{R}$, and over $\mathbb{C}$ they are (@ex:flm-conic). So there is no fine moduli space.
:::

The two real curves differ by the automorphism of $\mathbb{P}^1_{\mathbb{C}}$ that glues them (@ex:flm-conic). For every $g$ there are curves of genus $g$ with automorphisms, and the same problem comes back. The theory of *stacks* keeps the automorphisms as a part of the data (G23).

::: check chk:fop-moduli
1. Which family over $T = \operatorname{Spec} k[t]$ belongs to the morphism $T \to \mathbb{A}^2$, $s = 0$, $p = -t$? Describe the fibres over $t = 0$ and $t = 1$.
2. Why is the closed subscheme $tx = 1$ of $\mathbb{A}^1_T$ over $T = \operatorname{Spec} k[t]$ not an element of any $F_n(T)$?
3. Does @prop:fop-pic hold for $X = \operatorname{Spec} k$? What is the quotient $\operatorname{Pic}(X_T)/\operatorname{Pic}(T)$ then?
4. Show that there is no fine moduli space for locally free sheaves of rank $2$, up to isomorphism.
:::
