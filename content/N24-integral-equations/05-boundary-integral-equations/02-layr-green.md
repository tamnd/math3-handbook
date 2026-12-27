---
title: Green's representation
---

A harmonic function inside a curve is the sum of two integrals over the curve. One contains its values on the curve, and the other its normal derivative. Before we prove this, we fix what a curve is, and we study the plane near it.

## The curve and its neighborhood

In this chapter $\Gamma$ is a [closed curve of class $C^2$]{.idx}. This is the trace of a function $\gamma \colon \mathbb{R} \to \mathbb{R}^2$ of class $C^2$ with the period $2\pi$, with $\gamma'(t) \ne 0$ for all $t$, and one to one on $[0, 2\pi)$. By the Jordan curve theorem (@thm:jordan-curve) the complement of $\Gamma$ consists of the inside $\Omega$, which is bounded, and the outside $\Omega'$. Both are open and path connected, and $\Gamma$ is the boundary of each of them.

We write $T = \gamma'/|\gamma'|$ for the unit tangent vector and $n = (T_2, -T_1)$ for the normal on its right side. We choose the direction of the parameter so that $n$ points out of $\Omega$; @lem:layr-tube shows that one of the two directions does this. Then $\Omega$ is on the left of the curve. The length element is $ds = |\gamma'(t)| \, dt$, and $|\Gamma|$ is the length of $\Gamma$. We write $n(t)$ or $n(x)$ for the normal at $x = \gamma(t)$, and we do the same for other functions on $\Gamma$.

Since $n \cdot n = 1$, the derivative $n'(t)$ is orthogonal to $n(t)$. So there is a continuous function $\kappa$ with
$$ n'(t) = \kappa(t) \, |\gamma'(t)| \, T(t) , \qquad \gamma''(t) \cdot n(t) = - \kappa(t) \, |\gamma'(t)|^2 . $$ {#eq:layr-curvature}
The second formula is the derivative of $\gamma' \cdot n = 0$. The number $\kappa(t)$ is the curvature, with the sign of @eq:cur-signed-curvature. A circle of radius $r$ has $\kappa = \frac1r$, and $\kappa < 0$ where $\Omega$ has a dent.

::: lemma lem:layr-tube (The neighborhood of the curve) {lean="none: the library has no Jordan curve theorem and no parallel curves"}
There are numbers $C \ge 1$ and $\varepsilon_0 > 0$ with the following properties.

1. $\frac1C |t - \tau| \le |\gamma(t) - \gamma(\tau)| \le C |t - \tau|$ if $|t - \tau| \le \pi$.
2. $|(x - y) \cdot n(y)| \le C |x - y|^2$ and $|n(x) - n(y)| \le C |x - y|$ for $x, y \in \Gamma$.
3. The function $F(t, s) = \gamma(t) + s \, n(t)$ is one to one for $t \in [0, 2\pi)$ and $|s| < \varepsilon_0$, and its values form an open set that contains $\Gamma$. The inverse function has continuous derivatives, with $t$ taken modulo $2\pi$. For one of the two directions of $\gamma$ we have $F(t, s) \in \Omega$ for $s < 0$ and $F(t, s) \in \Omega'$ for $s > 0$, for all $t$.
4. If $x = F(t, s)$ with $|s| < \varepsilon_0$, then $\gamma(t)$ is the only point of $\Gamma$ with the least distance from $x$, and this distance is $|s|$.
5. For $0 < |s| < \varepsilon_0$ the [parallel curve]{.idx} $\Gamma_s$ with the points $F(t, s)$ is a simple closed curve of class $C^1$. Its unit normal at $F(t, s)$ is $n(t)$, and its length element is $(1 + s \kappa(t)) \, ds(t)$. The inside $\Omega_s$ of $\Gamma_s$ is $\Omega$ without the points $F(t, \sigma)$ with $s \le \sigma < 0$ if $s < 0$, and $\Omega$ together with the points $F(t, \sigma)$ with $0 \le \sigma < s$ if $s > 0$.
:::

::: proof
*Part 1.* The quotient $\frac{\gamma(t) - \gamma(\tau)}{t - \tau} = \int_0^1 \gamma'(\tau + \sigma (t - \tau)) \, d\sigma$ is a continuous function of $(t, \tau)$ for $|t - \tau| \le \pi$, with the value $\gamma'(t)$ for $t = \tau$. It is never 0, and it has the period $2\pi$ in both variables together. So its modulus has a positive minimum and a finite maximum.

