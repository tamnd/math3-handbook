---
title: Exercises
---

::: exercise exr:flm-integers {level=1}
Which of the rings $\mathbb{Z}[x]/(2x)$, $\mathbb{Z}[x]/(2x - 1)$ and $\mathbb{Z}[x]/(x^2 - 2)$ are flat over $\mathbb{Z}$? Which are faithfully flat?
:::

::: exercise exr:flm-two-points {level=1}
Find the flat limit for $t \to 0$ of the points $0$ and $t$ on the affine line over $k$, and of the $n$ points $0, t, 2t, \dots, (n - 1)t$ for $k = \mathbb{Q}$.
:::

::: exercise exr:flm-fibre-dimensions {level=1}
Compute the dimensions of the fibres over the closed points of $\mathbb{A}^2$ for the morphisms $(x, y) \mapsto (x, xy)$ and $(x, y) \mapsto (x^2, xy)$ from $\mathbb{A}^2$ to $\mathbb{A}^2$ over an algebraically closed field. Are these morphisms flat?
:::

::: exercise exr:flm-nodal-polynomial {level=1}
Let $F \in k[w, x, y]$ be a form of degree $d \ge 1$ with $F(1, 0, 0) = 0$, and let $I = (z^2, xz, yz, F) \subseteq k[w, x, y, z]$. Compute the Hilbert polynomial of $I$ without a flat family: count the multiples of $z$ first. Compare with @eq:flm-cubic-limit.
:::

::: exercise exr:flm-closed-open {level=2}
1. Let $i : Z \to X$ be a closed immersion that is flat and of finite presentation. Show that $i(Z)$ is open in $X$. Compare $I$ and $I^2$ for the ideal of an affine piece.
2. Show with the ring $\prod_{n \ge 1}\mathbb{F}_2$ of @exr:flt-not-projective that a flat closed immersion need not be open.
:::

::: exercise exr:flm-node {level=2}
Let $k$ be any field and $A = k[x, y]/(y^2 - x^2(x + 1))$. Show that $x \mapsto s^2 - 1$, $y \mapsto s^3 - s$ defines an injective finite homomorphism $A \to k[s]$, and that it is not flat.
:::

::: exercise exr:flm-three-points {level=2}
Find the flat limits for $t \to 0$ in the affine plane.

1. The three points $(0, 0)$, $(t, 0)$, $(0, t)$.
2. The three points $(0, 0)$, $(t, t^2)$, $(-t, t^2)$, for $\operatorname{char} k \neq 2$.

Are the two limits isomorphic as schemes?
:::

::: exercise exr:flm-generic-fibre {level=2}
Let $f : X \to S$ be a flat morphism of finite type, with $X \neq \varnothing$ and $S$ irreducible. Show that $f(X)$ contains the generic point of $S$. Do we need "finite type"? Give an example that shows that we need "flat".
:::

::: exercise exr:flm-squares {level=2}
Let $f : \mathbb{A}^2_k \to \mathbb{A}^2_k$, $(x, y) \mapsto (x^2, y^2)$, over any field $k$.

1. Show that $f$ is flat, and that $k[x, y]$ is free of rank $4$ over $k[x^2, y^2]$.
2. Describe the fibre over the origin. Where is $f$ smooth? Distinguish the case $\operatorname{char} k = 2$.
:::

::: exercise exr:flm-degree {level=3}
Let $f : X \to S$ be finite and flat, and let $S$ be connected and locally Noetherian.

1. Show that $f_\ast\mathcal{O}_X$ is locally free, and that $\deg f = \dim_{\kappa(s)}\Gamma(X_s, \mathcal{O}_{X_s})$ does not depend on $s$.
2. Show that $f$ is surjective if $X \neq \varnothing$, and that $f$ is an isomorphism if $\deg f = 1$.
:::

::: exercise exr:flm-sequence {level=3}
Let $A$, $B$, $M$ and $\mathfrak{m}$ be as in @lem:flm-slicing, and $b_1, \dots, b_r \in \mathfrak{n}$. A sequence is *regular* on a module $M'$ if $b_{i + 1}$ is injective on $M'/(b_1, \dots, b_i)M'$ for $0 \le i < r$.

1. Let the sequence be regular on $M/\mathfrak{m}M$. Show that it is regular on $M$, and that $M/(b_1, \dots, b_r)M$ is flat over $A$.
2. Conversely let the sequence be regular on $M$, and let $M/(b_1, \dots, b_i)M$ be flat over $A$ for all $i$. Show that the sequence is regular on $M/\mathfrak{m}M$.
:::

::: exercise exr:flm-quotient {level=3}
Let $\operatorname{char} k \neq 2$, and let $R$ be the ring of all $F \in k[x, y]$ with $F(-x, -y) = F(x, y)$.

