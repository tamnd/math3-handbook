---
title: Exercises
---

::: exercise exr:brcr-four-braids {level=1}
Find the exponent sum and the permutation in $S_4$ of $s_1 s_2 s_3$, $s_1 s_2^{-1} s_1 s_2^{-1}$, $s_2^2$ and $s_1 s_3^{-1} s_2$.
:::

::: exercise exr:brcr-unit-strict {level=1}
Let $\mathcal{C}$ be a strict braided monoidal category. Show directly from @eq:brcr-hexagons that $\sigma_{A, I} = 1_A$.
:::

::: exercise exr:brcr-klein-signs {level=1}
Show that $\mathbb{Z}/2 \times \mathbb{Z}/2$ has 16 bicharacters with values $\pm 1$ in $\mathbb{Q}^\times$. How many of them give symmetries?
:::

::: exercise exr:brcr-conjugate {level=1}
Show that $s_1$ and $s_2$ are conjugate in $B_3$.
:::

::: exercise exr:brcr-inverse-braiding {level=2}
Let $\sigma$ be a braiding of $\mathcal{C}$. Show that $\bar\sigma_{A, B} = \sigma_{B, A}^{-1}$ is a braiding too, and that $\bar\sigma = \sigma$ exactly if $\sigma$ is a symmetry.
:::

::: exercise exr:brcr-abelianized {level=2}
Let $n \ge 2$. Show that $B_n$ made abelian is isomorphic to $\mathbb{Z}$.
:::

::: exercise exr:brcr-pure-three {level=2}
Let $N$ be the kernel of $B_3 \to S_3$. Show that $s_1^2$, $s_2^2$ and $s_2 s_1^2 s_2^{-1}$ are three different elements of $N$, and that $N$ has index 6.
:::

::: exercise exr:brcr-two-three {level=2}
Let $a = s_1 s_2 s_1$ and $b = s_1 s_2$ in $B_3$. Show that $a^2 = b^3$ and that this element is central. Show that $B_3$ has the presentation $\langle a, b \mid a^2 = b^3 \rangle$.
:::

::: exercise exr:brcr-opposite {level=2}
Let $(M, \mu, \eta)$ be a monoid in a braided monoidal category. Show that $\mu \circ \sigma_{M, M}$ and $\mu \circ \sigma_{M, M}^{-1}$ are associative products on $M$ with the unit $\eta$.
:::

::: exercise exr:brcr-super-tensor {level=2}
Let $2 \neq 0$ in $K$ and let $A = K[x] / (x^2 - 1)$ with $x$ odd. Show that $A \otimes A$, formed in $\mathsf{sVect}_K$, is isomorphic to the algebra $M_2(K)$. What do you get with the swap?
:::

::: exercise exr:brcr-deterministic {level=2}
Show that the deterministic morphisms in @ex:brcr-coin are the maps of sets.
:::

::: exercise exr:brcr-lean {level=2 lean=true}
Prove the Yang-Baxter equation in Lean without the lemma `yang_baxter`. Use `braiding_naturality_right` and the hexagon `braiding_tensor_right_hom`, both in the namespace `BraidedCategory`.

```lean
import Mathlib.CategoryTheory.Monoidal.Braided.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [BraidedCategory C] (X Y Z : C) :
    (α_ X Y Z).inv ≫ (β_ X Y).hom ▷ Z ≫ (α_ Y X Z).hom ≫ Y ◁ (β_ X Z).hom ≫
      (α_ Y Z X).inv ≫ (β_ Y Z).hom ▷ X ≫ (α_ Z Y X).hom =
    X ◁ (β_ Y Z).hom ≫ (α_ X Z Y).inv ≫ (β_ X Z).hom ▷ Y ≫ (α_ Z X Y).hom ≫
      Z ◁ (β_ X Y).hom := by
  sorry
```
:::

::: exercise exr:brcr-center-count {level=2 compute=true}
Use `FromPerms` and `Center` of the package `braids`. Show that the centers for $D_4$ and $Q_8$ both have 22 simple objects.
:::

::: exercise exr:brcr-weighted-flip {level=3}
Let $V = K^2$ and let $c(e_i \otimes e_j) = q_{ij} \, e_j \otimes e_i$ with four numbers $q_{ij} \in K^\times$.

1. Show that $c_1 c_2 c_1 = c_2 c_1 c_2$ on $V^{\otimes 3}$. When is $c^2 = 1$?
2. Find a group $G$ and a braiding on $\mathsf{Vect}_K(G)$ with $c = \sigma_{V, V}$ for a grading of $V$.
:::

::: exercise exr:brcr-quadratic {level=3}
Let $\chi$ and $\chi'$ be bicharacters of $\mathbb{Z}/3$ with values in $\mathbb{C}^\times$, and let $F$ be a linear braided equivalence between the two braided categories.

1. Show that there is an automorphism $\varphi$ of $\mathbb{Z}/3$ with $\chi'(\varphi(a), \varphi(a)) = \chi(a, a)$ for all $a$.
2. Show that no two of the three braidings of @ex:brcr-z3 are equivalent in this way.
:::

::: exercise exr:brcr-center-double {level=3}
Let $\mathcal{C}$ be a braided monoidal category. Show that $A \mapsto (A, \sigma_{A, -})$ and $A \mapsto (A, \sigma_{-, A}^{-1})$ give two full and faithful monoidal functors $\mathcal{C} \to \mathcal{Z}(\mathcal{C})$. For which braidings on $\mathcal{C}$ is each of them braided?
:::

::: exercise exr:brcr-faithful {level=4 compute=true source=kasselturaev2008}
1. Show that Artin's action of $B_2$ on $F_2$ is faithful.
2. There are 127 words in $s_1, s_2$ of length at most 6. Show by a program that two of them with the same action on $F_3$ are equal in $B_3$.
:::

## Talk about it

- Teach it: show a friend with two strings that a double crossing is not trivial, and explain what this means for a formula with $\sigma_{A, B}$.
- When does a picture need the information which strand lies in front?
- Project: extend the Go package so that it decides by Artin's action whether two braids are equal. Test it on random words.
