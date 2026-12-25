---
title: Exercises
---

$U$ is bounded with a smooth boundary, and solutions are of class $C^2$ on $\bar U \times [0, T]$ or on $\bar U$, if nothing else is said.

::: exercise exr:pne-sine-energy {level=1}
A string on $[0, \pi]$ moves as $u = \sin x \cos t$. Compute its kinetic energy, its potential energy and their sum. When is all the energy kinetic?
:::

::: exercise exr:pne-insulated {level=1}
Let $u_t = u_{xx}$ on $[0, 1] \times [0, T]$ with $u_x = 0$ at both ends. Show that the mean value $m = \int_0^1 u \, dx$ is constant, that $\int_0^1 (u - m)^2 \, dx$ does not grow, and that $u$ is determined by its start.
:::

::: exercise exr:pne-saddle {level=1}
Compute the Dirichlet integral of $u = x^2 - y^2$ over the unit disc. Find a polynomial $v \ne u$ with the same boundary values, and check @eq:pne-pythagoras.
:::

::: exercise exr:pne-neumann-condition {level=1}
Let $-\Delta u = f$ in $U$ and $\partial_\nu u = b$ on $\partial U$. Show that $\int_U f \, dx + \int_{\partial U} b \, dS = 0$, and say what this means for heat.
:::

::: exercise exr:pne-robin {level=2}
Prove part 3 of @prop:pne-elliptic. Where does the proof fail if $U$ is not connected?
:::

::: exercise exr:pne-klein-gordon {level=2}
Find an energy for $u_{tt} - \Delta u + u = 0$, and prove that there is at most one solution with given $u$ on $\partial U \times [0, T]$ and given $u$ and $u_t$ at $t = 0$.
:::

::: exercise exr:pne-heat-decay {level=2}
Prove @prop:pne-heat-decay.
:::

::: exercise exr:pne-density {level=2}
A string with fixed ends has a continuous mass density $\rho(x) > 0$ on $[0, L]$, so $\rho \, u_{tt} = u_{xx}$. Find its energy and prove uniqueness. Bound $\int_0^L u_t^2 \, dx$ and $\max_x |u|$ for all $t$ by the energy at the start.
:::

::: exercise exr:pne-source {level=2}
Let $u$ be of class $C^2$ on $\bar U$ with $-\Delta u = f$, let $\mathcal{A}$ be as in @thm:pne-dirichlet, and let $J(v) = \frac12 D(v) - \int_U f v \, dx$. Show that $J(v) = J(u) + \frac12 D(v - u)$ for all $v \in \mathcal{A}$.
:::

::: exercise exr:pne-equipartition {level=3}
Prove @prop:pne-equipartition. Show with an example that the time $R$ cannot be made smaller.
:::

::: exercise exr:pne-cubic {level=3}
Let $\Omega$, $x_0$, $t_0$ be as in @thm:pne-cone, and let $u$ be of class $C^2$ on $\Omega \times [0, t_0]$ with $u_{tt} = \Delta u - u^3$ in the cone.

1. Show that $\int_{B_{t_0 - t}} \big( \frac12 u_t^2 + \frac12 |\nabla u|^2 + \frac14 u^4 \big) \, dx$ does not increase.
2. Let $\tilde u$ be another such solution, with $u = \tilde u$ and $u_t = \tilde u_t$ on $\bar B_{t_0}$ at $t = 0$. Show that $u = \tilde u$ in the cone.
:::

::: exercise exr:pne-damped {level=3}
Prove @prop:pne-damped with the function $F$ of the text.
:::

::: exercise exr:pne-caccioppoli {level=3}
Let $u$ be harmonic on an open set that contains the closed ball $\bar B(x_0, 2R)$ in $\mathbb{R}^n$.

1. Prove Caccioppoli's inequality $\int_{B(x_0, R)} |\nabla u|^2 \, dx \le \frac{16}{R^2} \int_{B(x_0, 2R)} u^2 \, dx$. Multiply $\Delta u = 0$ by $\eta^2 u$, where $\eta \in C_c^\infty(B(x_0, 2R))$, $0 \le \eta \le 1$, $\eta = 1$ on $B(x_0, R)$ and $|\nabla\eta| \le \frac2R$.
2. Deduce Liouville's theorem: a bounded harmonic function on $\mathbb{R}^n$ is constant. Apply part 1 to the derivatives of $u$ again and again.
:::

