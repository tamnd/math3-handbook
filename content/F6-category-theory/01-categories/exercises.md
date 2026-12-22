---
title: Exercises
---

::: exercise exr:cat-divisors-of-6 {level=1}
Let $P = \{1, 2, 3, 6\}$, ordered by divisibility. List the morphisms of the category of $P$, and write its table of composition for the pairs that are not identities. Which square in its drawing commutes, and why does it have to?
:::

::: exercise exr:cat-n-plus-isos {level=1}
Find the isomorphisms of $\mathsf{B}(\mathbb{N}, +)$, of $\mathsf{B}(\mathbb{Z}, +)$ and of $\mathsf{B}(\mathbb{Z}, \cdot)$. Which of the three categories are groupoids?
:::

::: exercise exr:cat-two-objects {level=1}
Describe all categories with two objects $a$ and $b$ and no morphisms from $a$ to $b$ or from $b$ to $a$. Which of them are groupoids? Which of them have exactly two morphisms?
:::

::: exercise exr:cat-opposite-poset {level=1}
Let $(P, \le)$ be a poset. Show that the opposite of the category of $P$ is the category of the reverse order $\ge$ on $P$. What is the opposite of $\mathsf{2}$?
:::

::: exercise exr:cat-one-sided-identity {level=1}
Let $X$ be an object of a category, and let $e \colon X \to X$ satisfy $e \circ f = f$ for every morphism $f$ with target $X$. Show that $e = 1_X$. You need only one of the two identity laws for $e$.
:::

::: exercise exr:cat-left-right-inverse {level=1}
Let $f \colon X \to Y$, and let $g, h \colon Y \to X$ satisfy $g \circ f = 1_X$ and $f \circ h = 1_Y$. Show that $g = h$, and deduce that $f$ is an isomorphism.
:::

::: exercise exr:cat-mono-ring {level=2}
Show that a ring homomorphism is a monomorphism of $\mathsf{Ring}$ exactly when it is injective. Write out the role of the ring $\mathbb{Z}[t]$, and say which property of $\mathbb{Z}[t]$ the proof uses.
:::

::: exercise exr:cat-epi-set {level=2}
Show that a function is an epimorphism of $\mathsf{Set}$ exactly when it is surjective. Then show that the same holds in $\mathsf{FinSet}$, and say why the proof still works there.
:::

::: exercise exr:cat-gaussian {level=2}
Show that a surjective ring homomorphism is an epimorphism of $\mathsf{Ring}$. Then show that the inclusion $\mathbb{Z} \to \mathbb{Z}[i]$ is not an epimorphism of $\mathsf{Ring}$, and compare with @thm:cat-epi-ring.
:::

::: exercise exr:cat-split-ab {level=2}
1. Show that every epimorphism of $\mathsf{Vect}_K$ is split.
2. Show that the inclusion $\mathbb{Z} \to \mathbb{Q}$ is a monomorphism of $\mathsf{Ab}$ that is not split.
3. Find an epimorphism of $\mathsf{Ab}$ that is not split.
:::

::: exercise exr:cat-fields-initial {level=2}
An object $I$ of a category is *initial* when there is exactly one morphism from $I$ to each object. Show that $\mathbb{Z}$ is initial in $\mathsf{Ring}$. Then show that the category of fields and ring homomorphisms has no initial object. (Hint: a homomorphism of fields respects the characteristic.) Find an initial object of the category of fields of characteristic $p$.
:::

::: exercise exr:cat-monoids-three {level=2 compute=true}
Find by hand all monoids with three elements up to isomorphism, that is the categories with one object and three morphisms. Use the elements $1$, $a$ and $b$, and sort the cases by the subgroup of invertible elements. Compare your list with the $7$ monoids that `fincat.Monoids(3)` finds. Then run `fincat.Monoids(4)` and count the monoids of order $4$.
:::

::: exercise exr:cat-lean-iso-mono {level=2 lean=true}
In Mathlib the composite of `g : Z ⟶ X` and `f : X ⟶ Y` is written `g ≫ f`, first `g` and then `f`. Prove that an isomorphism can be cancelled:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C : Type*} [Category C] {X Y Z : C} (f : X ⟶ Y) [IsIso f] (g h : Z ⟶ X)
    (w : g ≫ f = h ≫ f) : g = h := by
  sorry
