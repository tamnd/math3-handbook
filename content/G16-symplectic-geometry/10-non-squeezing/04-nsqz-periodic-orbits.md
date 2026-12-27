---
title: A periodic orbit instead of a curve
---

The complete proof of the non-squeezing theorem begins here. It replaces the holomorphic sphere by a closed orbit of a Hamiltonian system. This section states the theorem on closed orbits and derives the non-squeezing theorem from it.

## Orbits of radial functions

Recall the signs: the field $X_H$ is given by $q' = \partial H/\partial p$ and $p' = -\partial H/\partial q$. With $z = q + ip$ this is
$$ z' = X_H(z) = -i\,\nabla H(z) , $$ {#eq:nsqz-field}
where the gradient is a vector in $\mathbb{C}^n = \mathbb{R}^{2n}$. Let $H(z) = g(\pi|z|^2)$ with a smooth function $g$ of one variable. Then $\nabla H = 2\pi g'(\pi|z|^2)z$, so $\frac{d}{dt}|z|^2 = 2\langle z, z'\rangle = 0$. The number $u = \pi|z|^2$ is constant on each orbit, and
$$ z(t) = e^{-2\pi i g'(u)t}\,z(0) . $$ {#eq:nsqz-radial-orbits}
For $H = \pi|z|^2$ this is $e^{-2\pi it}z(0)$, which has the period $1$. In general all orbits are circles or points. An orbit with $g'(u) \ne 0$ and $z(0) \ne 0$ has the least period $1/|g'(u)|$. So the *slope of $g$ is the frequency*, and a small slope means a slow orbit. The variable $u$ is an area: it is the area of the disc with the radius $|z|$.

## The theorem on closed orbits

::: theorem thm:nsqz-periodic (Hofer and Zehnder) {lean="none: Mathlib has no action functional on loops and no theorem on closed orbits"}
Let $n \ge 1$ and $m > \pi$. Let $H \colon \mathbb{R}^{2n} \to \mathbb{R}$ be a smooth function with compact support in $Z(1)$, with $0 \le H \le m$, and with $H = m$ on a nonempty open set. Then there is a smooth map $x \colon \mathbb{R} \to \mathbb{R}^{2n}$ with
$$ x'(t) = X_H(x(t)) , \qquad x(t + 1) = x(t) \quad \text{for all } t , $$ {#eq:nsqz-orbit}
that is not constant.
:::

The proof takes @sec:nsqz-loops to @sec:nsqz-limit and ends there. The least period of $x$ is $1$ or $\frac1k$ for an integer $k \ge 2$. So the theorem says that a function in $Z(1)$ that rises above $\pi$ has an orbit that closes in a time of at most $1$. The support can be as long as we like in the directions of $z_2, \dots, z_n$. The theorem does not see it.

The bound $\pi$ is sharp. @exr:nsqz-slow gives for each $m < \pi$ a function with the maximum $m$ and no such orbit. We need the condition $H \le m$. The two estimates for the action in @sec:nsqz-extension use $H \ge 0$ and $H \le m$, one each.

## Non-squeezing follows

::: proposition prop:nsqz-periodic-implies (Fast orbits forbid squeezing) {lean="none: Mathlib has no symplectic embeddings and no flows of Hamiltonian fields"}
Let $n \ge 1$. If @thm:nsqz-periodic holds in $\mathbb{R}^{2n}$, then @thm:nsqz-gromov holds in $\mathbb{R}^{2n}$.
:::

::: proof
Suppose that $\varphi \colon B^{2n}(r) \to Z(R)$ is a symplectic embedding with $r > R$.

*Scaling.* The map $z \mapsto \varphi(Rz)/R$ sends $B^{2n}(r/R)$ into $Z(1)$. It pulls $\omega_0$ back to $R^{-2} \cdot R^2\omega_0 = \omega_0$. So we may assume that $R = 1$ and $r > 1$. Let $a = \pi r^2 > \pi$.

*A slow function on the ball.* Choose $m$ with $\pi < m < a$, and then $w > 0$ with $a - 3w > m$ and $a > 4w$. Let $h$ be the smooth step of @lem:pou-step. The function
$$ \sigma(u) = h\Bigl(\frac{u - w}{w}\Bigr)\,h\Bigl(\frac{a - w - u}{w}\Bigr) $$ {#eq:nsqz-plateau}
has values in $[0, 1]$. It is $0$ for $u \le w$ and for $u \ge a - w$, and it is $1$ for $2w \le u \le a - 2w$. Since $h(t) + h(1 - t) = 1$, the integral of $h$ over $[0, 1]$ is $\frac12$, and so $\int\sigma = (a - 4w) + 2 \cdot \frac w2 = a - 3w$. Put
$$ g(u) = \theta\int_u^a\sigma(v)\,dv , \qquad \theta = \frac{m}{a - 3w} < 1 . $$ {#eq:nsqz-profile}
Then $g$ is smooth and falls from $m$ to $0$, with $g = m$ for $u \le w$ and $g = 0$ for $u \ge a - w$. Its slope is $-\theta\sigma(u)$, so it lies in $(-1, 0]$. The function $G(z) = g(\pi|z|^2)$ on $B^{2n}(r)$ is smooth. It is $m$ near $0$, and it is $0$ outside the compact ball $A = \{ \pi|z|^2 \le a - w \}$.

*The function in the cylinder.* Let $H = G \circ \varphi^{-1}$ on the open set $\varphi(B^{2n}(r))$, and $H = 0$ on the complement of the compact set $\varphi(A)$. The two open sets cover $\mathbb{R}^{2n}$, and on their intersection both definitions give $0$. So $H$ is smooth, and its support is a compact subset of $\varphi(A) \subset Z(1)$. Also $0 \le H \le m$, and $H = m$ on the open set $\varphi(\{ \pi|z|^2 < w \})$.

*The contradiction.* By @thm:nsqz-periodic there is an orbit $x$ of $H$ with $x(t + 1) = x(t)$ that is not constant. At points outside $\varphi(B^{2n}(r))$ the field $X_H$ is $0$, so the orbits through these points are constant. By uniqueness $x$ stays in $\varphi(B^{2n}(r))$. Let $y = \varphi^{-1} \circ x$. Since $\varphi$ keeps the form and $G = H \circ \varphi$, for each vector $\xi$
$$ \omega_0(\dot y, \xi) = \omega_0(\dot x, d\varphi_y \xi) = dH_x(d\varphi_y \xi) = dG_y(\xi) . $$ {#eq:nsqz-carry}
So $y$ is an orbit of $G$. It has the period $1$ and is not constant. By @eq:nsqz-radial-orbits, $y(1) = e^{-2\pi i g'(u)}y(0)$ with $y(0) \ne 0$. So $g'(u)$ is an integer, and it lies in $(-1, 0]$. This gives $g'(u) = 0$, and then $y$ is constant. This is a contradiction.
:::

::: example ex:nsqz-slow-ball (A slow function on a ball that is too large)
Let $r = 1.2$. Then $a = \pi r^2 = 4.524$, and $m = 3.5$ lies between $\pi$ and $a$. Take $w = .2$. The integral of $\sigma$ is $a - .6 = 3.924$, and $\theta = 3.5/3.924 = .892$. The fastest orbits of $G$ lie on the spheres where $\sigma = 1$, and their period is $1/\theta = 1.121$. No orbit closes in the time $1$. @fig:nsqz-radial shows $g$ and its slope. In a ball with $\pi r^2 \le 3.5$ a function with this maximum must have a slope below $-1$ somewhere, by the mean value theorem.
:::

::: figure fig:nsqz-radial {fig=g16-nsqz-radial width=0.95}
The function of @ex:nsqz-slow-ball. (a) The graph of $g$ over the area $u$. It falls from $3.5$ to $0$ before $u = 4.524$. The dashed line has the slope $-1$. (b) The frequency $-g'(u)$ stays below $1$.
:::

## The plan for the closed orbit

The rest of the proof is a chain of four steps.

1. *A functional.* The orbits of period $1$ are the critical points of the action on the space of loops (@sec:nsqz-loops). This functional has no maximum and no minimum. It has infinitely many directions in which it rises and infinitely many in which it falls.
2. *A better function.* We change $H$ outside the cylinder into a function that grows like a quadratic form. The new system has more orbits, but the added orbits have an action $\le 0$ (@sec:nsqz-extension). An orbit with a positive action is the one that we want.
3. *A saddle.* A small sphere $\Gamma$, on which the action is positive, is linked with the boundary of a large half ball $\Sigma$. On this boundary the action is at most $0$. This gives a critical point on a finite-dimensional space of loops (@sec:nsqz-linking).
4. *A limit.* The dimension goes to infinity, and the critical points converge to an orbit with a positive action (@sec:nsqz-limit).

The number $\pi$ enters in step 2. It is the integral of $p_1\,dq_1$ over the loop $e^{-2\pi it}$, which goes once around the disc of the cylinder.

::: check chk:nsqz-periodic-orbits
1. Find the least period of the orbit of $H(z) = (\pi|z|^2)^2$ through a point with $|z| = 1$.
2. Where does the proof of @prop:nsqz-periodic-implies use that $\varphi$ is symplectic?
3. Let $n = 1$ and let $H = g(\pi|z|^2)$ be as in @thm:nsqz-periodic, with a function $g$ that does not rise. Find the orbit of the theorem without the theorem.
:::
