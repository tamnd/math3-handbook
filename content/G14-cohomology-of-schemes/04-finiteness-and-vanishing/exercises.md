---
title: Exercises
---

In these exercises $k$ is a field, and $C_d$ is the curve $(s^d : s^{d-1}t : st^{d-1} : t^d)$ of Section 4.1.

::: exercise exr:sfin-not-finite {level=1}
Let $U = \mathbb{A}^2_k \setminus \{0\}$. Show that $H^0(\mathbb{A}^1_k, \mathcal{O})$ and $H^1(U, \mathcal{O}_U)$ have infinite dimension over $k$. Show that $H^1(U, \mathcal{O}_U)$ is not even a finite module over $k[x, y] = H^0(U, \mathcal{O}_U)$. Which hypothesis of @thm:sfin-serre is missing?
:::

::: exercise exr:sfin-skyscraper {level=1}

1. Let $P$ be a closed point of a proper scheme $X$ over $k$. Find $\chi(X, \kappa(P))$.
2. Let $Z = V_+(F) \subset \mathbb{P}^1_k$ for a form $F$ of degree $d \geq 1$. Find $\chi(\mathcal{O}_Z)$ from an exact sequence. Compare the points of $Z$ for $F = x_0^2$, $F = x_0x_1$ and, over $k = \mathbb{R}$, $F = x_0^2 + x_1^2$.
:::

::: exercise exr:sfin-plane-curve {level=1}
Let $C \subset \mathbb{P}^2_k$ be a plane curve of degree $d \geq 1$. Show that $H^1(\mathcal{O}_C(m)) = 0$ if and only if $m \geq d - 2$. Deduce that the sheaf $\mathcal{O}_C$ on $\mathbb{P}^2_k$ has regularity $d - 1$.
:::

::: exercise exr:sfin-disjoint-lines {level=1}
Let $X \subset \mathbb{P}^3_k$ be the union of $r \geq 1$ lines, no two of which meet. Find $p_a(X)$. For which $r$ does a plane curve of degree $r$ have the same arithmetic genus?
:::

::: exercise exr:sfin-regularity-basic {level=1}
Let $n \geq 1$. Find the regularity on $\mathbb{P}^n_k$ of $\mathcal{O}(a)$ for $a \in \mathbb{Z}$, of $\kappa(P)$ for a closed point $P$, and of $\mathcal{O}_L$ for a line $L$. What is the regularity of $\mathcal{F}(a)$ if $\mathcal{F}$ has the regularity $r$?
:::

::: exercise exr:sfin-regularity-intersection {level=2}
Let $X \subset \mathbb{P}^3_k$ be a complete intersection of type $(a, b)$. Show $\operatorname{reg}\mathcal{I}_X = a + b - 1$. What does this say for $a = 1$? In which degrees are generators of the ideal of $X$?
:::

::: exercise exr:sfin-punctured-cone {level=2}
Let $X \subseteq \mathbb{P}^n_k$ be a nonempty closed subscheme with $n \geq 1$. Let $T = S/I$ with the saturated ideal $I$ of $X$. The *punctured cone* $U$ is $\operatorname{Spec} T$ without the point where all $x_j$ are $0$.

1. Show $H^i(U, \mathcal{O}_U) \cong \bigoplus_{m \in \mathbb{Z}}H^i(X, \mathcal{O}_X(m))$ for all $i \geq 0$.
2. For $X = C_4$ find the dimension of $H^0(U, \mathcal{O}_U)/T$, and an element that generates this module.
3. Is $H^0(U, \mathcal{O}_U)$ a finite $T$-module if $X$ is one rational point?
:::

::: exercise exr:sfin-five-points {level=2}
Let $\Gamma \subset \mathbb{P}^2_k$ be a set of five rational points, no four of them on a line, with its reduced structure and its ideal sheaf $\mathcal{I}$.

1. Let $P \in \Gamma$. Find a product of two linear forms that is $0$ at the other four points and not at $P$.
2. Find $h^1(\mathcal{I}(m))$ for all $m$, and $\operatorname{reg}\mathcal{I}$.
3. Show that $(1 : 0 : 0)$, $(0 : 1 : 0)$, $(0 : 0 : 1)$, $(1 : 1 : 1)$, $(1 : 1 : 0)$ is such a set over each field $k$.
4. Show $h^1(\mathcal{I}(2)) > 0$ for five points with four of them on a line.
:::

::: exercise exr:sfin-projections {level=2}
Let $d \geq 4$ and $2 \leq a \leq d - 2$. Let $C \subset \mathbb{P}^{d-1}_k$ be the image of $\mathbb{P}^1_k$ under the map with the coordinates $s^{d-e}t^e$ for $0 \leq e \leq d$, $e \neq a$. This is a projection of the rational normal curve from a point.

