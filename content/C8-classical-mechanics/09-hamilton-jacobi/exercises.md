---
title: Exercises
---

::: exercise exr:hjac-identity {level=1}
Show that $S = \sum_i q^iP_i$ generates the identity. Which map does $S = \sum_i (q^i + a^i)P_i$ generate for a constant $a$?
:::

::: exercise exr:hjac-swap {level=1}
For $n = 1$ show that $S_1(q, Q) = qQ$ generates $(q, p) \mapsto (p, -q)$. Which of the four types does this map have?
:::

::: exercise exr:hjac-free {level=1}
Write the equation @eq:hjac-time for a free particle of mass $m$ in $\mathbb{R}^n$. Show that $S = m\lvert q - P \rvert^2/(2t)$ is a complete integral for $t > 0$. What do $P$ and $Q$ mean here?
:::

::: exercise exr:hjac-generating {level=2}
Prove @prop:hjac-generating. Write the map as $\beta \circ \alpha^{-1}$ with $\alpha(q, P) = (q, \partial S/\partial q)$ and $\beta(q, P) = (\partial S/\partial P, P)$.
:::

::: exercise exr:hjac-oscillator {level=2}
In @ex:hjac-oscillator take the parameter $I = E/\nu$ in place of $E$. Find $S(q, I)$, the new position and $K(I)$. Compare with @ex:cano-polar for $\nu = 1$.
:::

::: exercise exr:hjac-falling {level=2}
A unit mass moves in the plane with $U = by$, $b > 0$. Find a complete integral with the parameters $P_1 = p_x$ and $E$. Show with Jacobi's theorem that the orbit is a parabola if $P_1 \ne 0$.
:::

::: exercise exr:hjac-central {level=2}
1. Derive the second equation in @eq:hjac-central-motion from $r' = w_r/m$ and $\theta' = M/(mr^2)$.
2. In @eq:hjac-kepler-s let $\psi \in (-\frac\pi2, \frac\pi2)$ be the angle from the node, so $\cos\vartheta = \sin\iota\sin\psi$. Show that the integral over $\vartheta$ has the derivatives $\psi$ in $M$ and $-(\varphi - h)$ in $M_3$.
:::

::: exercise exr:hjac-running {level=2}
Compute $E$, $a$, $\Lambda$ and $\ell'$ for $m = k = 1$, $\mathbf{x} = (1, 0, 0)$ and $\mathbf{p} = (0, 1.2, 0)$. At which time is $\ell = \pi/2$ for the first time? Is the body then a quarter of the way round the center?
:::

::: exercise exr:hjac-compute {level=2 compute=true}
Run @alg:hjac-quadrature for the running orbit with $s_1 = \pi$ and $N = 1, 2, 4, 8$. Compare $2t$ with the period and $2\theta$ with $2\pi$. Why is $t$ exact already for $N = 1$?
:::

::: exercise exr:hjac-lean {level=2 lean=true}
Prove in Lean that $S(x) = \int_0^xf(s)\,ds$ has the derivative $f(x)$ if $f$ is continuous.

```lean
example (f : ℝ → ℝ) (hf : Continuous f) (x : ℝ) :
    HasDerivAt (fun u => ∫ s in (0 : ℝ)..u, f s) (f x) x := by
  sorry
```
:::

::: lean exr:hjac-lean
:::

::: exercise exr:hjac-time {level=3}
Prove @prop:hjac-time. Use $(q, P, t)$ as coordinates, take $d$ of $dS$, and characterize the solutions by the form $\sum_i dq^i \wedge dp_i + dH \wedge dt$.
:::

::: exercise exr:hjac-jacobi {level=3}
Prove @thm:hjac-jacobi. For part 1 differentiate @eq:hjac-jacobi in $t$, and @eq:hjac-time in $P_i$ and in $q^i$.
:::

::: exercise exr:hjac-principal-function {level=3}
Prove @thm:hjac-principal-function.
:::

::: exercise exr:hjac-turning {level=3}
Prove @lem:hjac-turning. Write $g = (r - \rho)h$ with a smooth function $h$, and put $s = \rho + y^2$.
:::

::: exercise exr:hjac-two-centers {level=3}
Prove @prop:hjac-two-centers. For parts 1 and 2 use $x + iy = c\cosh(\xi + i\eta)$. For part 3 show first that $\{F, H\} = 0$ in case 2 of @prop:hjac-separation, with $F = -(A_1 - HB_1)$.
:::

::: exercise exr:hjac-parabolic {level=3}
A unit mass moves in the plane with $U = -k/r + bx$. Separate the Hamilton-Jacobi equation in the coordinates @eq:hjac-parabolic. Show that $p_yM - kx/r - \frac12by^2$ is constant, with $M = xp_y - yp_x$.
:::

::: exercise exr:hjac-optics {level=4 source=hamilton1834}
Hamilton's method treats both ends of a ray alike [@hamilton1834], [@hamilton1835]. Let $W(q_0, q, E)$ be the characteristic function of a mass $m$ in $\mathbb{R}^3$ as a function of both ends.

1. Show that $dW = p\,dq - p_0\,dq_0 + t\,dE$, and write the two partial differential equations for $W$.
2. In a medium with the index $\mathsf{n}(q)$ light rays are the stationary curves of $\int\mathsf{n}\,d\lvert q \rvert$ (the principle of Fermat). For which index are they the orbits of energy $E$?
3. Let $m = 1$, $U = by$, $\rho = \lvert q - q_0 \rvert$ and $s = 2E - b(y + y_0) > b\rho$. Show that
$$ W = \frac{(s + b\rho)^{3/2} - (s - b\rho)^{3/2}}{3b} $$
solves both equations.
:::

::: exercise exr:hjac-ellipsoid {level=4 source=jacobi1866}
Let $a_1 > a_2 > a_3 > 0$. On the ellipsoid $\sum x_i^2/a_i = 1$ take a point with all $x_i \ne 0$.

1. Show that $\sum x_i^2/(a_i - \mu) = 1$ has the roots $0$, $\mu_1 \in (a_3, a_2)$ and $\mu_2 \in (a_2, a_1)$, and find $x_i^2$ from $\mu_1$, $\mu_2$.
2. Show that $\mu_1$, $\mu_2$ are orthogonal coordinates. With $A(\mu) = -4\prod_i(a_i - \mu)/\mu$ show that a free unit mass on the ellipsoid has
$$ H = \frac{A(\mu_1)p_1^2 - A(\mu_2)p_2^2}{2(\mu_2 - \mu_1)} . $$
3. Separate the Hamilton-Jacobi equation, and so find the geodesics by integrals.
:::
