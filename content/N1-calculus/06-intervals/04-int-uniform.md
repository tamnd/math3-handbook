---
title: Uniform continuity
---

In @ex:cont-sqrt the $\delta$ for the continuity of $\sqrt x$ at $a$ was $\varepsilon \sqrt a$, which becomes small near 0. For $x^2$ on $[0, 1]$ there is no such loss. For $x, a \in [0, 1]$,
$$ |x^2 - a^2| = |x + a|\,|x - a| \le 2|x - a| , $$
so $\delta = \varepsilon/2$ works at every point $a$ of $[0, 1]$ at once. For $1/x$ on $(0, 1]$ the situation is different. With $\varepsilon = 0.5$, the largest $\delta$ that works at $a$ is $\varepsilon a^2/(1 + \varepsilon a)$: it is $0.1$ at $a = 0.5$ and $0.039$ at $a = 0.3$, and it tends to 0 as $a \to 0$. @fig:int-uniform draws both cases as boxes of the definition of continuity, placed at several points of the graph.

::: figure fig:int-uniform {fig=n1-uniform-continuity width=1}
Boxes of height $2\varepsilon$ and width $2\delta$ centred on a graph. (a) $x^2$ on $[0, 1]$ with $\varepsilon = 0.25$: the same $\delta = 0.125$ works at $a = 0.2$, $0.55$ and $0.9$, and the graph leaves each box through its sides. (b) $1/x$ on $(0, 1]$ with $\varepsilon = 0.5$: the largest $\delta$ that works is $0.254$ at $a = 0.85$, $0.1$ at $a = 0.5$ and $0.039$ at $a = 0.3$, and no single $\delta$ works at all points.
:::

The difference lies in the order of the quantifiers. Continuity on $D$ says: for each $a \in D$ and each $\varepsilon > 0$ there is a $\delta > 0$, so $\delta$ may depend on $a$. The next definition asks for a $\delta$ that is chosen before the point.

::: definition def:uniformly-continuous (Uniform continuity)
A function $f : D \to \mathbb{R}$ is **uniformly continuous** on $D$ when for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ |f(x) - f(y)| < \varepsilon \quad\text{for all } x, y \in D \text{ with } |x - y| < \delta . $$
:::

::: lean def:uniformly-continuous
:::

A uniformly continuous function is continuous at each point: put $y = a$. The first examples come from bounds of the form $|f(x) - f(y)| \le K|x - y|$, as in @exr:cont-lipschitz; then $\delta = \varepsilon/K$ works.

::: example ex:int-uniform (Uniformly continuous functions)
1. $x^2$ on $[0, 1]$, with $\delta = \varepsilon/2$, as above. On $[-R, R]$ the same argument gives $|x^2 - y^2| \le 2R|x - y|$ and $\delta = \varepsilon/(2R)$.
2. $|x|$ on $\mathbb{R}$, with $\delta = \varepsilon$, since $\big||x| - |y|\big| \le |x - y|$.
3. $1/x$ on $[1, \infty)$. For $x, y \ge 1$, $\left|\dfrac1x - \dfrac1y\right| = \dfrac{|x - y|}{xy} \le |x - y|$, so $\delta = \varepsilon$ works.
:::

To show that a function is not uniformly continuous, negate the definition. There is an $\varepsilon > 0$ such that each $\delta > 0$ fails: some $x, y \in D$ have $|x - y| < \delta$ and $|f(x) - f(y)| \ge \varepsilon$. With $\delta = 1/n$ this becomes a test with two sequences.

::: proposition prop:int-not-uniform (Two sequences that show the failure)
A function $f : D \to \mathbb{R}$ is not uniformly continuous on $D$ if and only if there are an $\varepsilon > 0$ and sequences $(x_n)$ and $(y_n)$ in $D$ with $x_n - y_n \to 0$ and $|f(x_n) - f(y_n)| \ge \varepsilon$ for all $n$.
:::

::: proof
If $f$ is not uniformly continuous, take the $\varepsilon$ of the negation, and for $\delta = 1/n$ take $x_n, y_n$ with $|x_n - y_n| < 1/n$ and $|f(x_n) - f(y_n)| \ge \varepsilon$. Conversely, given such sequences and any $\delta > 0$, some $n$ has $|x_n - y_n| < \delta$ and $|f(x_n) - f(y_n)| \ge \varepsilon$, so this $\delta$ fails.
:::

::: lean prop:int-not-uniform
:::

::: example ex:int-not-uniform (Functions that are not uniformly continuous)
1. $1/x$ on $(0, 1]$. Take $x_n = 1/n$ and $y_n = 1/(n + 1)$. Then $x_n - y_n \to 0$, and $|f(x_n) - f(y_n)| = 1$ for all $n$.
2. $x^2$ on $\mathbb{R}$. Take $x_n = n + 1/n$ and $y_n = n$. Then $x_n - y_n = 1/n \to 0$, and $x_n^2 - y_n^2 = 2 + 1/n^2 \ge 2$. The graph becomes steeper and steeper, so a fixed $\delta$ fails far out.
:::

Both failures come from the domain. The first domain is not closed, and the second is not bounded. On a closed bounded interval, continuity is enough.

::: theorem thm:heine-cantor (Heine-Cantor theorem)
Let $f$ be continuous on $[a, b]$. Then $f$ is uniformly continuous on $[a, b]$.
:::

::: proof
Suppose not. By @prop:int-not-uniform there are an $\varepsilon > 0$ and sequences $(x_n)$, $(y_n)$ in $[a, b]$ with $x_n - y_n \to 0$ and $|f(x_n) - f(y_n)| \ge \varepsilon$. By @thm:bolzano-weierstrass a subsequence $(x_{n_k})$ has a limit $c$, and $c \in [a, b]$ by @prop:limit-preserves-le. Then $y_{n_k} = x_{n_k} - (x_{n_k} - y_{n_k}) \to c - 0 = c$. By @cor:cont-sequential both $f(x_{n_k})$ and $f(y_{n_k})$ tend to $f(c)$, so their difference tends to 0. This contradicts $|f(x_{n_k}) - f(y_{n_k})| \ge \varepsilon$.
:::

::: lean thm:heine-cantor
:::

For example, $\sqrt x$ is uniformly continuous on $[0, 1]$, although the $\delta = \varepsilon\sqrt a$ of @ex:cont-sqrt suggests the opposite. That $\delta$ was one choice, not the largest one; near 0 the choice $\delta = \varepsilon^2$ works for all points (@exr:int-sqrt-uniform). The theorem gives no formula for $\delta$, but it gives a guarantee. If $f$ is continuous on $[a, b]$ and a table of values on a grid of step $\delta$ is given, then each value of $f$ is within $\varepsilon$ of the value at the nearest grid point. Chapter 10 uses this guarantee to prove that continuous functions have integrals.

::: pitfall pit:int-uniform-pieces
Uniform continuity on each piece of a domain does not give uniform continuity on the union of infinitely many pieces. The function $x^2$ is uniformly continuous on each $[-R, R]$, but not on $\mathbb{R}$, the union of these intervals: the $\delta = \varepsilon/(2R)$ shrinks as $R$ grows. For two pieces the statement is true when the pieces are closed intervals that share an end (@exr:int-uniform-pieces).
:::

::: check chk:int-uniform
1. Give a $\delta$ that works for $x^3$ on $[-1, 1]$ with $\varepsilon = 0.03$.
2. Show with two sequences that $x^3$ is not uniformly continuous on $\mathbb{R}$.
3. Is $1/x$ uniformly continuous on $[0.01, 1]$? Give a reason and a $\delta$ for $\varepsilon = 1$.
:::