1. Show that the map is a closed immersion.
2. Show that $h^1(\mathcal{I}_C(m))$ is $1$ for $m = 1$ and $0$ for all other $m$. So $C$ is not projectively normal, for every $d$.
3. Find $\operatorname{reg}\mathcal{I}_C$. Compare with $C_d$.
:::

::: exercise exr:sfin-euler-tensor {level=2}
Let $X$ be a proper scheme over $k$ and $\mathcal{E}$ a locally free sheaf of rank $r$ on $X$.

1. Let $\mathcal{F}$ be coherent with finite support. Show $\chi(\mathcal{F} \otimes \mathcal{E}) = r \cdot h^0(\mathcal{F})$.
2. Let $X$ be an integral curve and $\mathcal{L} \to \mathcal{M}$ a nonzero morphism of invertible sheaves. Show that it is injective, and that $\chi(\mathcal{M} \otimes \mathcal{E}) - \chi(\mathcal{L} \otimes \mathcal{E}) = r(\chi(\mathcal{M}) - \chi(\mathcal{L}))$.
3. Is part 1 true for each coherent $\mathcal{E}$ that has rank $r$ at the generic point of $X = \mathbb{P}^1_k$?
:::

::: exercise exr:sfin-global-functions {level=2}
Let $X$ be a nonempty proper scheme over $k$ and $B = H^0(X, \mathcal{O}_X)$.

1. Show that $X$ is connected if and only if the ring $B$ is local.
2. Let $B$ be a field that is separable over $k$, and let $\bar{k}$ be an algebraic closure of $k$. Show that $X_{\bar{k}}$ has exactly $[B : k]$ connected components.
3. Let $k = \mathbb{R}$. Find $B$ for $\mathbb{P}^1_{\mathbb{C}}$, seen as a scheme over $\mathbb{R}$, and for the curve $X = V_+(x_0^2 + x_1^2) \subset \mathbb{P}^2_{\mathbb{R}}$. Both are integral. Describe both over $\mathbb{C}$.
:::

::: exercise exr:sfin-monomial-curves {level=2 compute=true}
Let $0 < a < b < d$ have no common divisor, and let $C \subset \mathbb{P}^3_k$ be the image of $(s : t) \mapsto (s^d : s^{d-a}t^a : s^{d-b}t^b : t^d)$ with the reduced structure. On the chart $x_0 \neq 0$ the ring of $C$ is spanned by the monomials $u^e$ with $e$ a sum of numbers from $\{a, b, d\}$. On the chart $x_3 \neq 0$ it is the same with $\{d - b, d - a, d\}$.

1. Find a rule that says for which exponents $e$ the monomial $s^{md-e}t^e$ is a section of $\mathcal{O}_C(m)$, and one for $H^1(\mathcal{O}_C(m))$.
2. Compute $h^1(\mathcal{I}_C(m))$, $p_a(C)$ and $\operatorname{reg}\mathcal{I}_C$ for all such curves of degree $5$ and $6$.
3. Which of these curves have no gaps? Which group decides the regularity?
:::

::: exercise exr:sfin-ample-descends {level=3}
Let $A$ be a Noetherian ring, $X$ a proper scheme over $A$, $f : X' \to X$ a finite surjective morphism and $\mathcal{L}$ an invertible sheaf on $X$ with $f^\ast\mathcal{L}$ ample. Show that $\mathcal{L}$ is ample, in these steps.

