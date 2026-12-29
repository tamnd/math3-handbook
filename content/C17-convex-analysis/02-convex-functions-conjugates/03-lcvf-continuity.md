---
title: Continuity comes free
---

A convex function that is finite on $\mathbb{R}^n$ is continuous. Is this true on a Banach space? Not always. A bad example is a linear functional $\ell$ that is not bounded. Such functionals exist on every normed space of infinite dimension, by a Hamel basis and the axiom of choice (@exr:bop-unbounded-functional). The function $\ell$ is convex and finite everywhere, and it is continuous at no point. This section shows that an upper bound near one point, or lower semicontinuity on a complete space, rules this out.

In this section $X$ is a real normed space, and $B(x, r)$ is the open ball with centre $x$ and radius $r$.

## A bound gives a Lipschitz constant

::: theorem thm:lcvf-lipschitz (Local Lipschitz continuity) {lean="none: Mathlib has ConvexOn.continuousOn_tfae for real valued functions on a normed space, in another form"}
Let $f \colon X \to (-\infty, +\infty]$ be convex, and suppose that $f \le M$ on a ball $B(x_0, \delta)$. Then $\operatorname{int} \operatorname{dom} f$ is not empty, and $f$ is locally Lipschitz on it. In detail, each $x \in \operatorname{int} \operatorname{dom} f$ has a radius $r > 0$ and a bound $K$ with $\lvert f \rvert \le K$ on $B(x, 2r)$, and then
$$ \lvert f(w) - f(w') \rvert \le \frac{2K}{r} \lVert w - w' \rVert \qquad \text{for all } w, w' \in B(x, r) . $$ {#eq:lcvf-lipschitz}
:::

The plan: move the upper bound from $x_0$ to any interior point by convexity, and turn it into a lower bound by symmetry. The two bounds give a Lipschitz constant on a smaller ball.

::: proof
The ball $B(x_0, \delta)$ lies in $\operatorname{dom} f$, so $\operatorname{int} \operatorname{dom} f$ is not empty.

Step 1: an upper bound near $x$. Let $x \in \operatorname{int} \operatorname{dom} f$. Choose $\rho > 0$ with $z = x + \rho (x - x_0) \in \operatorname{dom} f$, and put $\lambda = \rho/(1 + \rho)$. Then $x = (1 - \lambda) z + \lambda x_0$. Each point of $B(x, \lambda \delta)$ has the form $(1 - \lambda) z + \lambda u$ with $u \in B(x_0, \delta)$. By convexity $f \le (1 - \lambda) f(z) + \lambda M$ there. So $f \le M'$ on a ball $B(x, 2r)$ for some $r > 0$ and $M' < \infty$.

Step 2: a lower bound. For $w \in B(x, 2r)$ the point $2x - w$ lies in $B(x, 2r)$ too, and $x$ is the midpoint of $w$ and $2x - w$. So $f(x) \le \frac12 f(w) + \frac12 f(2x - w) \le \frac12 f(w) + \frac12 M'$. Here $f(x)$ is finite, and $f(w) \ge 2 f(x) - M'$. With $K = \max(M', \lvert 2 f(x) - M' \rvert)$ we get $\lvert f \rvert \le K$ on $B(x, 2r)$.

Step 3: the Lipschitz bound. Let $w \ne w'$ in $B(x, r)$, and put $d = \lVert w' - w \rVert$ and $w'' = w' + r (w' - w)/d$. Then $\lVert w'' - x \rVert < 2r$, and $w' = (1 - t) w + t w''$ with $t = d/(d + r)$. By convexity
$$ f(w') - f(w) \le t \big( f(w'') - f(w) \big) \le \frac{d}{d + r} \, 2K \le \frac{2K}{r} \, d . $$
Exchanging $w$ and $w'$ gives @eq:lcvf-lipschitz.
:::

Let a convex $f$ take the value $-\infty$ at $z$. Each $x \in \operatorname{int} \operatorname{dom} f$ lies on an open segment from $z$ to a point of $\operatorname{dom} f$, so $f(x) = -\infty$ as in the proof of @prop:lcvf-improper. So the theorem covers every convex function that is bounded above near a point and is not $-\infty$ on the interior of its domain.

::: example ex:lcvf-lipschitz (A bound and a constant)
Let $f(x) = 1/x$ for $x > 0$ and $f = +\infty$ elsewhere, and take $x = 1$. On $B(1, \frac12) = (\frac12, \frac32)$ we have $\frac23 < f < 2$, so $r = \frac14$ and $K = 2$ work. The theorem gives the Lipschitz constant $2K/r = 16$ on $(\frac34, \frac54)$. The true constant there is $\sup 1/x^2 = \frac{16}{9}$. The bound is crude, but it uses no derivative.
:::

As for linear functionals, a bound above on one ball gives continuity. Let $f \colon X \to (-\infty, +\infty]$ be convex. Then these are equivalent: $f$ is bounded above on a nonempty open set; $f$ is continuous at a point of its domain; $f$ is continuous on $\operatorname{int} \operatorname{dom} f \ne \emptyset$. The first statement gives the third by @thm:lcvf-lipschitz, the third gives the second at once, and a function that is continuous at $x$ with $f(x) < +\infty$ is at most $f(x) + 1$ near $x$.

## Completeness and lower semicontinuity

The core of a convex set $C$ consists of the points $x$ such that for every $v \in X$ there is $\varepsilon > 0$ with $x + tv \in C$ for $0 \le t \le \varepsilon$ (@def:csep-core). By @thm:csep-core the core and the interior agree for closed convex sets in a Banach space. A domain need not be closed, so we need a version for functions.

::: theorem thm:lcvf-core (Continuity on a Banach space) {lean="none: the statement uses the core of a set, which this library has not stated yet"}
Let $X$ be a Banach space and $f \in \Gamma_0(X)$. Then $\operatorname{core} \operatorname{dom} f = \operatorname{int} \operatorname{dom} f$, and $f$ is continuous on this set.
:::

The plan: cover $X$ by countably many closed sets on which $f$ is bounded, use Baire to find a ball on which $f$ is bounded, and then apply @thm:lcvf-lipschitz.

::: proof
The interior is always in the core. Let $x_0 \in \operatorname{core} \operatorname{dom} f$. For $n = 1, 2, \dots$ let
$$ E_n = \{ v \in X : f(x_0 + v/n) \le n \} . $$
Each $E_n$ is closed. This is where we use lower semicontinuity: $E_n$ is the preimage of the closed set $\{ f \le n \}$ under the continuous map $v \mapsto x_0 + v/n$.

The sets $E_n$ cover $X$. Let $v \in X$. Since $x_0$ is in the core, there is $\varepsilon > 0$ with $x_0 + tv \in \operatorname{dom} f$ for $0 \le t \le \varepsilon$. On this segment $f$ is convex and finite, so $f(x_0 + tv) \le m = \max(f(x_0), f(x_0 + \varepsilon v))$. For $n \ge \max(1/\varepsilon, m)$ we get $f(x_0 + v/n) \le m \le n$, so $v \in E_n$.

This is where we use completeness. By the Baire category theorem (@cor:baire-category, part 3), some $E_n$ contains a ball $B(v_0, \eta)$. Then $f \le n$ on the ball $B(z, \eta/n)$ with centre $z = x_0 + v_0/n$. So $f$ is bounded above on a ball, and @thm:lcvf-lipschitz shows that $f$ is continuous on $\operatorname{int} \operatorname{dom} f$.

It remains to see that $x_0$ is an interior point. Since $x_0$ is in the core, $w = x_0 - s (z - x_0) \in \operatorname{dom} f$ for some $s > 0$. Then $x_0 = \frac{1}{1 + s} w + \frac{s}{1 + s} z$, and Step 1 of the proof of @thm:lcvf-lipschitz shows that $f$ is bounded above on a ball around $x_0$. So $x_0 \in \operatorname{int} \operatorname{dom} f$.
:::

## Where the hypotheses are needed

Completeness cannot be dropped. Let $c_{00}$ be the space of finite sequences with the norm of $\ell^2$, and let $C = \{ x \in c_{00} : \lvert x_n \rvert \le 1/n \text{ for all } n \}$. It is closed and convex, so $\iota_C \in \Gamma_0(c_{00})$. A vector $v$ with $v_n = 0$ for $n > N$ has $tv \in C$ for small $t$, so $0$ is in the core of $C$. But $\frac{2}{n} e_n \notin C$ tends to $0$, so $0$ is not an interior point, and $\iota_C$ is not continuous at $0$. @exr:lcvf-c00 gives a finite example.

Lower semicontinuity cannot be dropped. The unbounded linear functional $\ell$ of the opening paragraph on a Banach space has $\operatorname{core} \operatorname{dom} \ell = X = \operatorname{int} \operatorname{dom} \ell$, and it is continuous nowhere. So by the theorem it is not lower semicontinuous. Directly: its kernel is dense, so $\{ \ell \le 0 \} \ne X$ is not closed.

::: check chk:lcvf-continuity
(a) Let $f$ be convex on a normed space with $f \le 1$ on $B(0, 1)$ and $f(0) = 0$. Give a Lipschitz constant for $f$ on $B(0, \frac12)$ from the proof of @thm:lcvf-lipschitz. (b) Which step of the proof of @thm:lcvf-core fails for $\iota_C$ on $c_{00}$ above?
:::
