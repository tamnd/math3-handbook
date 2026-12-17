---
title: Bifurcations of equilibria
---

Chapter 1 studied equations $x' = f(x, r)$ with a parameter $r$, and found the values of $r$ at which the phase line changes (@def:foe-bifurcation). In the plane the same questions arise, and the linearization tells where to look. This section shows that nothing happens near a hyperbolic equilibrium, and describes the two simplest ways in which an equilibrium loses hyperbolicity: an eigenvalue passes through $0$, or a pair of complex eigenvalues crosses the imaginary axis.

## Hyperbolic equilibria persist

Let $\mathbf{f}(\mathbf{x}, \mu)$ be of class $C^1$ in $(\mathbf{x}, \mu)$, and let $\mathbf{p}_0$ be a hyperbolic equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x}, \mu_0)$. Then $0$ is not an eigenvalue of $D_{\mathbf{x}} \mathbf{f}(\mathbf{p}_0, \mu_0)$, so this matrix is invertible. By the implicit function theorem @thm:implicit-function there are neighbourhoods of $\mu_0$ and $\mathbf{p}_0$ and a $C^1$ map $\mu \mapsto \mathbf{p}(\mu)$ with $\mathbf{p}(\mu_0) = \mathbf{p}_0$, such that $\mathbf{p}(\mu)$ is the only equilibrium near $\mathbf{p}_0$ for $\mu$ near $\mu_0$. The eigenvalues of $D_{\mathbf{x}} \mathbf{f}(\mathbf{p}(\mu), \mu)$ are the roots of a characteristic polynomial whose coefficients depend continuously on $\mu$, so they move continuously. For $\mu$ near $\mu_0$ none of them reaches the imaginary axis, and the numbers of eigenvalues on either side stay the same. Two hyperbolic linear flows with the same dimensions of $E^s$ and $E^u$ are topologically conjugate [@teschl2012, Section 9.3]. So by @thm:lzn-hartman-grobman the portrait near $\mathbf{p}(\mu)$ does not change type as $\mu$ moves near $\mu_0$.

A change in the local portrait at an equilibrium can therefore only happen at a parameter where the equilibrium is not hyperbolic. In the plane this means that the Jacobian matrix has the eigenvalue $0$, or a pair $\pm i\omega$ with $\omega > 0$.

## The saddle-node

