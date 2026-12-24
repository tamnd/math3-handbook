---
title: Exercises
---

::: exercise exr:dgeo-sqrt2-sqrt5 {level=1}
Find all best denominators $q \leq 50$ for the pair $(\sqrt2, \sqrt5)$, and the two fractions for the last one.
:::

::: exercise exr:dgeo-ellipse {level=1}
Let $K$ be the ellipse $\frac{x^2}9 + 4y^2 \leq 1$. Find $\lambda_1$ and $\lambda_2$ for $\mathbb{Z}^2$, and check both bounds of @thm:dgeo-second-theorem.
:::

::: exercise exr:dgeo-square-polar {level=1}
Find the polar body of the square $|x|_\infty \leq 1$ in $\mathbb{R}^2$, and then the polar body of the result.
:::

::: exercise exr:dgeo-independent {level=1}
Show that $1, \sqrt2, \sqrt3$ are linearly independent over $\mathbb{Q}$.
:::

::: exercise exr:dgeo-pigeonhole {level=2}
Let $A$ be a real $n \times m$ matrix, and let $M, k \geq 1$ be integers with $(M + 1)^m > k^n$. Prove with the pigeonhole principle that there are $q \in \mathbb{Z}^m$, $q \neq 0$, and $p \in \mathbb{Z}^n$ with $|q|_\infty \leq M$ and $|Aq - p|_\infty < \frac1k$.
:::

::: exercise exr:dgeo-plane-basis {level=2}
Let $K$ be an ellipse and $\Lambda$ a lattice in the plane. Show that independent vectors $v_1, v_2 \in \Lambda$ with $|v_i|_K = \lambda_i$ are a basis of $\Lambda$. Show that this is false for the square $|x| + |y| \leq 1$ and $\Lambda = \mathbb{Z}^2 + \mathbb{Z}(\frac12, \frac12)$.
:::

::: exercise exr:dgeo-four {level=2}
Let $\Lambda = \mathbb{Z}^4 + \mathbb{Z}(\frac12, \frac12, \frac12, \frac12)$, and let $K$ be the unit ball. Find the minima. Find four vectors that attain them and are no basis, and four that are a basis.
:::

::: exercise exr:dgeo-double-dual {level=2}
Show that $(\Lambda^*)^* = \Lambda$ for every lattice $\Lambda$. Let $\Lambda' \subseteq \Lambda$ be a sublattice of index $k$. Show that $\Lambda^* \subseteq \Lambda'^*$, with the same index.
:::

::: exercise exr:dgeo-box {level=2}
Let $K$ be the box $|x_i| \leq c_i$ with $c_1 \geq \dots \geq c_n > 0$. Find the minima for $\mathbb{Z}^n$ and the product $\lambda_1 \cdots \lambda_n\operatorname{vol} K$.
:::

::: exercise exr:dgeo-digits {level=2}
Show that there are infinitely many $k$ such that $2^k$ starts with $31$ and $3^k$ starts with $27$. Find the first one.
:::

::: exercise exr:dgeo-line {level=2}
Let $\alpha = (\sqrt2, 1 - \sqrt2)$. Find all $a \in \mathbb{Z}^2$ with $a \cdot \alpha \in \mathbb{Z}$, and all points $\beta$ that the multiples of $\alpha$ approach modulo $1$.
:::

::: exercise exr:dgeo-equality {level=2}
Find a convex body $K$ in $\mathbb{R}^n$ with $\lambda_1 \cdots \lambda_n\operatorname{vol} K = \frac{2^n}{n!}$ for the lattice $\mathbb{Z}^n$.
:::

::: exercise exr:dgeo-lambda-one {level=3}
Let $\beta$ be a Liouville number (A5, @def:aclo-liouville), and let $\alpha = (\sqrt2, \beta)$. Show that $1, \sqrt2, \beta$ are independent over $\mathbb{Q}$, and that $\omega(\alpha) = \infty$ and $\lambda(\alpha) = 1$.
:::

::: exercise exr:dgeo-plane-second {level=3}
Prove $\lambda_1\lambda_2\operatorname{vol} K \leq 4\operatorname{covol}(\Lambda)$ for every convex body $K$ in the plane. Reduce to $\lambda_1 = 1$. Move each segment of $K$ that is parallel to $v_1$ to $\lambda_2$ times its height, so that it lies in $\lambda_2K$ with the same length. Then use Blichfeldt's lemma (T2, @lem:geon-blichfeldt).
:::

::: exercise exr:dgeo-quantitative {level=3}
Let $\alpha \in \mathbb{R}^n$ be a badly approximable vector. Find a number $C$ such that for all $\beta \in \mathbb{R}^n$ and $0 < \varepsilon < 1$ there is an integer $q$ with $1 \leq q \leq C\varepsilon^{-n}$ and $\lVert q\alpha_i - \beta_i \rVert \leq \varepsilon$ for all $i$.
:::

::: exercise exr:dgeo-khinchin-ends {level=4 source=jarnik1936}
Let $n = 2$, so $\frac{\omega}{\omega + 2} \leq \lambda \leq \frac{\omega - 1}2$.

1. Find a point with $\omega = 2$ and $\lambda = \frac12$. Find points with $\omega = \infty$ for both ends of the inequalities.
2. Let $2 < w < \infty$. Show that there is a point with $\omega = w$ and $\lambda = \frac{w}{w + 2}$. Take $\alpha_1$ with partial quotients $a_{k+1}$ of the size $q_k^{w-1}$, and show that almost every $\alpha_2$ is good.
:::

::: exercise exr:dgeo-cube-roots {level=2 compute=true}
Find the first ten best denominators for the pair $(\sqrt[3]2, \sqrt[3]4)$. For which one is the product of $\sqrt q$ and the larger error smallest?
:::

::: exercise exr:dgeo-lean {level=2 lean=true}
Prove Dirichlet's theorem for two real numbers in Lean. Sort the points $k(x, y)$ modulo $1$ with $0 \leq k \leq N^2$ into $N^2$ squares.

```lean
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

theorem dirichlet_two (x y : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ q : ℕ, ∃ a b : ℤ, 0 < q ∧ q ≤ N ^ 2 ∧
      |q * x - a| < 1 / N ∧ |q * y - b| < 1 / N := by
  sorry
```
:::
