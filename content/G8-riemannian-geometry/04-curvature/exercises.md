---
title: Exercises
---

::: exercise exr:rcur-sphere-line {level=1}
Find the sectional curvature of the plane with the unit normal vector $\nu$ in $S^2 \times \mathbb{R}$. Which values occur?
:::

::: exercise exr:rcur-sphere-ricci {level=1}
Compute $\operatorname{Ric}$ and $\operatorname{scal}$ of $S^n(r)$. For which $r$ is $\operatorname{Ric} = g$?
:::

::: exercise exr:rcur-r-fourth {level=1}
Compute $K$ of $dr^2 + r^4 d\theta^2$ for $r > 0$. Does this metric extend smoothly to $r = 0$?
:::

::: exercise exr:rcur-ball-scal {level=1}
Expand the volume ratio $\frac{3}{2} r^{-3} (r - \sin r \cos r)$ of @ex:rcur-balls up to $r^4$, and read off the scalar curvature of $S^3$.
:::

::: exercise exr:rcur-pair-symmetry {level=2}
Let a $4$-linear form $R$ have the properties 1 and 2 of @prop:rcur-symmetries. Prove property 3 by algebra. (Write property 2 for the four cyclic orders of $X, Y, Z, W$, and add.)
:::

::: exercise exr:rcur-einstein-three {level=2}
Prove that an Einstein metric in dimension $3$ has constant curvature.
:::

::: exercise exr:rcur-product {level=2}
Let $M = M_1 \times M_2$ with the product metric.

1. Express $R$, $\operatorname{Ric}$ and $\operatorname{scal}$ of $M$ by those of the factors.
2. When is $M$ Einstein?
3. Can a product of two manifolds of positive dimension have $K > 0$?
:::

::: exercise exr:rcur-torus-four {level=2}
The torus $x(s, t) = (\cos s, \sin s, \cos t, \sin t)$ lies in $\mathbb{R}^4$. Compute $\mathrm{II}$ and $\vec{H}$, and find $K$ from @eq:rcur-gauss-sectional.
:::

::: exercise exr:rcur-so-three {level=2}
1. Show that each bi-invariant metric on $SU(2)$ has constant curvature.
2. Compute $K$ for the metric $\frac{1}{2} \operatorname{tr}(A^{\mathsf{T}} B)$ on $SO(3)$. What is its volume?
:::

::: exercise exr:rcur-zero-weyl {level=3}
Let $n \ge 4$. Show that $W = 0$ for $S^n$, $\mathbb{H}^n$ and $S^1 \times S^{n-1}$, and also for $S^2 \times \mathbb{H}^2$. Show that $W \ne 0$ for $S^2 \times S^2$.
:::

::: exercise exr:rcur-motions {level=3}
The motions $w \mapsto e^{i\varphi} w + z$ of $\mathbb{C}$ form a group with the coordinates $(x + iy, \varphi) = (z, \varphi)$.

1. Show that $E_1 = \cos\varphi \, \partial_x + \sin\varphi \, \partial_y$, $E_2 = -\sin\varphi \, \partial_x + \cos\varphi \, \partial_y$ and $E_3 = \partial_\varphi$ are left-invariant, and that the metric for which they are orthonormal is flat.
2. For $c > 0$ let $E_1, \frac{1}{c} E_2, E_3$ be orthonormal. Compute $\operatorname{Ric}$. For which $c$ is the metric flat?
:::

::: exercise exr:rcur-heisenberg {level=3}
On $\mathbb{R}^3$ take the product $(x, y, z)(x', y', z') = (x + x', y + y', z + z' + \frac{1}{2}(xy' - yx'))$ and the metric of @ex:rcur-heisenberg-discs.

1. Show that the metric is left-invariant, and find an orthonormal frame with $[E_1, E_2] = E_3$ and all other brackets $0$.
2. Compute the sectional curvatures of the planes of this frame and $\operatorname{Ric}$. Which signs occur?
3. Show that the lines $t \mapsto (at, bt, 0)$ are geodesics.
:::

