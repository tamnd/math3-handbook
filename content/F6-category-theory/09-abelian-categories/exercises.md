---
title: Exercises
---

::: exercise exr:abc-module-zero {level=1}
Let $R$ be a ring. Show that the zero module is a zero object of $\mathsf{Mod}_R$, and that the zero morphism $M \to N$ of @def:abc-zero is the map $m \mapsto 0$, the zero of the group $\operatorname{Hom}(M, N)$. Then show that the category of commutative rings with unit has no zero object.
:::

::: exercise exr:abc-kernel-equalizer {level=1}
Let $\mathcal{C}$ be a category with a zero object. Show that $k \colon K \to X$ is a kernel of $f \colon X \to Y$ exactly when it is an equalizer of $f$ and $0$. In $\mathsf{Ab}$, let $f, g \colon \mathbb{Z}^2 \to \mathbb{Z}$ be $f(x, y) = x + y$ and $g(x, y) = 3x - y$. Find the equalizer of $f$ and $g$ as the kernel of $f - g$.
:::

::: exercise exr:abc-biproduct-z2 {level=1}
In $\mathsf{Ab}$ let $B = \mathbb{Z}/2 \oplus \mathbb{Z}/2$. Show that in a biproduct the injections determine the projections. Then let $i_1(x) = (x, 0)$ and $i_2(x) = (x, x)$, and find the projections $p_1, p_2 \colon B \to \mathbb{Z}/2$ that make $(B, i_1, i_2, p_1, p_2)$ a biproduct of $\mathbb{Z}/2$ and $\mathbb{Z}/2$.
:::

::: exercise exr:abc-three-groups {level=1}
Decide at which places each sequence is exact. Each number $k$ over an arrow is the map $x \mapsto k x$, and "mod $3$" is the reduction.

1. $0 \to \mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/6 \xrightarrow{\text{mod } 3} \mathbb{Z}/3 \to 0$.
2. $0 \to \mathbb{Z}/2 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to 0$.
3. $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$.
:::

::: exercise exr:abc-epi-cancel {level=2}
Let $\mathcal{C}$ be a preadditive category with a zero object, and let $f \colon X \to Y$. Show that $f$ is an epimorphism exactly when each $h$ with $h f = 0$ is $0$, and exactly when $Y \to 0$ is a cokernel of $f$. Then show that in $\mathsf{Grp}$ the inclusion of $\{e, (1\,2)\}$ in $S_3$ has the cokernel $S_3 \to 0$, but it is not an epimorphism (@thm:cat-epi-grp).
:::

::: exercise exr:abc-finite-abelian {level=2}
Show that the finite abelian groups form an abelian category, and that its inclusion in $\mathsf{Ab}$ is exact. Do the finite abelian groups whose order is a power of a fixed prime $p$ form an abelian category? Do the finite cyclic groups?
:::

::: exercise exr:abc-grp-not-additive {level=2}
Show that there is no way to make $\mathsf{Grp}$ a preadditive category. Use @thm:abc-biproduct: in a preadditive category, a product of two objects is also their coproduct. Compare $\mathbb{Z}/2 \times \mathbb{Z}/2$ with the free product $\mathbb{Z}/2 \ast \mathbb{Z}/2$. Then show directly that the pointwise product of two homomorphisms $S_3 \to S_3$ need not be a homomorphism.
:::

::: exercise exr:abc-hom-not-right-exact {level=2}
Apply $\operatorname{Hom}(\mathbb{Z}/2, -)$ to the short exact sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, and show that the result is exact except at the right end, as in @fig:abc-left-exact. Then apply $\operatorname{Hom}(-, \mathbb{Z})$ to the same sequence, and show that $\operatorname{Hom}(-, \mathbb{Z})$ is not right exact either.
:::

::: exercise exr:abc-split-additive {level=2}
Let $F \colon \mathcal{A} \to \mathcal{B}$ be an additive functor between abelian categories. Show that $F$ sends the split sequence $0 \to A \xrightarrow{i_1} A \oplus C \xrightarrow{p_2} C \to 0$ to a split exact sequence. Deduce that $F$ sends each split exact sequence to a split exact sequence. Give a short exact sequence of abelian groups that $- \otimes \mathbb{Z}/2$ does not send to a short exact sequence.
:::

::: exercise exr:abc-prove-biproduct {level=3}
Finish the proof of @thm:abc-biproduct without the duality principle. Show directly that a biproduct $(A \oplus B, i_1, i_2, p_1, p_2)$ is a coproduct with the injections $i_1$ and $i_2$. Then show that a biproduct of $n$ objects in the sense of @sec:abc-additive is a product and a coproduct of the $n$ objects.
:::

::: exercise exr:abc-prove-five {level=3}
Prove part 2 of @thm:abc-five: if $a_2$ and $a_4$ are epi and $a_5$ is mono, then $a_3$ is epi. Start with $u \in B_3$, and chase it to $B_4$, $A_4$, $A_5$ and back.
:::

