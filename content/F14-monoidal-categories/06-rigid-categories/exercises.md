---
title: Exercises
---

::: exercise exr:rgpv-matrices {level=1}
Let $V = K^2$ with the bases of @ex:rgpv-matrices. Write the second zigzag $(\operatorname{ev} \otimes 1_{V^*}) \circ (1_{V^*} \otimes \operatorname{coev})$ as a product of a $2 \times 8$ and an $8 \times 2$ matrix, and compute it.
:::

::: exercise exr:rgpv-super-dimension {level=1}
Let $V$ be the super vector space with $\dim V_0 = 2$ and $\dim V_1 = 3$. Find $\dim V$ and $\dim(V \otimes V)$, the second one also by counting the even and the odd basis tensors. What is the trace of the map that is $1$ on $V_0$ and $-1$ on $V_1$?
:::

::: exercise exr:rgpv-circle {level=1}
Compute $(e_1 e_3) e_2 (e_1 e_3)$ and $(e_1 e_3)^2$ in $\mathrm{TL}_4(\delta)$, once with pictures and once with the relations @eq:rgpv-tl-relations.
:::

::: exercise exr:rgpv-one-zigzag {level=2}
1. Let $X = K$ and $D = K^2$. Find linear maps $\operatorname{coev} \colon K \to X \otimes D$ and $\operatorname{ev} \colon D \otimes X \to K$ that satisfy the first equation of @eq:rgpv-zigzag and not the second one.
2. Let $\operatorname{ev} \colon D \otimes X \to I$ and $\operatorname{coev} \colon I \to X \otimes D$ be morphisms of a monoidal category that satisfy the first equation. Show that $e = (\operatorname{ev} \otimes 1_D) \circ (1_D \otimes \operatorname{coev})$ is an idempotent, so $e e = e$.
:::

::: exercise exr:rgpv-invertible {level=2}
Let $c \colon I \to X \otimes Y$ and $p \colon Y \otimes X \to I$ be isomorphisms, and let $\varphi = (1_X \otimes p) \circ (c \otimes 1_X)$. Show that $Y$ is a left dual of $X$ with $\operatorname{coev} = c$ and $\operatorname{ev} = p \circ (1_Y \otimes \varphi^{-1})$. Then show that $Y$ is also a right dual of $X$. Part 2 of @exr:rgpv-one-zigzag helps.
:::

::: exercise exr:rgpv-relation {level=2}
1. Let $S$ be the relation "$<$" on $\{1, 2, 3\}$. Find $S^*$ by two bends, as in @ex:rgpv-converse.
2. The category $\mathsf{Rel}$ has two scalars, the empty relation and the identity of $\{\ast\}$. For which relations $R \subseteq X \times X$ is $\operatorname{tr} R$ not empty? What is $\dim X$?
:::

::: exercise exr:rgpv-retract {level=2}
Let $\mathcal{C}$ be a monoidal category in which each idempotent $p$ splits, so $p = i r$ with $r i = 1$. Let $X$ have a left dual, and let $r \colon X \to Y$ and $i \colon Y \to X$ satisfy $r i = 1_Y$. Show that $Y$ has a left dual. Start with a splitting of $(i r)^*$.
:::

::: exercise exr:rgpv-representation {level=2}
Let $V$ be a finite-dimensional representation of a group $G$ over a field $K$, with the action $\rho$. Show that the dual representation $V^*$ of @def:rgal-dual is a left dual of $V$ in $\operatorname{Rep}_K(G)$. Of which map is $\rho^*(g)$ the mate?
:::

::: exercise exr:rgpv-rank {level=2}
Let $K_1$ and $K_2$ be fields and $R = K_1 \times K_2$. Describe the finitely generated projective $R$-modules and compute $\dim M \in R$ in the compact closed category of these modules. When does $\dim M$ determine $M$ up to isomorphism?
:::

::: exercise exr:rgpv-swap-trace {level=2}
Let $X$ be an object of a compact closed category. For $h \colon X \otimes X \to X \otimes X$ let
$$ P(h) = (1_X \otimes \widetilde{\operatorname{ev}}_X) \circ (h \otimes 1_{X^*}) \circ (1_X \otimes \operatorname{coev}_X) \colon X \to X . $$
Show $\operatorname{tr}(h) = \operatorname{tr}(P(h))$ and $P(\sigma_{X, X}) = 1_X$. Conclude $\operatorname{tr}(\sigma_{X, X}) = \dim X$, and check this for a super vector space.
:::

