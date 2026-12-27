---
title: Exercises
---

::: exercise exr:kam-mean-sin {level=1}
Compute the mean of $\sin^2t$ over one period. Average the equation $x' = -\varepsilon x\sin^2t$, $x(0) = 1$, and compare the average with the exact solution.
:::

::: exercise exr:kam-rotor-area {level=1}
Compute the Jacobian determinant of the map @eq:kam-rotor. Then write the map as a composition of two shears, and find its inverse.
:::

::: exercise exr:kam-fixed-points {level=1}
Find all fixed points of @eq:kam-rotor on the cylinder for $K > 0$. Find the eigenvalues of the derivative, and decide where a fixed point is a saddle and where it is elliptic.
:::

::: exercise exr:kam-accelerator {level=1}
Let $K = 2\pi$. Follow the orbit of @eq:kam-rotor from $(q, p) = (\pi/2, 0)$. Conclude that for $K = 2\pi$ no invariant circle goes around the cylinder.
:::

::: exercise exr:kam-kapitza {level=2}
Prove @prop:kam-kapitza.
:::

::: exercise exr:kam-section-area {level=2}
Prove @prop:kam-section-area.
:::

::: exercise exr:kam-homological {level=2}
Let $\nu = (1, \sqrt2)$. Solve @eq:kam-homological for $h = \cos\varphi_1\cos\varphi_2 + \sin(3\varphi_1 - 2\varphi_2)$. Which term of the solution is the largest, and why? For which $\nu$ is there no solution for this $h$?
:::

::: exercise exr:kam-golden {level=2}
Let $\alpha = (\sqrt5 - 1)/2$. Prove that $\lvert z_1 + z_2\alpha\rvert \ge \gamma/\lvert z\rvert$ for all $z \in \mathbb{Z}^2$, $z \ne 0$, with $\gamma = (3 - \sqrt5)/2$. Hint: multiply by $z_1 + z_2\alpha'$, where $\alpha'$ is the other root of $x^2 + x - 1$.
:::

::: exercise exr:kam-duffing {level=2}
Prove @prop:kam-lindstedt-duffing. For the bounds, use the substitution $x = A\sin u$ in the period integral.
:::

::: exercise exr:kam-rope {level=2}
Derive the laws @eq:kam-rope-laws from the action of small swings. How does the horizontal displacement $\ell q_{\max}$ change with $\ell$? Give a time for which the laws are good, if $g = 9.81$ m/s$^2$ and the rope grows from $1$ m to $2$ m.
:::

::: exercise exr:kam-averaging {level=3}
Prove @thm:kam-averaging.
:::

::: exercise exr:kam-adiabatic {level=3}
Prove @prop:kam-adiabatic.
:::

::: exercise exr:kam-diophantine-measure {level=3}
Prove @prop:kam-diophantine-measure.
:::

::: exercise exr:kam-resonance-pendulum {level=3}
Prove @prop:kam-resonance-pendulum.
:::

::: exercise exr:kam-kolmogorov {level=4 source=kolmogorov1954}
This is one step of Kolmogorov's iteration. Let $\nu$ satisfy @eq:kam-diophantine, and let
$$ H = \langle\nu, I\rangle + \tfrac12\langle Q(\varphi)I, I\rangle + \varepsilon\bigl( A(\varphi) + \langle B(\varphi), I\rangle \bigr) , $$ {#eq:kam-exr-kolmogorov}
where the symmetric matrix $Q$, the function $A$ and the vector $B$ are smooth on $T^n$. For simplicity $H$ has no terms of the third or a higher order in $I$. Let the mean $\bar Q$ of $Q$ be invertible. Look for a generating function $\langle\varphi, I'\rangle + \varepsilon(X(\varphi) + \langle\xi, \varphi\rangle + \langle Y(\varphi), I'\rangle)$ with $\xi \in \mathbb{R}^n$. Show that $X$, $\xi$ and $Y$ can be chosen so that in the new variables
$$ H = E' + \langle\nu, I'\rangle + \tfrac12\langle Q'(\varphi')I', I'\rangle + O(\varepsilon^2) $$ {#eq:kam-exr-step}
with a constant $E'$ and $Q' = Q + O(\varepsilon)$, for bounded $I'$. Where do you use that $\bar Q$ is invertible?
:::

::: exercise exr:kam-poincare {level=4 source=poincare1892}
Let $n = 2$, let $D$ be open and connected, and let $H_0$ satisfy @eq:kam-nondegenerate. Let $F = F_0 + \varepsilon F_1 + \cdots$ have smooth coefficients on $T^2 \times D$, and let $\{F, H_0 + \varepsilon H_1\} = 0$ in each order of $\varepsilon$. (a) Show that $F_0$ depends on $I$ only. (b) Let $f_z(I)$ and $h_z(I)$ be the Fourier coefficients of $F_1$ and $H_1$. Show that $\langle z, \nu\rangle f_z = \langle z, \partial F_0/\partial I\rangle h_z$. (c) Let $h_z(I) \ne 0$ for all $z \ne 0$ and all $I$. Show that $dF_0$ and $dH_0$ are linearly dependent at each point. (d) Give an analytic $H_1$ that satisfies the hypothesis of (c).
:::

::: exercise exr:kam-compute-rotor {level=2 compute=true}
Program @alg:kam-rotor. Draw $40$ orbits of $1000$ points for $K = 0.5$ and for $K = 2$. Follow the orbit from $(0.1, 0)$ for $100\,000$ kicks, and report the largest $\lvert p\rvert$. Then change the start by $10^{-9}$. What changes for each $K$?
:::

::: exercise exr:kam-lean {level=2 lean=true}
For $\nu = (1, x)$ the pigeonhole proof of @prop:kam-dirichlet can give a $z$ with $0 < z_2 \le N$. Prove this in Lean. Look for `Real.exists_int_int_abs_mul_sub_le` in Mathlib.

```lean
example (x : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ a b : ℤ, 0 < b ∧ b ≤ N ∧ |a + b * x| ≤ 1 / (N + 1) := by
  sorry
```
:::

::: lean exr:kam-lean
:::
