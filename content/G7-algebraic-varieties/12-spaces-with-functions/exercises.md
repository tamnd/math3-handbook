---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field.

::: exercise exr:vspc-two-origins {level=1}
Let $X$ be the line with two origins. Find $\mathcal{O}_X(X)$. Show with @prop:vspc-affine-test that $X$ is not affine.
:::

::: exercise exr:vspc-o-two {level=1}
Write the transition functions of $\mathcal{O}(2)$ on $\mathbb{P}^1$ and a basis of its sections on both pages. Find the section that vanishes exactly at $t = 0$ and $t = \infty$.
:::

::: exercise exr:vspc-swap {level=1}
The group with two elements acts on $\mathbb{A}^2$ by $(x, y) \mapsto (y, x)$. Show that the invariants are $k[x + y, xy]$ in every characteristic. Which variety is the quotient?
:::

::: exercise exr:vspc-not-prevariety {level=1}
Let $X$ be an infinite set with the discrete topology, and let every function on every subset be regular. Show that $X$ is a space with functions and not a prevariety. Then find a second example in which the open sets are the empty set and the sets with a finite complement.
:::

::: exercise exr:vspc-affine-intersection {level=2}
Let $X$ be a variety, and let $U$ and $V$ be affine open subsets. Show that $U \cap V$ is affine. Show that each element of $k[U \cap V]$ is a finite sum of products $f|_{U \cap V} \cdot g|_{U \cap V}$ with $f \in k[U]$ and $g \in k[V]$.
:::

::: exercise exr:vspc-plane-two-origins {level=2}
Glue two copies of $\mathbb{A}^2$ along the open set $\mathbb{A}^2 \setminus \{ (0, 0) \}$ by the identity. Show that the result has two affine open sets whose intersection is not affine. Which condition of @exr:vspc-affine-intersection fails?
:::

::: exercise exr:vspc-same-morphisms {level=2}
Prove @prop:vspc-same-morphisms.
:::

::: exercise exr:vspc-ufd {level=2}
1. Let $X$ be an irreducible affine variety for which $k[X]$ is a unique factorization domain. Show that $X$ is normal.
2. Show that the irreducible affine variety $V(xz - y^2)$ is normal but its ring is not a unique factorization domain.
3. Let $X$ be an irreducible affine curve for which $k[X]$ is a unique factorization domain. Show that $X$ is isomorphic to an open subset of $\mathbb{A}^1$. Hint: use the smooth projective model and @prop:cdiv-line-classes.
:::

::: exercise exr:vspc-quartic {level=2}
Find the normalization of the curve $y^2 = x^3(x + 1)$ in every characteristic. Is it isomorphic to $\mathbb{A}^1$? How many points lie over the origin?
:::

::: exercise exr:vspc-products {level=3}
Complete the proof of @prop:vspc-products: construct the product of two prevarieties, and show that it is irreducible if both factors are irreducible.
:::

::: exercise exr:vspc-cyclic-three {level=3}
Let $\operatorname{char} k \ne 3$, and let $\omega \ne 1$ with $\omega^3 = 1$. The group of order $3$ acts on $\mathbb{A}^2$ by $(x, y) \mapsto (\omega x, \omega^2y)$. Show that the quotient is the surface $uv = w^3$ in $\mathbb{A}^3$. Find its singular points, and show that it is normal.
:::

::: exercise exr:vspc-picard-pn {level=3}
Let $n \ge 1$. Show that $d \mapsto \mathcal{O}(d)$ is an isomorphism $\mathbb{Z} \to \operatorname{Pic}(\mathbb{P}^n)$. Hint: for an irreducible form $P$ count how often $P$ divides the rational functions $g_{i1}$.
:::

::: exercise exr:vspc-line-quotient {level=3}
A finite group $G$ acts on $\mathbb{P}^1$ by automorphisms. Show that $\mathbb{P}^1/G$ is isomorphic to $\mathbb{P}^1$. You can use @exr:vspc-orbit-space for the existence of the quotient. Give the quotient map for the group $t \mapsto \omega t$, where $\omega$ is a primitive $n$th root of $1$ and $\operatorname{char} k \nmid n$.
:::

::: exercise exr:vspc-bijective {level=3}
Let $\operatorname{char} k = 0$, and let $\varphi : X \to Y$ be a finite bijective morphism of irreducible varieties with $Y$ normal. Show that $\varphi$ is an isomorphism. Show by examples that it is not enough to assume that $X$ is normal, and that the statement is false in characteristic $p$.
:::