::: exercise exr:rgpv-cyclic-trace {level=2}
1. With $X$ as in @exr:rgpv-swap-trace let $c_1 = 1_X$ and $c_n = (c_{n-1} \otimes 1_X) \circ (1_{X^{\otimes (n-2)}} \otimes \sigma_{X, X})$ for $n \geq 2$. This is a cyclic permutation of the $n$ factors. Show $\operatorname{tr}(c_n) = \dim X$.
2. Let $X$ be a finite-dimensional space, and let a permutation with $k$ cycles act on $X^{\otimes n}$ by permuting the factors. Find its trace.
:::

::: exercise exr:rgpv-ev-epi {level=3}
Let $\mathcal{C}$ be a rigid abelian category with $\otimes$ additive in each variable, and let $I$ be simple. Show that $\operatorname{ev}_X$ is an epimorphism and $\operatorname{coev}_X$ is a monomorphism for each $X \neq 0$. Conclude: if $X \otimes Y = 0$, then $X = 0$ or $Y = 0$.
:::

::: exercise exr:rgpv-normal-form {level=3}
Let $d \neq 1$ be a planar matching from $n$ to $n$. Let $t$ be the greatest number for which the upper point $t$ is not joined to the lower point $t$, and let $j$ be the greatest number for which the upper points $j$ and $j + 1$ are joined.

1. Show that a normal word with the last letter $e_q$ joins the upper points $q$ and $q + 1$, and joins no upper points $k$ and $k + 1$ with $k > q$.
2. Show that the last block of the normal word of $d$ is $e_{t-1} e_{t-2} \cdots e_j$. How do you get the other blocks from the picture?
3. Read the normal word of the matching from $5$ to $5$ that joins the upper points $1, 4$ and $2, 3$, the lower points $2, 3$ and $4, 5$, and the upper point $5$ to the lower point $1$.
:::

::: exercise exr:rgpv-form {level=3}
Let $b(e_i, e_j) = B_{ij}$ be a bilinear form on $V = K^2$ with an invertible matrix $B$, let $C = B^{-1}$ and $\delta = \sum_{i, j} B_{ij} C_{ij}$. Show that there is a strict monoidal linear functor $F$ from $\mathsf{TL}(\delta)$ to the finite-dimensional spaces with $F(1) = V$ that sends $\operatorname{ev}$ to $b$ and $\operatorname{coev}$ to $1 \mapsto \sum_{i, j} C_{ij} \, e_i \otimes e_j$. For $q \in K^\times$ find a form with $\delta = -q - q^{-1}$.
:::

::: exercise exr:rgpv-idempotent {level=4 source=ridoutsaintaubin2014}
Let $p \neq 0$ be an idempotent of $\mathrm{TL}_n(\delta)$ with $e_i p = 0$ for all $i$. Show that the coefficient of $1$ in $p$ is $1$. For $n = 2$ and $n = 3$ find $p$ and all $\delta$ for which it exists. What is its trace for $n = 3$?
:::

::: exercise exr:rgpv-braid-check {level=2 compute=true}
Compute $s_1 s_2 s_1 - s_2 s_1 s_2$ in $\mathrm{TL}_3(\delta)$ for ten rational numbers $A$, for $\delta = -A^2 - A^{-2}$ and for $\delta = 2$. For which complex $A$ does the braid relation hold with $\delta = 2$?
:::

::: exercise exr:rgpv-lean {level=2 lean=true}
With $A = F(X)$, $B = G(X)$, $f = \theta_X$ and $f' = \theta_{X^*}$ the two hypotheses below are @eq:rgpv-theta-duals. Prove the core of @thm:rgpv-transformation-iso in Lean. In Mathlib `η_` is the coevaluation and `ε_` is the evaluation of an exact pairing.

```lean
import Mathlib.CategoryTheory.Monoidal.Rigid.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] {A A' B B' : C}
    [ExactPairing A A'] [ExactPairing B B'] (f : A ⟶ B) (f' : A' ⟶ B')
    (hη : η_ A A' ≫ (f ⊗ₘ f') = η_ B B') (hε : (f' ⊗ₘ f) ≫ ε_ B B' = ε_ A A') :
    IsIso f := by
  sorry
```
:::

## Talk about it

- Teach it: straighten a string on a table and explain with it why $\sum_i e_i \otimes e^i$ does not depend on the basis.
- Teleportation sends a state and no particle. Why does it not send a message faster than light? What does Bob know before the two bits arrive?
- Project: extend the Go package so that it computes the matrix of the traces $\operatorname{tr}(\bar{a} b)$ for all matchings $a$ and $b$, where $\bar{a}$ is $a$ upside down. For which $\delta$ is the determinant $0$ for $n = 2$ and $n = 3$?
