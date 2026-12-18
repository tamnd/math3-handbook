---
title: The Neimark-Sacker bifurcation
---

The third way for a fixed point of a planar map to lose hyperbolicity is a pair of complex multipliers $\lambda, \bar\lambda$ that crosses the unit circle. This is the analogue for maps of the Hopf bifurcation, with one difference. What is born is an invariant closed curve, and the map on that curve is a circle homeomorphism, whose orbits can be periodic or dense. So the dynamics after the bifurcation is decided by the rotation number of Chapter 6.

::: definition def:bif-neimark-sacker (Neimark-Sacker bifurcation)
Let $f(x, \mu)$ be a family of maps of $\mathbb{R}^2$ with a fixed point $p(\mu)$ whose multipliers are $\rho(\mu) e^{\pm i\theta(\mu)}$, with $0 < \theta(\mu) < \pi$. The family has a **Neimark-Sacker bifurcation** at $\mu_0$ if $\rho(\mu_0) = 1$ and the following holds. On one side of $\mu_0$ an invariant closed curve around $p(\mu)$ exists and shrinks to $p(\mu_0)$ as $\mu \to \mu_0$, and on the other side there is none near $p(\mu_0)$.
:::

## The normal form

Use the complex coordinate $z$ in which the linear part is $z \mapsto \lambda z$. As in @sec:bif-normal-forms the second variable is $\bar z$, with the multiplier $\bar\lambda$. Let $\lambda_0 = e^{i\theta_0}$ be the multiplier at $\mu_0$. A monomial $z^p \bar z^q$ in the equation for $z$ is resonant when $\lambda_0 = \lambda_0^p \bar\lambda_0^q = \lambda_0^{p - q}$, that is $\lambda_0^{p - q - 1} = 1$. For $p = q + 1$ this always holds, so $z|z|^2$ is resonant, as for the Hopf bifurcation. For the other monomials of degree $2$ and $3$, $p - q - 1$ is one of $\pm 1$, $\pm 2$, $-3$ and $-4$. So if
$$ \lambda_0^k \ne 1 \qquad \text{for } k = 1, 2, 3, 4 , $$ {#eq:bif-strong-resonance}
they can all be removed, and the map takes the form
$$ z \mapsto \lambda(\mu) z + c_1(\mu) \, z|z|^2 + O(|z|^4) . $$ {#eq:bif-ns-normal}
The excluded multipliers $1$, $-1$, $e^{\pm 2\pi i/3}$ and $\pm i$ are the **strong resonances**. In polar coordinates $z = re^{i\varphi}$ the normal form gives
$$ r \mapsto \rho(\mu) r + d(\mu) r^3 + O(r^4) , \qquad \varphi \mapsto \varphi + \theta(\mu) + O(r^2) , $$ {#eq:bif-ns-polar}
with $d(\mu) = \operatorname{Re}(\bar\lambda c_1)/\rho(\mu)$, which is $\operatorname{Re}(\bar\lambda_0 c_1)$ at $\mu = 0$. This comes from $|\lambda z + c_1 z|z|^2| = |\lambda| r \, \big| 1 + (c_1/\lambda) r^2 \big|$.

::: theorem thm:bif-neimark-sacker (Neimark-Sacker bifurcation)
Let $f(x, \mu)$ be a $C^\infty$ family of maps of $\mathbb{R}^2$ with $f(0, \mu) = 0$, whose multipliers at $0$ are $\rho(\mu) e^{\pm i\theta(\mu)}$ with $\rho(0) = 1$ and $\rho'(0) \ne 0$. Suppose that $\lambda_0 = e^{i\theta(0)}$ satisfies @eq:bif-strong-resonance and that $d(0) \ne 0$ in @eq:bif-ns-polar. Then for small $\mu$ with $\rho'(0)\mu/d(0) < 0$ the map $f_\mu$ has a unique invariant closed curve near $0$. It surrounds $0$, lies at a distance of order $\sqrt{|\mu|}$ from it, and attracts the nearby orbits if $d(0) < 0$ and repels them if $d(0) > 0$. For small $\mu \ne 0$ of the other sign there is no invariant closed curve near $0$.
:::

The proof is in [@kuznetsov2004, Sections 4.6 and 4.7]; Neimark announced the result [@neimark1959], and Sacker proved it in a paper drawn from his thesis [@sacker1965]. The idea is visible in @eq:bif-ns-polar. Without the terms $O(r^4)$, the radius does not depend on the angle, and $r \mapsto \rho r + d r^3$ has the fixed point $r^2 = (1 - \rho)/d$, which is positive when $\rho - 1$ and $d$ have opposite signs. The circle of this radius is invariant, and the map rotates it by $\theta(\mu) + O(r^2)$. The terms $O(r^4)$ couple $r$ to $\varphi$. The work of the proof is to show that a closed curve survives, as a fixed point of a contraction on a space of curves $r = R(\varphi)$, in the spirit of the graph transform of @sec:stm-graph-transform. Unlike the Hopf bifurcation there is no short proof by a Poincaré map: the return to a ray takes different numbers of steps for different points.

## The motion on the curve

The map sends the invariant curve to itself and keeps its orientation, so it is a circle homeomorphism in the sense of Chapter 6, with a rotation number $\varrho_\mu$ (@def:rotn-rotation-number). Near the bifurcation $\varrho_\mu$ is close to $\theta(0)/2\pi$ or to $1 - \theta(0)/2\pi$, according to the direction in which the map turns. If $\varrho_\mu$ is irrational, $f_\mu$ has no periodic points on the curve (@thm:rotn-rational), and every orbit on it is spread around the whole curve when the restriction is smooth enough for Denjoy's theorem (@thm:rotn-denjoy). If $\varrho_\mu = p/q$, the curve carries cycles of period $q$, typically one attracting and one of saddle type, and the other orbits on the curve tend to the attracting cycles. As $\mu$ moves away from the bifurcation, the rotation number changes, and it locks on every rational value for an interval of $\mu$. In a family with two parameters these intervals fill regions like the Arnold tongues of @def:rotn-tongue. They grow out of the curve on which the modulus $\rho$ of the multipliers is $1$, at the points where $\theta/2\pi = p/q$. The strong resonances @eq:bif-strong-resonance are the tongues with $q \le 4$. They are so wide near the curve that the picture of the theorem does not hold there.

::: example ex:bif-delayed-logistic (The delayed logistic map)
A model of a population with a delay, analysed in [@kuznetsov2004, Section 4.7], is
$$ (x, y) \mapsto \big( y, \, \mu y (1 - x) \big) , $$
the logistic map in which the crowding term is taken from the previous generation. For $\mu > 1$ it has the fixed point $(p, p)$ with $p = 1 - 1/\mu$, and the Jacobian matrix there is
$$ \begin{pmatrix} 0 & 1 \\ -\mu p & \mu(1 - p) \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 - \mu & 1 \end{pmatrix} . $$
Its characteristic polynomial is $\lambda^2 - \lambda + (\mu - 1)$. For $\mu > \frac54$ the multipliers are complex, with $|\lambda|^2 = \det = \mu - 1$. So they cross the unit circle at $\mu = 2$, with $\rho(\mu) = \sqrt{\mu - 1}$, $\rho'(2) = \frac12$, and $\lambda^2 - \lambda + 1 = 0$ gives $\lambda_0 = e^{\pm i\pi/3}$. Since $\lambda_0^6 = 1$ but $\lambda_0^k \ne 1$ for $k \le 4$, the condition @eq:bif-strong-resonance holds. Numerically, for $\mu$ slightly above $2$ the orbits near $(p, p)$ approach an invariant curve, so $d(0) < 0$ and the bifurcation is supercritical (@fig:bif-neimark-sacker). The orbits turn around $(p, p)$ clockwise. The fraction of a turn per step, measured clockwise, near $\theta_0/2\pi = \frac16$ at $\mu = 2$, is $0.1648$ at $\mu = 2.02$, $0.1618$ at $\mu = 2.05$ and $0.1561$ at $\mu = 2.1$. In the counterclockwise convention of @def:rotn-rotation-number the rotation number is $1$ minus this fraction. On $2.18 \le \mu \le 2.2$ the fraction locks at $\frac17$, and there the orbits tend to an attracting cycle of period $7$ on the curve.
:::

::: figure fig:bif-neimark-sacker {fig=n10-bif-neimark-sacker panels=3 width=1.0}
The delayed logistic map $(x, y) \mapsto (y, \mu y(1 - x))$. (a) For $\mu = 1.95$ the orbit of a point near the fixed point $(p, p)$ (cross) turns around it and approaches it. (b) For $\mu = 2.1$ the orbits of a point near $(p, p)$ and of a point farther out (grey) approach the invariant curve (accent) from inside and outside. (c) The rotation number of the motion on the curve, in turns per step clockwise, against $\mu$: it decreases from $\frac16$ and stays at $\frac17$ on an interval of $\mu$ around $2.19$.
:::

::: check chk:bif-neimark-sacker
1. For the linear map $z \mapsto (1 + \mu) e^{2\pi i/5} z$, what happens as $\mu$ passes $0$? Is there an invariant closed curve?
2. A family has multipliers crossing the unit circle at $\pm i$. Which condition of @thm:bif-neimark-sacker fails?
3. For the delayed logistic map, at which $\mu$ do the multipliers at $(p, p)$ become complex, and what is their modulus at $\mu = 2.1$?
:::
