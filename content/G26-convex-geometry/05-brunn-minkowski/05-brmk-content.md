---
title: Boundary content
---

## The first variation

Let $K$ and $L$ be convex bodies. The body $K + sL$ grows with $s \ge 0$, and the speed of its volume at $s = 0$ is a measure of the boundary of $K$ against $L$. For $L = B$ it is the area of the boundary, as Chapter 8 shows, and @fig:brmk-shell shows the shell $(K + sB) \setminus K$ in the plane.

::: figure fig:brmk-shell {fig=g26-brmk-shell width=0.85}
(a) A pentagon $K$ of area $1$ and the shell $(K + sB) \setminus K$ for $s = 0.12$. Its area is $p s + \pi s^2$, where $p$ is the perimeter. (b) The disc $D$ of area $1$ with its shell of the same width. The disc has the smaller perimeter, $2\sqrt{\pi} \approx 3.545$.
:::

::: theorem thm:brmk-first (The first variation of the volume) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $K$ and $L$ be convex bodies in $\mathbb{R}^n$, and let $K$ have interior points.

1. The limit $D(K, L) = \lim_{s \downarrow 0} (\operatorname{vol}(K + sL) - \operatorname{vol}(K))/s$ exists and is finite, and
$$ D(K, L) \ge n \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n} . $$ {#eq:brmk-first}

2. If $L$ also has interior points, equality holds in @eq:brmk-first if and only if $L = \lambda K + x$ with $\lambda > 0$.
:::

::: proof
Put $g(s) = \operatorname{vol}(K + sL)^{1/n}$ for $s \ge 0$. For $s, s' \ge 0$ and $0 \le t \le 1$, @exr:cbod-dilates for $K$ and for $L$ gives
$$ (1 - t)(K + sL) + t(K + s'L) = K + ((1 - t)s + ts') L . $$
So form 2 of @cor:brmk-measurable says that $g$ is concave on $[0, \infty)$. By @lem:mvt-three-chords, applied to $-g$, the quotient $q(s) = (g(s) - g(0))/s$ decreases on $(0, \infty)$, so $D_g = \lim_{s \downarrow 0} q(s)$ exists in $(-\infty, \infty]$.

The quotient is bounded. A translation of $K$ moves each $K + sL$ by the same vector, so we may let $\rho B \subseteq K$ with $\rho > 0$. Choose $R$ with $L \subseteq R B$. Then $L \subseteq (R/\rho) K$, and $K + sL \subseteq (1 + sR/\rho) K$ by @exr:cbod-dilates. So $g(s) \le (1 + sR/\rho) g(0)$ and $q(s) \le R g(0)/\rho$. Form 1 and @prop:omeas-dilation give $g(s) \ge g(0) + s \operatorname{vol}(L)^{1/n}$. Hence $g(s) \to g(0)$ and
$$ \operatorname{vol}(L)^{1/n} \le D_g \le R g(0)/\rho . $$
Now $g(s)^n - g(0)^n = (g(s) - g(0)) \sum_{i=0}^{n-1} g(s)^{n-1-i} g(0)^i$. Divide by $s$ and let $s \downarrow 0$. So $D(K, L)$ exists and equals $n g(0)^{n-1} D_g \ge n \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n}$.

For part 2, equality in @eq:brmk-first means $D_g = \operatorname{vol}(L)^{1/n}$. Since $q$ decreases, $g(1) - g(0) = q(1) \le D_g$. Form 1 gives the opposite inequality, so $\operatorname{vol}(K + L)^{1/n} = \operatorname{vol}(K)^{1/n} + \operatorname{vol}(L)^{1/n}$. Divided by $2$, this is equality in form 2 for $K$, $L$ and $t = \frac12$, and @thm:brmk-equality gives $L = \lambda K + x$. Conversely, for $L = \lambda K + x$ the body $K + sL$ is a translate of $(1 + s\lambda) K$. Then $D(K, L) = n \lambda \operatorname{vol}(K)$, and this is the right side of @eq:brmk-first.
:::

