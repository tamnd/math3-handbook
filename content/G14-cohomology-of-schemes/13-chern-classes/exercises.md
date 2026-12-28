---
title: Exercises
---

The conventions of Section 13.1 hold.

::: exercise exr:chrn-quadric {level=1}
Compute $c(\mathcal{T}_X)$ for $X = \mathbb{P}^1 \times \mathbb{P}^1$ and the degree of $c_2(\mathcal{T}_X)$.
:::

::: exercise exr:chrn-segre-line {level=1}
Find the Segre classes of $\mathcal{O}(a) \oplus \mathcal{O}(b)$ on $\mathbb{P}^1$.
:::

::: exercise exr:chrn-twist {level=1}
Let $\mathcal{E}$ have rank $2$ and let $\mathcal{L}$ be invertible. Express $c_1$ and $c_2$ of $\mathcal{E} \otimes \mathcal{L}$. Show that $c_1^2 - 4c_2$ does not change.
:::

::: exercise exr:chrn-product-of-spaces {level=2}
Show that the classes $[L_i \times L_j]$ of products of linear subspaces are a basis of $A_\ast(\mathbb{P}^n \times \mathbb{P}^m)$. Find the ring.
:::

::: exercise exr:chrn-diagonal-class {level=2}
Show that $[\Delta] = \sum_{i=0}^{n}[L_i \times L_{n-i}]$ for the diagonal $\Delta \subset \mathbb{P}^n \times \mathbb{P}^n$.
:::

::: exercise exr:chrn-euler-hypersurface {level=2}
Let $X \subset \mathbb{P}^{n+1}$ be a smooth hypersurface of degree $d$. Show that $\int_Xc_n(\mathcal{T}_X) = \frac{1}{d}\bigl((1 - d)^{n+2} - 1\bigr) + n + 2$. Which numbers do you get for $d = 2$?
:::

::: exercise exr:chrn-quintic {level=3 compute=true}
Let $\mathcal{S}$ be the universal subbundle on $G = \operatorname{Gr}(2, 5)$. Compute the degree of $c_6(\operatorname{Sym}^5\mathcal{S}^\vee)$, by hand or with the package `examples/G14/chern`. What does it say about lines on a hypersurface of degree $5$ in $\mathbb{P}^4$?
:::

::: exercise exr:chrn-conics {level=3}
Let $K$ be algebraically closed with $\operatorname{char}K \neq 2$. Conics in $\mathbb{P}^2$ are points of a $\mathbb{P}^5$.

1. Show that exactly one smooth conic touches five given lines if no three of them have a common point.
2. The conics that touch a line form a hypersurface of degree $2$ in $\mathbb{P}^5$, and those that touch a smooth conic one of degree $6$. Why are $2^5$ and $6^5$ no answers for five lines and for five conics?
:::

::: exercise exr:chrn-double-points {level=3}
Let $K$ be algebraically closed, $C$ a smooth projective curve of genus $g$ and $f : C \to \mathbb{P}^2$ a morphism with $\deg f^\ast\mathcal{O}(1) = d$. Let $\mathcal{T}_C \to f^\ast\mathcal{T}_{\mathbb{P}^2}$ be injective in each fibre. Suppose that $f$ is injective but for $r$ pairs of points, and that at each pair the image has two different tangent lines. Show that $r = \frac{1}{2}(d - 1)(d - 2) - g$.
:::

::: exercise exr:chrn-grassmannian {level=3}
Show that $A_k(\operatorname{Gr}(2, 4))$ is free of rank $1, 1, 2, 1, 1$ for $k = 0, \dots, 4$. Use the pairs of a point and a line through it.
:::

::: exercise exr:chrn-tor {level=3}
Compute $\operatorname{Tor}_i$ of the rings of $V$ and $W$ in @ex:chrn-planes for all $i$, and check @thm:chrn-serre.
:::

::: exercise exr:chrn-associative {level=4 source=stacksproject2026}
For a function $\lambda$ on a scheme $T$ let $T_\lambda$ be the subscheme $\lambda = 0$. Let $t_\lambda^!$ be the Gysin homomorphism of $\{0\} \to \mathbb{A}^1$ for $\lambda : T \to \mathbb{A}^1$.

1. Compute $t_\lambda^![W]$ for a subvariety $W$. Show that $t_\lambda^!t_\mu^! = t_\mu^!t_\lambda^!$ for two functions $\lambda, \mu$ on $T$.
2. Let $j$ be a regular embedding such that $j^!$ commutes with all $t_\lambda^!$. Show that $j^!$ commutes with $i^!$ for each regular embedding $i$. Compare two classes on a deformation space that agree for $\lambda \neq 0$.
3. Conclude that any two Gysin homomorphisms commute.
4. Write $(\alpha \cdot \beta) \cdot \gamma$ and $\alpha \cdot (\beta \cdot \gamma)$ with $\alpha \times \beta \times \gamma$ and two Gysin homomorphisms. Prove @thm:chrn-associative.
:::

::: exercise exr:chrn-lean {level=2 lean=true}
Let $h$ be the class of $X$ in $\mathbb{Z}[X]/(X^{n+1})$. Show in Lean that $1 + h$ is a unit.

```lean
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.RingTheory.Nilpotent.Basic

open Polynomial

theorem isUnit_one_add_class (n : ℕ) :
    IsUnit (1 + Ideal.Quotient.mk (Ideal.span {(X : ℤ[X]) ^ (n + 1)}) X) := by
  sorry
```
:::

## Talk about it

1. Why do we need a class that lives on $V \cap W$, and not only on $X$?
2. Where does the proof of the sum formula use that $f^\ast$ is injective?
3. The length is easy to compute, and the right multiplicity is not. When is the length enough?

Project: which numbers does the Go package give for lines on hypersurfaces of degree $2n - 3$ in $\mathbb{P}^n$? Look for patterns.
