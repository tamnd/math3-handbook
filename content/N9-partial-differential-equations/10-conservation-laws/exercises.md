---
title: Exercises
---

::: exercise exr:pcs-first-shock {level=1}
Solve Burgers' equation with $g = 3$ for $x < 0$ and $g = 1$ for $x > 0$. What is $u(1.9, 1)$?
:::

::: exercise exr:pcs-first-fan {level=1}
Solve Burgers' equation with $g = 0$ for $x < 0$ and $g = 2$ for $x > 0$. Find $u(1, t)$ for all $t > 0$.
:::

::: exercise exr:pcs-queue {level=1}
On a road with the speed limit $60$ km/h there are $30$ cars per km. A light turns red. In the queue there are $150$ cars per km. How fast does the end of the queue move in the traffic model? How long is the queue after one minute, and how many cars stand in it?
:::

::: exercise exr:pcs-two-fluxes {level=1}
Let $g = 0$ for $x < 0$ and $g = 1$ for $x > 0$. Find the entropy solution for $f(u) = \frac12 u^2$ and for $f(u) = u(1 - u)$. What does the second one mean for the cars?
:::

::: exercise exr:pcs-standing {level=2}
Let $u = u_-$ for $x < 0$ and $u = u_+$ for $x > 0$ at all times. Show directly from @eq:pcs-integral, without @thm:pcs-rankine-hugoniot, that $u$ is an integral solution if and only if $f(u_-) = f(u_+)$.
:::

::: exercise exr:pcs-other-law {level=2}
Find the speed of a jump for the law $(\frac12 u^2)_t + (\frac13 u^3)_x = 0$ of @pit:pcs-multiply. Compare with Burgers' equation for the jump from $1$ to $0$.
:::

::: exercise exr:pcs-green-light {level=2}
At $t = 0$ a light at $x = 0$ turns green. The road is full for $x < 0$ and empty for $x > 0$. Find the density in the traffic model, and the path of the car that stands at $x = -d$. When does it pass the light?
:::

::: exercise exr:pcs-join {level=2}
Let $u_1 > u_2 > u_3$. Solve Burgers' equation with $g = u_1$ for $x < 0$, $g = u_2$ for $0 < x < d$ and $g = u_3$ for $x > d$. When and where do the shocks join? How does the time depend on $u_2$?
:::

::: exercise exr:pcs-four-pieces {level=2}
Let $a > 0$. For $t > 0$ let $u = -a$ for $-\frac{at}{2} < x < 0$, $u = a$ for $0 < x < \frac{at}{2}$ and $u = 0$ elsewhere. Show that $u$ is an integral solution of Burgers' equation with the data $g = 0$. Which jump is not allowed?
:::

::: exercise exr:pcs-energy {level=3}
Let $u$ be an entropy solution of Burgers' equation.

1. Integrate @eq:pcs-entropy over $k$, and show that $\iint (\frac12 u^2\psi_t + \frac13 u^3\psi_x) \, dx \, dt \ge 0$ for each test function $\psi \ge 0$ on $t > 0$.
2. Show that a shock destroys the amount $\frac{1}{12} |[u]|^3$ of $\int \frac12 u^2 \, dx$ per time. Check this for @ex:pcs-box with $t > 2$.
:::

::: exercise exr:pcs-decay-proof {level=3}
Prove @prop:pcs-decay.
:::

::: exercise exr:pcs-cole-hopf-proof {level=3}
Prove @prop:pcs-cole-hopf. For the bound and for the data show first that $u^\varepsilon(x, t)$ is a mean of the values of $g$.
:::

::: exercise exr:pcs-cubic {level=3}
Let $f(u) = u^3$. Find the entropy solution for $u_- = 1$ and $u_+ = -1$. Begin with a shock from $1$ to a value $w$ whose speed is $f'(w)$.
:::

::: exercise exr:pcs-l1-scheme {level=3}
Let $f$ be strictly convex, and let $U_j^k$ and $V_j^k$ be computed by the Godunov scheme from data with $|U_j^0|, |V_j^0| \le B$ and $\frac\tau h M \le 1$. Let $\sum_j |U_j^0 - V_j^0| < \infty$. Show that $\sum_j |U_j^k - V_j^k|$ does not grow with $k$. Compare $U_j^k$ and $V_j^k$ with a step from $\max(U_j^k, V_j^k)$.
:::

::: exercise exr:pcs-lax1957 {level=4 source=lax1957}
Lax found the shape of a solution after a long time. Let $u$ be the entropy solution of Burgers' equation for a bounded $g$ that is $0$ outside $[-R, R]$. Let
$$ P = -\min_y \int_{-\infty}^y g \, dx , \qquad Q = \max_y \int_y^\infty g \, dx , $$
and let $N(x, t) = \frac xt$ for $-\sqrt{2Pt} < x < \sqrt{2Qt}$ and $N = 0$ elsewhere.

1. Show that $P$ and $Q$ do not change if $g$ is replaced by $u(\cdot, t)$.
2. Show that $\int |u(x, t) - N(x, t)| \, dx \le \frac{C}{\sqrt t}$ for $t \ge 1$. How much of $g$ can one recover from $u(\cdot, t)$ for large $t$?
3. How does Lax state the result for a general convex flux?
:::

::: exercise exr:pcs-oleinik1957 {level=4 source=oleinik1957}
Oleinik proved uniqueness with a one-sided bound, before Kruzkov's theorem. Let $f \in C^2(\mathbb{R})$ with $f'' \ge \theta > 0$. Let $u$ be an integral solution that takes its data as in @eq:pcs-data, and let there be a constant $E$ such that for almost all $t$
$$ u(x + z, t) - u(x, t) \le \frac{Ez}{t} \qquad \text{for all } z > 0 \text{ and almost all } x . $$

1. Show that $u$ is the entropy solution.
2. Find out how Oleinik proves that there is at most one such $u$. Which linear equation does she solve?
:::

::: exercise exr:pcs-order {level=2 compute=true}
Compute the solution of @ex:pcs-box at $t = 1$ and $t = 4$ with the Godunov scheme for $\frac\tau h = 0.8$ and $h = \frac{1}{20}, \frac{1}{40}, \dots, \frac{1}{320}$. Measure $h\sum_j |U_j - \bar u_j|$, where $\bar u_j$ is the exact mean over the cell. How fast does the error fall?
:::

::: exercise exr:pcs-lean {level=2 lean=true}
In Lean with Mathlib, prove that the shock speed @eq:pcs-speed for $f(u) = \frac12 u^2$ is $\frac12 (u_- + u_+)$ if $u_- \ne u_+$.
:::

## Talk about it

- Watch a queue at a traffic light. Where does the density jump, and where does it change slowly? Which of the two moves with a car?
- The equation without viscosity is simpler, and yet it needs a rule from the equation with viscosity. What information is lost when $\varepsilon$ is set to $0$?
- Two friends compute the same shock with two schemes. Both results are sharp, but the shocks are at different places. How can they find out who is right without the exact solution?
- Project: film the cars at a green light from a bridge. Draw their paths in the $(x, t)$ plane, and compare them with @exr:pcs-green-light.
