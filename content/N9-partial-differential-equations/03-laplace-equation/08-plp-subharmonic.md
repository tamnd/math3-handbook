---
title: Subharmonic functions
---

## Below the mean

The maximum principle uses only one half of the mean value property, the inequality $u(x) \le M_u(x, r)$. The functions with this inequality are more flexible than the harmonic ones. We can take the larger of two, or change one inside a ball.

::: definition def:plp-subharmonic (Subharmonic function)
A continuous function $v \colon U \to \mathbb{R}$ is a **subharmonic function** if each $x \in U$ has a radius $r_x > 0$ with $\bar B(x, r_x) \subseteq U$ and
$$ v(x) \le M_v(x, r) \qquad \text{for } 0 < r \le r_x . $$ {#eq:plp-subharmonic}
The function $v$ is superharmonic if $-v$ is subharmonic.
:::

::: lean def:plp-subharmonic
:::

A harmonic function is both subharmonic and superharmonic. In one dimension the inequality describes convex functions, which lie below their chords. In $\mathbb{R}^n$ a subharmonic function lies below harmonic functions, as we show now.

::: proposition prop:plp-subharmonic-rules (Rules for subharmonic functions) {lean="none: needs the spherical mean of a subharmonic function in R^n and the maximum principle, which Mathlib does not have"}
Let $v$ and $w$ be subharmonic on $U$.

1. The functions $\max(v, w)$ and $av + bw$ with $a, b \ge 0$ are subharmonic on $U$.
2. A function $v$ of class $C^2$ is subharmonic on $U$ if and only if $\Delta v \ge 0$ on $U$.
3. If $U$ is connected and $v$ has a maximum at a point of $U$, then $v$ is constant.
4. (Comparison) Let $U$ be bounded and not empty. Let $v$ and $h$ be continuous on $\bar U$, with $h$ harmonic on $U$ and $v \le h$ on $\partial U$. Then $v \le h$ on $U$.
:::

::: proof
*Part 1.* Let $r$ be at most the smaller of the two radii at $x$. Then $v(x) \le M_v(x, r) \le M_{\max(v, w)}(x, r)$, and the same holds for $w$. So the larger of $v(x)$ and $w(x)$ is at most this mean. For $av + bw$, add the two inequalities.

*Part 2.* If $\Delta v \ge 0$, then $M_v(x, r)$ does not decrease in $r$, by @lem:plp-mean-derivative. Its limit for $r \to 0$ is $v(x)$, so $v(x) \le M_v(x, r)$. If $\Delta v(x) < 0$ at some $x$, then $\Delta v < 0$ on a ball around $x$. So the mean decreases strictly for small $r$, and $M_v(x, r) < v(x)$. Then $v$ is not subharmonic.

*Part 3.* Let $M$ be the maximum, and let $W = \{ v = M \}$, which is closed in $U$. For $x \in W$ and $0 < r \le r_x$ the mean of $M - v \ge 0$ over $\partial B(x, r)$ is at most $M - v(x) = 0$. Since $M - v$ is continuous, $v = M$ on each of these spheres, and so on $\bar B(x, r_x)$. Hence $W$ is open, and $W = U$.

*Part 4.* The function $v - h$ is subharmonic, by part 1, because $-h$ is harmonic. The proof of part 2 of @thm:plp-strong-maximum uses only the statement of part 3. So the maximum of $v - h$ over $\bar U$ is attained on $\partial U$, where it is at most $0$.
:::

Part 4 gives the name: a subharmonic function lies below the harmonic function with the same boundary values.

::: example ex:plp-subharmonic (Subharmonic functions)
- $|x|^2$ is subharmonic, since its Laplacian is $2n$.
- If $u$ is harmonic, then $|u| = \max(u, -u)$ is subharmonic. So is $u^2$, since $\Delta (u^2) = 2|\nabla u|^2 + 2u \Delta u = 2|\nabla u|^2$.
- The function $\max(-1, -1/|x|)$ on $\mathbb{R}^3 \setminus \{0\}$ is subharmonic. It is $-1$ for $|x| \le 1$, so with the value $-1$ at $0$ it is subharmonic on $\mathbb{R}^3$. By @eq:plp-newton it is minus the potential of a shell of radius $1$.
- The smaller of two harmonic functions need not be subharmonic. For $-|x_1| = \min(x_1, -x_1)$ the mean over a sphere around $0$ is negative, and the value at $0$ is $0$.
:::

## The lift on a ball

Let $v$ be subharmonic, and replace $v$ inside a ball by the harmonic function with the same values on the sphere. The new function is larger or equal, it is still subharmonic, and it is harmonic in the ball.

::: proposition prop:plp-lift (Harmonic lift) {lean="none: needs the Poisson integral for a ball in R^n, which Mathlib does not have"}
Let $v$ be subharmonic on $U$ and let $B$ be an open ball with $\bar B \subset U$. Suppose that there is a function $h$, continuous on $\bar B$ and harmonic on $B$, with $h = v$ on $\partial B$. Let
$$ V = h \ \text{ on } B , \qquad V = v \ \text{ on } U \setminus B . $$ {#eq:plp-lift}

1. The function $V$ is continuous and subharmonic on $U$, it is harmonic on $B$, and $v \le V$.
2. If $w$ is subharmonic on $U$ with $v \le w$, and $w$ has the lift $W$ on $B$, then $V \le W$.
3. For the center $x$ and the radius $r$ of $B$, $v(x) \le M_v(x, r)$.
:::

::: proof
*Part 1.* The two definitions agree on $\partial B$, so $V$ is continuous. By part 4 of @prop:plp-subharmonic-rules on $B$, $v \le h$ on $B$. So $v \le V$ on $U$. If $x \in B$, then $V$ is harmonic near $x$, and @eq:plp-subharmonic holds for $V$ with a small radius. If $x \in U \setminus B$, then for $r \le r_x$
$$ V(x) = v(x) \le M_v(x, r) \le M_V(x, r) . $$

*Part 2.* On $U \setminus B$ we have $V = v \le w = W$. On $\partial B$ this gives $V \le W$. Both are harmonic on $B$, and part 4 of @prop:plp-subharmonic-rules gives $V \le W$ on $B$.

*Part 3.* We have $v(x) \le h(x)$. By the last claim of @thm:plp-mean-value, $h(x) = M_h(x, r) = M_v(x, r)$.
:::

The function $V$ is the **harmonic lift** of $v$ on $B$. The hypothesis asks for a solution of the Dirichlet problem in a ball for continuous data. In the plane N5 proves that it exists (@thm:harm-dirichlet-disc). In $\mathbb{R}^n$ Chapter 4 proves it with the Poisson formula for the ball. That proof uses the mean value property and the maximum principle of this chapter. It uses nothing from this section, so there is no circle.

Once this is known, part 3 holds for each closed ball in $U$. So the small radii of @def:plp-subharmonic can be replaced by all radii with $\bar B(x, r) \subset U$. The definition uses small ones, because for them the proof of part 1 is short.

::: example ex:plp-lift (A lift in the plane)
Let $v(x) = |x_1|$ on $\mathbb{R}^2$ and let $B$ be the unit disc. The boundary values are $|\cos \theta|$, with the Fourier series $\frac{2}{\pi} + \frac{4}{\pi} \sum_{k \ge 1} \frac{(-1)^{k+1}}{4k^2 - 1} \cos 2k\theta$. So the lift in $B$ is
$$ h(r \cos\theta, r \sin\theta) = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k=1}^\infty \frac{(-1)^{k+1}}{4k^2 - 1} \, r^{2k} \cos 2k\theta . $$ {#eq:plp-lift-example}
The series converges uniformly on $\bar B$, and each term is harmonic. At the center the value rises from $0$ to $\frac{2}{\pi} = 0.637$, the mean of $|\cos \theta|$. @fig:plp-lift shows $v$ and $V$ on a line.
:::

::: figure fig:plp-lift {fig=n9-plp-lift width=0.8}
The subharmonic function $v = |x_1|$ (dashed) and its harmonic lift $V$ on the unit disc (solid), on the line $x_2 = 0$. Outside the disc they agree. The lift removes the kink at $0$ and makes new, smaller ones at $x_1 = \pm 1$.
:::

## What the lift is for

Let $g$ be continuous on the boundary of a bounded set $U$. Consider all functions $v$ that are continuous on $\bar U$ and subharmonic on $U$, with $v \le g$ on $\partial U$. By the comparison, each of them lies below the solution of the Dirichlet problem, if there is one. Perron's idea was to take at each point the supremum of all these $v$ [@perron1923]. The maximum of two and the lift stay in the family, and Harnack's principle shows that the supremum is harmonic. Chapter 4 carries this out.

::: check chk:plp-subharmonic
1. For which real $a$ is $x_1^2 + a x_2^2$ subharmonic on $\mathbb{R}^2$?
2. Let $v$ be subharmonic on a connected set and let $v = 0$ on a small ball. Must $v$ be $0$ everywhere?
3. Find the harmonic lift of $|x|^2$ on the unit ball.
:::
