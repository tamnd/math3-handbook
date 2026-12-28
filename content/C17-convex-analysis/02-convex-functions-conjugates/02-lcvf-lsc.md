---
title: Lower semicontinuous convex functions
---

On $\mathbb{R}$ let $f(x) = 0$ for $\lvert x \rvert < 1$, $f(\pm 1) = 1$, and $f(x) = +\infty$ for $\lvert x \rvert > 1$. This function is convex. Is it the supremum of the lines below it? A line $a$ with $a \le f$ has $a \le 0$ on $(-1, 1)$, so $a(\pm 1) \le 0$ by continuity. The supremum of these lines is $0$ at $\pm 1$, not $1$. No line can follow the jump at the ends, and such jumps are the only obstacle.

In this chapter $X$ is a real locally convex space (@def:lcvx-locally-convex) with the dual $X^*$, the space of continuous linear functionals, and $\langle x, y \rangle = y(x)$. The values of our functions lie in $\overline{\mathbb{R}} = [-\infty, +\infty]$.

## Proper and lower semicontinuous functions

For $f \colon X \to \overline{\mathbb{R}}$ the domain is $\operatorname{dom} f = \{ x : f(x) < +\infty \}$, and the [[epigraph|epigraph]] is $\operatorname{epi} f = \{ (x, s) \in X \times \mathbb{R} : f(x) \le s \}$. The function $f$ is convex when $\operatorname{epi} f$ is convex. For $f > -\infty$ this is the inequality $f((1 - t) x + t z) \le (1 - t) f(x) + t f(z)$ of C4 for $0 < t < 1$, with $t \cdot (+\infty) = +\infty$. Also $f(x) = \inf \{ s : (x, s) \in \operatorname{epi} f \}$.

::: definition def:lcvf-gamma-zero (Proper and lower semicontinuous functions) {lean="none: Mathlib has lower semicontinuous functions, but no name for this class"}
Let $f \colon X \to \overline{\mathbb{R}}$.

1. $f$ is **lower semicontinuous** at $x$ if for every real $r < f(x)$ there is a neighbourhood $U$ of $x$ with $f > r$ on $U$. It is lower semicontinuous if it is so at every point.
2. $f$ is proper if $f(x) > -\infty$ for all $x$ and $\operatorname{dom} f \ne \emptyset$. A **proper convex function** is a convex function that is proper.
3. $\Gamma_0(X)$ is the set of the proper, convex and lower semicontinuous functions on $X$.
:::

The indicator $\iota_C$ of a set $C$, equal to $0$ on $C$ and to $+\infty$ off $C$, is lower semicontinuous exactly when $C$ is closed. So $\iota_C \in \Gamma_0(X)$ exactly when $C$ is nonempty, closed and convex. A supremum of lower semicontinuous functions is lower semicontinuous, since $\{ \sup_i f_i \le r \} = \bigcap_i \{ f_i \le r \}$. So the opening function is in $\Gamma_0(\ell^2)$.

::: proposition prop:lcvf-closure (Lower semicontinuity and the closure) {lean="none: the statement is left to a later pass"}
Let $f \colon X \to \overline{\mathbb{R}}$.

