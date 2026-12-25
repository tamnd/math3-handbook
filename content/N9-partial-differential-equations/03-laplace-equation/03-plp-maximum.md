---
title: The strong maximum principle
---

## Connected sets

::: theorem thm:plp-strong-maximum (Strong maximum principle for harmonic functions) {lean="none: Mathlib has the maximum principle only for complex differentiable functions, not for harmonic functions on R^n"}
Let $U$ be open and let $u$ be harmonic on $U$.

1. Let $U$ be connected. If there is a point $x_0 \in U$ with $u(x_0) \ge u(x)$ for all $x \in U$, then $u$ is constant on $U$.
2. Let $U$ be bounded and not empty, connected or not, and let $u$ be continuous on $\bar U$. Then
$$ \max_{\bar U} u = \max_{\partial U} u . $$ {#eq:plp-weak-maximum}

Both parts hold for minima too.
:::

::: proof
*Part 1.* Let $M = u(x_0)$ and $W = \{ x \in U : u(x) = M \}$. Then $W$ is not empty, and it is closed in $U$, since $u$ is continuous. We show that $W$ is open. Let $x \in W$ and $\bar B(x, r) \subseteq U$. By @eq:plp-mean-value
$$ 0 = M - u(x) = \frac{1}{\omega_n r^n} \int_{B(x, r)} \big( M - u(y) \big) \, dy . $$
The integrand is continuous and at least $0$. If it were positive at one point, it would be positive near that point, and so would the integral. So $u = M$ on $B(x, r)$, and $B(x, r) \subseteq W$. Since $U$ is connected, $W = U$.

*Part 2.* The set $\bar U$ is compact, so $u$ has a maximum $M$ on $\bar U$, at a point $x_0$. If $x_0 \in \partial U$, we are done. Otherwise let $V$ be the connected component of $U$ that contains $x_0$. It is open, since each ball in $U$ around a point of $V$ is connected and so lies in $V$. By part 1, $u = M$ on $V$, and by continuity $u = M$ on $\bar V$.

The set $V$ is bounded and not empty, so it is not closed: the only open and closed subsets of $\mathbb{R}^n$ are $\emptyset$ and $\mathbb{R}^n$. Let $z \in \bar V \setminus V$. If $z$ were in $U$, a ball in $U$ around $z$ would meet $V$, and then $z \in V$. So $z \in \partial U$, and $u(z) = M$.

For minima, use $-u$.
:::

The first part is the **strong maximum principle for harmonic functions**. The second part does not need a connected set. It is often called the weak maximum principle. @fig:plp-maximum shows the idea of the first part.

::: figure fig:plp-maximum {fig=n9-plp-maximum width=0.8}
A chain of balls in a connected set $U$ from $x_0$ to $x$. The center of each ball lies in the ball before it. If $u$ has its maximum at $x_0$, then $u$ is constant on the first ball. So it has its maximum at the next center, and so on up to $x$.
:::

::: pitfall pit:plp-connected (A maximum inside does not make $u$ constant)
Let $U$ be the union of two open balls whose closures are disjoint, $u = 1$ on the first and $u = 0$ on the second. Then $u$ is harmonic on $U$ and has its maximum at each point of the first ball, and $u$ is not constant. The reason is that $U$ is not connected. Part 1 holds only on the component of the maximum point. Part 2 holds: $u = 1$ on the boundary of the first ball.
:::

::: pitfall pit:plp-unbounded (Unbounded sets)
On the half space $x_n > 0$ the function $u = x_n$ is harmonic and $0$ on the boundary, but it is not at most $0$ inside. Part 2 needs a bounded set, or a condition at infinity (@exr:plp-exterior).
:::

## The Dirichlet problem has at most one solution

Let $U$ be bounded. The [[dirichlet-problem]] with a source is to find $u$ of class $C^2$ on $U$ and continuous on $\bar U$ with
$$ -\Delta u = f \ \text{ on } U , \qquad u = g \ \text{ on } \partial U . $$ {#eq:plp-dirichlet}

::: corollary cor:plp-uniqueness (Uniqueness and dependence on the data) {lean="none: needs the maximum principle for harmonic functions on R^n, which Mathlib does not have"}
Let $U$ be bounded, open and not empty. Let $u_1$ and $u_2$ be of class $C^2$ on $U$ and continuous on $\bar U$. Let them solve @eq:plp-dirichlet with the same function $f$ on $U$ and with the boundary values $g_1$ and $g_2$. Then
$$ \max_{\bar U} |u_1 - u_2| = \max_{\partial U} |g_1 - g_2| . $$ {#eq:plp-dependence}
In particular, @eq:plp-dirichlet has at most one solution.
:::

::: proof
The function $w = u_1 - u_2$ is harmonic on $U$ and continuous on $\bar U$, with the boundary values $g_1 - g_2$. By part 2 of @thm:plp-strong-maximum, for $w$ and for $-w$, both $\max w$ and $\max (-w)$ are attained on $\partial U$. The larger of the two is $\max |w|$. If $g_1 = g_2$, it is $0$.
:::

So the Dirichlet problem has two of the three properties of a well-posed problem (@def:pcl-well-posed): uniqueness and dependence on the data. Existence is harder. Chapter 4 proves it for balls and then for many other sets.

::: example ex:plp-hot-side (The center of the square)
Let $Q = (0, 1)^2$. Let $u$ be a bounded harmonic function on $Q$ that extends continuously to $\partial Q$ without the corners, with the value $1$ on the top side and $0$ on the other sides. Such a function exists: the program for @fig:plp-opening sums its series of terms $\sin(k\pi x) \sinh(k\pi y)$. What is $u$ at the center $c$?

Turn the square by $90$, $180$ and $270$ degrees. This gives three more harmonic functions, with the value $1$ on one of the other sides. The sum $s$ of the four functions has the boundary value $1$, except at the corners. If $s = 1$ on $Q$, then $4u(c) = s(c) = 1$ and $u(c) = \frac14$.

@cor:plp-uniqueness does not apply directly, since $s$ has no values at the corners $p_1, \dots, p_4$. Let $w = s - 1$, which is bounded, and let $\varepsilon > 0$. The function $q(x) = \sum_j \log \frac{2}{|x - p_j|}$ is harmonic and positive on $Q$, and it tends to $\infty$ at the corners. So $w - \varepsilon q$ has limits at most $0$ at the boundary points that are not corners, and it tends to $-\infty$ at the corners.

If $w - \varepsilon q$ had a positive value on $Q$, it would have a positive maximum in $Q$. By the strong maximum principle it would be a positive constant, against its limits at the boundary. Hence $w \le \varepsilon q$ for each $\varepsilon > 0$, and so $w \le 0$. The same argument for $-w$ gives $w = 0$.
:::

## Comparison with a source

For $\Delta w \ge 0$ the maximum also lies on the boundary. We prove this directly, since later sections need it.

::: lemma lem:plp-weak-maximum (Weak maximum principle) {lean="none: Mathlib has no weak maximum principle for functions with a nonnegative Laplacian on R^n"}
Let $U$ be bounded, open and not empty. Let $w$ be of class $C^2$ on $U$ and continuous on $\bar U$, with $\Delta w \ge 0$ on $U$. Then $\max_{\bar U} w = \max_{\partial U} w$.
:::

::: proof
Let $\varepsilon > 0$ and $w_\varepsilon(x) = w(x) + \varepsilon |x|^2$. Then $\Delta w_\varepsilon \ge 2n\varepsilon > 0$. At a maximum in $U$ all $\partial^2 w_\varepsilon / \partial x_j^2$ would be at most $0$, so $w_\varepsilon$ has no maximum in $U$. Its maximum over the compact set $\bar U$ lies on $\partial U$. Let $|x| \le R$ on $\bar U$. Then for $x \in \bar U$
$$ w(x) \le w_\varepsilon(x) \le \max_{\partial U} w_\varepsilon \le \max_{\partial U} w + \varepsilon R^2 . $$
Let $\varepsilon \to 0$.
:::

::: proposition prop:plp-bound (Comparison, and a bound by a quadratic function) {lean="none: needs the weak maximum principle for the Laplacian on R^n, which Mathlib does not have"}
Let $U$ be bounded, open and not empty. Let $u$ and $v$ be of class $C^2$ on $U$ and continuous on $\bar U$.

1. If $-\Delta u \le -\Delta v$ on $U$ and $u \le v$ on $\partial U$, then $u \le v$ on $U$.
2. Let $u$ solve @eq:plp-dirichlet with $|f| \le F$ on $U$, and let $U \subseteq \bar B(c, R)$. Then for all $x \in U$
$$ |u(x)| \le \max_{\partial U} |g| + \frac{F}{2n} \big( R^2 - |x - c|^2 \big) . $$ {#eq:plp-bound}
:::

::: proof
*Part 1.* Let $w = u - v$. Then $\Delta w \ge 0$ on $U$ and $w \le 0$ on $\partial U$. By @lem:plp-weak-maximum, $w \le 0$.

*Part 2.* Let $v(x)$ be the right side of @eq:plp-bound. Then $-\Delta v = \frac{F}{2n} \cdot 2n = F$, so $-\Delta(\pm u) = \pm f \le -\Delta v$. The boundary $\partial U$ lies in $\bar B(c, R)$, so $v \ge \max |g| \ge \pm u$ on $\partial U$. Part 1 gives $\pm u \le v$.
:::

::: example ex:plp-square (Between two quadratic functions)
Let $u$ solve $-\Delta u = 1$ on the square $Q = (0, 1)^2$, with $u = 0$ on $\partial Q$. This is the height of a membrane under a constant load. Let $c = (\frac12, \frac12)$. Then for all $x \in Q$
$$ \frac14 \Big( \frac14 - |x - c|^2 \Big) \le u(x) \le \frac14 \Big( \frac12 - |x - c|^2 \Big) . $$ {#eq:plp-square}
The right side comes from part 2 of @prop:plp-bound, because $Q$ lies in the ball around $c$ with $R^2 = \frac12$. For the left side, first $u \ge 0$ on $Q$, by part 1 for $0$ and $u$. The function $v = \frac14(\frac14 - |x - c|^2)$ solves $-\Delta v = 1$, and it is $0$ on the circle of radius $\frac12$ around $c$, where $u \ge 0$. So $v \le u$ in this disc, and outside it $v \le 0 \le u$.

At the center, $0.0625 \le u(c) \le 0.125$. The five-point equations of @sec:plp-discrete give $u(c) = 0.0737$.
:::

::: check chk:plp-maximum
1. A harmonic function on a bounded connected set $U$ is continuous on $\bar U$, with $0 \le u \le 1$ on $\partial U$ and both values attained. Can $u(x) = 1$ hold for some $x \in U$?
2. Two sets of boundary data differ by at most $0.01$. By how much can the two harmonic functions differ in $U$?
3. Bound the solution of $-\Delta u = f$, $|f| \le 1$, with $u = 0$ on the boundary of a set in $\mathbb{R}^3$ that lies in a ball of radius $1$.
:::