::: exercise exr:rcur-flat-hypersurface {level=3}
Let $n \ge 2$. Prove that no compact flat manifold of dimension $n$ is a submanifold of $\mathbb{R}^{n+1}$ with the induced metric. (Look at a point farthest from $0$.)
:::

::: exercise exr:rcur-warped-einstein {level=3}
Let $g = dr^2 + f(r)^2 g_N$ have dimension $n$, with $f'' = -kf$ for a constant $k$.

1. Show that $f'^2 + kf^2$ is constant, and that $g$ is Einstein if $\operatorname{Ric}_N = (n-2)(f'^2 + kf^2) \, g_N$.
2. Find an Einstein metric of dimension $5$ with $\operatorname{Ric} = 4g$ that does not have constant curvature.
:::

::: exercise exr:rcur-milnor {level=4 source=milnor1976}
Milnor studied the curvature of left-invariant metrics [@milnor1976]. Let $e_1, e_2, e_3$ be a left-invariant orthonormal frame on a group of dimension $3$ with $[e_2, e_3] = \lambda_1 e_1$, $[e_3, e_1] = \lambda_2 e_2$, $[e_1, e_2] = \lambda_3 e_3$. Put $\mu_i = \frac{1}{2}(\lambda_1 + \lambda_2 + \lambda_3) - \lambda_i$.

1. Show that $K(e_1, e_2) = \mu_3(\mu_1 + \mu_2) - \mu_1 \mu_2$ and $\operatorname{Ric}(e_1, e_1) = 2 \mu_2 \mu_3$, that the cyclic copies hold, and that $\operatorname{Ric}(e_i, e_j) = 0$ for $i \ne j$.
2. Show that the signs of the three numbers $\operatorname{Ric}(e_i, e_i)$ are, up to the order, $(+, +, +)$, $(+, -, -)$, $(+, 0, 0)$, $(-, 0, 0)$ or $(0, 0, 0)$.
3. Which of these occur for $\lambda_1, \lambda_2, \lambda_3 > 0$, the case of $SU(2)$?
4. Find numbers $\lambda_i$ for the two remaining cases.
:::

::: exercise exr:rcur-chern {level=4 source=chern1944}
Chern proved the theorem of Gauss and Bonnet in all even dimensions with a form on the manifold of unit tangent vectors [@chern1944]. Do this for a compact oriented surface $M$. Let $\pi \colon UM \to M$ be the bundle of unit vectors, and let $Je$ be $e$ turned by $+90^\circ$.

1. For a curve $e(t)$ in $UM$ let $\alpha(e') = \langle D_t e, Je \rangle$. Show that this is a smooth $1$-form on $UM$ with $d\alpha = -\pi^*(K \, dA)$, and that its integral over each fibre is $2\pi$.
2. Let $X$ be a smooth unit field on $M$ without the points $p_1, \dots, p_k$. Integrate $X^* \alpha$ over small circles around $p_j$, and let the radius go to $0$.
3. Deduce @eq:rcur-index-sum for smooth fields.
:::

::: exercise exr:rcur-schwarzschild {level=2 compute=true}
For $m > 0$ take $\frac{dr^2}{1 - 2m/r} + r^2 ds^2$ on $r > 2m$, with $ds^2$ on $S^2$. The package has this metric as `Schwarzschild`.

1. Compute $\operatorname{Ric}$ and $\operatorname{scal}$ for $m = 1$ at ten points, and guess formulas.
2. Prove them with @prop:rcur-warped.
:::

::: exercise exr:rcur-lean {level=2 lean=true}
Prove @exr:rcur-pair-symmetry in Lean, for a function of four vectors.

```lean
example {V : Type*} (R : V → V → V → V → ℝ)
    (h₁ : ∀ x y z w, R x y z w = -R y x z w) (h₂ : ∀ x y z w, R x y z w = -R x y w z)
    (h₃ : ∀ x y z w, R x y z w + R y z x w + R z x y w = 0) (x y z w : V) :
    R x y z w = R z w x y := by
  sorry
```
:::