*Part 2.* Let $x = \gamma(t)$ and $y = \gamma(\tau)$ with $|t - \tau| \le \pi$. By Taylor's formula $\gamma(t) - \gamma(\tau) - \gamma'(\tau)(t - \tau)$ has a modulus of at most $\frac12 \max |\gamma''| \, |t - \tau|^2$, and $\gamma'(\tau) \cdot n(\tau) = 0$. This and part 1 give the first bound. The second one follows from $|n(t) - n(\tau)| \le \max |n'| \, |t - \tau|$ and part 1. We take $C$ so large that all these bounds hold.

*Part 3.* The function $n$ is of class $C^1$, and so is $F$. By @eq:layr-curvature
$$ \partial_t F = (1 + s \kappa(t)) \, \gamma'(t) , \qquad \partial_s F = n(t) . $$ {#eq:layr-tube-derivative}
Let $|s| \max |\kappa| < 1$. Then the two vectors are linearly independent, so by @thm:inverse-function $F$ is one to one near each point, its values fill a neighborhood, and the inverse there is of class $C^1$. We show that $F$ is one to one for all small $|s|$. If not, there are $s_j, s_j' \to 0$ and $t_j, t_j' \in [0, 2\pi)$ with $F(t_j, s_j) = F(t_j', s_j')$ and $(t_j, s_j) \ne (t_j', s_j')$. For a subsequence $t_j \to t$ and $t_j' \to t'$ in $[0, 2\pi]$, and then $\gamma(t) = \gamma(t')$. So $t = t'$ modulo $2\pi$, and for large $j$ this contradicts that $F$ is one to one near $(t, 0)$.

So $F$ is one to one for $|s| < \varepsilon_0$ with some $\varepsilon_0$. The points with $s < 0$ form a connected set $A$, the image of a rectangle, and so do the points with $s > 0$, a set $A'$. Neither of them meets $\Gamma$, so each of them is in $\Omega$ or in $\Omega'$. The points of $\Gamma$ are boundary points of $\Omega$ and of $\Omega'$, and the values of $F$ fill a neighborhood of $\Gamma$. So one of the sets $A, A'$ is in $\Omega$ and the other in $\Omega'$. If we change the direction of $\gamma$, then $n$ changes its sign and the two sets change their places.

*Part 4.* Since $\Gamma$ is compact, there is a point $\gamma(t')$ of $\Gamma$ nearest to $x$. Its distance is at most $|s| < \varepsilon_0$. The derivative of $|x - \gamma|^2$ is 0 at $t'$, so $x - \gamma(t')$ is orthogonal to $\gamma'(t')$. Hence $x = F(t', s')$, where $|s'|$ is the distance. By part 3 $t' = t$ and $s' = s$.

*Part 5.* By @eq:layr-tube-derivative the derivative of $t \mapsto F(t, s)$ is a positive multiple of $\gamma'(t)$. So $\Gamma_s$ is a simple closed curve of class $C^1$ with the tangent vector $T(t)$ and the given length element. Let $s < 0$, let $\Omega_s$ be the set in the lemma, and let $W_s$ be the union of $\Omega'$, $\Gamma$ and the points $F(t, \sigma)$ with $s < \sigma < 0$. Then the plane without $\Gamma_s$ is the union of the disjoint sets $\Omega_s$ and $W_s$. The set $W_s$ is open, as it is the union of $\Omega'$ and the points $F(t, \sigma)$ with $s < \sigma < \varepsilon_0$. These two sets are connected and have common points, so $W_s$ is connected. The complement of $\Omega_s$ is the union of $\Omega' \cup \Gamma$, which is closed, and of the compact set of the $F(t, \sigma)$ with $s \le \sigma \le 0$. So $\Omega_s$ is open. By @thm:jordan-curve the plane without $\Gamma_s$ has exactly two connected parts. One of them is $W_s$, which is not bounded. So the other one, the inside, is $\Omega_s$. Points $F(t, s + \delta)$ with small $\delta > 0$ are not in $\Omega_s$, so $n(t)$ points out of $\Omega_s$. The proof for $s > 0$ is the same with $\Omega$ and $\Omega'$ exchanged.
:::

@fig:layr-parallel shows why $s$ has to be small. On the ellipse with the half axes 2 and 1 the largest curvature is $\frac{a}{b^2} = 2$, at the ends of the long axis. For $s < -\frac12$ the factor $1 + s\kappa$ is negative there, and the curve $\Gamma_s$ crosses itself.

::: figure fig:layr-parallel {fig=n24-layr-parallel width=0.8}
The ellipse with the half axes 2 and 1 and its parallel curves for $s = .3$, $s = -.3$ and $s = -.8$. Each short line is normal to all of them. The curve for $s = -.8$ has four sharp points and crosses itself.
:::

Two consequences are used in every section of this chapter. The first one is a formula with a flux. Let $G$ be a field of class $C^1$ on an open set that contains $\Gamma_s$ and its inside $\Omega_s$. By @prop:green-flux-form and part 5
$$ \int_{\Omega_s} \operatorname{div} G \, dx = \int_\Gamma G(y + s \, n(y)) \cdot n(y) \, (1 + s \kappa(y)) \, ds(y) . $$ {#eq:layr-flux}
All parallel curves carry the parameter of $\Gamma$, so this is an integral over the fixed curve $\Gamma$. The second consequence is an inequality. Let $x \in \mathbb{R}^2$, let $x_0$ be a point of $\Gamma$ with the least distance from $x$, and let $y \in \Gamma$. Then $|x - x_0| \le |x - y|$, and so
$$ |x_0 - y| \le |x_0 - x| + |x - y| \le 2 \, |x - y| . $$ {#eq:layr-near}

## The fundamental solution

A unit charge at the point 0 of the plane has the potential
$$ \Phi(x) = \frac{1}{2\pi} \log \frac{1}{|x|} , \qquad x \ne 0 . $$ {#eq:layr-phi}
It is called the [fundamental solution]{.idx} of Laplace's equation. We have $\nabla \Phi(x) = - \frac{x}{2\pi |x|^2}$, and $\Phi$ is harmonic for $x \ne 0$. For $x \ne y$ and a unit vector $n(y)$ the chain rule gives
$$ \frac{\partial \Phi(x - y)}{\partial n(y)} = - \nabla \Phi(x - y) \cdot n(y) = \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} . $$ {#eq:layr-dipole}
This is the kernel of @eq:layr-opening-kernel. It is the potential of two opposite charges that are close to each other in the direction of $n(y)$.

::: remark rem:layr-signs (Signs)
With this sign $\Phi$ is large and positive near its charge, and the flux of $\nabla \Phi$ out of a circle around 0 is $-1$. The normal $n$ points out of $\Omega$, also when we work outside. Some books have the opposite sign of $\Phi$ or of $n$. Then the terms $\pm \frac12 \varphi$ of the next sections change their signs. N8 and N9 use the sign of this chapter, with $-\Delta\Phi = \delta$. N7 has the fundamental solution of $\Delta$, which is $-\Phi$.
:::

## The representation

The normal derivative of a harmonic function on $\Gamma$ will often exist only as a limit from one side. We need a name for the good case.

::: definition def:layr-normal-derivative (Normal derivative from one side) {lean="none: the library has no closed curves of class C^2 and no boundary limits along their normals"}
Let $v$ be harmonic in $\Omega$. The function $v$ has the [normal derivative]{.idx} $g$ from inside if $v$ extends to a continuous function on $\Omega \cup \Gamma$ and
$$ \lim_{s \to 0, \, s < 0} \; n(y) \cdot \nabla v(y + s \, n(y)) = g(y) \qquad \text{uniformly for } y \in \Gamma . $$ {#eq:layr-normal-derivative}
We write $\partial_n^{\mathrm{in}} v = g$. If $v$ is harmonic in $\Omega'$ and extends continuously to $\Omega' \cup \Gamma$, and the limit for $s > 0$ exists uniformly, it is the normal derivative from outside, $\partial_n^{\mathrm{ex}} v$. The normal is the same in both cases.
:::

The function $g$ is continuous, as a uniform limit of continuous functions. If $v$ and $\nabla v$ extend continuously to $\Gamma$, then $\partial_n^{\mathrm{in}} v = n \cdot \nabla v$. We say in this case that $v$ is of class $C^1$ up to $\Gamma$.

::: theorem thm:layr-representation (Green's representation) {lean="none: the library has no Green formula for a region bounded by a closed curve"}
Let $u$ be harmonic in $\Omega$ with a normal derivative $\partial_n u = \partial_n^{\mathrm{in}} u$ from inside. Then
$$ \int_\Gamma \Big( \Phi(x - y) \, \partial_n u(y) - u(y) \, \frac{\partial \Phi(x - y)}{\partial n(y)} \Big) \, ds(y) = \begin{cases} u(x) & \text{for } x \in \Omega , \\ 0 & \text{for } x \in \Omega' . \end{cases} $$ {#eq:layr-representation}
Moreover $\int_\Gamma \partial_n u \, ds = 0$.
:::

::: proof
For fixed $x$ let $G(y) = \Phi(x - y) \, \nabla u(y) - u(y) \, \nabla_y \Phi(x - y)$. Both $u$ and $y \mapsto \Phi(x - y)$ are harmonic for $y \in \Omega$, $y \neq x$. So $\operatorname{div} G = \Phi \Delta u - u \Delta \Phi = 0$ there.

*Outside.* Let $x \in \Omega'$ and $s < 0$. The field $G$ is of class $C^1$ on $\Omega$, which contains $\Gamma_s$ and $\Omega_s$. So the right side of @eq:layr-flux is 0. As $s \to 0$, the function $u(y + s \, n(y))$ and the normal part of $\nabla u(y + s \, n(y))$ converge uniformly in $y$ by assumption. The functions $\Phi(x - y - s \, n(y))$ and their gradients also converge uniformly, since $x \notin \Gamma$. The limit is @eq:layr-representation with the value 0.

*Inside.* Let $x \in \Omega$ and let $r$ be so small that the closed disc of radius $r$ around $x$ is in $\Omega$. For small $|s|$ it is in $\Omega_s$. We use @prop:green-flux-form for $\Omega_s$ without this disc. It says that the flux of $G$ through $\Gamma_s$ is equal to the flux of $G$ out of the circle $|y - x| = r$. On the circle the normal is $\frac{y - x}{r}$. There $\Phi(x - y) = \frac{1}{2\pi} \log \frac1r$ is constant, and $\nabla_y \Phi(x - y) \cdot \frac{y - x}{r} = - \frac{1}{2\pi r}$. So the flux is
$$ \frac{1}{2\pi} \log \frac1r \int_{|y - x| = r} \nabla u \cdot \frac{y - x}{r} \, ds(y) + \frac{1}{2\pi r} \int_{|y - x| = r} u(y) \, ds(y) = 0 + u(x) . $$
The first integral is 0 by @prop:green-flux-form for the disc, since $\operatorname{div} \nabla u = 0$, and the second term is $u(x)$ by @thm:harm-mean-value. The limit $s \to 0$ is as before.

The last statement follows in the same way from @eq:layr-flux with the field $\nabla u$.
:::

The formula contains both $u$ and $\partial_n u$ on $\Gamma$. But we cannot choose both. By @cor:harm-uniqueness the values $u$ on $\Gamma$ determine $u$ in $\Omega$, and so they determine $\partial_n u$. So the formula does not solve a boundary value problem. It tells us which functions to use: integrals over $\Gamma$ with $\Phi$ and with its normal derivative.

## Gauss's lemma

For $u = 1$ the representation is a statement on the curve only. It has a third case.

::: lemma lem:layr-gauss (Gauss) {lean="none: the library has no Jordan curve theorem and no flux through a closed curve"}
$$ \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(y)} \, ds(y) = \begin{cases} -1 & \text{for } x \in \Omega , \\ -\frac12 & \text{for } x \in \Gamma , \\ 0 & \text{for } x \in \Omega' . \end{cases} $$ {#eq:layr-gauss}
For $x \in \Gamma$ the integrand is bounded, and the integral is an ordinary one.
:::

::: proof
The first and the third case are @thm:layr-representation with $u = 1$. Let $x \in \Gamma$. The integrand is bounded by $\frac{C}{2\pi}$ by part 2 of @lem:layr-tube. We remove the singularity of $\nabla_y \Phi(x - y) = - \frac{y - x}{2\pi |y - x|^2}$ with a factor. Let $\chi \colon [0, \infty) \to [0, 1]$ be of class $C^1$ with $\chi = 0$ on $[0, \frac12]$ and $\chi = 1$ on $[1, \infty)$, and let
$$ G_r(y) = \chi \Big( \frac{|y - x|}{r} \Big) \, \nabla_y \Phi(x - y) , \qquad r > 0 . $$
This field is of class $C^1$ in the whole plane. We use @eq:layr-flux for it with $s < 0$ and let $s \to 0$. The sets $\Omega_s$ grow to $\Omega$, so
$$ \int_\Gamma \chi \Big( \frac{|y - x|}{r} \Big) \frac{\partial \Phi(x - y)}{\partial n(y)} \, ds(y) = \int_\Omega \operatorname{div} G_r \, dy . $$
Since $\Phi$ is harmonic, $\operatorname{div} G_r = \nabla \big( \chi(|y - x|/r) \big) \cdot \nabla_y \Phi(x - y) = - \frac{1}{2\pi \rho r} \, \chi'(\rho/r)$ with $\rho = |y - x|$. Let $a(\rho)$ be the measure of the set of the angles $\theta \in [0, 2\pi)$ with $x + \rho (\cos \theta, \sin \theta) \in \Omega$. In polar coordinates around $x$ (@thm:cvar-polar) the right side is
$$ - \int_{r/2}^r \frac{a(\rho)}{2\pi} \, \chi' \Big( \frac{\rho}{r} \Big) \frac{d\rho}{r} = - \int_{1/2}^1 \frac{a(r \sigma)}{2\pi} \, \chi'(\sigma) \, d\sigma . $$ {#eq:layr-gauss-angle}
We show that $a(\rho) \to \pi$ as $\rho \to 0$. Let $0 < \varepsilon < \varepsilon_0$. By part 4 of @lem:layr-tube the distance of $x - \varepsilon \, n(x)$ from $\Gamma$ is $\varepsilon$. So the open disc of radius $\varepsilon$ around this point does not meet $\Gamma$, and it is in $\Omega$. In the same way the disc around $x + \varepsilon \, n(x)$ is in $\Omega'$. A point $x + \rho \omega$ with $|\omega| = 1$ is in the first disc if $\omega \cdot n(x) < - \frac{\rho}{2\varepsilon}$, and in the second one if $\omega \cdot n(x) > \frac{\rho}{2\varepsilon}$. The angles of the other directions $\omega$ fill a set with a measure that tends to 0. This shows $a(\rho) \to \pi$.

As $r \to 0$, the right side of @eq:layr-gauss-angle tends to $- \frac12 \int_{1/2}^1 \chi'(\sigma) \, d\sigma = - \frac12$. On the left side the factor $\chi$ tends to 1 at each $y \neq x$, and the integrand is bounded. So the left side tends to the integral of the lemma.
:::

The three values have a simple picture. Let $\theta$ be the angle of the vector $y - x$ with a fixed direction, as a continuous function of $t$ for $y = \gamma(t)$ on an arc that does not contain $x$. The derivative of the angle is
$$ \theta'(t) = \frac{(y_1 - x_1) \, y_2'(t) - (y_2 - x_2) \, y_1'(t)}{|y - x|^2} = \frac{(y - x) \cdot n(y)}{|y - x|^2} \, |\gamma'(t)| , $$ {#eq:layr-angle}
since $n \, |\gamma'| = (y_2', - y_1')$. So the integral of $\frac{\partial \Phi(x - y)}{\partial n(y)}$ over an arc is $- \frac{1}{2\pi}$ times the angle under which the arc is seen from $x$. A part of the arc that is seen from its outer side counts as negative. From a point inside, the whole curve is seen under the angle $2\pi$. From a point on the curve it is the angle between the two directions of the tangent, which is $\pi$. From outside, the parts cancel (@fig:layr-angle).

::: figure fig:layr-angle {fig=n24-layr-angle width=0.98}
The same arc of a circle is seen from a point inside, from a point on the circle and from a point outside. The angle is $100^\circ$, $50^\circ$ and $27.4^\circ$. The full circle gives the angles $2\pi$, $\pi$ and $0$, where the part that is seen from its outer side counts as negative.
:::

::: check chk:layr-green
1. Let $\Omega$ be the unit disc, and let $u(x) = x_1$. What are $\partial_n u$ and $u$ on $\Gamma$? Compute the two sides of @eq:layr-representation at $x = 0$.
2. Let $u$ be harmonic in $\Omega$ and of class $C^1$ up to $\Gamma$. Can $\partial_n u$ be positive everywhere on $\Gamma$?
3. A curve has a corner at $x$, and near $x$ the region $\Omega$ fills the angle $\alpha$ instead of $\pi$. Which value replaces $-\frac12$ in Gauss's lemma?
:::