::: exercise exr:pne-maxwell {level=3}
In empty space the electric field $E$ and the magnetic field $B$ satisfy $E_t = \operatorname{curl} B$ and $B_t = -\operatorname{curl} E$, with the speed of light $1$. Let $E$ and $B$ be of class $C^1$ on $\Omega \times [0, t_0]$, with $\Omega \subseteq \mathbb{R}^3$ and the cone as in @thm:pne-cone. Show that $E = B = 0$ in the cone if this holds on $\bar B_{t_0}$ at $t = 0$. Use $\operatorname{div}(E \times B) = B \cdot \operatorname{curl} E - E \cdot \operatorname{curl} B$.
:::

::: exercise exr:pne-weierstrass {level=4 source=hilbert1904b}
1. For the integral $J$ of Weierstrass in @sec:pne-counterexample let $v_\varepsilon(x) = \frac12 + \frac{\arctan(x/\varepsilon)}{2 \arctan(1/\varepsilon)}$. Show that $J(v_\varepsilon) \le \frac{2\varepsilon}{\pi}$ for $0 < \varepsilon \le 1$, and that no function of the class has $J(v) = 0$.
2. Let $W$ be of class $C^1$ on the rectangle $[0, l] \times [0, l']$, with the Dirichlet integral $D$. Prove Hilbert's inequality $\big| \int_0^l W(x, l') \, dx - \int_0^l W(x, 0) \, dx \big| \le D + \frac14 l l'$.
3. In the class $\mathcal{A}$ of @thm:pne-dirichlet let $D(v_j)$ tend to the infimum $d$ of $D$. Show that $D(v_j - v_k) \to 0$ as $j, k \to \infty$.

In his paper Hilbert takes a minimizing sequence on a Riemann surface of finitely many sheets. With part 2 he selects a subsequence whose integrals over all rectangles with rational corners converge. From the limits he builds a harmonic function with a given jump across a closed curve.
:::

::: exercise exr:pne-friedrichs-lewy {level=4 source=friedrichslewy1928}
1. Let $\varphi \in C^1[a, b]$ with $|\varphi'| < 1$. Let $P = (x_1, t_1)$ be a point above the graph of $\varphi$, such that the two lines $|x - x_1| = t_1 - t$ through $P$ meet the graph below $P$. Let $G$ be the closed region between the graph and these lines, and let $u$ be of class $C^2$ on an open set that contains $G$, with $u_{tt} = u_{xx}$. Show that $u(P) = 0$ if $u = u_t = 0$ on the graph. Integrate $2u_t (u_{tt} - u_{xx})$ over $G$.
2. Let $\alpha$, $\beta$, $\gamma$ be continuous on the closed triangle $|x - x_0| \le t_0 - t$, $t \ge 0$. Let $u$ be of class $C^2$ on an open set that contains it, with $u_{tt} = u_{xx} + \alpha u_t + \beta u_x + \gamma u$ and $u = u_t = 0$ at $t = 0$. Show that $u = 0$ in the triangle.

Friedrichs and Lewy prove part 1 with this integral. They prove uniqueness in the characteristic triangle also for $a u_{tt} - b u_{xx} + c u_t + d u_x + e u = 0$, where $a, b > 0$ and all coefficients have continuous first derivatives.
:::

::: exercise exr:pne-leapfrog-energy {level=2 compute=true}
Compute the energy @eq:pne-leapfrog-energy for the plucked string of @ex:pwv-plucked with $N = 100$ and the start @eq:pwv-leapfrog-start. Take $\lambda = 0.9$, $1$ and $1.05$, and up to $10^5$ steps. Part 1 of @prop:pne-leapfrog holds for all three. What do you see?
:::

::: exercise exr:pne-lean-energy {level=1 lean=true}
In Lean with Mathlib, let `E : ℝ → ℝ` be differentiable with `E 0 = 0`, `0 ≤ E t` for all `t`, and `deriv E t ≤ 0` for `0 < t`. Prove that `E t = 0` for `0 ≤ t`. Use `antitoneOn_of_deriv_nonpos`.
:::

## Talk about it

- Explain to a friend why a rod forgets its start and a string does not.
- The heat flow has a unique past, and yet you cannot compute it. What does uniqueness give you in practice?
- Why do builders not make the dampers of a tall tower as strong as they can?
- Project: film a guitar string or a hanging rope in slow motion. Measure how its amplitude falls, and find the damping $a$.
