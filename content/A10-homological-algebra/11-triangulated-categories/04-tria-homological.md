---
title: Homological functors
---

## Two kinds of functors

::: definition def:tria-homological (Homological and triangulated functors)
Let $\mathcal{T}$ and $\mathcal{T}'$ be triangulated categories.

1. An additive functor $H$ from $\mathcal{T}$ to an abelian category is a **homological functor** if $H(X) \to H(Y) \to H(Z)$ is exact for each distinguished triangle $X \to Y \to Z \to X[1]$.
2. A **triangulated functor** is an additive functor $F\colon \mathcal{T} \to \mathcal{T}'$ with a natural isomorphism $\varphi_X\colon F(X[1]) \to F(X)[1]$, such that $(Fu,\ Fv,\ \varphi_X \circ Fw)$ is distinguished for each distinguished triangle $(u, v, w)$.
:::

::: lean def:tria-homological
:::

By TR2 a homological functor gives a long exact sequence
$$ \cdots \to H(X[n]) \to H(Y[n]) \to H(Z[n]) \to H(X[n+1]) \to \cdots . $$ {#eq:tria-homological}
The functors $\operatorname{Hom}(W, -)$ are homological by @prop:tria-long-exact. The functor $H^0$ on $\mathsf{K}(\mathcal{A})$ is homological by @prop:lexh-cone-sequence, for an abelian category $\mathcal{A}$, and $H^0(C[n]) = H^n(C)$. An additive functor $F\colon \mathcal{A} \to \mathcal{B}$ gives a triangulated functor $\mathsf{K}(\mathcal{A}) \to \mathsf{K}(\mathcal{B})$ with $\varphi = 1$, because it sends cones to cones. It need not be exact.

## Adjoints

Between abelian categories a right adjoint of an exact functor is only left exact. Between triangulated categories nothing is lost.

::: theorem thm:tria-adjoint (Adjoints are triangulated)
Let $F\colon \mathcal{S} \to \mathcal{T}$ be a triangulated functor with a right adjoint $G$. Then $G$ is a triangulated functor, with natural isomorphisms $\psi_T\colon G(T[1]) \to G(T)[1]$. The same holds for a left adjoint.
:::

::: proof
$G$ is additive, since the bijections of the adjunction respect sums. Write $h^\flat\colon S \to GT$ for the transpose of $h\colon FS \to T$, and $\varepsilon_T\colon FGT \to T$ for the counit (@def:adj-unit-counit).

*The shift.* Let $\chi_T\colon G(T)[1] \to G(T[1])$ be the transpose of $\varepsilon_T[1] \circ \varphi_{GT}\colon F(G(T)[1]) \to T[1]$. It is natural in $T$. For $h\colon FS \to T$ the transpose of $h[1] \circ \varphi_S\colon F(S[1]) \to T[1]$ is $\chi_T \circ h^\flat[1]$, because
$$ \varepsilon_T[1] \circ \varphi_{GT} \circ F(h^\flat[1]) = \bigl(\varepsilon_T \circ F(h^\flat)\bigr)[1] \circ \varphi_S = h[1] \circ \varphi_S . $$
So the composition with $\chi_T$ is the bijection
$$ \operatorname{Hom}(S[1], G(T)[1]) \cong \operatorname{Hom}(FS, T) \cong \operatorname{Hom}(F(S[1]), T[1]) \cong \operatorname{Hom}(S[1], G(T[1])) . $$
Every object of $\mathcal{S}$ is an $S[1]$. So $\chi_T$ is an isomorphism, and we put $\psi_T = \chi_T^{-1}$.

*Triangles.* Let $X \xrightarrow{u} Y \xrightarrow{v} Z \xrightarrow{w} X[1]$ be distinguished in $\mathcal{T}$. Choose a distinguished triangle
$$ GX \xrightarrow{\ Gu\ } GY \xrightarrow{\ v'\ } C \xrightarrow{\ w'\ } G(X)[1] . $$
$F$ sends it to a distinguished triangle in $\mathcal{T}$. Since $\varepsilon_Y F(Gu) = u\varepsilon_X$, TR3 gives a $c\colon FC \to Z$ with
$$ c\,F(v') = v\varepsilon_Y, \qquad wc = \varepsilon_X[1]\,\varphi_{GX}\,F(w') . $$ {#eq:tria-adjoint}
We take transposes. The first equation becomes $c^\flat v' = Gv$. In the second one the left side becomes $G(w)c^\flat$ and the right side $\chi_X w'$. So $\psi_X G(w) c^\flat = w'$, and $(1, 1, c^\flat)$ is a morphism of triangles
$$ (Gu, v', w') \longrightarrow (Gu,\ Gv,\ \psi_X G(w)) . $$

We show that $c^\flat$ is an isomorphism. Apply $\operatorname{Hom}(S, -)$. The first triangle gives an exact sequence. By the adjunction and $\psi$ the second one gives the sequence @eq:tria-hom-out for $W = FS$ and the triangle $(u, v, w)$. It is exact too. By the five lemma $\operatorname{Hom}(S, c^\flat)$ is bijective for each $S$, so $c^\flat$ is an isomorphism. By TR1 the second triangle is distinguished.

The opposite category of a triangulated category is triangulated, with the inverse shift. So the statement for a left adjoint follows.
:::

::: lean thm:tria-adjoint
:::

## Compact objects

::: definition def:tria-compact (Compact objects and generators) {lean="none: Mathlib has no compact objects of a triangulated category"}
Let $\mathcal{T}$ be a triangulated category with all coproducts. An object $C$ is a **compact object** if the map
$$ \bigoplus_i \operatorname{Hom}(C, X_i) \to \operatorname{Hom}\Bigl(C, \bigoplus_i X_i\Bigr) $$
is bijective for each family $(X_i)$. A set $\mathcal{G}$ of objects *generates* $\mathcal{T}$ if $X = 0$ is the only object with $\operatorname{Hom}(G, X[n]) = 0$ for all $G \in \mathcal{G}$ and all $n$.
:::

In $\mathsf{K}(\mathsf{Ab})$ we have $\operatorname{Hom}(\mathbb{Z}, X[n]) = H^n(X)$, and cohomology commutes with direct sums. So $\mathbb{Z}$ is a compact object. It does not generate $\mathsf{K}(\mathsf{Ab})$: the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2$ is acyclic, but not contractible. Chapter 12 makes all acyclic complexes zero, and then $\mathbb{Z}$ generates.

## The group of a triangulated category

::: definition def:tria-k0 (Grothendieck group) {lean="none: Mathlib has no the Grothendieck group of a triangulated category"}
Let $\mathcal{T}$ be a triangulated category whose isomorphism classes form a set. The *Grothendieck group* $K_0(\mathcal{T})$ is the abelian group with one generator $[X]$ for each isomorphism class and one relation $[Y] = [X] + [Z]$ for each distinguished triangle $X \to Y \to Z \to X[1]$.
:::

The triangle of $1_X$ gives $[0] = 0$. The triangle $X \to 0 \to X[1] \to X[1]$ gives $[X[1]] = -[X]$.

::: example ex:tria-k0 (Bounded complexes of free abelian groups)
Let $\mathcal{T}$ be $\mathsf{K}^b$ of the category of finitely generated free abelian groups. Then $K_0(\mathcal{T}) \cong \mathbb{Z}$, by the Euler characteristic $\chi(C) = \sum_i (-1)^i \operatorname{rank} C^i$.

The number $\chi(C)$ is also the alternating sum of the ranks of the $H^i(C)$, so it depends only on the isomorphism class. By @eq:lexh-cone, $\chi(\operatorname{cone}(f)) = \chi(B) - \chi(A)$. So $\chi$ is a homomorphism $K_0(\mathcal{T}) \to \mathbb{Z}$, and it sends $[\mathbb{Z}]$ to $1$. It remains to show that $[\mathbb{Z}]$ generates the group. Let $n$ be the last degree with $C^n \neq 0$. The terms $C^i$ with $i < n$ form a complex $C'$, and $C^n[-n] \to C \to C'$ is a degreewise split sequence. By @thm:lexh-split-cone it gives a distinguished triangle. So $[C] = [C'] + (-1)^n [C^n]$, and $[C] = \chi(C)[\mathbb{Z}]$ by induction.
:::

Some size condition is needed. If $\mathcal{T}$ has countable coproducts, then $X^{(\mathbb{N})} \cong X \oplus X^{(\mathbb{N})}$ gives $[X] = 0$ for each $X$.

::: check chk:tria-homological
1. Let $F\colon \mathcal{T} \to \mathcal{T}'$ be triangulated. Show that the objects $X$ with $F(X) = 0$ contain the third object of a triangle if they contain the other two.
2. Is a finitely generated free abelian group in degree $0$ a compact object of $\mathsf{K}(\mathsf{Ab})$? Is $\mathbb{Z}^{(\mathbb{N})}$?
3. Compute the class of $P_6$ in $K_0$ of @ex:tria-k0. Is $P_6 \cong 0$?
:::
