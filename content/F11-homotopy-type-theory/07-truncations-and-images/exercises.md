---
title: Exercises
---

::: exercise exr:trnc-inhabited {level=1}
Let $A : \mathcal{U}_i$ and $a : A$. Prove that $\lVert A \rVert$ is contractible, and give its center.
:::

::: exercise exr:trnc-prop-itself {level=1}
Let $P$ be a proposition. Prove that $\lvert \cdot \rvert : P \to \lVert P \rVert$ is an equivalence. Use @cor:trnc-recursion and @lem:ntyp-logical-equivalence, and do not use @cor:trnc-of-ntype.
:::

::: exercise exr:trnc-surjective-fin {level=1}
Let $f : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ have the values $0, 1, 2, 1$, and let $g : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ have the values $0, 0, 1, 1$. Prove that $f$ is a surjection and that $g$ is not. Then compare the types $\prod_{b} \mathrm{fib}_f(b)$ and $\prod_{b} \lVert \mathrm{fib}_f(b) \rVert$. How many elements does each have up to paths?
:::

::: exercise exr:trnc-join-examples {level=1}
Use @thm:trnc-join-connectivity and @cor:trnc-spheres to find a level $k$ such that each type below is $k$-connected:
$$ S^1 * S^1, \qquad S^2 * S^3, \qquad \Sigma(S^2 * S^2). $$
Then check the three values with @cor:hits-join-of-spheres.
:::

::: exercise exr:trnc-product {level=2}
Let $n \ge -2$ and $A, B : \mathcal{U}_i$. Prove $\lVert A \times B \rVert_n \simeq \lVert A \rVert_n \times \lVert B \rVert_n$, by a map that sends $\lvert (a, b) \rvert_n$ to $(\lvert a \rvert_n, \lvert b \rvert_n)$. Say where you use function extensionality.
:::

::: exercise exr:trnc-image-least {level=2}
Let $f : A \to B$, and let $S : B \to \mathcal{U}_j$ be a family of propositions. Prove
$$ \Bigl(\prod_{a : A} S(f(a))\Bigr) \simeq \prod_{b : B} \bigl(\lVert \mathrm{fib}_f(b) \rVert \to S(b)\bigr). $$
Explain why this makes $\mathrm{im}(f)$ the least subtype of $B$ through which $f$ factors.
:::

::: exercise exr:trnc-constant-maps {level=2}
Let $A : \mathcal{U}_i$ be $0$-connected and $B : \mathcal{U}_j$ a set. Prove that $\mathrm{const} : B \to (A \to B)$ is an equivalence. Use part 2 of @prop:trnc-universal, and do not use @thm:trnc-connected-induction.
:::

::: exercise exr:trnc-circle-not-simply {level=2}
Give a second proof that $S^1$ is not $1$-connected. Use @cor:trnc-connected-constant with the type $\mathcal{U}_0^{\le 0}$ of sets, and a map $S^1 \to \mathcal{U}_0^{\le 0}$ that sends $\mathrm{loop}$ to a path built from $\mathrm{ua}(\mathrm{exch})$.
:::

::: exercise exr:trnc-connected-compose {level=2}
Let $n \ge -2$, $A, B, C : \mathcal{U}_i$, $f : A \to B$ and $g : B \to C$.

1. Prove that $g \circ f$ is $n$-connected if $f$ and $g$ are.
2. Prove that $g$ is $n$-connected if $f$ and $g \circ f$ are.
:::

::: exercise exr:trnc-base-point {level=2}
Let $\hat b : \mathbf{1} \to S^1$ be the map with value $\mathrm{base}$. Prove that $\lVert \hat b \rVert_0$ is an equivalence, and that $\hat b$ is not $0$-connected. Conclude that the converse of part 1 of @exr:trnc-connected-compose fails: a composite $g \circ f$ and $g$ can be $0$-connected while $f$ is not.
:::

::: exercise exr:trnc-suspension-prop {level=2}
Let $P : \mathcal{U}_i$ be a proposition. Prove $(\mathrm{N} = \mathrm{S}) \simeq P$ in the suspension $\Sigma P$, and prove that $\Sigma P$ is a set. Use codes $\Sigma P \to \mathcal{U}_i$ with $\mathrm{N} \mapsto \mathbf{1}$ and $\mathrm{S} \mapsto P$.
:::

