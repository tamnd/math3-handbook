---
title: Exercises
---

::: exercise exr:geon-covolume {level=1}
Find the covolume of the lattice with the basis $(4, 1)$, $(1, 3)$. Is $(5, 4)$, $(-3, 2)$ also a basis of it?
:::

::: exercise exr:geon-rotated-square {level=1}
A square of side $3$ has its center at $0$. Show that it contains a point of $\mathbb{Z}^2$ other than $0$, for every rotation of the square.
:::

::: exercise exr:geon-163 {level=1}
Compute $M_K$ for $K = \mathbb{Q}(\sqrt{-163})$. Every ideal $\mathfrak{a}$ contains $\alpha \neq 0$ with $\operatorname{N}(\alpha) = k\operatorname{N}\mathfrak{a}$ for a small integer $k$. Which bound for $k$ do you get from @thm:geon-small-element, and which from the proof of @prop:idfn-class-bound?
:::

::: exercise exr:geon-congruence {level=1}
Show that the points $(x, y) \in \mathbb{Z}^2$ with $x \equiv 3y \pmod 7$ are a sublattice of index $7$, and find a basis.
:::

::: exercise exr:geon-bases {level=2}
Prove @prop:geon-bases.
:::

::: exercise exr:geon-index {level=2}
Prove @prop:geon-index. Use @prop:fab-index-det.
:::

::: exercise exr:geon-compact {level=2}
Prove @cor:geon-compact from @thm:geon-minkowski, without part 2 of @lem:geon-blichfeldt.
:::

::: exercise exr:geon-x2-2y2 {level=2}
Let $p$ be a prime with $p \equiv 1$ or $3 \pmod 8$. Show with an ellipse that $p = x^2 + 2y^2$ has a solution in integers.
:::

::: exercise exr:geon-real-quadratic {level=2}
Let $K$ be a real quadratic field. Deduce $d_K \geq 5$ from @thm:geon-ramified-prime and @thm:nrmd-stickelberger.
:::

::: exercise exr:geon-short-plane {level=2}
Show that every lattice $\Lambda$ in $\mathbb{R}^2$ contains a vector $v \neq 0$ with $\lvert v \rvert \leq \sqrt{4\operatorname{covol}(\Lambda)/\pi}$. Compare the constant with the one in A7, @lem:dede-short-vector.
:::

::: exercise exr:geon-linear-forms {level=3}
Prove @prop:geon-linear-forms.
:::

::: exercise exr:geon-volume {level=3}
Complete the proof of part 1 of @lem:geon-volume. Compute the bodies $B_{1,0}(t)$ and $B_{0,1}(t)$, and then the two integrals of the induction.
:::

::: exercise exr:geon-circle {level=3}
Let $\Lambda$ be a lattice in $\mathbb{R}^2$, and let $N(R)$ be the number of its points in the disc $\lvert x \rvert \leq R$. Show that there is a constant $c$ with $\lvert N(R) - \pi R^2/\operatorname{covol}(\Lambda) \rvert \leq cR$ for all $R \geq 1$.
:::

::: exercise exr:geon-growth {level=3}
Let $c$ be a number with $1 < c < \frac{e\sqrt\pi}{2} = 2.40\ldots$. Show that $\sqrt{\lvert d_K \rvert} > c^n$ for all number fields $K$ of degree $n$, if $n$ is large enough. Which numbers $c$ are possible for totally real fields?
:::

::: exercise exr:geon-good-basis {level=3}
Show that every lattice $\Lambda$ in $\mathbb{R}^2$ has a basis $v, w$ with $\lvert v \rvert\lvert w \rvert \leq \frac{2}{\sqrt3}\operatorname{covol}(\Lambda)$.
:::

::: exercise exr:geon-dense {level=4 source=gauss1831a}
All nonzero vectors of a lattice have length at least $1$. What is the smallest possible covolume in $\mathbb{R}^2$? And in $\mathbb{R}^3$? For $\mathbb{R}^3$, choose a basis $a, b, c$ of short vectors, and compare the determinant of its inner products with $\lvert a \rvert^2\lvert b \rvert^2\lvert c \rvert^2$.
:::

::: exercise exr:geon-thousand {level=2 compute=true}
There are $1000$ ideals of $\mathbb{Z}[\sqrt{-5}]$ with norm at most $720$. Find with @alg:geon-short the smallest quotient $\operatorname{N}(\alpha)/\operatorname{N}\mathfrak{a}$ for each of them. How often does each value occur, and what does it mean?
:::

::: exercise exr:geon-lean {level=2 lean=true}
Prove in Lean that a convex symmetric set of area more than $4$ in the plane contains a point of $\mathbb{Z}^2$ other than $0$. Use Mathlib's form of Minkowski's theorem, `exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory in
example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 4 < volume C) :
    ∃ a : Fin 2 → ℤ, a ≠ 0 ∧ (fun i => (a i : ℝ)) ∈ C := by
  sorry
```
:::
