---
title: Uniform convergence of maps
---

N1 defined uniform convergence for real functions on a set $D \subseteq \mathbb{R}$. The definition uses only the distance $|f_n(x) - f(x)|$ between two values. So it works for maps from any set into any metric space, such as curves in $\mathbb{R}^m$, or maps with values in a space of functions.

::: definition def:nsp-uniform-convergence (Uniform convergence)
Let $X$ be a set, let $(Y, d)$ be a metric space, and let $f_n, f \colon X \to Y$. The sequence $(f_n)$ **converges uniformly** to $f$ on $X$ when for each $\varepsilon > 0$ there is an $N$ such that
$$ d\big( f_n(x), f(x) \big) < \varepsilon \quad \text{for all } n \ge N \text{ and all } x \in X . $$
It converges [pointwise]{.idx} to $f$ when $f_n(x) \to f(x)$ in $Y$ for each $x \in X$.
:::

::: lean def:nsp-uniform-convergence
:::

As in N1, $N$ depends on $\varepsilon$ and not on $x$, and uniform convergence gives pointwise convergence to the same limit. For maps into a normed space $Y$ the condition reads $\sup_{x \in X} \lVert f_n(x) - f(x) \rVert \to 0$. For bounded real functions it says that $f_n \to f$ in the space $B(X)$ of Chapter 1, and so in the normed space $B(X)$ of @ex:nsp-normed-spaces.

So in a space of bounded functions with the sup norm, uniform convergence is convergence of points, and the ball $B(f, \varepsilon)$ has a picture. It is the set of the functions whose graphs stay in a band of half width $\varepsilon$ about the graph of $f$, in the sense that $\sup |g - f| < \varepsilon$. @fig:nsp-function-ball shows the ball in $C[0, 1]$.

::: figure fig:nsp-function-ball {fig=n3-nsp-function-ball width=0.6}
The ball of radius $\varepsilon = 0.15$ about $f$ in $C[0, 1]$ is a tube about the graph of $f$. The function $g$ lies in the ball. The dashed function $h$ leaves the tube near $x = 0.7$, so $\lVert h - f \rVert_\infty > \varepsilon$, although $h$ is close to $f$ at most points.
:::

The two examples below fail in two different ways. In the first, the limit jumps. In the second, the limit is continuous, and the functions run away from it.

::: example ex:nsp-two-failures (Pointwise and not uniform)
1. On $[0, 1]$ let $f_n(x) = x^n$. The limit is $0$ for $x < 1$ and $1$ for $x = 1$, as in @fig:nsp-power-functions. For each $n$ the points $x$ close to $1$ have $x^n > \tfrac12$, so $\sup_{x < 1} |f_n(x) - 0| = 1$. The convergence is not uniform on $[0, 1]$, nor on $[0, 1)$. On $[0, a]$ with $a < 1$ the sup is $a^n \to 0$, and the convergence there is uniform.
2. Let $b$ be the tent of height $1$ on $[0, 1]$, with $b(x) = 1 - |2x - 1|$ there and $b = 0$ elsewhere, and let $f_n(x) = b(x - n)$ on $\mathbb{R}$. At a fixed $x$, $f_n(x) = 0$ for all $n > x$, so $f_n \to 0$ pointwise. But $f_n(n + \tfrac12) = 1$, so $\lVert f_n - 0 \rVert_\infty = 1$ for each $n$. The bump moves to the right and never flattens, as in @fig:nsp-moving-bump.
:::

::: figure fig:nsp-power-functions {fig=n3-nsp-power-functions width=0.55}
The powers $x$, $x^2$, $x^4$, $x^8$ and $x^{32}$ on $[0, 1]$. Their pointwise limit is $0$ on $[0, 1)$ and $1$ at $1$, drawn as the thick segment and the filled dot. Each power rises above $\tfrac12$ before $x$ reaches $1$.
:::

::: figure fig:nsp-moving-bump {fig=n3-nsp-moving-bump width=0.8}
The moving bump $f_n(x) = b(x - n)$ for $n = 0, 1, 2, 3$. At the dotted point $x = 2.3$ the values are $0$ for $n \ge 3$. Each $f_n$ has the height $1$, so the uniform distance from $f_n$ to $0$ is $1$.
:::

The first example cannot converge uniformly, because a uniform limit of continuous maps is continuous. The proof of N1 carries over word for word.

