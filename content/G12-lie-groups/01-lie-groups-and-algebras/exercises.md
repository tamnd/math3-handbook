---
title: Exercises
---

::: exercise exr:gliea-dims {level=1}
Find the dimensions of $U(2)$, $SU(4)$, $Sp(3)$ and $SO(7)$. Two of them agree. Can the two groups be isomorphic?
:::

::: exercise exr:gliea-plane-motions {level=1}
Show that the group $E(2)$ of all isometries of the plane has two components, and describe both.
:::

::: exercise exr:gliea-affine {level=1}
In the group of the maps $x \mapsto ax + b$ with $a > 0$ compute $\exp(xv_1 + yv_2)$. Then check $\operatorname{Ad}(\exp X) = e^{\operatorname{ad} X}$ in the basis $v_1, v_2$.
:::

::: exercise exr:gliea-centers {level=1}
Find the centers of $U(n)$ and $SO(4)$. For $SU(n)$ see @ex:gliea-center-sun.
:::

::: exercise exr:gliea-gl-components {level=2}
1. Show that $GL(n, \mathbb{C})$ is connected. Hint: for $A \in GL(n, \mathbb{C})$, how many zeros does $z \mapsto \det(I + z(A - I))$ have?
2. Show that $GL(n, \mathbb{R})$ has two components.
:::

::: exercise exr:gliea-un-quotient {level=2}
Let $F \colon SU(n) \times U(1) \to U(n)$, $F(A, z) = zA$.

1. Show that $F$ is an onto homomorphism whose kernel is cyclic of order $n$.
2. Show that the manifolds $SU(n) \times U(1)$ and $U(n)$ are diffeomorphic.
3. Show that the groups are not isomorphic for $n \ge 2$.
:::

::: exercise exr:gliea-o2-normal {level=2}
Find infinitely many discrete normal subgroups of $O(2)$ that do not lie in the center.
:::

::: exercise exr:gliea-sp-intersection {level=2}
Consider $M(n, \mathbb{H})$ as a subset of $M(2n, \mathbb{C})$, as in @prop:gliea-quaternionic. Show that $Sp(n) = U(2n) \cap Sp(2n, \mathbb{C})$.
:::

::: exercise exr:gliea-heisenberg {level=2}
Compute the center and the adjoint representation of $\mathrm{Heis}$ from @eq:gliea-heisenberg. Check @eq:gliea-ad, and check that $\ker \operatorname{Ad}$ is the center.
:::

::: exercise exr:gliea-ker-ad {level=2}
Show that $\ker \operatorname{Ad} = SO(2)$ for $G = O(2)$, and that the center is $\{I, -I\}$. Which step in the proof of @cor:gliea-center fails?
:::

::: exercise exr:gliea-dim-two {level=2}
By @prop:lalg-dim-two there are two real Lie algebras of dimension 2 up to isomorphism. Find a connected Lie group for each. For one of them find two that are not isomorphic.
:::

::: exercise exr:gliea-aut-heisenberg {level=3}
Let $x, y, z$ be the basis of the Lie algebra $\mathfrak{n}_3$ of $\mathrm{Heis}$ with $[x, y] = z$. Find all its automorphisms, as matrices. Show that they form a Lie group of dimension 6 with two components.
:::

::: exercise exr:gliea-momentum {level=3}
Let $G = \mathbb{R}^{1,3} \rtimes O(1, 3)$ with the Lie algebra $\mathfrak{g}$, and let $\ell$ be a linear function on $\mathfrak{g}$. The group acts by $g \cdot \ell = \ell \circ \operatorname{Ad}(g^{-1})$. Put $p_i = \ell(P_i)$. Show that $p_0^2 - p_1^2 - p_2^2 - p_3^2$ is the same for $\ell$ and $g \cdot \ell$.
:::

::: exercise exr:gliea-sl2-real-forms {level=3}
Let $\mathfrak{g}$ be a real form of $\mathfrak{sl}(2, \mathbb{C})$. Show that $\mathfrak{g}$ is isomorphic to $\mathfrak{sl}(2, \mathbb{R})$ or to $\mathfrak{su}(2)$. Hint: if $\kappa(X, X) > 0$ for some $X \in \mathfrak{g}$, find the eigenvalues of $\operatorname{ad} X$.
:::

::: exercise exr:gliea-schur-commuting {level=4 source=schur1905b}
Let $\mathcal{A}$ be a space of complex $n \times n$ matrices that commute with each other. Show that $\dim \mathcal{A} \le \lfloor n^2/4 \rfloor + 1$, and find an algebra with this dimension. Hint: make all matrices upper triangular. Then use induction with the block without the first row and column, and with the block without the last row and column.
:::

::: exercise exr:gliea-bianchi {level=4 source=bianchi1898}
Let $\mathfrak{g}$ be a real Lie algebra of dimension 3, with the derived algebra $\mathfrak{g}' = [\mathfrak{g}, \mathfrak{g}]$. Classify $\mathfrak{g}$ up to isomorphism by the dimension of $\mathfrak{g}'$. Show that for dimension 2 the algebra is given by an invertible real $2 \times 2$ matrix, up to conjugation and a factor $c \ne 0$. Show that for dimension 3 there are two algebras.
:::

::: exercise exr:gliea-cubic {level=2 compute=true}
A cubic form $f$ on $\mathbb{R}^3$ has the group $\{ A \in GL(3, \mathbb{R}) : f(Av) = f(v) \text{ for all } v \}$. Write a program that finds the dimension of its Lie algebra by a null space. Try $xyz$, $x^3 + y^3 + z^3$, and forms with random integer coefficients.
:::

::: exercise exr:gliea-lean {level=2 lean=true}
Prove in Lean that conjugation by an invertible matrix respects the commutator of matrices.

```lean
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Algebra.Lie.OfAssociative
import Mathlib.Basic.Real.Basic

example {n : Type*} [Fintype n] [DecidableEq n] (g : (Matrix n n ℝ)ˣ)
    (X Y : Matrix n n ℝ) :
    (g : Matrix n n ℝ) * ⁅X, Y⁆ * (↑g⁻¹ : Matrix n n ℝ) =
      ⁅(g : Matrix n n ℝ) * X * (↑g⁻¹ : Matrix n n ℝ),
        (g : Matrix n n ℝ) * Y * (↑g⁻¹ : Matrix n n ℝ)⁆ := by
  sorry
```
:::

::: lean exr:gliea-lean
:::
