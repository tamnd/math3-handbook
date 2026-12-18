---
title: Exercises
---

::: exercise exr:cvxf-normal-cone {level=1}
Let $C$ be a nonempty closed convex set and $x \in C$.

1. Show that $\partial \iota_C(x) = \{ g : \langle g, y - x \rangle \le 0 \text{ for all } y \in C \}$, and that this set is a closed convex cone.
2. Find $\partial \iota_C(x)$ for the square $C = [0, 1]^2$ at $x = (\frac12, \frac12)$, at $x = (1, \frac12)$ and at $x = (1, 1)$.
3. Find $\partial \iota_C(x)$ for the unit disc at a point $x$ with $\lVert x \rVert = 1$.
:::

::: exercise exr:cvxf-quasiconvex-line {level=2}
Let $f \colon \mathbb{R} \to \mathbb{R}$ be continuous. Show that $f$ is quasiconvex if and only if one of these holds: $f$ is nonincreasing, $f$ is nondecreasing, or there is a point $c$ such that $f$ is nonincreasing on $(-\infty, c]$ and nondecreasing on $[c, \infty)$.
:::

::: exercise exr:cvxf-monotone-convex {level=2}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be differentiable with $\langle \nabla f(x) - \nabla f(y), x - y \rangle \ge 0$ for all $x, y$. Show that $f$ is convex. Restrict $f$ to a line, $\varphi(t) = f(x + t(y - x))$, show that $\varphi'$ is nondecreasing, and recall from N1 that a differentiable function of one variable with a nondecreasing derivative is convex.
:::

::: exercise exr:cvxf-logistic {level=2}
For a vector $a \in \mathbb{R}^n$ with $a \ne 0$ and a label $b \in \{ -1, 1 \}$, let $\ell(x) = \log(1 + e^{-b \langle a, x \rangle})$ be the logistic loss of one sample.

1. Show that $\nabla^2 \ell(x) = \sigma(u) \sigma(-u) \, a a^{\mathsf T}$ with $u = b \langle a, x \rangle$ and $\sigma(u) = 1 / (1 + e^{-u})$.
2. Show that $\ell$ is convex and L-smooth with $L = \frac14 \lVert a \rVert^2$, and that this $L$ is the best constant.
3. Show that $\ell$ is not strongly convex. What are $\mu$ and $L$ of $\ell(x) + \frac{\lambda}{2} \lVert x \rVert^2$?
:::

::: exercise exr:cvxf-self-conjugate {level=2}
Let $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ be proper with $f^* = f$. Show that $f(x) = \frac12 \lVert x \rVert^2$. First use @eq:cvxf-fenchel-young with $y = x$. Then show that $g \le h$ implies $h^* \le g^*$.
:::

::: exercise exr:cvxf-norm-conjugate {level=2}
Let $\lVert \cdot \rVert$ be a norm on $\mathbb{R}^n$ with the dual norm $\lVert y \rVert_* = \sup_{\lVert x \rVert \le 1} \langle y, x \rangle$.

1. Show that the conjugate of $\lVert \cdot \rVert$ is $0$ when $\lVert y \rVert_* \le 1$ and $+\infty$ otherwise.
2. Show that the dual norm of $\lVert \cdot \rVert_1$ is $\lVert \cdot \rVert_\infty$, and that the Euclidean norm is its own dual norm.
3. Find the conjugate of $\frac12 \lVert x \rVert_1^2$.
:::

::: exercise exr:cvxf-lse-conjugate {level=2}
Show that the conjugate of $\operatorname{lse}(x) = \log \sum_i e^{x_i}$ is $\sum_i y_i \log y_i$ for $y \in \Delta_n$, with $0 \log 0 = 0$, and $+\infty$ for $y \notin \Delta_n$. For $y$ with a negative entry, let $x_i \to -\infty$ in that entry. For $y \ge 0$ with $\sum_i y_i \ne 1$, take $x = t (1, \dots, 1)$. For $y$ in the relative interior of $\Delta_n$, solve $\nabla \operatorname{lse}(x) = y$.
:::

::: exercise exr:cvxf-subdifferential-sum {level=2}
Let $f_1, f_2$ be convex and finite on $\mathbb{R}^n$. Prove the inclusions $\partial f_1(x) + \partial f_2(x) \subseteq \partial (f_1 + f_2)(x)$, $A^{\mathsf T} \partial f_1(Ax + b) \subseteq \partial h(x)$ for $h(x) = f_1(Ax + b)$, and, when $f_1(x) = f_2(x)$, the inclusion of the convex hull of $\partial f_1(x) \cup \partial f_2(x)$ in $\partial \max(f_1, f_2)(x)$.
:::

