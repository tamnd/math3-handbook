---
title: Exercises
---

::: exercise exr:enrc-truth {level=1}
Let $P$ and $Q$ be preorders, seen as categories enriched over the truth values. What are the enriched functors $P \to Q$, and when is there an enriched natural transformation between two of them?
:::

::: exercise exr:enrc-graph-distance {level=1}
Let $X$ be a set and $w \colon X \times X \to [0, \infty]$ a function with $w(x, x) = 0$. Let $t(x, y)$ be the infimum of the sums $w(x_0, x_1) + \dots + w(x_{n - 1}, x_n)$ over all chains from $x_0 = x$ to $x_n = y$. Show that $t$ is a Lawvere metric with $t \le w$, and that it is the largest one.
:::

::: exercise exr:enrc-table {level=1}
Is this table a Lawvere metric space, with the start in the row? If not, find the largest Lawvere metric below it.
$$ \begin{pmatrix} 0 & 3 & 8 \\ 2 & 0 & 4 \\ 1 & 5 & 0 \end{pmatrix} $$
:::

::: exercise exr:enrc-underlying-metric {level=1}
Describe the underlying category of a Lawvere metric space. What is it for a metric space, and what for the one-way line?
:::

::: exercise exr:enrc-line-functors {level=2}
Let $[0, \infty]$ have the distance $d(u, v) = (v - u)^+$.

1. Find all enriched functors from the space with one point to $[0, \infty]$.
2. Show that $h \colon [0, \infty] \to [0, \infty]$ is an enriched functor exactly if it is nondecreasing and $h(v) \le h(u) + (v - u)$ for $u \le v < \infty$.
:::

::: exercise exr:enrc-graded {level=2}
Let $G$ be an abelian group. What is a category with one object over $\mathsf{Vect}_K(G)$? What are the enriched functors between two of them, and the enriched natural transformations?
:::

::: exercise exr:enrc-free-linear {level=2}
The free vector space functor $S \mapsto K[S]$ is strong monoidal from $(\mathsf{Set}, \times)$ to $\mathsf{Vect}_K$. Describe the change of enrichment $K[\mathcal{C}]$ of a locally small category $\mathcal{C}$. Show that the $K$-linear functors $K[\mathcal{C}] \to \mathcal{D}$ are the functors $\mathcal{C} \to \mathcal{D}_0$, for each $K$-linear category $\mathcal{D}$.
:::

::: exercise exr:enrc-isometry {level=2}
A $\mathcal{V}$-functor $F$ is *fully faithful* if each $F_{a, b}$ is an isomorphism. Which maps of Lawvere metric spaces are these? Must they be injective? Is it different for metric spaces?
:::

::: exercise exr:enrc-zero-distance {level=2}
Let $h, k \colon X \to Y$ be non-expanding maps. Show that there is an enriched natural transformation $h \Rightarrow k$ exactly if $\sup_x d(h(x), k(x)) = 0$. Find $h \neq k$ on the one-way line with this property. Can this happen in a metric space $Y$?
:::

::: exercise exr:enrc-free-module {level=2}
Let $A$ be an algebra over $K$, and let $\mathcal{B}$ be the $K$-linear category of the left $A$-modules. Show that $\mathcal{B}$ is tensored, and that $X \otimes A$ is the tensor of $A$ with the space $X$. What is the cotensor?
:::

::: exercise exr:enrc-lean {level=2 lean=true}
In Lean, let the opposite of the order $[0, \infty]$ be a monoidal category with the sum. Prove the two rules of @def:enrc-lawvere for a category enriched over it.

```lean
import Mathlib.CategoryTheory.Enriched.Basic
import Mathlib.Basic.ENNReal.Basic
open CategoryTheory MonoidalCategory ENNReal OrderDual

example [MonoidalCategory ℝ≥0∞ᵒᵈ]
    (hI : 𝟙_ ℝ≥0∞ᵒᵈ = toDual 0)
    (hT : ∀ u v : ℝ≥0∞ᵒᵈ, u ⊗ v = toDual (ofDual u + ofDual v))
    {X : Type*} [EnrichedCategory ℝ≥0∞ᵒᵈ X] (d : X → X → ℝ≥0∞)
    (hd : ∀ x y : X, (x ⟶[ℝ≥0∞ᵒᵈ] y) = toDual (d x y)) (x y z : X) :
    d x x = 0 ∧ d x z ≤ d x y + d y z := by
  sorry
```
:::

::: exercise exr:enrc-degrees {level=3}
Let $G$ be an abelian group, $\mathcal{V} = \mathsf{Vect}_K(G)$ with the swap as symmetry, and $A$ a $G$-graded algebra. Let $F$ be the identity functor of $\mathsf{B}A$, the $\mathcal{V}$-category with one object. Find the object $[\mathsf{B}A, \mathsf{B}A](F, F)$ of $\mathcal{V}$. Which part of it are the $\mathcal{V}$-natural transformations? Take $A = K[x]$ with $G = \mathbb{Z}$ and $x$ in degree $1$ as an example.
:::

::: exercise exr:enrc-completion {level=3}
Let $(f, g)$ and $(f', g')$ be adjoint pairs on a metric space $X$, and let $p$ and $p'$ be their points in $\widehat X$. Show that
$$ d(p, p') = \inf_{x \in X} \bigl( g(x) + f'(x) \bigr) = \sup_{x \in X} \bigl( f'(x) - f(x) \bigr)^+ . $$
:::

::: exercise exr:enrc-hausdorff {level=3}
Let $X$ be a Lawvere metric space. For a subset $A$ that is not empty let $f_A(x) = \inf_{a \in A} d(x, a)$.

1. Show that $f_A$ is an enriched functor $X^{\mathrm{op}} \to [0, \infty]$.
2. Show that the distance $\sup_x (f_B(x) - f_A(x))^+$ from $f_A$ to $f_B$ is $\sup_{a \in A} f_B(a)$.
3. Compute both directions for $A = \{0\}$ and $B = [0, 1]$ in $\mathbb{R}$ with $|x - y|$. How do you get a symmetric distance of subsets?
:::

::: exercise exr:enrc-ultrametric {level=4 source=lawvere1973}
Write the rules of an adjoint pair over the base $([0, \infty], \max, 0)$. Show that on an ultrametric space these pairs are again the points of the completion.
:::

## Talk about it

- Teach it: explain to a friend with a map of one-way streets why a distance is like a set of morphisms.
- Find a distance in your day that is not symmetric. Which rules does it obey?
- Project: extend the Go package so that it finds weighted limits in a finite Lawvere metric space.
