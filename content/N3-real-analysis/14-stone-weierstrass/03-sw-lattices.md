---
title: Lattices of functions
---

An algebra of functions is closed under sums and products. Its closure turns out to be closed under two more operations, the maximum and the minimum of two functions. The reason is that $|t|$ is a uniform limit of polynomials, and N1 built such polynomials without Weierstrass's theorem.

## The absolute value of a function

N1 defined the polynomials $p_n$ by @eq:fs-sqrt-iteration: $p_0 = 0$ and $p_{n+1}(t) = p_n(t) + \frac12\big(t - p_n(t)^2\big)$. On $[0, 1]$ they increase with $n$ and tend to $\sqrt t$. By Dini's theorem (@prop:fs-dini) the convergence is uniform. @exr:fs-sqrt-bound gives the bound
$$ 0 \le \sqrt t - p_n(t) \le \frac{2}{n + 1} \qquad (0 \le t \le 1) . $$ {#eq:sw-sqrt-bound}
Each $p_n$ has no constant term. This holds for $p_0 = 0$, and if $p_n(0) = 0$ then $p_{n+1}(0) = 0 + \frac12 (0 - 0) = 0$. @fig:sw-square-root shows the errors.

::: figure fig:sw-square-root {fig=n3-sw-square-root width=0.85}
The errors $\sqrt t - p_n(t)$ on $[0, 1]$ for $n = 1$, $2$, $4$, $8$ and $16$, plotted against $\sqrt t$ to spread out the points near $t = 0$. The largest errors are $0.5$, $0.2590$, $0.1336$, $0.0681$ and $0.0344$. For $n \ge 2$ they occur at points that move toward $0$ as $n$ grows. The dashed lines are the bounds $2/(n + 1)$ of @eq:sw-sqrt-bound.
:::

::: proposition prop:sw-square-root (The closure of an algebra contains absolute values)
Let $A$ be a subalgebra of $C(K)$. If $f \in \overline A$, then $|f| \in \overline A$.
:::

::: proof
First let $f \in A$ with $M = \lVert f \rVert_\infty > 0$. Write $p_n(t) = \sum_{k=1}^{m} a_k t^k$, without a constant term. Then
$$ g_n = M p_n\Big( \frac{f^2}{M^2} \Big) = \sum_{k=1}^{m} \frac{a_k}{M^{2k - 1}} f^{2k} $$
lies in $A$. At each $x \in K$ the number $t = f(x)^2 / M^2$ lies in $[0, 1]$, and $|f(x)| = M \sqrt t$. By @eq:sw-sqrt-bound,
$$ 0 \le |f(x)| - g_n(x) = M \big( \sqrt t - p_n(t) \big) \le \frac{2M}{n + 1} . $$
So $g_n \to |f|$ uniformly, and $|f| \in \overline A$. For $f = 0$ the claim holds since $0 \in A$.

Now let $f \in \overline A$. By @prop:sw-closure-algebra, $\overline A$ is an algebra, and the first part applied to $\overline A$ gives $|f| \in \overline{\overline A} = \overline A$.
:::

::: lean prop:sw-square-root
:::

The proof gives an algorithm. On a grid of points $t_i$ in $[0, 1]$ we run the iteration at each point and record the largest error.

::: algorithm alg:sw-square-root (The iteration for the square root)
Input: the number of steps $n$ and points $t_1, \dots, t_m$ in $[0, 1]$. Output: the values $p_n(t_i)$ and the largest error $\max_i \big(\sqrt{t_i} - p_n(t_i)\big)$.

1. Set $p(t_i) = 0$ for each $i$.
2. Repeat $n$ times: replace each $p(t_i)$ by $p(t_i) + \frac12\big(t_i - p(t_i)^2\big)$.
3. Return the values and the largest of the errors $\sqrt{t_i} - p(t_i)$.
:::

```go file=examples/N3/approx/approx.go region=sqrt
for k := 0; k < n; k++ {
    for i, t := range ts {
        p[i] += (t - p[i]*p[i]) / 2 // p(k+1) = p(k) + (t - p(k)^2)/2
    }
}
worst := 0.0
for i, t := range ts {
    worst = math.Max(worst, math.Sqrt(t)-p[i]) // the error is >= 0
}
```

On the grid $t_i = i/100000$ the largest errors for $n = 1$, $2$, $4$, $8$, $16$, $32$ and $64$ are $0.5$, $0.25903$, $0.13357$, $0.06808$, $0.03441$, $0.01730$ and $0.00868$. Each doubling of $n$ halves the error, so the error is close to $0.55/n$, about a quarter of the bound $2/(n + 1)$. The convergence is slow, but the proof needs only that it is uniform.

## Maximum and minimum

For real numbers $a$ and $b$,
$$ \max(a, b) = \frac{a + b + |a - b|}{2} , \qquad \min(a, b) = \frac{a + b - |a - b|}{2} . $$ {#eq:sw-max-min}
Apply this at each point to two functions $f$ and $g$. The functions $\max(f, g)$ and $\min(f, g)$ are linear combinations of $f$, $g$ and $|f - g|$, as @fig:sw-lattice-max shows.

::: figure fig:sw-lattice-max {fig=n3-sw-lattice-max width=0.85}
Two functions $f$ and $g$ on $[0, 1]$ (thin lines) and their maximum $\max(f, g) = \frac12 (f + g + |f - g|)$ (thick line). The maximum follows $f$ where $f \ge g$ and $g$ elsewhere. It has corners where the graphs cross, so it is not a polynomial even when $f$ and $g$ are.
:::

::: definition def:sw-lattice (Lattice of functions)
A set $L \subseteq C(K)$ is a **lattice of functions** when $\max(f, g) \in L$ and $\min(f, g) \in L$ for all $f, g \in L$.
:::

::: lean def:sw-lattice
:::

By induction, a lattice contains the maximum and the minimum of each finite family of its elements. By @prop:sw-square-root and @eq:sw-max-min, the closure of a subalgebra of $C(K)$ is a lattice. The polynomials on $[0, 1]$ do not form a lattice, but their closure does.

## The lattice form of the theorem

::: theorem thm:sw-lattice (Lattice form of the Stone-Weierstrass theorem)
Let $K$ be a compact metric space with at least two points, and let $L \subseteq C(K)$ be a lattice of functions. Suppose that for all $x \ne y$ in $K$ and all $a, b \in \mathbb{R}$ some $h \in L$ has $h(x) = a$ and $h(y) = b$. Then $L$ is dense in $C(K)$.
:::

::: proof
Let $f \in C(K)$ and $\varepsilon > 0$. We build $g \in L$ with $\lVert f - g \rVert_\infty < \varepsilon$ in two steps. The first step makes functions that lie above $f - \varepsilon$, and the second step pushes them below $f + \varepsilon$.

Fix $x \in K$. For each $y \in K$ choose $h_y \in L$ with $h_y(x) = f(x)$ and $h_y(y) = f(y)$. For $y = x$ use any second point $z$ of $K$, and ask for $h_x(x) = f(x)$ and $h_x(z) = f(z)$. The set
$$ U_y = \{ t \in K : h_y(t) > f(t) - \varepsilon \} $$
is open, since $h_y - f$ is continuous, and it contains $y$. The sets $U_y$ cover the compact space $K$, so finitely many of them, $U_{y_1}, \dots, U_{y_m}$, cover it (@fig:sw-proof-cover). Let $g_x = \max(h_{y_1}, \dots, h_{y_m})$. Then $g_x \in L$, $g_x(x) = f(x)$, and $g_x(t) > f(t) - \varepsilon$ for all $t \in K$, since $t$ lies in some $U_{y_j}$.

The set
$$ V_x = \{ t \in K : g_x(t) < f(t) + \varepsilon \} $$
is open and contains $x$. Finitely many of these sets, $V_{x_1}, \dots, V_{x_k}$, cover $K$. Let $g = \min(g_{x_1}, \dots, g_{x_k})$. Then $g \in L$. Each $g_{x_i}$ exceeds $f - \varepsilon$, so $g > f - \varepsilon$. Each $t$ lies in some $V_{x_i}$, so $g(t) \le g_{x_i}(t) < f(t) + \varepsilon$. So $|f(t) - g(t)| < \varepsilon$ for all $t$. The continuous function $|f - g|$ takes its maximum on $K$ (@thm:mcont-extreme-value), so $\lVert f - g \rVert_\infty < \varepsilon$.
:::

::: lean thm:sw-lattice
:::

::: figure fig:sw-proof-cover {fig=n3-sw-proof-cover width=0.85}
The first step of the proof of @thm:sw-lattice on $K = [0, 1]$, for a fixed point $x$. Each $h_{y_j}$ agrees with $f$ at $x$ and at $y_j$. The bars under the axis, in the colours of the lines, mark the open sets $U_{y_j}$ where $h_{y_j} > f - \varepsilon$; the band between $f - \varepsilon$ and $f + \varepsilon$ is shaded. The three sets cover $[0, 1]$, and the maximum of the three functions lies above $f - \varepsilon$.
:::

The proof uses compactness twice, and continuity only to make the sets $U_y$ and $V_x$ open. The values of the functions at single points are the only other information it uses.

::: check chk:sw-lattices
1. Compute $p_3$ and the error $\sqrt t - p_3(t)$ at $t = \frac14$.
2. Write $\max(f, g, h)$ with two maxima of two functions. Show that $\min(f, g) = -\max(-f, -g)$.
3. Is the set of the increasing functions in $C[0, 1]$ a lattice? Does it satisfy the condition of @thm:sw-lattice?
:::
