---
title: The Schwarzian derivative
---

The bifurcation diagram shows at most one attracting cycle for each $\mu$, and it finds that cycle by following the orbit of $\frac12$. Neither fact holds for every smooth map of an interval. Both hold for the logistic map, because a certain combination of its derivatives is negative. Singer found the combination in 1978 [@singer1978].

## The Schwarzian derivative

::: definition def:logi-schwarzian (Schwarzian derivative)
Let $f$ be a $C^3$ function on an interval. At a point $x$ with $f'(x) \ne 0$, the **Schwarzian derivative** of $f$ is
$$ S f(x) = \frac{f'''(x)}{f'(x)} - \frac32 \left( \frac{f''(x)}{f'(x)} \right)^2 . $$ {#eq:logi-schwarzian}
:::

For the logistic map, $f_\mu'(x) = \mu (1 - 2x)$, $f_\mu'' = -2\mu$ and $f_\mu''' = 0$, so
$$ S f_\mu(x) = -\frac32 \cdot \frac{4}{(1 - 2x)^2} = -\frac{6}{(1 - 2x)^2} < 0 $$
for $x \ne \frac12$, for every $\mu$. Every polynomial of degree at least $2$ whose derivative has only real roots has $S f < 0$ (@exr:logi-schwarzian-examples). A Möbius map $(ax + b)/(cx + d)$ has $S f = 0$, and $S f$ measures how far $f$ is from such a map.

With $N = f''/f' = (\log |f'|)'$ the definition reads
$$ S f = N' - \tfrac12 N^2 , $$ {#eq:logi-schwarzian-n}
since $N' = f'''/f' - (f''/f')^2$. This form makes the next computation short.

::: proposition prop:logi-schwarzian-composition (The Schwarzian of a composition)
Let $f$ and $g$ be $C^3$, and let $f'(x) \ne 0$ and $g'(f(x)) \ne 0$. Then
$$ S(g \circ f)(x) = S g(f(x)) \, f'(x)^2 + S f(x) . $$ {#eq:logi-composition}
In particular, if $S f < 0$ and $S g < 0$ wherever they are defined, then $S(g \circ f) < 0$, and $S(f^n) < 0$ for all $n \ge 1$ at the points where $(f^n)' \ne 0$.
:::

::: proof
Let $h = g \circ f$. By the chain rule (@thm:chain-rule), $\log |h'| = \log |g' \circ f| + \log |f'|$, and differentiating gives
$$ N_h = (N_g \circ f) \, f' + N_f . $$
Differentiate again, using $(N_g \circ f)' = (N_g' \circ f) f'$ and $f'' = N_f f'$:
$$ N_h' = (N_g' \circ f) \, f'^2 + (N_g \circ f) \, N_f f' + N_f' . $$
Also $\frac12 N_h^2 = \frac12 (N_g \circ f)^2 f'^2 + (N_g \circ f) N_f f' + \frac12 N_f^2$. Subtracting, the middle terms cancel, and @eq:logi-schwarzian-n gives @eq:logi-composition. If $S g < 0$ and $S f < 0$, both terms on the right are negative. The claim for $f^n$ follows by induction, since $(f^n)'(x) \ne 0$ means that $f'$ does not vanish at $x, f(x), \ldots, f^{n-1}(x)$.
:::

@fig:logi-schwarzian shows $S f_\mu$ and $S(f_\mu^2)$. The second has three troughs, at the three critical points of $f_\mu^2$: the point $\frac12$, and the two points that $f_\mu$ maps to $\frac12$.

::: figure fig:logi-schwarzian {fig=n10-logi-schwarzian panels=2 width=1.0}
The Schwarzian derivative on a logarithmic scale, from $-1$ down to $-10^4$. (a) $S f_\mu(x) = -6/(1 - 2x)^2$, the same for every $\mu$: it equals $-6$ at the ends and tends to $-\infty$ at $\frac12$. (b) $S(f_\mu^2)$ for $\mu = 3.2$, computed by @eq:logi-composition. It is negative wherever it is defined, and it tends to $-\infty$ at the three critical points of $f_\mu^2$.
:::

## The minimum principle

A negative Schwarzian controls the shape of $|f'|$.

::: lemma lem:logi-minimum (Minimum principle)
Let $f$ be $C^3$ on an interval $J$ with $f' \ne 0$ and $S f < 0$ on $J$. Then $|f'|$ has no local minimum in the interior of $J$. In particular, on a closed interval $[u, v] \subseteq J$ the function $|f'|$ takes its least value only at $u$ or $v$.
:::

::: proof
Suppose $f' > 0$ on $J$; otherwise replace $f$ by $-f$, which has the same Schwarzian. Let $x$ be an interior point where $f'$ has a local minimum. Then $f''(x) = 0$, and $S f(x) = f'''(x)/f'(x) < 0$ gives $f'''(x) < 0$. So $f'$ has a strict local maximum at $x$ by the second derivative test, which contradicts the local minimum.
:::

## Singer's theorem

