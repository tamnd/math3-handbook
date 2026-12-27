---
title: Uniform convergence
---

For $f_n(x) = x/n$ on $[0, 1]$ one bound serves all points: $|f_n(x) - 0| \le 1/n$ for every $x \in [0, 1]$. So for $\varepsilon > 0$ each $N > 1/\varepsilon$ works at every point at once. For $x^n$ on $[0, 1)$, @pit:fs-n-depends-on-x showed that no single $N$ works. The difference is again the order of the quantifiers, as for uniform continuity in Chapter 6.

::: definition def:uniform-convergence (Uniform convergence)
Let $f_n, f : D \to \mathbb{R}$. The sequence $(f_n)$ **converges uniformly** to $f$ on $D$ when for each $\varepsilon > 0$ there is an $N$ such that
$$ |f_n(x) - f(x)| < \varepsilon \quad\text{for all } n \ge N \text{ and all } x \in D . $$ {#eq:fs-uniform}
:::

::: lean def:uniform-convergence
:::

Here $N$ depends on $\varepsilon$ only. Uniform convergence gives pointwise convergence to the same $f$: fix $x$ in @eq:fs-uniform. In a picture, the graph of $f_n$ lies inside the band of half-height $\varepsilon$ around the graph of $f$, over the whole of $D$, for all $n \ge N$. @fig:fs-uniform-band shows a sequence that enters each band and a sequence that leaves the band for each $n$.

::: figure fig:fs-uniform-band {fig=n1-uniform-band width=1}
(a) The band of half-height $\varepsilon = 0.25$ around $|x|$ on $[-1, 1]$, with $f_n(x) = \sqrt{x^2 + 1/n^2}$ for $n = 2$ (dashed) and $n = 5$. The error is at most $1/n$, so $f_5$ stays in the band; $f_2$ leaves it near 0. (b) The band of half-height $0.2$ around the limit 0 of $x^n$ on $[0, 1)$. The graph of $x^n$ leaves the band at $x = 0.2^{1/n}$, at $0.7248$ for $n = 5$ and at $0.9227$ for $n = 20$. Each $x^n$ leaves it, however large $n$ is.
:::

The largest error over $D$ decides the matter, so we give it a name.

::: definition def:uniform-norm (Uniform norm)
Let $g : D \to \mathbb{R}$ be bounded. The **uniform norm** of $g$ on $D$ is
$$ \lVert g \rVert_D = \sup_{x \in D} |g(x)| . $$
When $D$ is clear we write $\lVert g \rVert$.
:::

::: lean def:uniform-norm
:::

The supremum exists by the completeness axiom (@def:reals-supremum), since $\{|g(x)| : x \in D\}$ is bounded and nonempty. For continuous $g$ on $[a, b]$ the supremum is a maximum by @thm:extreme-value. The norm measures distance between functions: $\lVert f - g \rVert_D$ is the largest vertical gap between the two graphs over $D$, or the supremum of the gaps when no gap is the largest.

::: proposition prop:fs-norm-rules (Rules of the uniform norm)
Let $g, h : D \to \mathbb{R}$ be bounded and $c \in \mathbb{R}$. Then $\lVert g \rVert_D \ge 0$, with equality only for $g = 0$; $\lVert cg \rVert_D = |c|\,\lVert g \rVert_D$; and
$$ \lVert g + h \rVert_D \le \lVert g \rVert_D + \lVert h \rVert_D . $$
:::

::: proof
The first two rules follow from the same rules for $|g(x)|$ at each point. For the third, $|g(x) + h(x)| \le |g(x)| + |h(x)| \le \lVert g \rVert_D + \lVert h \rVert_D$ for each $x \in D$ by @thm:reals-triangle. So the right side is an upper bound of the set $\{|g(x) + h(x)| : x \in D\}$, and the supremum is at most this bound.
:::

::: lean prop:fs-norm-rules
:::

::: proposition prop:fs-uniform-norm (Uniform convergence through the norm)
Let $f_n, f : D \to \mathbb{R}$. Then $f_n \to f$ uniformly on $D$ if and only if $f_n - f$ is bounded for all large $n$ and $\lVert f_n - f \rVert_D \to 0$.
:::

::: proof
Let $f_n \to f$ uniformly, and let $\varepsilon > 0$. Take $N$ as in @eq:fs-uniform. For $n \ge N$ the number $\varepsilon$ is an upper bound of $|f_n(x) - f(x)|$ over $D$, so $f_n - f$ is bounded and $\lVert f_n - f \rVert_D \le \varepsilon$. Hence $\lVert f_n - f \rVert_D \to 0$. Conversely, let $\lVert f_n - f \rVert_D < \varepsilon$ for $n \ge N$. Then $|f_n(x) - f(x)| \le \lVert f_n - f \rVert_D < \varepsilon$ for all $x \in D$ and $n \ge N$.
:::

::: lean prop:fs-uniform-norm
:::

This gives the method for a given sequence. First find the pointwise limit $f$. Then compute or bound $M_n = \lVert f_n - f \rVert_D$. If $M_n \to 0$, the convergence is uniform. If $M_n \not\to 0$, it is not; to show this, it is enough to find points $x_n \in D$ and an $\varepsilon > 0$ with $|f_n(x_n) - f(x_n)| \ge \varepsilon$ for infinitely many $n$.

::: example ex:fs-uniform (Deciding uniform convergence)
1. $x^n$ on $[0, a]$ with $0 < a < 1$. The limit is 0, and $\lVert x^n \rVert_{[0, a]} = a^n \to 0$, since $x^n$ is increasing. The convergence is uniform. On $[0, 1)$ the norm is 1 for each $n$, so the convergence there is not uniform.
2. $f_n(x) = \sqrt{x^2 + 1/n^2}$ on $[-1, 1]$, with limit $|x|$. Multiply and divide by $\sqrt{x^2 + 1/n^2} + |x| \ge 1/n$:
$$ 0 \le f_n(x) - |x| = \frac{1/n^2}{\sqrt{x^2 + 1/n^2} + |x|} \le \frac{1/n^2}{1/n} = \frac1n , $$
with equality at $x = 0$. So $\lVert f_n - |x| \rVert = 1/n \to 0$, and the convergence is uniform.
3. $h_n(x) = \dfrac{nx}{1 + n^2x^2}$ on $[0, 1]$. At $x = 0$ all values are 0, and for $x > 0$, $0 \le h_n(x) \le nx/(n^2x^2) = 1/(nx) \to 0$. So $h_n \to 0$ pointwise. But $h_n(1/n) = \tfrac12$ for every $n$, so the points $x_n = 1/n$ and $\varepsilon = \tfrac12$ show that the convergence is not uniform. On $[a, 1]$ with $a > 0$ the bound $1/(nx) \le 1/(na)$ gives $\lVert h_n \rVert_{[a, 1]} \le 1/(na) \to 0$, so there it is uniform.
:::

In the third example the limit 0 is continuous, but the convergence is still not uniform: a hump of fixed height runs into the point 0. To prove uniform convergence without knowing the limit, we use a Cauchy criterion, as for series in Chapter 4.

::: proposition prop:uniform-cauchy (Cauchy criterion for uniform convergence)
A sequence of functions $f_n : D \to \mathbb{R}$ converges uniformly on $D$ to some function if and only if for each $\varepsilon > 0$ there is an $N$ such that
$$ |f_n(x) - f_m(x)| < \varepsilon \quad\text{for all } m, n \ge N \text{ and all } x \in D . $$ {#eq:fs-uniform-cauchy}
:::

::: proof
Let $f_n \to f$ uniformly, and take $N$ with $|f_n(x) - f(x)| < \varepsilon/2$ for $n \ge N$ and all $x$. For $m, n \ge N$, $|f_n(x) - f_m(x)| \le |f_n(x) - f(x)| + |f(x) - f_m(x)| < \varepsilon$.

Conversely, assume @eq:fs-uniform-cauchy. For each fixed $x \in D$ the sequence $(f_n(x))$ is a Cauchy sequence of numbers, so it has a limit by @thm:cauchy-criterion; call it $f(x)$. Let $\varepsilon > 0$, and take $N$ for $\varepsilon/2$ in @eq:fs-uniform-cauchy. Fix $n \ge N$ and $x \in D$. For all $m \ge N$ we have $|f_n(x) - f_m(x)| < \varepsilon/2$. Let $m \to \infty$: by @prop:limit-preserves-le, $|f_n(x) - f(x)| \le \varepsilon/2 < \varepsilon$. This holds for all $n \ge N$ and all $x \in D$, so $f_n \to f$ uniformly.
:::

::: lean prop:uniform-cauchy
:::

::: pitfall pit:fs-uniform-pieces
Uniform convergence on each set of a family does not give uniform convergence on their union. The powers $x^n$ converge uniformly on each $[0, a]$ with $a < 1$, but not on $[0, 1)$, the union of these intervals: the bound $a^n$ grows worse as $a$ approaches 1. For a union of two sets, or of finitely many, the statement is true; take the largest of the $N$.
:::

::: check chk:fs-uniform
1. Compute $\lVert x - x^2 \rVert_{[0, 1]}$.
2. Does $f_n(x) = \dfrac{x}{1 + nx}$ tend to 0 uniformly on $[0, \infty)$?
3. Does $f_n(x) = x/n$ tend to 0 uniformly on $\mathbb{R}$? On $[-5, 5]$?
:::
