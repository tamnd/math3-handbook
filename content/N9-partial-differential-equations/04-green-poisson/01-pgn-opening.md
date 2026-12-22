---
title: A point charge
---

## The fundamental solution

A small source at the origin of $\mathbb{R}^n$ gives off one unit of heat in each unit of time. The state is steady. How warm is it at the distance $r$? The heat that crosses the sphere of radius $r$ in a unit of time is $1$, for each $r$. By symmetry the flux is the same at all points of the sphere, whose area is $n\omega_n r^{n-1}$. So the temperature $\varphi(r)$ satisfies
$$ -\varphi'(r) = \frac{1}{n \omega_n r^{n-1}} . $$ {#eq:pgn-flux-density}
An integration gives $\varphi$ up to a constant. For $n \ge 3$ we choose the constant so that $\varphi(r) \to 0$ as $r \to \infty$. For $n = 2$ this is not possible, and we choose $\varphi(1) = 0$.

::: definition def:pgn-phi (Fundamental solution of the Laplacian)
For $x \in \mathbb{R}^n$, $x \ne 0$, let
$$ \Phi(x) = -\frac{1}{2\pi} \log |x| \ \ (n = 2) , \qquad \Phi(x) = \frac{1}{n(n - 2)\omega_n} \, |x|^{2 - n} \ \ (n \ge 3) . $$ {#eq:pgn-phi}
:::

In $\mathbb{R}^3$ we have $\omega_3 = \frac{4\pi}{3}$ and $\Phi(x) = \frac{1}{4\pi|x|}$. In the plane $\Phi$ is negative for $|x| > 1$. The function is harmonic for $x \ne 0$, by @prop:plp-radial. Its first derivatives are
$$ \nabla \Phi(x) = -\frac{x}{n \omega_n |x|^n} , \qquad |\nabla \Phi(x)| = \frac{1}{n \omega_n |x|^{n-1}} , $$ {#eq:pgn-gradient}
for all $n \ge 2$. The same function is the electric potential of a point charge $1$ in suitable units, and $-\nabla\Phi$ is the field of the charge (@fig:pgn-opening). We use the words of electricity from now on: a charge $q$ at the point $a$ has the potential $q \, \Phi(x - a)$.

::: figure fig:pgn-opening {fig=n9-pgn-opening width=0.95}
(a) The field $-\nabla \Phi$ of a point charge and the level sets of $\Phi$ in a plane through the charge, for $n = 3$. The values of $\Phi$ on the circles are in equal steps, so the circles come closer near the charge. (b) $\Phi(r)$ for $n = 2$ and $n = 3$. For $n = 2$ the potential does not stay above any number as $r \to \infty$.
:::

::: example ex:pgn-flux (The flux through each sphere)
On the sphere $\partial B(0, r)$ the outward normal is $\nu = \frac{x}{r}$, so $\partial_\nu \Phi = \nabla\Phi \cdot \nu = -\frac{1}{n\omega_n r^{n-1}}$. This is constant on the sphere, and
$$ \int_{\partial B(0, r)} \partial_\nu \Phi \, dS = -1 \qquad \text{for each } r > 0 . $$ {#eq:pgn-flux}
If $\Phi$ had an extension of class $C^2$ to the whole ball, the divergence theorem would give $0$ here. The whole flux comes from the point $0$.
:::

How large is $\Phi$ near $0$? By @prop:cvar-power-integrable, $|x|^{-a}$ is integrable near $0$ exactly for $a < n$. So $\Phi$ and $\nabla\Phi$ are [[locally-integrable-function|locally integrable]] on $\mathbb{R}^n$. The second derivatives have the size $|x|^{-n}$ and are not. This is the difficulty of the next theorem: we cannot put both derivatives of $\Delta$ on $\Phi$.

## Poisson's equation

A charge spread with the density $f$ is a sum of small charges $f(y) \, dy$ at the points $y$. Its potential should be the integral of the potentials.

::: definition def:pgn-newtonian (Newtonian potential)
Let $f$ be continuous on $\mathbb{R}^n$, with $f = 0$ outside a ball. The **Newtonian potential** of $f$ is
$$ u(x) = \int_{\mathbb{R}^n} \Phi(x - y) f(y) \, dy = \int_{\mathbb{R}^n} \Phi(z) f(x - z) \, dz . $$ {#eq:pgn-newtonian}
:::

The integrals converge, since $\Phi$ is locally integrable and $f$ is bounded and vanishes far away. The equation $-\Delta u = f$ is **Poisson's equation**.

::: theorem thm:pgn-newtonian (The Newtonian potential solves Poisson's equation)
Let $f$ be of class $C^1$ on $\mathbb{R}^n$, with $f = 0$ outside a ball $B(0, R)$. Then its Newtonian potential $u$ is of class $C^2$ on $\mathbb{R}^n$, and $-\Delta u = f$. For all $i$ and $j$,
$$ \partial_i u(x) = \int \partial_i \Phi(z) \, f(x - z) \, dz , \qquad \partial_j \partial_i u(x) = \int \partial_i \Phi(z) \, \partial_j f(x - z) \, dz . $$ {#eq:pgn-derivatives}
:::

::: proof
The plan has four steps. Put the first derivative on $f$. Move it to $\Phi$ by the divergence theorem outside a small ball. Put the second derivative on $f$. Then compute $\Delta u$, again outside a small ball. One derivative falls on $\Phi$ and one on $f$, so no second derivative of $\Phi$ is integrated near $0$.

*Step 1.* Fix $\rho > 0$ and let $|x| < \rho$. If $f(x - z) \ne 0$ or $\nabla f(x - z) \ne 0$, then $|x - z| \le R$, so $|z| < R' = R + \rho + 1$. Let $M$ be a bound for $|f|$ and $|\nabla f|$. As a function of $x_i$ the integrand $\Phi(z) f(x - z)$ has the derivative $\Phi(z) \, \partial_i f(x - z)$, and its absolute value is at most $M |\Phi(z)|$ for $|z| < R'$ and $0$ for other $z$. This bound is integrable and does not depend on $x$. By @thm:mct-parameter-derivative,
$$ \partial_i u(x) = \int \Phi(z) \, \partial_i f(x - z) \, dz . $$ {#eq:pgn-first-derivative}

*Step 2.* Let $0 < \varepsilon < 1$ and let $A_\varepsilon$ be the shell $\varepsilon < |z| < R'$. With respect to $z$ we have $\partial_i f(x - z) = -\frac{\partial}{\partial z_i} f(x - z)$. So on $A_\varepsilon$
$$ \Phi(z) \, \partial_i f(x - z) = \partial_i \Phi(z) \, f(x - z) - \frac{\partial}{\partial z_i} \big( \Phi(z) f(x - z) \big) . $$
Apply the divergence theorem @eq:plp-divergence on $A_\varepsilon$ to the field $\Phi(z) f(x - z) e_i$. It is $0$ near the outer sphere. On the inner sphere the outward normal of $A_\varepsilon$ is $-\frac{z}{\varepsilon}$. Hence
$$ \int_{A_\varepsilon} \Phi(z) \, \partial_i f(x - z) \, dz = \int_{A_\varepsilon} \partial_i \Phi(z) \, f(x - z) \, dz + \int_{|z| = \varepsilon} \Phi(z) f(x - z) \, \frac{z_i}{\varepsilon} \, dS(z) . $$
The last integral is at most $M \cdot |\Phi(\varepsilon e_1)| \cdot n\omega_n \varepsilon^{n-1}$ in absolute value. This is $M \varepsilon |\log \varepsilon|$ for $n = 2$ and $\frac{M \varepsilon}{n - 2}$ for $n \ge 3$, and it tends to $0$ with $\varepsilon$. The other two integrals tend to the integrals over $\mathbb{R}^n$, by dominated convergence, since $\Phi$ and $\partial_i \Phi$ are integrable for $|z| < R'$. This is the first formula of @eq:pgn-derivatives.

*Step 3.* In this formula $x$ appears only in $f$. As in step 1, the derivative of the integrand with respect to $x_j$ is at most $M |\nabla \Phi(z)|$ for $|z| < R'$ and $0$ for other $z$. This bound is integrable, and we get the second formula. The function $\partial_j f$ is continuous, and the same bound allows dominated convergence for $x_k \to x$. So the second derivatives of $u$ are continuous. The first derivatives and $u$ are continuous for the same reason.

*Step 4.* Take $j = i$ in @eq:pgn-derivatives and add:
$$ \Delta u(x) = \int \nabla\Phi(z) \cdot (\nabla f)(x - z) \, dz = \lim_{\varepsilon \to 0} \int_{A_\varepsilon} \nabla\Phi(z) \cdot (\nabla f)(x - z) \, dz . $$
On $A_\varepsilon$ the function $\Phi$ is harmonic. So the divergence of the field $f(x - z) \nabla \Phi(z)$ with respect to $z$ is $-(\nabla f)(x - z) \cdot \nabla\Phi(z)$. On the inner sphere $\nabla\Phi(z) \cdot \big( {-\frac{z}{\varepsilon}} \big) = \frac{1}{n\omega_n \varepsilon^{n-1}}$, by @eq:pgn-gradient. The divergence theorem gives
$$ \int_{A_\varepsilon} \nabla\Phi(z) \cdot (\nabla f)(x - z) \, dz = -\frac{1}{n \omega_n \varepsilon^{n-1}} \int_{|z| = \varepsilon} f(x - z) \, dS(z) = -M_f(x, \varepsilon) . $$ {#eq:pgn-small-sphere}
Since $f$ is continuous, the mean $M_f(x, \varepsilon)$ tends to $f(x)$. So $\Delta u(x) = -f(x)$.
:::

The proof needs $f$ of class $C^1$ to put a derivative on it. For $f$ that is only continuous, $u$ is of class $C^1$, but second derivatives need not exist. [@gilbargtrudinger2001, Chapter 4] has an example, and it also shows that a Hölder condition on $f$ is enough.

Is $u$ the only solution? Two solutions differ by a harmonic function, so there are many. For $n \ge 3$ the potential satisfies $u(x) \to 0$ as $|x| \to \infty$, since $\Phi(x - y) \to 0$ uniformly for $|y| \le R$. A harmonic function on $\mathbb{R}^n$ that tends to $0$ at infinity is bounded, and @cor:plp-liouville shows that it is $0$. So for $n \ge 3$ the Newtonian potential is the only solution that tends to $0$. For $n = 2$ it behaves like $-\frac{1}{2\pi} \big( \int f \, dy \big) \log |x|$ for large $|x|$.

## The meaning of $-\Delta \Phi = \delta$

Let $\varphi \in C_c^\infty(\mathbb{R}^n)$, a smooth function that vanishes outside a ball. Put $f(z) = \varphi(-z)$. Both derivatives of $\Delta$ can go on $f$ in the way of step 1, so $\Delta u(0) = \int \Phi(z) \, \Delta\varphi(z) \, dz$. By @thm:pgn-newtonian this is $-f(0)$. Hence
$$ \int_{\mathbb{R}^n} \Phi(z) \, \big( {-\Delta \varphi}(z) \big) \, dz = \varphi(0) \qquad \text{for all } \varphi \in C_c^\infty(\mathbb{R}^n) . $$ {#eq:pgn-delta}
This is the exact meaning of the short formula $-\Delta \Phi = \delta$. Outside $0$ the function is harmonic, and all of its Laplacian sits at the point $0$ with the total mass $1$. N7 defines derivatives of distributions, and there $E = -\Phi$ is a [[pde-fundamental-solution]] of $\Delta$. We need only @eq:pgn-delta.

## A uniform ball

::: example ex:pgn-uniform-ball (The potential of a uniform ball)
Let $n = 3$, and let $f = 1$ on $B(0, R)$ and $f = 0$ elsewhere. We add the potentials of thin shells. By Newton's theorem @eq:plp-newton, the shell with radius $s$ and thickness $ds$ has the mass $4\pi s^2 \, ds$ and the potential $\frac{4\pi s^2 \, ds}{4\pi \max(s, |x|)}$. For $r = |x| \le R$ and for $r \ge R$ this gives
$$ u = \int_0^r \frac{s^2}{r} \, ds + \int_r^R s \, ds = \frac{R^2}{2} - \frac{r^2}{6} , \qquad u = \int_0^R \frac{s^2}{r} \, ds = \frac{R^3}{3r} . $$ {#eq:pgn-uniform-ball}
Outside, the ball acts like a point charge with its total mass $\frac{4\pi}{3} R^3$ at the center. At the center the potential is $\frac{R^2}{2}$, which is $\frac32$ times its value $\frac{R^2}{3}$ on the surface.

The density jumps on the sphere $r = R$, so @thm:pgn-newtonian does not apply there. The two formulas agree at $r = R$, and so do their derivatives $-\frac{R}{3}$. The second derivatives are $-\frac13$ inside and $\frac23$ outside. So $u$ is of class $C^1$ but not of class $C^2$, and $-\Delta u = f$ holds away from the sphere.
:::

::: check chk:pgn-opening
1. Find $\Phi(x)$ for $n = 4$, with $\omega_4 = \frac{\pi^2}{2}$.
2. In step 2 of the proof the boundary term tends to $0$, but in step 4 it tends to $-f(x)$. Which size of the integrand on the small sphere makes the difference?
3. A charge $2$ at $a$ and a charge $-1$ at $b$ lie in $B(0, 1)$. What is the flux of $-\nabla u$ out of $B(0, 1)$ for their potential $u$?
:::