Let $\{ q_0, \ldots, q_{m-1} \}$ be an attracting cycle of a continuous map $f$ of $[0, 1]$, so that each $q_j$ is an attracting fixed point of $f^m$ (@def:orb-attracting-point). The *basin* of $q_j$ is the set of points $x$ with $f^{mn}(x) \to q_j$ as $n \to \infty$. It is open, since it is the union of the preimages under $f^{mn}$ of a neighbourhood $U$ of $q_j$ as in @def:orb-attracting-point. The *immediate basin* of the cycle is the union of the components of these basins that contain the points $q_j$.

::: theorem thm:logi-singer (Singer's theorem)
Let $f \colon [0, 1] \to [0, 1]$ be $C^3$ with finitely many critical points and $S f < 0$ at all other points. Then the immediate basin of every attracting cycle of $f$ contains a critical point of $f$, or the point $0$, or the point $1$.
:::

::: proof
Let $\{ q_0, \ldots, q_{m-1} \}$ be an attracting cycle, with $q_{j+1} = f(q_j)$, and let $W_j$ be the component of the basin of $q_j$ that contains $q_j$. Suppose that no $W_j$ contains a critical point of $f$, nor $0$ nor $1$. The map $f$ sends the basin of $q_j$ into the basin of $q_{j+1}$, and $f(W_j)$ is connected and contains $q_{j+1}$, so $f(W_j) \subseteq W_{j+1}$, with $W_m = W_0$. Let $g = f^m$ and $W = W_0 = (a, b)$, an open interval since it avoids $0$ and $1$. Then $g(W) \subseteq W$, and $g' \ne 0$ on $W$ by the chain rule, since $W, f(W), \ldots, f^{m-1}(W)$ contain no critical point. So $g$ is strictly monotone on $W$, and $S g < 0$ there by @prop:logi-schwarzian-composition.

The endpoint $a$ is not in the basin of $q_0$, and $g(a) \in [a, b]$ by continuity. If $g(a)$ were in $W$, then by continuity a neighbourhood of $a$ would be mapped into $W$ and would lie in the basin, and the component $W$ would be larger. So $g(a) \in \{ a, b \}$, and likewise $g(b) \in \{ a, b \}$. Since $g$ is strictly monotone on $[a, b]$, it maps $\{ a, b \}$ onto itself. Let $h = g^2$. It increases on $[a, b]$, fixes $a$, $q_0$ and $b$, and $S h < 0$ on $W$. On $(a, q_0)$ we have $h(x) > x$: otherwise, by @lem:logi-monotone, the orbit of $x$ under $h$ would decrease to a fixed point in $[a, x]$, while it tends to $q_0$. In the same way $h(x) < x$ on $(q_0, b)$. By the mean value theorem there are $u \in (a, q_0)$ with $h'(u) = 1$ and $v \in (q_0, b)$ with $h'(v) = 1$.

Since $q_0$ attracts under $h$, $h'(q_0) \le 1$, by @prop:orb-repelling. If $h'(q_0) < 1$, then $h'$ takes its least value on $[u, v]$ at an interior point. If $h'(q_0) = 1$, then either the least value is less than $1$ and is taken at an interior point, or it is $1$ and is taken at $q_0$. Both contradict @lem:logi-minimum.
:::

For the logistic map the theorem has two consequences, which justify @alg:logi-diagram.

::: corollary cor:logi-one-cycle (One attracting cycle)
Let $1 < \mu \le 4$. Then $f_\mu$ has at most one attracting cycle, and if it has one, its immediate basin contains $\frac12$, so the orbit of $\frac12$ tends to the cycle.
:::

::: proof
The fixed point $0$ repels, since $f_\mu'(0) = \mu > 1$. The immediate basin of an attracting cycle cannot contain $0$, since $0$ would then be attracted to the cycle, and $0$ is a repelling fixed point. It cannot contain $1$ either, since $f_\mu(1) = 0$ would then lie in the immediate basin. So by @thm:logi-singer it contains the only critical point $\frac12$. The immediate basins of two different attracting cycles are disjoint, so there is at most one attracting cycle.
:::

At $\mu = 4$ the orbit of $\frac12$ is $\frac12, 1, 0, 0, \ldots$, which ends at the repelling fixed point. So $f_4$ has no attracting cycle at all. The hypothesis $S f < 0$ matters. An increasing function can cross the diagonal three times, with slopes less than $1$, greater than $1$ and less than $1$. Take a map of $[0, 1]$ with $f(0) = f(1) = 0$, $f'(0) > 1$, one critical point and such an increasing branch. Its lower attracting fixed point lies between two repelling ones, so its immediate basin contains neither the critical point nor an end of $[0, 1]$. By @thm:logi-singer its Schwarzian is positive somewhere. @exr:logi-convex shows that $S f < 0$ means that $1/\sqrt{|f'|}$ is convex.

::: check chk:logi-schwarzian
1. Compute $S f$ for $f(x) = e^x$ and for $f(x) = x^3$, $x > 0$.
2. Let $f$ have $S f < 0$. What is the sign of $S(f^3)$ at a point $x$ where $(f^3)'(x) \ne 0$?
3. At $\mu = 3.2$, which point of $[0, 1]$ lies in the immediate basin of the $2$-cycle by @cor:logi-one-cycle?
:::