1. These are equivalent: $f$ is lower semicontinuous; each sublevel set $\{ f \le r \}$ with $r \in \mathbb{R}$ is closed; $\operatorname{epi} f$ is closed in $X \times \mathbb{R}$.
2. The closure of $\operatorname{epi} f$ is the epigraph of the function
$$ \operatorname{cl} f(x) = \sup_{U} \inf_{z \in U} f(z) , $$ {#eq:lcvf-closure}
where $U$ runs over the neighbourhoods of $x$. The function $\operatorname{cl} f$ is lower semicontinuous, $\operatorname{cl} f \le f$, and every lower semicontinuous $g \le f$ has $g \le \operatorname{cl} f$. If $f$ is convex, so is $\operatorname{cl} f$.
:::

::: proof
(1) Lower semicontinuity says exactly that each set $\{ f > r \}$ is open, that is, each $\{ f \le r \}$ is closed. If the sublevel sets are closed and $(x, s) \notin \operatorname{epi} f$, choose $r$ with $s < r < f(x)$. Then $\{ f > r \} \times (-\infty, r)$ is a neighbourhood of $(x, s)$ that misses $\operatorname{epi} f$. If $\operatorname{epi} f$ is closed, then $\{ f \le r \}$ is its preimage under the continuous map $x \mapsto (x, r)$.

(2) Let $h$ be the right side of @eq:lcvf-closure. A point $(x, s)$ lies in the closure of $\operatorname{epi} f$ when each set $U \times (s - \varepsilon, s + \varepsilon)$ meets $\operatorname{epi} f$. This holds exactly when $\inf_U f < s + \varepsilon$ for all $U$ and $\varepsilon > 0$, that is, when $h(x) \le s$. Thus the closure of $\operatorname{epi} f$ is $\operatorname{epi} h$, and $h$ is lower semicontinuous by part 1. Each $U$ contains $x$, so $h \le f$. A lower semicontinuous $g \le f$ has a closed epigraph that contains $\operatorname{epi} f$, and so $\operatorname{epi} h$. The closure of a convex set in the topological vector space $X \times \mathbb{R}$ is convex, so $h$ is convex when $f$ is.
:::

For the function of the opening question, $\operatorname{cl} f = \iota_{[-1, 1]}$: near $\pm 1$ the function takes the value $0$, so the infimum over each neighbourhood is $0$.

## Weak and strong lower semicontinuity

The weak topology $\sigma(X, X^*)$ has fewer closed sets, so weak lower semicontinuity implies lower semicontinuity. For convex functions the converse holds.

::: proposition prop:lcvf-weak-lsc (Weak and strong lower semicontinuity agree) {lean="none: the statement is left to a later pass"}
Let $f \colon X \to \overline{\mathbb{R}}$ be convex. Then $f$ is lower semicontinuous for the topology of $X$ if and only if it is lower semicontinuous for $\sigma(X, X^*)$. In that case $f(x) \le \liminf_k f(x_k)$ whenever $x_k \to x$ weakly.
:::

::: proof
The sublevel sets of $f$ are convex. The topology of $X$ and $\sigma(X, X^*)$ are locally convex with the same dual $X^*$ (@thm:csep-dual-pair). So they have the same closed convex sets (@cor:csep-mazur), and part 1 of @prop:lcvf-closure gives the equivalence. If $x_k \to x$ weakly and $r < f(x)$, then $\{ f > r \}$ is a weakly open set that contains $x$. So $x_k$ lies in it for all large $k$, and $\liminf_k f(x_k) \ge r$.
:::

For a normed space this is Mazur's theorem (@thm:wtop-mazur) for the sublevel sets. Convexity is needed. On $\ell^2$ the function $g(x) = -\lVert x \rVert$ is continuous, and $e_n \to 0$ weakly. But $g(e_n) = -1$ for all $n$, while $g(0) = 0$. So $g$ is not weakly lower semicontinuous.

## Affine minorants

A continuous affine function on $X$ is a function $a(x) = \langle x, y \rangle - c$ with $y \in X^*$ and $c \in \mathbb{R}$. It is a minorant of $f$ when $a \le f$ everywhere.

::: theorem thm:lcvf-affine (Supremum of affine minorants) {lean="none: the statement is left to a later pass"}
Each $f \in \Gamma_0(X)$ is the pointwise supremum of its continuous affine minorants. In particular each $f \in \Gamma_0(X)$ has a continuous affine minorant.
:::

The plan: separate a point below the graph from the epigraph. A hyperplane that is not vertical is the graph of a minorant, and a vertical one tilts a known minorant.

::: proof
Each continuous linear functional on the locally convex space $X \times \mathbb{R}$ is $\ell(x, s) = \ell(x, 0) + s \, \ell(0, 1) = \langle x, y \rangle + \alpha s$ with $y \in X^*$ and $\alpha \in \mathbb{R}$.

Let $x_0 \in X$ and let $r < f(x_0)$ be real. We find a continuous affine $a \le f$ with $a(x_0) > r$. The set $\operatorname{epi} f$ is nonempty, convex and closed, and the compact set $\{ (x_0, r) \}$ is disjoint from it. By the strict separation of @thm:csep-separation there are $(y, \alpha) \in X^* \times \mathbb{R}$ and $\gamma \in \mathbb{R}$ with
$$ \langle x_0, y \rangle + \alpha r < \gamma < \langle x, y \rangle + \alpha s \qquad \text{for all } (x, s) \in \operatorname{epi} f . $$ {#eq:lcvf-affine-sep}
With $(x, s) \in \operatorname{epi} f$ also $(x, s + t) \in \operatorname{epi} f$ for every $t > 0$, so the right side stays above $\gamma$ only if $\alpha \ge 0$.

Case $\alpha > 0$. Put $a(x) = (\gamma - \langle x, y \rangle)/\alpha$. For $x \in \operatorname{dom} f$ the value $f(x)$ is finite, since $f$ is proper, and @eq:lcvf-affine-sep with $s = f(x)$ gives $f(x) > a(x)$. Off $\operatorname{dom} f$ we have $f = +\infty$. So $a \le f$, and the left inequality of @eq:lcvf-affine-sep gives $a(x_0) > r$.

Case $\alpha = 0$, the vertical hyperplane. Now @eq:lcvf-affine-sep says $\langle x_0, y \rangle < \gamma < \langle x, y \rangle$ for all $x \in \operatorname{dom} f$. So $x_0 \notin \operatorname{dom} f$. First we find some continuous affine minorant $a_0$. Since $f$ is proper, there is $x_1 \in \operatorname{dom} f$. Run the separation for $(x_1, f(x_1) - 1)$. Its $\alpha$ cannot be $0$, since that would give $x_1 \notin \operatorname{dom} f$. So the first case gives $a_0$. Now let
$$ a_k(x) = a_0(x) + k \big( \gamma - \langle x, y \rangle \big) , \qquad k = 1, 2, \dots $$
On $\operatorname{dom} f$ the bracket is negative, so $a_k \le a_0 \le f$ there, and off $\operatorname{dom} f$ we have $f = +\infty$. At $x_0$ the bracket is positive, so $a_k(x_0) \to \infty$, and $a_k(x_0) > r$ for large $k$.

So the supremum of the minorants at $x_0$ is $f(x_0)$.
:::

::: example ex:lcvf-vertical (The vertical case)
Let $f(x) = 1/x$ for $x > 0$ and $f(x) = +\infty$ for $x \le 0$. Then $f \in \Gamma_0(\mathbb{R})$, and the vertical line $x = -\frac14$ separates all the points $(-\frac12, r)$ with $r \in \mathbb{R}$ from $\operatorname{epi} f$ at once. No line that is not vertical does this. But for each single $r$ a steep line does it. The minimum of $1/x + kx$ over $x > 0$ is $2 \sqrt{k}$, at $x = 1/\sqrt{k}$, so $a_k(x) = 2 \sqrt{k} - kx$ is a minorant. Its value at $-\frac12$ is $2\sqrt{k} + \frac{k}{2}$, which tends to $\infty$, as the theorem requires (@fig:lcvf-minorants).
:::

::: figure fig:lcvf-minorants {fig=c17-lcvf-minorants width=0.95}
(a) The function $\frac12 x^2 + \frac12$ and three of its affine minorants, the tangents at $-1$, $\frac12$ and $2$. (b) The function $1/x$ on $(0, \infty)$, with the value $+\infty$ elsewhere, and the point $(-\frac12, 0)$ outside the closure of its domain. The dashed vertical line separates the whole line $x = -\frac12$ from the epigraph. Each steep minorant separates only the points below it. The minorants $2\sqrt{k} - kx$ for $k = 1, 4, 16$ take the values $2.5$, $6$ and $16$ at $x = -\frac12$, and they grow without bound.
:::

## Functions with the value minus infinity

::: proposition prop:lcvf-improper (Improper lower semicontinuous convex functions) {lean="none: the statement is left to a later pass"}
Let $f \colon X \to \overline{\mathbb{R}}$ be convex and lower semicontinuous, and suppose that $f(x_0) = -\infty$ for some $x_0$. Then $f$ takes no finite value: $f = -\infty$ on $\operatorname{dom} f$, and $f = +\infty$ off it.
:::

::: proof
Suppose that $f(x_1)$ is finite for some $x_1$. For $0 < t \le 1$ let $z_t = (1 - t) x_1 + t x_0$. The convex set $\operatorname{epi} f$ contains $(x_1, f(x_1))$ and all the points $(x_0, s)$, so it contains $(z_t, (1 - t) f(x_1) + t s)$ for all $s \in \mathbb{R}$. So $f(z_t) = -\infty$. Now $z_t \to x_1$ as $t \to 0$. Lower semicontinuity at $x_1$ with $r = f(x_1) - 1$ gives a neighbourhood $U$ of $x_1$ with $f > r$ on $U$, and $U$ contains $z_t$ for small $t$. This contradicts $f(z_t) = -\infty$.
:::

::: example ex:lcvf-improper (Improper functions on the line)
The function equal to $-\infty$ on $[-1, 1]$ and to $+\infty$ elsewhere is convex and lower semicontinuous, and it has no finite value. The function $h$ with $h = -\infty$ on $(0, \infty)$, $h(0) = 0$ and $h = +\infty$ on $(-\infty, 0)$ is convex, and it is not lower semicontinuous at $0$. The function equal to $-\infty$ at $0$ and to $0$ elsewhere is lower semicontinuous and not convex.
:::

So a lower semicontinuous convex function is in $\Gamma_0(X)$, or $\equiv +\infty$, or $-\infty$ on a nonempty closed convex set and $+\infty$ off it.

::: check chk:lcvf-lsc
(a) Find $\operatorname{cl} f$ for $f(x) = x$ on $(0, 1)$ and $f(x) = +\infty$ elsewhere. (b) Is $g(x) = -\log x$ for $x > 0$, with $g(x) = +\infty$ for $x \le 0$, in $\Gamma_0(\mathbb{R})$? (c) Is the function equal to $-\infty$ on $(0, 1]$ and to $+\infty$ elsewhere lower semicontinuous?
:::