::: exercise exr:cvxf-linear-fractional {level=2}
Let $P = \{ x : Gx \le h \}$ be a bounded polyhedron with $c^{\mathsf T} x + d > 0$ on $P$. Consider the problem to minimize $(a^{\mathsf T} x + b) / (c^{\mathsf T} x + d)$ over $P$. Put $s = 1 / (c^{\mathsf T} x + d)$ and $z = s x$. Show that the problem is equivalent to the linear program
$$ \text{minimize } a^{\mathsf T} z + b s \quad \text{subject to } Gz \le h s , \ c^{\mathsf T} z + d s = 1 , \ s \ge 0 . $$
:::

::: exercise exr:cvxf-legendre-compute {level=2 compute=true}
Use `Conjugate` of the package `examples/C4/convfn`.

1. Sample $f(x) = \frac13 \lvert x \rvert^3$ on the grid $-3, -2.99, \dots, 3$ and compute its conjugate at the slopes $-4, -3.99, \dots, 4$. Compare it with $\frac23 \lvert y \rvert^{3/2}$. Where is the error largest, and why?
2. Compute the biconjugate of the samples of $\cos x$ on $[0, 4\pi]$, and plot it with $\cos x$. On which intervals do the two agree?
:::

::: exercise exr:cvxf-lean-convex {level=2 lean=true}
Mathlib writes `ConvexOn ℝ s f` for a function `f` convex on the set `s`. Prove that $x^2 + \lvert x \rvert$ is convex on $\mathbb{R}$. Use `Even.convexOn_pow` for $x^2$, `convexOn_univ_norm` for $\lVert x \rVert = \lvert x \rvert$, and `ConvexOn.add` for the sum.

```lean
import Mathlib

theorem convexOn_sq_add_norm :
    ConvexOn ℝ Set.univ (fun x : ℝ => x ^ 2 + ‖x‖) := by
  sorry
```
:::

::: exercise exr:cvxf-first-order-proof {level=3}
Prove part 2 of @thm:cvxf-first-order. Let $f$ be differentiable on an open convex set $C$.

1. Let the inequality @eq:cvxf-first-order be strict for $x \ne y$. Let $x \ne y$, $0 < t < 1$ and $z = (1 - t) x + t y$. Apply the strict inequality at $z$ to the points $x$ and $y$, and add the two results with the weights $1 - t$ and $t$. Conclude that $f$ is strictly convex.
2. Let $f$ be strictly convex and $x \ne y$. Apply part 1 of the theorem at $x$ to the midpoint $m$ of $x$ and $y$, and compare with $f(m) < \frac12 f(x) + \frac12 f(y)$.
3. The function $x^4$ is strictly convex with $f''(0) = 0$. Check part 2 for it at $x = 0$, and say why the Hessian test of @prop:cvxf-hessian-test has no converse for strict convexity.
:::

::: exercise exr:cvxf-continuity-proof {level=3}
Prove @thm:cvxf-continuity, in the three steps given after it. In step 1, use the simplex with the corners $x \pm \delta e_i$, which contains the ball $B(x, \delta / \sqrt{n})$, and the fact that each point of the simplex is a convex combination of its corners. In step 3, for $y, z \in B(x, r)$ with $y \ne z$, put $w = z + r (z - y) / \lVert z - y \rVert$, and write $z$ as a convex combination of $y$ and $w$.
:::

::: exercise exr:cvxf-cocoercive-proof {level=3}
Prove @prop:cvxf-cocoercive by the idea given after it.

1. Show that $g(z) = f(z) - \langle \nabla f(x), z \rangle$ is convex and L-smooth and has its minimum at $z = x$.
2. Apply @eq:cvxf-sufficient-decrease to $g$ at $y$ to get $f(x) \le f(y) - \langle \nabla f(x), y - x \rangle - \frac{1}{2L} \lVert \nabla f(y) - \nabla f(x) \rVert^2$.
3. Exchange $x$ and $y$ and add.
:::

::: exercise exr:cvxf-fenchel-history {level=4 source=fenchel1949}
Fenchel's paper of 1949 defined the conjugate of a convex function as in @def:cvxf-conjugate. Before it, mechanics used the Legendre transform: for a smooth strictly convex $f$ on $\mathbb{R}$ with $f'$ onto $\mathbb{R}$, the transform is $g(y) = x y - f(x)$ where $f'(x) = y$.

1. Show that $g = f^*$, that $g' = (f')^{-1}$, and that the Legendre transform of $g$ is $f$.
2. Let $L(v) = \frac12 m v^2$ be the Lagrangian of a free particle of mass $m$. Find its Legendre transform $H(p)$, the energy in terms of the momentum $p$.
:::