In Chapter 6 the number $D(K, L)/n$ is the mixed volume $V(K, \dots, K, L)$, and @eq:brmk-first becomes Minkowski's first inequality for mixed volumes.

## Minkowski content

Let $\kappa_n = \operatorname{vol}(B)$ be the volume of the unit ball (@thm:volume-ball). For $K = B$ and $L = B$ we have $\operatorname{vol}(B + sB) = (1 + s)^n \kappa_n$, so $D(B, B) = n \kappa_n$. The quotient in @thm:brmk-first makes sense for each compact set.

::: definition def:brmk-content (Minkowski content) {lean="none: Mathlib has no Minkowski content"}
Let $A \subseteq \mathbb{R}^n$ be compact. The (outer) **Minkowski content** of $A$ is
$$ \mathcal{M}(A) = \liminf_{s \downarrow 0} \frac{\operatorname{vol}(A + sB) - \operatorname{vol}(A)}{s} \in [0, \infty] . $$
:::

For a convex body with interior points the lower limit is the limit $D(K, B)$ of @thm:brmk-first. For the square $Q = [0, 1]^2$, @eq:cbod-square-disc gives $\operatorname{vol}(Q + sB) - 1 = 4s + \pi s^2$, so $\mathcal{M}(Q) = 4$, the perimeter. For a circle $S$ of radius $1$ in the plane, $S + sB$ is the ring between the radii $1 - s$ and $1 + s$ for $s < 1$. Its area is $4\pi s$, so $\mathcal{M}(S) = 4\pi$, twice the length. A set with an empty interior is counted from both sides.

::: proposition prop:brmk-content (A lower bound for the content) {lean="none: Mathlib has no Minkowski content"}
Each nonempty compact set $A \subseteq \mathbb{R}^n$ satisfies
$$ \mathcal{M}(A) \ge n \kappa_n^{1/n} \operatorname{vol}(A)^{(n-1)/n} , $$
with equality for the balls $A = x + rB$, $r \ge 0$. For $n = 1$ the power $\operatorname{vol}(A)^0$ is $1$, also when $\operatorname{vol}(A) = 0$.
:::

::: proof
Let $V = \operatorname{vol}(A)$. The set $A + sB$ is compact, and $\operatorname{vol}(sB) = s^n \kappa_n$. So @thm:brmk-compact gives $\operatorname{vol}(A + sB)^{1/n} \ge V^{1/n} + s \kappa_n^{1/n}$. Expand the $n$-th power with the binomial theorem and keep two terms:
$$ \operatorname{vol}(A + sB) - V \ge \big( V^{1/n} + s \kappa_n^{1/n} \big)^n - V \ge n V^{(n-1)/n} \kappa_n^{1/n} s . $$
Divide by $s$ and take the lower limit. For $A = x + rB$ we have $\operatorname{vol}(A + sB) = (r + s)^n \kappa_n$, so $\mathcal{M}(A) = n r^{n-1} \kappa_n = n \kappa_n^{1/n} (r^n \kappa_n)^{(n-1)/n}$, with $0^0 = 1$ for $n = 1$ and $r = 0$.
:::

So among the compact sets of a given volume the ball has the least Minkowski content. In the plane the bound is $2\sqrt{\pi \operatorname{vol}(A)}$. For the square it reads $4 \ge 2\sqrt{\pi} \approx 3.545$. Chapter 8 defines the surface area of a convex body and proves the isoperimetric inequality with its case of equality. The bound above is its form for compact sets.

::: check chk:brmk-content

1. Compute $D(K, L)$ for $K = [0, 1]^2$ and $L = [0, 1] \times \{0\}$, and compare it with @eq:brmk-first.
2. Find $\mathcal{M}(A)$ for a single point $A = \{0\}$ in $\mathbb{R}^n$, $n \ge 2$, and for $n = 1$.
3. Why is the lower bound of @prop:brmk-content of no use for a segment in the plane?
:::