::: exercise exr:trnc-diaconescu {level=3}
Prove that $\mathrm{AC}_{i, i}$ of @def:trnc-ac gives $\mathrm{LEM}_i$ of @def:ntyp-lem. For a proposition $P : \mathcal{U}_i$, use the set $\Sigma P$ of @exr:trnc-suspension-prop and the map $f : \mathbf{2} \to \Sigma P$ with $f(0_{\mathbf{2}}) := \mathrm{N}$ and $f(1_{\mathbf{2}}) := \mathrm{S}$. Then compare with @thm:lkern-diaconescu.
:::

::: exercise exr:trnc-weakly-constant {level=3}
A map $f : X \to Y$ is weakly constant if it has an element $c : \prod_{x, y : X} f(x) = f(y)$. Let $X : \mathcal{U}_i$.

1. Let $f : X \to X$ be weakly constant, and put $\mathrm{Fix}(f) := \sum_{x : X} f(x) = x$. Prove that $\mathrm{Fix}(f)$ is a proposition.
2. Prove that $X$ has a weakly constant map $X \to X$ exactly when it has a map $\lVert X \rVert \to X$.
:::

::: exercise exr:trnc-integers {level=2}
On $\mathbb{N} \times \mathbb{N}$ put $R((a, b), (c, d)) := (a + d = c + b)$. Prove $(\mathbb{N} \times \mathbb{N}) / R \simeq \mathbb{Z}$, with $\mathbb{Z}$ as in @def:mltt-integers. Do not use @thm:trnc-quotient-effective.
:::

::: exercise exr:trnc-generated-relation {level=2}
Let $A : \mathcal{U}_i$, and let $R$ be a family of propositions on $A$. Define zigzags by recursion on $k : \mathbb{N}$:
$$ \begin{aligned} Z_0(a, b) &:= (a = b), \\ Z_{k+1}(a, b) &:= \textstyle\sum_{c : A} Z_k(a, c) \times \bigl(R(c, b) + R(b, c)\bigr). \end{aligned} $$
Put $\tilde R(a, b) := \lVert \sum_{k : \mathbb{N}} Z_k(a, b) \rVert$. Prove that $\tilde R$ is an equivalence relation with values in propositions, and that $[a] \mapsto [a]$ extends to an equivalence $A / R \simeq A / \tilde R$.
:::

::: exercise exr:trnc-image-count {level=2 compute=true}
Count the maps $\mathrm{Fin}(3) \to \mathrm{Fin}(4)$ whose image has exactly $1$, $2$ and $3$ points. Prove the counts by hand. Then check them with the program in examples/F11/truncation, together with the fact that the image of each map is the least subset through which the map factors. This check covers maps between finite sets only, and it proves no theorem about types that are not sets.
:::

::: exercise exr:trnc-lean-range {level=2 lean=true}
In Lean, the image of a function `f` is the set `Set.range f`. Prove that `f` factors as a surjection onto `Set.range f` followed by an injection into the codomain, and that `Set.range f` lies in every set through which `f` factors. Compare with @thm:trnc-image-factorization at $n = -1$ and with @exr:trnc-image-least.

```lean
import Mathlib

example {α β : Type} (f : α → β) :
    Function.Surjective (Set.rangeFactorization f) ∧
    Function.Injective (Subtype.val : Set.range f → β) ∧
    Subtype.val ∘ Set.rangeFactorization f = f ∧
    ∀ S : Set β, (∀ a, f a ∈ S) → Set.range f ⊆ S := by
  sorry
```
:::

## Talk about it

- Tell a friend the difference between "here is a red sock" and "there merely is a red sock". Which of the two can you hand to someone?
- @sec:trnc-quotients takes the $0$-truncation of a coequalizer. Discuss what goes wrong without it, with the relation $R(\star, \star) := \mathbf{1}$ on $\mathbf{1}$.
- Discuss why the axiom of choice for sets is a hypothesis in this volume, while unique choice (@prop:trnc-unique-choice) is a theorem.
- *Teach it.* Explain @thm:trnc-image-factorization with @fig:trnc-factorization. Let your listener choose a map $\mathrm{Fin}(5) \to \mathrm{Fin}(4)$, and draw its image and its $0$-image.
- Project: Extend the program in examples/F11/truncation to finite groupoids. Compute the $0$-truncation of a finite groupoid as its set of components, and the image factorization of a functor between finite groupoids at the levels $-1$ and $0$.