::: exercise exr:vspc-hironaka {level=4 source=hironaka1962}
In $\mathbb{P}^3$ with the coordinates $x, y, z, w$ let $c_1$, $c_2$ and $c_3$ be the lines $x = w = 0$, $y = w = 0$ and $z = w = 0$. Any two of them meet in one point. We construct a complete smooth variety $X$ with a morphism to $\mathbb{P}^3$ and show that it is not projective.

*Blow-up of a line.* Let $B \subseteq \mathbb{A}^3 \times \mathbb{P}^1$ be the set of the $((a_1, a_2, a_3), [u_1 : u_2])$ with $a_1u_2 = a_2u_1$, with its projection $\beta$ to $\mathbb{A}^3$. The line is $a_1 = a_2 = 0$, and $B$ is the blow-up of this line in $\mathbb{A}^3$.

1. Show that $B$ is glued from two copies of $\mathbb{A}^3$, that $\beta$ is an isomorphism outside the line, and that each point of the line has a $\mathbb{P}^1$ as its fibre.
2. Let $V_3$ be the page $z \ne 0$. It contains parts of $c_1$ and $c_2$, and they meet at the point $q_3$. Blow up $c_1$ in $V_3$, and then blow up the closure of the preimage of $c_2 \setminus \{ q_3 \}$. Do the same on the pages $V_1 = \{ x \ne 0 \}$ and $V_2 = \{ y \ne 0 \}$, on $V_1$ with $c_2$ first and $c_3$ second, and on $V_2$ with $c_3$ first and $c_1$ second. Show that the results can be glued to a complete smooth variety $X$.
3. Let $l_i$ be the fibre in $X$ over a point of $c_i$ that is on no other line. Show that the fibre over $q_3$ consists of two curves $m$ and $l_1^0$ isomorphic to $\mathbb{P}^1$, where $m$ is a limit of curves $l_2$, and $m$ and $l_1^0$ together are a limit of curves $l_1$.
4. Let $\mathcal{L}$ be a line bundle on $X$. For a curve $l \subseteq X$ with $l \cong \mathbb{P}^1$ let $\deg(\mathcal{L}|_l)$ be the number $d$ with $\mathcal{L}|_l \cong \mathcal{O}(d)$. Show that $\deg(\mathcal{L}|_{l_1})$ does not depend on the point of $c_1$, and that $\deg(\mathcal{L}|_{l_1}) = \deg(\mathcal{L}|_{l_1^0}) + \deg(\mathcal{L}|_{l_2})$.
5. Conclude that $X$ is not projective.
:::

::: exercise exr:vspc-orbit-space {level=4 source=serre1959}
Let a finite group $G$ act on a quasi-projective variety $X$ by automorphisms. Show that the set $X/G$ of the orbits, with the quotient topology and with the functions that become regular on $X$, is a variety, and that it has part 4 of @thm:vspc-quotient. Show first that each orbit lies in an affine open set that $G$ maps to itself.
:::

::: exercise exr:vspc-cyclic-invariants {level=2 compute=true}
Let $n \le 8$, let $\operatorname{char} k \nmid n$, and let $\omega$ be a primitive $n$th root of $1$. Use @alg:vspc-invariants to find generators of the invariants of the cyclic group of order $n$ that acts on $\mathbb{A}^2$ by $(x, y) \mapsto (\omega x, \omega^{-1}y)$. Which relation do they satisfy? Compare with the action $(x, y) \mapsto (\omega x, \omega y)$: how many generators does the program find there?
:::

::: exercise exr:vspc-lean {level=2 lean=true}
Let a finite group $G$ act on a commutative ring $B$ by automorphisms. Show that each $b \in B$ is a zero of a polynomial with the leading coefficient $1$ whose coefficients are fixed by $G$. Then prove it in Lean.

```lean
import Mathlib.RingTheory.Invariant.Basic

example {G B : Type*} [Group G] [Finite G] [CommRing B] [MulSemiringAction G B] (b : B) :
    ∃ f : Polynomial (FixedPoints.subring B G), f.Monic ∧ Polynomial.aeval b f = 0 := by
  sorry
```
:::

## Talk about it

- Explain to a friend how two flat pages can make a projective line, and why the same two pages can also make a line with two origins.
- Discuss with your group: a program knows the ring of a variety, but not its points. What can it still find out, and which question from this book becomes hard?
- Teach the main idea in your own words: why does an integral fraction repair a singular curve, and what can remain singular on a surface?
- Project: choose a finite group of matrices of size $2$, for example the group generated by $(x, y) \mapsto (y, x)$ and $(x, y) \mapsto (-x, y)$. Find invariants of low degree by averaging monomials over the group, and guess generators and relations. Show others a picture of the quotient.