1. Reduce to the case that $X$ and $X'$ are integral, and that $\mathcal{L}|_Z$ is ample for each closed subscheme $Z$ of $X$ whose underlying set is not $X$.
2. Let $\mathcal{I} \neq 0$ be a coherent sheaf of ideals on $X$, and $r = [K(X') : K(X)]$. Construct a coherent sheaf $\mathcal{G}$ on $X'$ and a morphism $\varphi : f_\ast\mathcal{G} \to \mathcal{I}^{\oplus r}$ to the direct sum of $r$ copies of $\mathcal{I}$, such that $\varphi$ is an isomorphism at the generic point of $X$.
3. Show $H^1(X, \mathcal{I} \otimes \mathcal{L}^m) = 0$ for all large $m$, and finish the proof.
:::

::: exercise exr:sfin-quasi-coherent {level=3}
Let $\mathcal{F} = \bigoplus_{a \geq 0}\mathcal{O}(-a)$ on $\mathbb{P}^n_k$, $n \geq 1$.

1. Show that $\mathcal{F}$ is quasi-coherent, and that $H^n(\mathcal{F}(m)) \neq 0$ for all $m$. Which step in the proof of @thm:sfin-serre fails?
2. Let $\mathcal{F}$ be a quasi-coherent sheaf on $\mathbb{P}^1_k$ whose stalk at the generic point has finite dimension over $K(\mathbb{P}^1_k)$. Show that $H^1(\mathcal{F}(m)) = 0$ for all large $m$.
3. Show that part 2 is false on $\mathbb{P}^2_k$, also if the stalk at the generic point is $0$.
:::

::: exercise exr:sfin-general-line {level=3}
Let $\mathcal{F}$ be an $m$-regular coherent sheaf on $\mathbb{P}^n_k$, $n \geq 1$. Let $H = V_+(h)$ be a hyperplane such that multiplication by $h$ is injective on $\mathcal{F}(-1) \to \mathcal{F}$.

1. Show that $\mathcal{F}|_H$ is $m$-regular on $H \cong \mathbb{P}^{n-1}_k$. Show that such an $H$ exists if $k$ is infinite.
2. Let $\mathcal{I}$ be the ideal sheaf of a set $\Gamma$ of $r \geq 1$ rational points of $\mathbb{P}^2_k$. Show $1 \leq \operatorname{reg}\mathcal{I} \leq r$. Show that $\mathcal{I}|_L$ has regularity $0$ if the line $L$ does not meet $\Gamma$.
3. Let $L$ contain exactly $c$ points of $\Gamma$. Show $\operatorname{reg}\mathcal{I} \geq c$. Find $\operatorname{reg}\mathcal{I}$ if all points of $\Gamma$ lie on one line.
:::

::: exercise exr:sfin-class-group {level=3}
Let $X$ be a Noetherian scheme. Let $G(X)$ be the abelian group with one generator $[\mathcal{F}]$ for each isomorphism class of coherent sheaves on $X$, and the relation $[\mathcal{F}] = [\mathcal{F}'] + [\mathcal{F}'']$ for each exact sequence $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$.

1. Show that the classes $[\mathcal{O}_Z]$ of the integral closed subschemes $Z$ generate $G(X)$.
2. Let $X$ be integral. Show that the rank at the generic point gives a surjective homomorphism $G(X) \to \mathbb{Z}$, and that the classes $[\mathcal{O}_Z]$ with $Z \neq X$ generate its kernel.
3. Show $G(\operatorname{Spec}\mathbb{Z}) \cong \mathbb{Z}$ by the rank.
4. Show $G(\mathbb{P}^1_k) \cong \mathbb{Z}^2$ by the rank and $\chi$. Find $[\mathcal{O}(m)]$ in the basis $[\mathcal{O}]$, $[\kappa(Q)]$ for a rational point $Q$.
:::

::: exercise exr:sfin-low-degree {level=4}
Let $k$ be algebraically closed and $d \in \{3, 4, 5\}$. Let $C \subset \mathbb{P}^3_k$ be an integral curve that is not contained in a plane. Assume that for some plane $H$ the scheme $\Gamma = C \cap H$ is reduced and has exactly $d$ points, no three of them on a line. Let $\mathcal{I}$ be the ideal sheaf of $C$, and $a_m = h^1(\mathcal{I}(m))$.

1. Show that $\mathcal{I}$ is $(d - 1)$-regular if and only if $a_{d-2} = 0$. Show $a_1 \leq d - 3$ and $a_1 \geq a_2 \geq a_3 \geq \cdots$.
2. Show $a_{d-2} = 0$ for $d = 3$ and $d = 4$.
3. Let $d = 5$ and $a_3 \neq 0$. Show that $C$ lies in a complete intersection $X$ of type $(2, 3)$, and that the ideal sheaf of $C$ in $X$ is $\mathcal{O}_L(-5)$ for a line $L$ with $C \cap L$ of length $5$. Derive a contradiction.
4. So $\operatorname{reg}\mathcal{I} \leq d - 1$. Name a curve of degree $d$ with $\operatorname{reg}\mathcal{I} = d - 1$ for each $d \geq 3$.
:::

::: exercise exr:sfin-lean {level=2 lean=true}
Prove in Lean 4 that the alternating sum of the dimensions in a finite exact sequence $0 \to V_0 \to V_1 \to \dots \to V_n \to 0$ of vector spaces is $0$. The first statement helps: the partial sums count the image of the last map.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Exact.Basic
import Mathlib.Algebra.BigOperators.Intervals

open Module

variable {K : Type*} [Field K] (V : ℕ → Type*) [∀ i, AddCommGroup (V i)]
  [∀ i, Module K (V i)] [∀ i, FiniteDimensional K (V i)]

theorem alternating_partial_sum (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) =
      (-1) ^ n * finrank K (LinearMap.range (d n)) := by
  sorry

theorem alternating_sum_eq_zero (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ)
    (hn : Subsingleton (V (n + 1))) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) = 0 := by
  sorry
```
:::

## Talk about it

1. The theorems of this chapter are false on $\mathbb{A}^1_k$. In which proofs does a projective or proper scheme enter, and at which step?
2. The regularity is one number for infinitely many groups. Which questions about a curve does it answer, and which not?
3. Two curves with the same degree and the same arithmetic genus can have different gaps. Look for examples in this chapter.

Project: extend the program to monomial curves in $\mathbb{P}^4_k$. For each degree up to $8$ find the largest regularity among them. Compare it with the degree, and guess a bound.
