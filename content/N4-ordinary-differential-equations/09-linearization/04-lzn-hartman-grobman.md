---
title: The Hartman-Grobman theorem
---

@thm:lzn-attracting covers equilibria whose eigenvalues all have negative real part. The Hartman-Grobman theorem covers every equilibrium without eigenvalues on the imaginary axis. Near such an equilibrium the nonlinear flow is a continuous deformation of the linear flow. The deformation maps orbits to orbits and keeps the direction of time, but it need not be smooth.

## Hyperbolic equilibria

::: definition def:lzn-hyperbolic (Hyperbolic equilibrium)
An equilibrium $\mathbf{p}$ of @eq:lzn-system is a **hyperbolic equilibrium** if no eigenvalue of $D\mathbf{f}(\mathbf{p})$ has real part $0$.
:::

::: lean def:lzn-hyperbolic
:::

So in the plane saddles, nodes and foci are hyperbolic, and centers and equilibria with a zero eigenvalue are not. Let $A = D\mathbf{f}(\mathbf{p})$ be hyperbolic. The *stable subspace* $E^s$ is the sum of the generalized eigenspaces (@def:jor-generalized-eigenspace) of the eigenvalues with negative real part, and the *unstable subspace* $E^u$ the sum of those with positive real part. For a pair of complex eigenvalues one takes the real and imaginary parts of the generalized eigenvectors, so both are real subspaces. By @thm:jor-decomposition they are invariant under $A$, and
$$ \mathbb{R}^n = E^s \oplus E^u . $$
On $E^s$ all eigenvalues of $A$ have negative real part, so $e^{tA}\mathbf{y} \to \mathbf{0}$ as $t \to \infty$ for $\mathbf{y} \in E^s$. On $E^u$ all have positive real part, and $e^{tA}\mathbf{y} \to \mathbf{0}$ as $t \to -\infty$. Every other solution of $\mathbf{y}' = A\mathbf{y}$ is unbounded in both directions of time. At a saddle in the plane, $E^s$ and $E^u$ are the two eigenvector lines.

## Topological conjugacy

The right notion of "looks like" compares two flows near two equilibria, up to a continuous change of coordinates.

