---
title: Global bifurcations
---

The bifurcations so far happen near one fixed point and are found from its Taylor coefficients. A periodic orbit can also appear or disappear far from any equilibrium that changes type. Then the local analysis at the equilibria sees nothing, and the bifurcation is called **global**. This section treats the two that end a periodic orbit of a planar flow by making its period infinite: the orbit runs into a saddle, or a saddle-node appears on it.

## A homoclinic loop

A [homoclinic orbit]{.idx} of a saddle $p$ is an orbit other than $p$ that tends to $p$ both as $t \to \infty$ and as $t \to -\infty$. It lies in both the stable and the unstable manifold of $p$. In the plane it bounds a region together with $p$, and it is a saddle connection from $p$ to itself, so by @thm:sst-peixoto a field with a homoclinic orbit is not structurally stable. In a family, a homoclinic orbit typically exists only at isolated parameters. A **homoclinic bifurcation** is the change in the portrait at such a parameter. On one side a periodic orbit near the loop exists. As the parameter approaches the critical value it grows into the loop, and its period tends to infinity.

::: example ex:bif-homoclinic (A cycle that grows into a loop)
The system
$$ x' = y , \qquad y' = \mu y + x - x^2 + xy $$ {#eq:bif-homoclinic}
is studied in [@strogatz2018, Section 8.4]. Its equilibria are $(0, 0)$ and $(1, 0)$. At $(0, 0)$ the Jacobian matrix $\left(\begin{smallmatrix} 0 & 1 \\ 1 & \mu \end{smallmatrix}\right)$ has determinant $-1$, so the origin is a saddle, with the eigenvalues $\lambda_\pm = \frac12 (\mu \pm \sqrt{\mu^2 + 4})$. At $(1, 0)$ the matrix is $\left(\begin{smallmatrix} 0 & 1 \\ -1 & \mu + 1 \end{smallmatrix}\right)$, with determinant $1$ and trace $\mu + 1$. So $(1, 0)$ is a focus that loses stability at $\mu = -1$, with $\alpha(\mu) = \frac12 (\mu + 1)$ and $\omega(-1) = 1$. With $u = x - 1$ the system at $\mu = -1$ is $u' = y$, $y' = -u - u^2 + uy$, whose first Lyapunov coefficient is $-\frac18$ (@exr:bif-lyapunov-system). So a stable periodic orbit is born at $\mu = -1$, of radius about $2\sqrt{\mu + 1}$ by @thm:bif-hopf. For $\mu = -0.99$ the prediction is $0.2$, and the computed orbit crosses the $x$-axis at the distances $0.186$ and $0.213$ from $(1, 0)$, on its right and on its left.

As $\mu$ increases, the orbit grows towards the saddle. Follow the branch of the unstable manifold of the origin that leaves into $x > 0$. For $\mu < \mu_c$ it turns around $(1, 0)$ and winds onto the periodic orbit from outside. For $\mu > \mu_c$ it passes outside the stable manifold of the origin and escapes. At $\mu = \mu_c$ it returns into the origin, and it is a homoclinic orbit. Bisection on this behaviour, with the Runge-Kutta method of step $0.001$, gives
$$ \mu_c = -0.86455 . $$
As $\mu \to \mu_c$ from below, the periodic orbit spends longer and longer near the saddle. The computed periods are $10.25$ at $\mu_c - 10^{-2}$, $13.73$ at $\mu_c - 10^{-3}$ and $17.23$ at $\mu_c - 10^{-4}$. Each factor $10$ adds about $3.5 = 1.52 \cdot \ln 10$, and $1/\lambda_+ = 1.52$ at $\mu_c$. So the period grows like $-\ln(\mu_c - \mu)/\lambda_+$, as for an orbit that passes at a distance proportional to $\mu_c - \mu$ from a saddle (@exr:bif-homoclinic-period). For $\mu > \mu_c$ there is no periodic orbit near the loop (@fig:bif-homoclinic).
:::

::: figure fig:bif-homoclinic {fig=n10-bif-homoclinic panels=3 width=1.0}
The system @eq:bif-homoclinic with the saddle at $(0, 0)$ and the focus at $(1, 0)$. (a) $\mu = -0.92$: the right branch of the unstable manifold of the saddle (ink) winds onto the stable periodic orbit (accent). (b) $\mu = \mu_c = -0.86455$: the branch returns to the saddle along its stable manifold, a homoclinic loop. (c) $\mu = -0.8$: the branch passes outside and escapes, and there is no periodic orbit.
:::

The orbit that runs into the loop attracts, because the saddle has $\lambda_+ + \lambda_- = \mu_c < 0$. Near the saddle the contraction $e^{\lambda_- t}$ beats the expansion $e^{\lambda_+ t}$, and the orbit spends most of its time there. When $\lambda_+ + \lambda_- > 0$ the periodic orbit near the loop repels instead [@kuznetsov2004, Section 6.2].

## A saddle-node on an invariant circle

In the second global bifurcation a periodic orbit carries a fold. The model is the equation
$$ \theta' = \mu - \sin\theta $$ {#eq:bif-snic}
on the circle, the nonuniform oscillator of [@strogatz2018, Section 4.3]. It also describes an overdamped pendulum driven by a constant torque. For $|\mu| < 1$ it has the two equilibria with $\sin\theta = \mu$: the point $\arcsin\mu$, where the derivative $-\cos\theta$ is negative, attracts, and $\pi - \arcsin\mu$ repels. At $\mu = 1$ they meet at $\theta = \pi/2$ in a fold, and for $\mu > 1$ there is no equilibrium and every solution goes around the circle. In the plane, the system $r' = r(1 - r^2)$ with @eq:bif-snic has the invariant circle $r = 1$. For $|\mu| < 1$ it carries a node and a saddle. For $\mu > 1$ it is a periodic orbit, which attracts. This **saddle-node on an invariant circle** is the second way for the period of a periodic orbit to become infinite.

::: proposition prop:bif-snic-period (Period near a saddle-node on a circle)
For $\mu > 1$ every solution of @eq:bif-snic is periodic modulo $2\pi$, with the period
$$ T(\mu) = \int_0^{2\pi} \frac{d\theta}{\mu - \sin\theta} = \frac{2\pi}{\sqrt{\mu^2 - 1}} . $$
As $\mu \to 1$ from above, $T(\mu) \sqrt{\mu - 1} \to \sqrt2 \, \pi$.
:::

::: proof
Since $\theta' \ge \mu - 1 > 0$, the solution reaches $\theta + 2\pi$ after the time $\int d\theta/\theta'$ over a turn, and the integrand is $2\pi$-periodic, so the time is the same for every turn and every start. For the integral, take $\theta$ in $(-\pi, \pi)$ and substitute $t = \tan(\theta/2)$, so that $\sin\theta = 2t/(1 + t^2)$ and $d\theta = 2 \, dt/(1 + t^2)$:
$$ T = \int_{-\infty}^{\infty} \frac{2 \, dt}{\mu(1 + t^2) - 2t} = \int_{-\infty}^{\infty} \frac{2 \, dt}{\mu (t - 1/\mu)^2 + (\mu^2 - 1)/\mu} = \frac{2\pi}{\sqrt{\mu^2 - 1}} , $$
using $\int_{\mathbb{R}} ds/(\mu s^2 + k) = \pi/\sqrt{\mu k}$ for $\mu, k > 0$. Finally $\mu^2 - 1 = (\mu - 1)(\mu + 1)$ and $\mu + 1 \to 2$.
:::

The rate $1/\sqrt{\mu - 1}$ is that of every fold. Near $\theta = \pi/2$ write $\theta = \pi/2 + u$; then $\theta' = (\mu - 1) + u^2/2 + O(u^4)$, and the time to pass the bottleneck is close to $\int_{\mathbb{R}} du/((\mu - 1) + u^2/2) = \sqrt2 \, \pi/\sqrt{\mu - 1}$. The rest of the circle takes a bounded time. The same count gave the passage time of the fold of a map in @sec:bif-saddle-node. Because the period tends to infinity while the orbit keeps its size (@fig:bif-snic), this is also called an **infinite-period bifurcation** [@strogatz2018, Section 8.4]. In a homoclinic bifurcation the period grows only like a logarithm.

::: figure fig:bif-snic {fig=n10-bif-snic panels=2 width=1.0}
The saddle-node on an invariant circle, $r' = r(1 - r^2)$, $\theta' = \mu - \sin\theta$. (a) For $\mu = 0.95$ the circle $r = 1$ carries a node (dot) and a saddle (hollow dot), and the solutions from inside and outside approach the node. For $\mu > 1$ the node and the saddle are gone, and the circle is a periodic orbit. (b) The period $2\pi/\sqrt{\mu^2 - 1}$ against $\mu$ (accent), its asymptote $\sqrt2\,\pi/\sqrt{\mu - 1}$ (dashed), and the periods measured by integrating @eq:bif-snic with the Runge-Kutta method (dots).
:::

## A catalogue

The table collects the bifurcations of the chapter with one parameter. The first column says what loses hyperbolicity.

| at the critical parameter | name | what happens | section |
|:--|:--|:--|:--|
| eigenvalue $0$, multiplier $1$ | fold (saddle-node) | two fixed points meet and disappear | @sec:bif-saddle-node |
| the same, with a fixed point for all $\mu$ | transcritical | two fixed points exchange stability | @sec:bif-families |
| the same, with a symmetry $x \mapsto -x$ | pitchfork | one fixed point splits into three | @sec:bif-families |
| eigenvalues $\pm i\omega$ | Hopf | a periodic orbit of radius $\sim \sqrt{\lvert\mu\rvert}$ | @sec:bif-hopf |
| multiplier $-1$ | flip | a cycle of period $2$ | @sec:bif-flip |
| multipliers $e^{\pm i\theta}$ | Neimark-Sacker | an invariant closed curve | @sec:bif-neimark-sacker |
| a homoclinic orbit of a saddle | homoclinic | a periodic orbit grows into the loop, period $\sim -\ln\lvert\mu - \mu_c\rvert$ | this section |
| a fold on a periodic orbit | saddle-node on an invariant circle | the orbit breaks at a node and a saddle, period $\sim \lvert\mu - \mu_c\rvert^{-1/2}$ | this section |

Two of the entries apply to periodic orbits as well as fixed points. Through a Poincaré map, a multiplier $1$ of a periodic orbit gives a fold of periodic orbits, as in @eq:bif-subcritical-model at $\mu = -\frac14$. A multiplier $-1$ gives a period-doubling of periodic orbits in dimension at least $3$. With two parameters there are more, at the points where two of the conditions meet [@kuznetsov2004, Chapters 8 and 9].

::: check chk:bif-global
1. For @eq:bif-snic with $\mu = 2$, compute the period.
2. Why does the Hopf analysis at $(1, 0)$ in @ex:bif-homoclinic not see the homoclinic bifurcation at $\mu_c$?
3. If the period of a periodic orbit grows like $1/\sqrt{\mu - \mu_c}$ as it disappears, which of the two global bifurcations is the more likely cause?
:::