1. Show that $R = k[x^2, xy, y^2]$, and that $\operatorname{Spec} k[x, y] \to \operatorname{Spec} R$ is finite and not flat.
2. Show that it is flat outside one point.
:::

::: exercise exr:flm-isomorphism {level=3}
1. Let $A \to B$ be faithfully flat and $q : \operatorname{Spec} B \to \operatorname{Spec} A$. Let $Z \subseteq \operatorname{Spec} A$ be a set such that $q^{-1}(Z) = V(J)$ is closed. Show that $Z$ is closed. Use the primes that are minimal over $I = J \cap A$, and going down.
2. Let $K/k$ be any field extension and $f : X \to Y$ a morphism of schemes over $k$ such that $f_K : X_K \to Y_K$ is an isomorphism. Show that $f$ is an isomorphism.
:::

::: exercise exr:flm-finite {level=3}
Let $A \to A'$ be faithfully flat.

1. Let $B$ be an $A$-algebra such that $B \otimes_A A'$ is a finite $A'$-algebra. Show that $B$ is a finite $A$-algebra. So "finite" descends for morphisms of affine schemes.
2. Show that "free" does not descend: find $A \to A'$ and a finitely generated $A$-module $M$ that is not free, with $M \otimes_A A'$ free.
:::

::: exercise exr:flm-real-forms {level=3}
Let $Y$ be a form of $\mathbb{P}^1_{\mathbb{R}}$ over $\mathbb{C}$. Fix an isomorphism $Y_{\mathbb{C}} \cong \mathbb{P}^1_{\mathbb{C}}$.

1. Show that the conjugation of $Y_{\mathbb{C}}$ becomes $v \mapsto M\bar{v}$ on $\mathbb{P}^1_{\mathbb{C}}$ with $M \in \operatorname{GL}_2(\mathbb{C})$ and $M\overline{M} = \lambda \cdot 1$, and that $\lambda$ is real. Show that we can take $\lambda = \pm 1$.
2. Show that $Y \cong \mathbb{P}^1_{\mathbb{R}}$ for $\lambda = 1$.
3. Show that $Y$ is isomorphic to the conic $Q$ of @ex:flm-conic for $\lambda = -1$. So there are exactly two forms.
:::

::: exercise exr:flm-miracle {level=4 source=matsumura1986}
A Noetherian local ring $B$ is called *Cohen-Macaulay* if some system of parameters of $B$ is a regular sequence on $B$. You may use that then every system of parameters is a regular sequence. Let $(A, \mathfrak{m}) \to (B, \mathfrak{n})$ be a local homomorphism of Noetherian local rings, with $A$ regular, $B$ Cohen-Macaulay and $\dim B = \dim A + \dim B/\mathfrak{m}B$.

1. Show that a minimal system of generators $x_1, \dots, x_d$ of $\mathfrak{m}$ is mapped to a part of a system of parameters of $B$.
2. Show that $B$ is flat over $A$. Use induction on $d$ and @exr:flt-local-criterion.
3. Let $X$ and $S$ be irreducible smooth schemes over a field $k$, of finite type, and let $f : X \to S$ be a morphism such that all nonempty fibres have the dimension $\dim X - \dim S$. Show that $f$ is flat.
:::

::: exercise exr:flm-random {level=2 compute=true}
1. Take two linear forms in $w, x, y, z$ with random coefficients in $\mathbb{Q}[t]$ of degree $1$. Compute the flat limit at $t = 0$ and its Hilbert function. Which Hilbert polynomials occur? Do the same for a conic, given by a linear and a quadratic form.
2. Choose forms such that they become dependent for $t = 0$. Then putting $t = 0$ in the equations gives a wrong answer. What does the program give?
:::

::: exercise exr:flm-lean {level=2 lean=true}
Prove in Lean that a flat module stays flat after a base change, and use it for two steps $A \to B \to C$.

```lean
import Mathlib

open TensorProduct

example (A B C M : Type*) [CommRing A] [CommRing B] [CommRing C] [Algebra A B] [Algebra B C]
    [AddCommGroup M] [Module A M] [Module.Flat A M] : Module.Flat C (C ⊗[B] (B ⊗[A] M)) := by
  sorry
```
:::

::: lean exr:flm-lean
:::

## Talk about it

1. "A flat family is a family without surprises." Which surprises does flatness forbid, and which does it allow? Use $xy = t$, $tx = 1$ and the blow-up.
2. The limit of the twisted cubics has a point that remembers a direction. Explain to a friend why the limit of the equations sees more than the limit of the points.
3. A sheaf is glued from pieces, and a real vector space is found in a complex one by a semilinear map. In which sense are these the same?

Project: choose two curves in $\mathbb{P}^3$ that move and meet at $t = 0$, for example a line and a conic. Find the flat limit with the program for several ways of meeting. Where are the embedded points? Compare the Hilbert polynomial of the limit with the one of the reduced curve, and explain the difference by the number of points where the curves meet.