::: theorem thm:nsp-uniform-limit (Uniform limits of continuous maps)
Let $X$ and $Y$ be metric spaces, and let $f_n \colon X \to Y$ converge uniformly to $f$. If each $f_n$ is continuous at $a \in X$, then $f$ is continuous at $a$. In particular, a uniform limit of continuous maps is a continuous map.
:::

::: proof
Let $\varepsilon > 0$. Choose $n$ with $d(f_n(x), f(x)) < \varepsilon/3$ for all $x \in X$. Since $f_n$ is continuous at $a$, there is a $\delta > 0$ with $d(f_n(x), f_n(a)) < \varepsilon/3$ for $d(x, a) < \delta$. For such $x$ the triangle inequality gives
$$ d\big( f(x), f(a) \big) \le d\big( f(x), f_n(x) \big) + d\big( f_n(x), f_n(a) \big) + d\big( f_n(a), f(a) \big) < \varepsilon . $$
:::

::: lean thm:nsp-uniform-limit
:::

Continuity at $a$ needs only the values near $a$. So the theorem also holds when each point of $X$ has a ball on which $f_n \to f$ uniformly. The geometric series $\sum x^k$ converges uniformly on $[-r, r]$ for each $r < 1$, since the tail after the term $x^n$ is at most $r^{n+1}/(1 - r)$ there. It does not converge uniformly on $(-1, 1)$, since its sum $1/(1 - x)$ is not bounded there. Each point of $(-1, 1)$ lies inside some $[-r, r]$, so the sum is continuous on $(-1, 1)$.

To show that a sequence converges uniformly without knowing its limit, we need a Cauchy condition.

::: definition def:nsp-uniformly-cauchy (Uniformly Cauchy sequence)
Let $X$ be a set and $(Y, d)$ a metric space. A sequence of maps $f_n \colon X \to Y$ is a **uniformly Cauchy sequence** when for each $\varepsilon > 0$ there is an $N$ such that
$$ d\big( f_n(x), f_m(x) \big) < \varepsilon \quad \text{for all } m, n \ge N \text{ and all } x \in X . $$
:::

::: lean def:nsp-uniformly-cauchy
:::

::: proposition prop:nsp-uniformly-cauchy (Uniformly Cauchy sequences converge)
Let $X$ be a set and $Y$ a complete metric space. A sequence of maps $f_n \colon X \to Y$ converges uniformly to some map exactly when it is uniformly Cauchy.
:::

::: proof
If $f_n \to f$ uniformly, take $N$ with $d(f_n(x), f(x)) < \varepsilon/2$ for $n \ge N$, and use the triangle inequality. Conversely, let $(f_n)$ be uniformly Cauchy. For each $x$, the sequence $(f_n(x))$ is a Cauchy sequence of $Y$, so it has a limit $f(x)$ since $Y$ is complete. Let $\varepsilon > 0$, and take $N$ as in the definition. Fix $n \ge N$ and $x \in X$. For each $m \ge N$,
$$ d\big( f_n(x), f(x) \big) \le d\big( f_n(x), f_m(x) \big) + d\big( f_m(x), f(x) \big) < \varepsilon + d\big( f_m(x), f(x) \big) . $$
The last term tends to $0$ as $m \to \infty$, so $d(f_n(x), f(x)) \le \varepsilon$. This holds for all $n \ge N$ and all $x$, so $f_n \to f$ uniformly.
:::

::: lean prop:nsp-uniformly-cauchy
:::

The proof is the proof of @thm:cmpl-bounded-functions with $\mathbb{R}$ replaced by $Y$. The maps need not be bounded, and the completeness of $Y$ replaces the completeness of $\mathbb{R}$. The Hilbert curve of @exr:mcont-hilbert-curve is a uniform limit of this kind, of maps from $[0, 1]$ into the complete space $\mathbb{R}^2$.

::: check chk:nsp-uniform
1. Let $f_n(x) = x/(1 + n x^2)$ on $\mathbb{R}$. Find $\lVert f_n \rVert_\infty$, and decide whether $f_n \to 0$ uniformly.
2. Let $\gamma_n(t) = \big( t, \tfrac1n \sin(n t) \big)$ for $t \in [0, 1]$, a map into $\mathbb{R}^2$ with $d_2$. Does $\gamma_n$ converge uniformly? To what?
3. Is the moving bump of @ex:nsp-two-failures uniformly Cauchy?
:::