```

Which of the two cancellation laws of @def:cat-mono-epi does this statement give, in the notation $g \circ f$ of the book?
:::

::: lean exr:cat-lean-iso-mono
:::

::: exercise exr:cat-mono-divisible {level=3}
1. Write out the proof of @thm:cat-mono-concrete for $\mathsf{Grp}$ and for $\mathsf{Top}$ in full.
2. An abelian group $D$ is *divisible* when for each $d \in D$ and each integer $n \ge 1$ there is $x \in D$ with $nx = d$. Show that $\mathbb{Q}$ and $\mathbb{Q}/\mathbb{Z}$ are divisible, and that the image of a divisible group under a homomorphism is divisible.
3. In the full subcategory of $\mathsf{Ab}$ of the divisible groups, show that the quotient map $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ is a monomorphism. So a monomorphism need not be injective, and part 1 fails in this category.
:::

::: exercise exr:cat-epi-dense {level=3}
Prove the converse of @prop:cat-epi-hausdorff: an epimorphism $e \colon X \to Y$ of $\mathsf{Haus}$ has a dense image. (Hint: let $C$ be the closure of $e(X)$. Glue two copies of $Y$ along $C$, show that the result $Z$ is Hausdorff, and compare the two inclusions $Y \to Z$.)
:::

::: exercise exr:cat-localization {level=3}
Let $R$ be an integral domain and $S$ a multiplicative set with $0 \notin S$ (A4, @def:idom-ring-of-fractions). Show that the map $R \to S^{-1}R$, $a \mapsto a/1$, is a monomorphism and an epimorphism of $\mathsf{CRing}$. When is it an isomorphism?
:::

::: exercise exr:cat-slice-iso {level=3}
Let $X$ be a set.

1. Show that a morphism $f$ of $\mathsf{Set}/X$ from $p \colon A \to X$ to $q \colon B \to X$ is an isomorphism of $\mathsf{Set}/X$ exactly when $f$ is a bijection.
2. Deduce that $p$ and $q$ are isomorphic objects of $\mathsf{Set}/X$ exactly when the fibres $p^{-1}(x)$ and $q^{-1}(x)$ have the same cardinality for each $x \in X$.
3. How many classes of isomorphic objects does the full subcategory of $\mathsf{Set}/\{0, 1\}$ have whose objects are the maps from sets with at most $3$ elements?
:::

::: exercise exr:cat-linderholm {level=4 source=linderholm1970}
This exercise works through @thm:cat-epi-grp.

1. Let $H = S_3$ and $K = A_3$. List the set $X$ of the proof, and write $g_1(h)$ and $g_2(h)$ as permutations of $X$ for $h = (1\,2)$. Check that $g_1$ and $g_2$ agree on $A_3$.
2. Show that in $\mathsf{Ab}$ an epimorphism is surjective by a shorter proof: compare the quotient map $H \to H/K$ with the zero map. Why does this proof fail in $\mathsf{Grp}$?
3. Show that the proof of @thm:cat-epi-grp also works in the full subcategory of finite groups.
:::

::: exercise exr:cat-freyd-outline {level=4 source=freyd1970}
Let $\mathsf{hTop}_*$ be the category whose objects are pointed spaces and whose morphisms are classes of pointed maps under homotopy (G1, @def:fsp-homotopy). Call a category *concrete* when there is a way to send each object to a set and each morphism to a function. This assignment must respect composition and identities, and it must send different morphisms with the same ends to different functions. Chapter 2 makes this precise. Freyd proved that $\mathsf{hTop}_*$ is not concrete [@freyd1970].

1. Explain why $\mathsf{Set}$, $\mathsf{Grp}$ and every category of @ex:cat-concrete are concrete.
2. Show that every small category is concrete, by sending $X$ to the set of all morphisms with target $X$.
3. Read Freyd's paper in outline. State the property of morphisms that a concrete category has and $\mathsf{hTop}_*$ lacks.
:::

## Talk about it

- In $\mathsf{B}(\mathbb{Z}/3)$ the elements of the group became arrows and the object carries no information. Discuss with a friend whether $\mathsf{B}(\mathbb{Z}/3)$ and the group $\mathbb{Z}/3$ are the same thing, and what would count as an answer.
- The inclusion $\mathbb{Z} \to \mathbb{Q}$ is an epimorphism of rings. Is "epimorphism" a bad name for this, or does the example say something true about rings? Use the formula $f(m/n) = f(m) f(n)^{-1}$ in the discussion.
- Duality proves two theorems for the price of one. Find a theorem from A3 or G1 that has a true dual, and one whose dual is false, and explain the difference.
- Teach the category of the divisors of $12$ to someone who knows divisibility but not categories. Let them draw the Hasse diagram, then ask them to count all the arrows, identities and composites included, before you show @fig:cat-divisors.
- A small project: with the package `fincat`, build the category of the divisors of $n$ for each $n \le 200$, and compare its number of morphisms with $\sum_{e \mid n} d(e)$, where $d(e)$ is the number of divisors of $e$. Then find a formula for this number in terms of the exponents in the prime factorization of $n$.