::: definition def:lzn-conjugate (Topological conjugacy)
Let $\varphi_t$ be the flow of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ and $\psi_t$ the flow of $\mathbf{y}' = \mathbf{g}(\mathbf{y})$, with equilibria $\mathbf{p}$ and $\mathbf{q}$. A **topological conjugacy** near $\mathbf{p}$ and $\mathbf{q}$ is a homeomorphism $\mathbf{h} \colon U \to V$ between open neighbourhoods $U$ of $\mathbf{p}$ and $V$ of $\mathbf{q}$, with $\mathbf{h}(\mathbf{p}) = \mathbf{q}$, such that
$$ \mathbf{h}(\varphi_t(\mathbf{x})) = \psi_t(\mathbf{h}(\mathbf{x})) $$ {#eq:lzn-conjugacy}
for all $\mathbf{x} \in U$ and $t$ with $\varphi_s(\mathbf{x}) \in U$ for all $s$ between $0$ and $t$. The two equilibria are then **topologically conjugate**.
:::

::: lean def:lzn-conjugate
:::

The condition says that $\mathbf{h}$ maps each piece of an orbit inside $U$ to a piece of an orbit inside $V$, with the same times. So $\mathbf{h}$ maps equilibria to equilibria and periodic orbits to periodic orbits, and a solution in $U$ that tends to $\mathbf{p}$ to one that tends to $\mathbf{q}$. In one dimension the conjugacy can be written down.

::: proposition prop:lzn-one-dimension (Equilibria on a line)
Let $f$ be of class $C^1$ on an open interval, with $f(p) = 0$ and $a = f'(p) \ne 0$. Then $p$ is topologically conjugate, as an equilibrium of $x' = f(x)$, to $0$ as an equilibrium of $y' = a y$.
:::

::: proof
Let $a < 0$; the case $a > 0$ follows by reversing time in both equations. Choose $\delta > 0$ such that $f < 0$ on $(p, p + \delta]$ and $f > 0$ on $[p - \delta, p)$, and $|f(s)| \le 2|a| \, |s - p|$ on $[p - \delta, p + \delta]$. This is possible since $f(s) = a(s - p) + o(s - p)$. For $x \in (p, p + \delta]$ let
$$ T(x) = \int_{p + \delta}^{x} \frac{ds}{f(s)} . $$
The integrand is negative, and $x < p + \delta$, so $T(x) \ge 0$. $T$ is continuous and strictly decreasing, $T(p + \delta) = 0$, and $T(x) \ge \frac{1}{2|a|} \ln \frac{\delta}{x - p} \to \infty$ as $x \to p$. By @thm:foe-phase-line a solution that starts in $(p, p + \delta]$ stays in this interval and decreases. Along it $\frac{d}{dt} T(x(t)) = x'(t)/f(x(t)) = 1$, so
$$ T(\varphi_t(x)) = T(x) + t $$
as long as the solution stays in $(p, p + \delta]$: $T$ is the time needed to get from $p + \delta$ to $x$. Let $h(x) = \delta e^{a T(x)}$ on $(p, p + \delta]$. It maps this interval continuously and increasingly onto $(0, \delta]$, and
$$ h(\varphi_t(x)) = \delta e^{a T(x) + a t} = e^{a t} h(x) . $$
On $[p - \delta, p)$ define $h(x) = -\delta e^{a T_-(x)}$ with $T_-(x) = \int_{p - \delta}^x ds / f(s)$ in the same way, and let $h(p) = 0$. Then $h$ is an increasing bijection from $[p - \delta, p + \delta]$ onto $[-\delta, \delta]$, continuous at $p$ since $T(x) \to \infty$, so a homeomorphism. Restricted to the open interval $U = (p - \delta, p + \delta)$, it satisfies @eq:lzn-conjugacy with $\psi_t(y) = e^{at} y$.
:::

## The theorem

::: theorem thm:lzn-hartman-grobman (Hartman-Grobman theorem)
Let $\mathbf{f}$ be of class $C^1$ on the open set $W \subseteq \mathbb{R}^n$, and let $\mathbf{p}$ be a hyperbolic equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ with $A = D\mathbf{f}(\mathbf{p})$. Then $\mathbf{p}$ is topologically conjugate, as an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, to $\mathbf{0}$ as an equilibrium of the linearization $\mathbf{y}' = A\mathbf{y}$.
:::

We do not give the proof, which is in [@teschl2012, Section 9.3], following [@hartman1960] and [@grobman1959]. Its plan is as follows. Write $\mathbf{f}(\mathbf{p} + \mathbf{y}) = A\mathbf{y} + \mathbf{r}(\mathbf{y})$ and replace $\mathbf{r}$ outside a small ball by a function that is globally Lipschitz with a small constant. The new system agrees with the old one near $\mathbf{p}$ and has a global flow. Its time-$1$ map is $e^{A} + \mathbf{F}$ with a bounded $\mathbf{F}$ of small Lipschitz constant, and $e^A$ has no eigenvalue of modulus $1$. One looks for $\mathbf{h} = I + \mathbf{u}$ with a bounded continuous $\mathbf{u}$ and $\mathbf{h} \circ (e^A + \mathbf{F}) = e^A \circ \mathbf{h}$. Splitting $\mathbf{u}$ into its parts in $E^s$ and $E^u$ turns this into a fixed point equation, which the contraction principle @thm:cmap-banach solves in the space of bounded continuous functions, as in the proof of @prop:lzn-planar-saddle. A further averaging step makes $\mathbf{h}$ conjugate the whole flows and not only the time-$1$ maps. @exr:lzn-hartman-paper goes through the paper.

## What the conjugacy keeps

A conjugacy maps a solution that tends to $\mathbf{p}$ to a solution that tends to $\mathbf{0}$, and a solution that leaves a neighbourhood to one that leaves. So near a hyperbolic equilibrium the linearization decides:

1. whether all nearby solutions tend to $\mathbf{p}$ (all real parts negative), all leave (all positive), or some tend to $\mathbf{p}$ and some leave (both signs), and
2. the dimensions of the sets of points whose solutions tend to $\mathbf{p}$ as $t \to \infty$ or as $t \to -\infty$. These are images of $E^s$ and $E^u$ under a homeomorphism, so they are topological manifolds of the dimensions $\dim E^s$ and $\dim E^u$.

The conjugacy forgets everything that a homeomorphism can bend. A stable node and a stable focus are topologically conjugate: the map $\mathbf{y} \mapsto R(\theta(|\mathbf{y}|))\mathbf{y}$, which turns each circle by an angle that depends on the radius, can unwind the spirals, and @exr:lzn-sinks-conjugate carries this out. The rates of approach are lost as well. In one dimension, $x' = -x$ and $x' = -2x$ are conjugate by $h(x) = x |x|$, since $h(e^{-t} x) = e^{-2t} h(x)$. The inverse of $h$ is not differentiable at $0$, and no conjugacy can be differentiable with a differentiable inverse, since its derivative at $0$ would carry the rate $-1$ to the rate $-2$. Two smooth systems may be conjugate only by homeomorphisms that are not diffeomorphisms, so the theorem cannot be improved to a smooth conjugacy in general.

## An example

The system
$$ x' = -x , \qquad y' = y + x^2 $$ {#eq:lzn-quadratic-saddle}
has the single equilibrium $\mathbf{0}$, with $A = \operatorname{diag}(-1, 1)$, a saddle. It can be solved: $x = x_0 e^{-t}$, and the linear equation $y' = y + x_0^2 e^{-2t}$ gives
$$ y(t) = \Big( y_0 + \frac{x_0^2}{3} \Big) e^{t} - \frac{x_0^2}{3} e^{-2t} . $$
The solution tends to $\mathbf{0}$ as $t \to \infty$ exactly when $y_0 = -x_0^2/3$, so on the parabola $y = -x^2/3$. It tends to $\mathbf{0}$ as $t \to -\infty$ exactly when $x_0 = 0$, on the $y$-axis. The map
$$ \mathbf{h}(x, y) = \Big( x , \; y + \frac{x^2}{3} \Big) $$
is a homeomorphism of the plane, in fact smooth with a smooth inverse, and with $u = x$, $v = y + x^2/3$,
$$ u' = -x = -u , \qquad v' = y + x^2 - \frac{2x^2}{3} = v . $$
So $\mathbf{h}$ carries the flow of @eq:lzn-quadratic-saddle to the flow of the linearization, on the whole plane. It straightens the parabola into the $u$-axis. @fig:lzn-conjugacy shows the linear portrait and its image under $\mathbf{h}^{-1}$.

::: figure fig:lzn-conjugacy {fig=n4-lzn-conjugacy width=0.8}
Left: the linear saddle $u' = -u$, $v' = v$ with a grid and some orbits. Right: the images of the same grid and orbits under $\mathbf{h}^{-1}(u, v) = (u, v - u^2/3)$, which are the orbits of @eq:lzn-quadratic-saddle. The $u$-axis becomes the parabola $y = -x^2/3$ (accent), the set of points whose solutions tend to the saddle.
:::

::: check chk:lzn-hartman-grobman
1. Which of the equilibria of the damped pendulum @eq:lzn-pendulum with $c = 0$ are hyperbolic?
2. Is the origin of $x' = -x$ conjugate to the origin of $x' = -x^3$? Is the origin of $x' = -x$ conjugate to the origin of $x' = x$?
3. Find $E^s$ and $E^u$ for $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$.
:::
