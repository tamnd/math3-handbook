---
title: Subharmonic functions
---

A continuous function of one real variable is convex if its graph lies below each chord. The chords are the graphs of the solutions of $u'' = 0$. In two dimensions the harmonic functions take the place of the linear functions, and discs that of the intervals.

## The definition

Let $X$ be a Riemann surface. A *closed coordinate disc* in $X$ is a set $B$ that a chart $z$, defined on a neighbourhood of $B$, maps onto a closed disc $\{ |z| \leq \rho \}$. We write $\operatorname{int} B$ for $\{ |z| < \rho \}$ and $\partial B$ for the circle $\{ |z| = \rho \}$. Let $u$ be a continuous real function on $\partial B$. By @thm:harm-dirichlet-disc there is exactly one continuous function on $B$ that is harmonic on $\operatorname{int} B$ and equal to $u$ on $\partial B$. We call it $u_B$. At the centre,
$$ u_B(0) = \frac{1}{2 \pi} \int_0^{2 \pi} u(\rho e^{it}) \, dt , $$ {#eq:unfm-mean}
where $u(\rho e^{it})$ is the value at the point with $z = \rho e^{it}$.

::: definition def:unfm-subharmonic (Subharmonic function on a Riemann surface)
Let $W \subseteq X$ be open. A **subharmonic function on a Riemann surface** is a continuous function $u \colon W \to \mathbb{R}$ with $u \leq u_B$ on $B$ for each closed coordinate disc $B \subset W$.
:::

::: lean def:unfm-subharmonic
:::

A harmonic function $u$ satisfies $u_B = u$, so it is subharmonic, and a function $u$ is harmonic exactly when $u$ and $-u$ are subharmonic. The definition does not mention a particular chart. The next result shows that one chart at each point is enough to test it.

::: proposition prop:unfm-maximum (Local test and maximum principle) {lean="none: the proof compares the function with Poisson integrals on each disc by a maximum principle, a long argument that is not in Mathlib"}
Let $u$ be a continuous real function on an open set $W \subseteq X$. Suppose that for each $p \in W$ there is a chart $z$ with $z(p) = 0$ such that for all small $\rho > 0$
$$ u(p) \leq \frac{1}{2 \pi} \int_0^{2 \pi} u(\rho e^{it}) \, dt . $$ {#eq:unfm-local-test}

1. If $W$ is connected and $u$ has a maximum on $W$, then $u$ is constant.
2. The function $u$ is subharmonic. Conversely, each subharmonic function on $W$ satisfies @eq:unfm-local-test.
3. Let $W$ have compact closure, with $W \neq X$, and let $h$ be harmonic on $W$. If $\limsup_{x \to y} (u(x) - h(x)) \leq 0$ for each $y \in \partial W$, then $u \leq h$ on $W$.
:::

::: proof
1. Let $m$ be the maximum. The set $\{ u = m \}$ is closed in $W$. Let $p$ be a point of it. In @eq:unfm-local-test the right side is at most $m$, and it is less than $m$ if $u < m$ somewhere on the circle. So $u = m$ on all small circles round $p$, and $\{ u = m \}$ is open. Since $W$ is connected, $u = m$ on $W$.
2. Let $B \subset W$ be a closed coordinate disc and $v = u - u_B$ on $B$. The harmonic function $u_B$ has the mean value property in each chart (@thm:harm-mean-value). So $v$ satisfies @eq:unfm-local-test on $\operatorname{int} B$, and $v = 0$ on $\partial B$. Suppose that $v$ has a maximum $m > 0$ on $B$. It is taken in $\operatorname{int} B$, so $v = m$ on $\operatorname{int} B$ by part 1. By continuity $v = m$ on $\partial B$, a contradiction. So $u \leq u_B$. The converse is @eq:unfm-mean.
3. Let $v = u - h$, and suppose that $m = \sup_W v > 0$. Take $x_n \in W$ with $v(x_n) \to m$. The closure of $W$ is compact, so we may assume that $x_n \to x$. By hypothesis $x \notin \partial W$, so $x \in W$, and $m = v(x)$ is a maximum. By part 1, $v = m$ on the component $W'$ of $W$ that contains $x$. Since $X$ is connected and $W' \neq X$, there is a point $y \in \partial W'$, and $y \in \partial W$. At $y$ the hypothesis fails.
:::

We call part 3 the *comparison principle*. For a harmonic $u$ we can apply part 1 to $-u$, so a harmonic function with a minimum on a connected $W$ is constant.

On a compact surface each continuous function has a maximum, so each subharmonic function on it is constant.

## New subharmonic functions from old ones

::: proposition prop:unfm-max-subharmonic (Maxima and sums)
Let $u$ and $v$ be subharmonic on $W$, let $h$ be harmonic on $W$, and let $c \geq 0$. Then $\max(u, v)$, $u + v$, $c u$ and $u + h$ are subharmonic on $W$.
:::

::: proof
We use the local test. Let $p \in W$ with $\max(u, v)(p) = u(p)$, say. Then $u(p)$ is at most the mean of $u$ on a small circle, and this is at most the mean of $\max(u, v)$. The other cases follow from the linearity of the mean.
:::

::: lean prop:unfm-max-subharmonic
:::

So $\max(x, -x) = |x|$ is subharmonic on $\mathbb{C}$, and so is $\max(0, \log(R/|z|))$ on $\mathbb{C} \setminus \{ 0 \}$. The minimum of two subharmonic functions need not be subharmonic: $\min(x, -x) = - |x|$ has the value $0$ at $0$ and a negative mean on each circle round $0$.

::: proposition prop:unfm-poisson-modification (Poisson modification) {lean="none: the proof needs that the Poisson integral of continuous boundary values is harmonic and continuous up to the circle, which Mathlib does not have"}
Let $u$ be subharmonic on $W$ and $B \subset W$ a closed coordinate disc. Extend $u_B$ to $W$ by $u_B = u$ outside $B$. Then $u_B$ is subharmonic on $W$, harmonic on $\operatorname{int} B$, and $u_B \geq u$. If $v$ is also subharmonic on $W$ and $u \leq v$, then $u_B \leq v_B$.
:::

::: proof
The function $u_B$ is continuous, since the two definitions agree on $\partial B$. By @def:unfm-subharmonic, $u \leq u_B$. At a point of $\operatorname{int} B$, @eq:unfm-local-test holds for $u_B$ with equality. At a point $p \in W \setminus \operatorname{int} B$, $u_B(p) = u(p)$ is at most the mean of $u$ on a small circle, and so at most the mean of $u_B$. So $u_B$ is subharmonic by @prop:unfm-maximum. The function $u_B - v_B$ is harmonic on $\operatorname{int} B$ and at most $0$ on $\partial B$. By the comparison principle it is at most $0$ on $B$.
:::

The function $u_B$ is the *Poisson modification* of $u$ in $B$. @fig:unfm-poisson shows it for $u = |x|$ and the unit disc.

::: figure fig:unfm-poisson {fig=g6-unfm-poisson width=0.95}
The Poisson modification of $u = |x|$ in the disc $B = \{ |z| \leq 1 \}$. (a) The values on the real axis: $u$ is dashed inside $B$, and $u_B$ is the solid curve. (b) Level lines of $u_B$. Outside $B$ they are the vertical lines of $u$.
:::

::: example ex:unfm-abs-x (The modification of $|x|$)
On the unit circle $|x| = |\cos \theta|$. This function has the Fourier series $\frac{2}{\pi} + \frac{4}{\pi} \sum_{k \geq 1} \frac{(-1)^{k + 1}}{4 k^2 - 1} \cos 2 k \theta$. So
$$ u_B(r e^{i \theta}) = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k \geq 1} \frac{(-1)^{k + 1}}{4 k^2 - 1} \, r^{2k} \cos 2 k \theta . $$
At the centre $u = 0$ and $u_B = \frac{2}{\pi} \approx 0.637$. The modification has removed the edge of $|x|$ inside $B$ and made a new edge on the circle.
:::

::: check chk:unfm-subharmonic
1. Show that $u = |z|^2$ is subharmonic on $\mathbb{C}$, and find $u_B$ for $B = \{ |z| \leq \rho \}$.
2. Let $f$ be holomorphic on $X$. Show that $|f|$ is subharmonic.
3. Where does the proof of part 3 of @prop:unfm-maximum use that $W \neq X$?
:::
