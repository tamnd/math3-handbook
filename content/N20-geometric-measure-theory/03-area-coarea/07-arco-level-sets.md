---
title: Level sets and tubes
---

For a real function $u$ the Jacobian is $|Du|$. The coarea formula is then a statement on the *level sets* $\{u = t\}$, and it is used most often in this form.

::: proposition prop:arco-level-sets (Almost every level set)
Let $u \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz.

1. For every measurable set $A \subset \mathbb{R}^n$
$$ \int_A |Du| \, dx = \int_{-\infty}^\infty \mathcal{H}^{n-1} \big( A \cap \{u = t\} \big) \, dt . $$ {#eq:arco-level-sets}
2. For almost every $t$ the set $\{u = t\}$ has finite measure $\mathcal{H}^{n-1}$ in every ball. If $\int |Du| < \infty$, then $\mathcal{H}^{n-1}(\{u = t\}) < \infty$ for almost every $t$.
3. For almost every $t$ the following holds at $\mathcal{H}^{n-1}$-almost every point $x$ of $\{u = t\}$: $u$ is differentiable at $x$, and $Du(x) \ne 0$. If points $x_j \ne x$ of $\{u = t\}$ tend to $x$ and the directions $\frac{x_j - x}{|x_j - x|}$ tend to $v$, then $Du(x) \cdot v = 0$.
:::

::: proof
Part 1 is @thm:arco-coarea with $k = 1$. For part 2 use it with the ball $A = B(0, j)$, $j \in \mathbb{N}$, where $|Du| \le \operatorname{Lip}(u)$, or with $A = \mathbb{R}^n$. For part 3 let $Z$ be the set of the points where $u$ is not differentiable or $Du = 0$. Then $\int_Z |Du| = 0$. So $\mathcal{H}^{n-1}(Z \cap \{u = t\}) = 0$ for almost every $t$. At the other points $0 = u(x_j) - u(x) = Du(x) \cdot (x_j - x) + o(|x_j - x|)$. Divide by $|x_j - x|$.
:::

So the unit vector $\frac{Du}{|Du|}$ is a normal of almost every level set at almost every point. The words "almost every" are needed at both places. For the function $u = d(\cdot, F)$ with a closed set $F$ the level set $\{u = 0\}$ is $F$ itself, which can be any nonempty closed set, with infinite measure and no normals.

## The distance function

Let $F \subset \mathbb{R}^n$ be closed and nonempty, and let $d(x)$ be the distance from $x$ to $F$. The set $\{d \le r\}$ is the *tube* of radius $r$ around $F$.

::: proposition prop:arco-tubes (The volume of a tube)
Let $F \subset \mathbb{R}^n$ be closed and nonempty, and let $d(x) = d(x, F)$.

1. At almost every point of $\mathbb{R}^n \setminus F$ the function $d$ is differentiable, with $|Dd| = 1$. For every measurable $g \ge 0$
$$ \int_{\mathbb{R}^n \setminus F} g \, dx = \int_0^\infty \Big( \int_{\{d = t\}} g \, d\mathcal{H}^{n-1} \Big) dt . $$ {#eq:arco-tube-integral}
2. Let $F$ be compact and $V(r) = |\{ d \le r \}|$. Then for all $r \ge 0$
$$ V(r) = |F| + \int_0^r \mathcal{H}^{n-1}(\{d = t\}) \, dt < \infty . $$ {#eq:arco-tube}
So $V$ is absolutely continuous on each interval $[0, R]$, and $V'(r) = \mathcal{H}^{n-1}(\{d = r\})$ for almost every $r > 0$. This holds in particular at each $r > 0$ where $t \mapsto \mathcal{H}^{n-1}(\{d = t\})$ is continuous.
3. For every $r > 0$ the set $\{d = r\}$ is the boundary of the open set $\{d < r\}$.
:::

::: proof
The function $d$ has the constant $1$. It is differentiable almost everywhere, and by @ex:lipf-distance its gradient at such a point $x \notin F$ is a unit vector. So @cor:arco-coarea-change for the function $g \, 1_{\mathbb{R}^n \setminus F}$ is part 1. For part 2 take $g$ as the indicator function of $\{0 < d \le r\}$, a bounded set. Then use @thm:ldiff-ftc, and the usual fundamental theorem at points of continuity.

For part 3 let $d(x) = r > 0$. Then $x$ is not in the open set $\{d < r\}$. Let $p \in F$ be a nearest point to $x$. The points $x + \tau (p - x)$ with $0 < \tau \le 1$ have a distance of at most $(1 - \tau) r$ from $p$. So $x$ is a limit of points with $d < r$. Conversely, $d = r$ on the boundary of $\{d < r\}$, because $d$ is continuous.
:::

The set $\{d = r\}$ need not be the boundary of the *closed* tube $\{d \le r\}$. For the unit circle $F$ in the plane, $\{d = 1\}$ consists of the circle of radius $2$ and the origin. The origin is an inner point of $\{d \le 1\}$. In the next example such points form a segment.

::: example ex:arco-slot (A slot that fills up)
Let $F$ be the rectangle $[0, 3] \times [0, 2]$ without the slot $(1, 2) \times (\frac12, 2]$ (@fig:arco-tubes). Its area is $\frac92$. Let $P(r)$ be the length of $\{d = r\}$. For $0 < r < \frac12$ the level line consists of six quarter circles of radius $r$ and of eight segments. For $r > \frac12$ the slot is full, and two arcs meet above it:
$$ P(r) = \begin{cases} 13 + (3\pi - 4) r , & 0 < r < \frac12 , \\ 9 + 2 \pi r + 2r \arcsin \frac{1}{2r} , & r > \frac12 . \end{cases} $$ {#eq:arco-slot}
For $r \to \frac12$ the limits are $11 + \frac{3\pi}{2}$ from the left and $9 + \frac{3\pi}{2}$ from the right. At $r = \frac12$ the two sides of the slot meet in the segment from $(\frac32, 1)$ to $(\frac32, 2)$, of length $1$. It belongs to $\{d = \frac12\}$ and lies in the closed tube, but it is not in the boundary of the closed tube, except for its upper end. So $P(\frac12) = 10 + \frac{3\pi}{2}$. The function $V$ has two different one-sided derivatives at $\frac12$, and neither is $P(\frac12)$.
:::

::: figure fig:arco-tubes {fig=n20-arco-tubes width=0.95}
(a) The region $F$ of @ex:arco-slot and its level lines $d = r$ for $r = \frac14$, $\frac12$ and $1$. (b) The length $P(r)$ of the level line. It jumps down by $2$ at $r = \frac12$, where the slot is full. The point marks the value at $r = \frac12$.
:::

For a compact surface of class $C^\infty$ in $\mathbb{R}^3$ and small $r$, @exr:arco-weyl computes $V$.

## Polar coordinates again

Let $F = \{0\}$. Then $d(x) = |x|$, and $\{d = r\}$ is the sphere of radius $r$. Part 1 of @prop:arco-tubes is
$$ \int_{\mathbb{R}^n} g \, dx = \int_0^\infty \Big( \int_{\{|x| = r\}} g \, d\mathcal{H}^{n-1} \Big) dr = \int_0^\infty \Big( \int_{S^{n-1}} g(r \xi) \, d\mathcal{H}^{n-1}(\xi) \Big) r^{n-1} \, dr , $$ {#eq:arco-polar}
since a scaling by $r$ multiplies $\mathcal{H}^{n-1}$ by $r^{n-1}$ (@prop:haus-scaling). With part 3 of @prop:arco-surfaces this is the [[polar-integration-formula|formula for polar coordinates]] of N6. The first form needs no parametrization of the sphere and holds for any nonempty closed set of measure $0$ in place of $\{0\}$.

::: check chk:arco-level-sets
1. Let $u(x) = |x|^2$ on the unit ball of $\mathbb{R}^3$. Compute both sides of @eq:arco-level-sets.
2. What is $V(r)$ for a finite set $F$ of $q$ points in $\mathbb{R}^n$ and small $r > 0$?
3. Why does part 2 of @prop:arco-tubes start at $|F|$ and not at $0$?
:::