The system
$$ x' = r - x^2 , \qquad y' = -y $$ {#eq:lzn-saddle-node}
consists of the saddle-node equation of @prop:foe-saddle-node and an independent decaying $y$. For $r < 0$ it has no equilibria. For $r > 0$ it has the two equilibria $(\pm \sqrt r, 0)$, with the Jacobian matrices
$$ \begin{pmatrix} -2\sqrt r & 0 \\ 0 & -1 \end{pmatrix} \quad \text{at } (\sqrt r, 0) , \qquad \begin{pmatrix} 2\sqrt r & 0 \\ 0 & -1 \end{pmatrix} \quad \text{at } (-\sqrt r, 0) . $$
So $(\sqrt r, 0)$ is a stable node and $(-\sqrt r, 0)$ a saddle. As $r$ decreases to $0$ they approach each other and merge at $r = 0$ into the single equilibrium $\mathbf{0}$, whose Jacobian matrix $\operatorname{diag}(0, -1)$ has the eigenvalue $0$. For $r < 0$ both have disappeared. This is a saddle-node bifurcation in the plane: a node and a saddle are born together, and the name of the one-dimensional case now describes the two equilibria. The same happens for many systems where a real eigenvalue passes through $0$. The competing species of @ex:lzn-competition-linear show it as well, when the coefficients change so that the saddle $(1, 1)$ runs into one of the nodes on the axes.

## The Hopf bifurcation

When a pair of complex eigenvalues crosses the imaginary axis, the equilibrium survives, by the implicit function theorem, but changes from a stable focus to an unstable one. Something else must appear: the solutions that now leave the equilibrium are still held near it by the terms of order three. The model example is
$$ x' = \mu x - y - x(x^2 + y^2) , \qquad y' = x + \mu y - y(x^2 + y^2) . $$ {#eq:lzn-hopf-example}
At $\mathbf{0}$ the Jacobian matrix is $\begin{pmatrix} \mu & -1 \\ 1 & \mu \end{pmatrix}$, with the eigenvalues $\mu \pm i$. As in the proof of @prop:lzn-center-fails, the polar coordinates satisfy
$$ r' = \mu r - r^3 , \qquad \theta' = 1 . $$
For $\mu \le 0$, $r' < 0$ for all $r > 0$, and all solutions spiral into $\mathbf{0}$; for $\mu = 0$ they do so slowly, as in @prop:lzn-center-fails with $\varepsilon = -1$. For $\mu > 0$ the equation $r' = r(\mu - r^2)$ has the equilibrium $r = \sqrt\mu$, and by @thm:foe-phase-line every solution with $r_0 > 0$ tends to it. So the circle of radius $\sqrt\mu$ is a periodic orbit of period $2\pi$, and all solutions other than $\mathbf{0}$ spiral onto it, from inside and from outside (@fig:lzn-hopf).

::: figure fig:lzn-hopf {fig=n4-lzn-hopf width=1.0}
The system @eq:lzn-hopf-example for $\mu = -0.2$, $0$ and $0.2$. For $\mu = -0.2$ the origin is a stable focus, and the solution spirals in fast. For $\mu = 0$ the linearization is a center, and the solution still spirals in, slowly. For $\mu = 0.2$ the origin is an unstable focus, and the solutions from inside and outside approach the periodic orbit of radius $\sqrt{0.2}$ (accent).
:::

The **Hopf bifurcation** is this birth of a periodic orbit from an equilibrium, as a pair of complex eigenvalues crosses the imaginary axis. The theorem says that the example is typical.

::: theorem thm:lzn-hopf (Hopf bifurcation theorem)
Let $\mathbf{f}(\mathbf{x}, \mu)$ be a $C^\infty$ map from $\mathbb{R}^2 \times \mathbb{R}$ to $\mathbb{R}^2$ with $\mathbf{f}(\mathbf{0}, \mu) = \mathbf{0}$ for all $\mu$. Suppose that $D_{\mathbf{x}} \mathbf{f}(\mathbf{0}, \mu)$ has the eigenvalues $\alpha(\mu) \pm i\omega(\mu)$ with $\alpha(0) = 0$, $\omega(0) \ne 0$ and $\alpha'(0) > 0$. Then there is a number $a$, determined by the derivatives of $\mathbf{f}(\cdot, 0)$ of orders $2$ and $3$ at $\mathbf{0}$, such that after a smooth change of coordinates near $\mathbf{0}$ the system has the polar form
$$ r' = \alpha(\mu) r + a r^3 + O(r^4) , \qquad \theta' = \omega(\mu) + O(r) , $$
up to terms of higher order in $\mu$. If $a < 0$, then for small $\mu > 0$ there is exactly one periodic orbit near $\mathbf{0}$; it attracts the nearby solutions, and its radius is $\sqrt{\alpha'(0) \mu / |a|}$ to leading order. For small $\mu \le 0$ there is none. If $a > 0$, the same holds with $\mu < 0$ in place of $\mu > 0$, and the periodic orbit repels.
:::

The proof reduces the system to the polar form by a sequence of polynomial changes of coordinates and then compares $r'$ with $\alpha r + a r^3$, as in the example. It is in [@marsden1976, Section 3], with Hopf's paper of 1942 in translation. For @eq:lzn-hopf-example, $\alpha(\mu) = \mu$, $\omega = 1$ and $a = -1$, and the radius is exactly $\sqrt\mu$. The case $a < 0$ is called supercritical. In the subcritical case $a > 0$, for example $r' = \mu r + r^3$, a repelling periodic orbit of radius $\sqrt{-\mu}$ surrounds the stable focus for $\mu < 0$. It shrinks onto the equilibrium as $\mu \to 0$, and for $\mu > 0$ the nearby solutions leave the neighbourhood altogether (@exr:lzn-hopf-polar). Periodic orbits that attract or repel their neighbours are the subject of Chapter 12.

::: check chk:lzn-bifurcations
1. For which $r$ does $x' = r + x^2$, $y' = -y$ have equilibria, and of which types?
2. For @eq:lzn-hopf-example with $\mu = 0.25$, what are the radius and the period of the periodic orbit?
3. Why can no periodic orbit appear near a stable focus whose eigenvalues stay off the imaginary axis as $\mu$ varies?
:::
