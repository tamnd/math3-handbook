---
title: Exercises
---

::: exercise exr:varp-lines {level=1}
The length of a graph $y(x)$, $a \le x \le b$, is $\int_a^b \sqrt{1 + y'^2} \, dx$. Write its Euler-Lagrange equation, and show that the $C^2$ solutions are the functions $y = mx + c$.
:::

::: exercise exr:varp-oscillator-equation {level=1}
Write the Euler-Lagrange equation of $L = \frac12 v^2 - \frac12 x^2$ and its first integral @eq:varp-beltrami. For which $T > 0$ is there a stationary curve with $x(0) = 0$ and $x(T) = 1$, and how many are there?
:::

::: exercise exr:varp-beltrami {level=1}
Prove @prop:varp-beltrami. First prove the identity @eq:varp-beltrami-identity.
:::

::: exercise exr:varp-total-derivative {level=1}
Let $F(q, t)$ be $C^2$ on $\mathbb{R}^n \times \mathbb{R}$, and let $\tilde{L} = L + \sum_i \frac{\partial F}{\partial q^i} v^i + \frac{\partial F}{\partial t}$. Show that $L$ and $\tilde{L}$ have the same stationary curves. Do not compute the Euler-Lagrange equation.
:::

::: exercise exr:varp-catenary {level=2}
Derive @eq:varp-catenary from the Euler-Lagrange equation of $L = y\sqrt{1 + y'^2}$ with $y > 0$. Show that every solution is a piece of a catenary $y = c\cosh((x - x_0)/c)$ with $c > 0$.
:::

::: exercise exr:varp-half-circles {level=2}
Find all stationary curves $y(x) > 0$ of $\int \sqrt{1 + y'^2}\,/y \, dx$. Show that they are arcs of circles with the center on the $x$-axis.
:::

::: exercise exr:varp-fundamental {level=2}
Prove @lem:varp-fundamental. Start from $f^i(t_0) \ne 0$ for some $i$ and some $t_0$ with $a < t_0 < b$, and use the bump function @eq:pou-bump-rn.
:::

::: exercise exr:varp-great-circles {level=2}
A curve on the unit sphere is given by the longitude $\varphi(\theta)$ as a function of the colatitude $\theta \in (0, \pi)$. Its length is $\int \sqrt{1 + \sin^2\theta \, \varphi'^2} \, d\theta$. Show that the stationary curves lie on planes through the center.
:::

::: exercise exr:varp-tautochrone {level=2 source=huygens1673}
A bead starts from rest at the parameter $\theta_0 \in [0, \pi)$ of the cycloid $x = r(\theta - \sin\theta)$, $y = r(1 - \cos\theta)$. Show that it reaches the lowest point $\theta = \pi$ after the time $\pi\sqrt{r/g}$, for each $\theta_0$. Substitute $w = \cos(\theta/2)$.
:::

::: exercise exr:varp-snell {level=2}
Prove @prop:varp-snell. Show that the time $T(x)$ is strictly convex, and look at the signs of $T'(0)$ and $T'(d)$.
:::

::: exercise exr:varp-short-minimum {level=3}
Prove @prop:varp-short-minimum. For $k \ge 1$ let $b_k = \frac2T\int_0^T h\sin\frac{k\pi t}{T} \, dt$.

1. Express the cosine coefficients of $h'$ by the $b_k$, and use Bessel's inequality (@prop:cip-bessel) for $h'$.
2. Show that $\int_0^T h^2 \, dt = \frac T2\sum_k b_k^2$ with @cor:sw-trigonometric. Extend $h$ to an odd function of period $2T$.
3. Compare the two sums, and treat the three cases.
:::

::: exercise exr:varp-hamilton-principle {level=3}
Prove @thm:varp-hamilton-principle. Cut $[a, b]$ at $a = t_0 < t_1 < \dots < t_k = b$ such that $\gamma$ maps each $[t_{i-1}, t_i]$ into a chart domain. Show that the boundary terms at $t_1, \dots, t_{k-1}$ cancel, although the charts are different.
:::

::: exercise exr:varp-jacobi-metric {level=3}
Prove @thm:varp-jacobi-metric. For a variation $\gamma_s$ put $A = \sqrt{2(E - U(\gamma_s))}$ and $B = \lvert\gamma_s'\rvert_g$. Compare $\partial_s(AB)$ with $\partial_s\big(\frac12(A^2 + B^2)\big)$ at $s = 0$.
:::

::: exercise exr:varp-isoperimetric-circle {level=3}
Let $(x, y)$ be a closed regular $C^2$ curve of the length $\ell$ in the plane that starts and ends at $P$. Its signed area is $A = \oint y \, dx$, positive for a simple curve run clockwise (@prop:area-line-integral).

1. Let the curve be stationary for $A$ among the closed curves through $P$ of the length $\ell$. Show with @prop:varp-isoperimetric that it is a circle, run through one or more times.
2. Prove $\ell^2 \ge 4\pi A$, with equality exactly for a circle run once clockwise. Cut the curve into two halves of the length $\ell/2$, and use @prop:varp-semicircle for each.
:::

::: exercise exr:varp-bernoulli {level=4 source=bernoulli1696}
Johann Bernoulli set the problem of the brachistochrone in 1696. In 1697 he published his solution by the refraction of light [@bernoulli1697], and Newton's construction appeared without a name [@newton1697].

1. A medium has thin horizontal layers, and in the layer at the depth $y$ light has the speed $\sqrt{2gy}$. Show that along a ray $\sin\alpha/\sqrt y$ is the same in all layers, where $\alpha$ is the angle with the vertical. For a smooth ray $y(x)$ in the limit of thin layers, conclude $y(1 + y'^2) = 2r$ with a constant $r$.
2. Substitute $y = r(1 - \cos\theta)$, and find that the ray from the origin is a cycloid.
3. Newton draws one arch of any cycloid from $A$ on the horizontal line through $A$. The line $AB$ meets this arch at $Q$. He then scales the arch from $A$ by the factor $AB/AQ$. Prove that this gives the brachistochrone to $B$.
4. Which part of @prop:varp-brachistochrone does the optical argument not prove?
:::

::: exercise exr:varp-euler {level=4 source=euler1744b}
In the second appendix of his book Euler takes a body in the plane whose speed $v$ depends only on its place, and he makes $\int v \, ds$ least [@euler1744b, Additamentum II]. Let a unit mass move in a central field with $v(r) = \sqrt{2(E - U(r))} > 0$.

1. Write the integral for an orbit $r(\theta)$. Show with @prop:varp-beltrami that $v\,r^2/\sqrt{r^2 + r'^2}$ is constant on stationary curves.
2. Let $P$ be the distance from the center to the tangent of the orbit. Show that $vP$ is constant. This is Euler's result for a central force. Compare it with the law of areas.
3. For $U = -1/r$ and an orbit on which $r' = 0$ only at isolated points, find the orbits from part 1 with $u = 1/r$.
4. Euler says that the principle does not hold in a medium that resists. Which hypothesis fails? Use the resistance $-kv$ along the path.
:::

::: exercise exr:varp-compute {level=2 compute=true}
Take the pendulum $q'' = -\sin q$ with $q(0) = 0$ and $q(2) = 1$.

1. Find a stationary point of the discrete action with `DiscretePath` for $n = 20$ and $n = 200$. Give $q(1)$ and the initial velocity $v_h = (q_1 - q_0)/h + \frac h2\sin q_0$.
2. Find the initial velocity of the motion by shooting (@prop:bvp-shooting) with `Shoot`, and compare.
3. Show that the motion is the only curve with the least action between these ends.
:::

::: exercise exr:varp-lean-stationary {level=2 lean=true}
Prove in Lean that a minimum of a functional is stationary. Here `S` is a function on a real vector space of curves, and `h` is a direction. Mathlib has `IsLocalMin.hasDerivAt_eq_zero`.

```lean
example {E : Type*} [AddCommGroup E] [Module ℝ E]
    (S : E → ℝ) (q h : E) (d : ℝ)
    (hmin : IsLocalMin (fun s : ℝ => S (q + s • h)) 0)
    (hd : HasDerivAt (fun s : ℝ => S (q + s • h)) d 0) :
    d = 0 := by
  sorry
```
:::

::: lean exr:varp-lean-stationary
:::