::: exercise exr:abc-prove-snake {level=3}
Finish the proof of @thm:abc-snake. Prove exactness at $\ker b$ and at $\operatorname{coker} b$. Then prove that $\ker a \to \ker b$ is mono when $i$ is mono, and that $\operatorname{coker} b \to \operatorname{coker} c$ is epi when $p'$ is epi.
:::

::: exercise exr:abc-prove-adjoint {level=3}
Finish the proof of @prop:abc-adjoint-exact: show that the left adjoint $F$ is right exact. Use that a left adjoint keeps colimits, and that $A \to B \to C \to 0$ is exact exactly when $B \to C$ is a cokernel of $A \to B$.
:::

::: exercise exr:abc-prove-coimage {level=3}
Let $f \colon M \to N$ be a homomorphism of $R$-modules. Show that the coimage of $f$ in the sense of @sec:abc-abelian is the quotient map $M \to M / \ker f$, and that its image is the inclusion of the submodule $f(M)$, the kernel of $N \to N / f(M)$. Show that $\bar f$ is the isomorphism of the first isomorphism theorem (@thm:modh-isomorphism-theorems). Deduce from @thm:abc-coimage-image that $\mathsf{Mod}_R$ is abelian.
:::

::: exercise exr:abc-grothendieck {level=4 source=grothendieck1957}
Grothendieck sorted abelian categories by axioms on infinite sums. An abelian category satisfies AB3 if each family of objects has a coproduct. It satisfies AB4 if moreover a coproduct of monomorphisms is a monomorphism. It satisfies AB5 if it satisfies AB3 and the colimit over a directed set of short exact sequences is exact. The axioms AB3\*, AB4\* and AB5\* are the duals.

1. Show that $\mathsf{Ab}$ satisfies AB5, and so AB4 and AB3.
2. Show that $\mathsf{Ab}$ satisfies AB4\* but not AB5\*. For the last part, take the limit over $n$ of the short exact sequences $0 \to p^n \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/p^n \to 0$.
3. Show that the category of finite abelian groups does not satisfy AB3.
:::

::: exercise exr:abc-mitchell {level=4 source=mitchell1964}
Let $\mathcal{A}$ be an abelian category and $S$ a set of objects. Build a small full subcategory $\mathcal{A}_0$ that contains $S$, is abelian, and has the zero object, the biproducts, the kernels and the cokernels of $\mathcal{A}$. Choose a kernel, a cokernel and a biproduct for each morphism and each pair of objects, add them in countably many rounds, and take the union. Then use @thm:abc-freyd-mitchell to prove @thm:abc-five in $\mathcal{A}$.
:::

::: exercise exr:abc-compute {level=2 compute=true}
Use the type `Snake` of the package `abelian` with both rows $0 \to \mathbb{Z}/3 \xrightarrow{3} \mathbb{Z}/9 \xrightarrow{\text{mod } 3} \mathbb{Z}/3 \to 0$. Let each vertical map be multiplication by $k$, for $k = 1, \dots, 8$. For each $k$, call `Sequence` to find the orders of the six groups of @thm:abc-snake, and call `Delta` on the elements of $\ker c$. Explain the table by hand, and find $\delta$ for $k = 3$.
:::

::: exercise exr:abc-lean {level=2 lean=true}
In Mathlib, a preadditive category is the class `Preadditive`, and `Preadditive.sub_comp` says `(g - h) ≫ f = g ≫ f - h ≫ f`. Mathlib writes `g ≫ f` for $f \circ g$. Prove one direction of part 2 of @prop:abc-mono-kernel: if `g ≫ f = 0` implies `g = 0`, then $f$ is mono.

```lean
import Mathlib.CategoryTheory.Preadditive.Basic
open CategoryTheory

example {C : Type*} [Category C] [Preadditive C] {X Y : C} (f : X ⟶ Y)
    (h : ∀ {Z : C} (g : Z ⟶ X), g ≫ f = 0 → g = 0) : Mono f := by
  sorry
```
:::

::: lean exr:abc-lean
:::

## Talk about it

- In $\mathsf{Ab}$ the product and the coproduct of two groups agree, and in $\mathsf{Grp}$ they differ. Explain to a friend which part of the structure of $\mathsf{Ab}$ makes them agree.
- An abelian category has no elements, yet the chases of @sec:abc-chase use elements. Discuss how the embedding theorem settles this, and whether a proof by elements is less rigorous than a proof by arrows.
- The free abelian groups of finite rank form an additive category with kernels and cokernels, and it is not abelian. What goes wrong, and what does it say about torsion?
- The functor $\operatorname{Hom}(\mathbb{Z}/2, -)$ loses exactness at the right end. Describe in words what information it loses, and how a derived functor could keep track of it.
- A small project: with the package `abelian`, list all the short exact sequences $0 \to \mathbb{Z}/2 \to B \to \mathbb{Z}/4 \to 0$ with $B$ a group of order $8$ of the form $\mathbb{Z}/n_1 \oplus \mathbb{Z}/n_2$, and decide which of them split.
