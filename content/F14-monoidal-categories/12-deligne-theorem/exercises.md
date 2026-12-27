---
title: Exercises
---

::: exercise exr:dlgn-shapes-of-three {level=1}
Let $\dim X = 4$ in characteristic 0. Compute $\dim S_\lambda(X)$ for $\lambda = (3)$, $(2, 1)$ and $(1^3)$, and check @eq:dlgn-schur-decomposition with your numbers.
:::

::: exercise exr:dlgn-powers-of-a-cycle {level=1}
Let $c \in S_n$ be a cycle of length $n$, and let $k \geq 1$. Find $\operatorname{tr}(P_{c^k})$ on $X^{\otimes n}$ in terms of $t = \dim X$.
:::

::: exercise exr:dlgn-composites {level=1}
Let $\pi$ from 2 to 3 have the blocks $\{1, 1'\}, \{2\}, \{2', 3'\}$, where $i'$ is a lower point. Let $\sigma_1$ and $\sigma_2$ from 3 to 1 have the blocks $\{1, 1'\}, \{2, 3\}$ and $\{1\}, \{2, 3, 1'\}$. Compute $\sigma_1 \circ \pi$ and $\sigma_2 \circ \pi$ in $\mathsf{Par}(t)$.
:::

::: exercise exr:dlgn-rectangle {level=1}
Use the rule of @fig:dlgn-hook-shape. How many boxes has the smallest $\lambda$ such that $S_\lambda$ kills a super space of dimension $p|q$? Find all $\lambda$ with 7 boxes that kill one of dimension $2|1$.
:::

::: exercise exr:dlgn-sum-of-dimensions {level=2}
Show that $\sum_{\lambda \vdash n} f^\lambda \dim S_\lambda(X) = t^n$ in the situation of @thm:dlgn-dimension. Then derive $\sum_{\lambda} (f^\lambda)^2 = n!$ from it.
:::

::: exercise exr:dlgn-square-of-a-sum {level=2}
Let $X$ and $Y$ be objects of a category as in @thm:dlgn-dimension, and let $S^2$ be the symmetric square. Show that $S^2(X \oplus Y) \cong S^2 X \oplus S^2 Y \oplus (X \otimes Y)$. Which identity of polynomials is this?
:::

::: exercise exr:dlgn-transpose {level=2}
Let $\lambda'$ be the transposed diagram of $\lambda$. Compare $\dim S_\lambda$ at $-t$ with $\dim S_{\lambda'}$ at $t$. What does this say about $K^d$ and a super space of dimension $0|d$?
:::

::: exercise exr:dlgn-golden {level=2}
Let $X$ be an object with $X \otimes X \cong I \oplus X$ in a compact closed linear monoidal category with $\operatorname{End}(I) = K$ and finite direct sums. Find an equation for $\dim X$ and check it for $L_3 \in \mathsf{Ver}_5$. Show that no symmetric fusion category in characteristic 0 has such an object.
:::

::: exercise exr:dlgn-two-points {level=2}
Let $K$ have characteristic 0. Describe the algebra $\operatorname{End}(X)$ in $\operatorname{Rep}(S_t)$ for $t = 1$ and for $t = 0$. In both cases find the image of $X$ in $\operatorname{Rep}(S_t) / \mathcal{N}$.
:::

::: exercise exr:dlgn-six-points {level=2}
Let $S_3$ act on $V = K^3$, with $K$ of characteristic 0. Find the dimension of the space of maps $V^{\otimes 3} \to V^{\otimes 3}$ that commute with $S_3$ in two ways: with partitions and with the character of $V$.
:::

::: exercise exr:dlgn-lean {level=2 lean=true}
Prove @eq:dlgn-cycles for the transposition of two factors of a vector space. The map `TensorProduct.comm K M M` is the swap.

```lean
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.TensorProduct.Basis
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

open TensorProduct

example {K M : Type*} [Field K] [AddCommGroup M] [Module K M] [FiniteDimensional K M] :
    LinearMap.trace K (M ⊗[K] M) (TensorProduct.comm K M M).toLinearMap =
      Module.finrank K M := by
  sorry
```
:::

::: exercise exr:dlgn-super-negligible {level=3}
Show that in $\mathsf{sVect}_K$ only $0$ is negligible. Then let $F \colon \mathcal{C} \to \mathsf{sVect}_K$ be a $K$-linear symmetric strong monoidal functor, with $\mathcal{C}$ compact closed and linear with $\operatorname{End}(I) = K$. Show that $F(f) = 0$ implies that $f$ is negligible. Is the converse true?
:::

::: exercise exr:dlgn-killed-powers {level=3}
Let $K$ have characteristic 0. Show that no Schur functor kills the object $X$ of $\operatorname{Rep}(S_t)$, for each $t \in K$. For $t = n$, which $S_\lambda(X)$ become $0$ in the quotient by $\mathcal{N}$? Why does this not contradict @prop:dlgn-growth-schur?
:::

::: exercise exr:dlgn-temperley-lieb-one {level=3}
Let $\mathcal{N}$ be the ideal of the negligible morphisms in the Temperley-Lieb category (@def:rgpv-temperley-lieb) with $\delta = 1$ over a field $K$. Show that a combination $\sum_i a_i D_i$ of diagrams from $n$ to $m$ is in $\mathcal{N}$ exactly if $\sum_i a_i = 0$. Describe the quotient.
:::

::: exercise exr:dlgn-verlinde-products {level=3}
Show that $J_2 \otimes J_p \cong J_p \oplus J_p$. Then show for $1 \leq r, s < p$ that in $\mathsf{Ver}_p$
$$ L_r \otimes L_s \cong \bigoplus_{i = 1}^{m} L_{\lvert r - s \rvert + 2 i - 1} , \qquad m = \min(r, s, p - r, p - s) . $$
:::

::: exercise exr:dlgn-jucys-murphy {level=4 source=okounkovvershik1996}
Let $K$ have characteristic 0 and $\lambda \vdash n$.

1. Show that the elements $J_1, \dots, J_n$ of $K[S_n]$ commute.
2. Show that $S^\lambda$ has a basis $(v_T)$, numbered by the standard tableaux $T$ of shape $\lambda$, such that $J_i v_T = c_T(i) v_T$. Here $c_T(i)$ is the content of the box of $T$ with the number $i$.
3. Show that the vector $(c_T(1), \dots, c_T(n))$ determines $T$ and its shape.
:::

## Talk about it

- Teach it: explain without formulas why an object with $\frac{1}{2}$ points is possible, and why it cannot be a space.
- Project: use the package `partitions` to compute the ranks of the matrices of traces $\operatorname{tr}(\sigma \pi)$ on the diagrams from 2 to 2 for many $t$. At which $t$ does the rank fall?
