---
title: Continuity at a point
---

Throughout this chapter, $X$ and $Y$ are metric spaces with the metrics $d_X$ and $d_Y$. We write $d$ for both when no confusion can arise. A map $f \colon X \to Y$ assigns a point of $Y$ to each point of $X$.

::: definition def:mcont-continuous (Continuous map)
A map $f \colon X \to Y$ is continuous at the point $x \in X$ when for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ d_Y(f(x'), f(x)) < \varepsilon \quad \text{for all } x' \in X \text{ with } d_X(x', x) < \delta . $$
The map $f$ is a **continuous map** when it is continuous at each point of $X$.
:::

::: lean def:mcont-continuous
:::

In the language of balls, $f$ is continuous at $x$ when each ball $B(f(x), \varepsilon)$ contains the image $f(B(x, \delta))$ of some ball about $x$. For a function on a set of real numbers with the distance $|x - y|$, this is the definition of N1 (@def:continuous-at). The number $\delta$ may depend on $\varepsilon$ and on the point $x$.

Continuity at $x$ looks only at the points near $x$. So when $x$ is an isolated point of $X$ (@def:mtop-isolated-point), each map on $X$ is continuous at $x$: a ball $B(x, \delta)$ that contains only $x$ works for each $\varepsilon$. In particular, each map from a space with the discrete metric is continuous. Each constant map is continuous, and so is the identity map of $X$.

## The sequence form

In N1, a function is continuous at $x$ exactly when it sends each sequence that converges to $x$ to a sequence that converges to $f(x)$ (@cor:cont-sequential). The proof uses only distances, and so it carries over.

::: proposition prop:mcont-sequential (Continuity by sequences)
A map $f \colon X \to Y$ is continuous at $x \in X$ exactly when $f(x_n) \to f(x)$ for each sequence $(x_n)$ of $X$ with $x_n \to x$.
:::

::: proof
Let $f$ be continuous at $x$, let $x_n \to x$, and let $\varepsilon > 0$. Choose $\delta$ as in @def:mcont-continuous, and then $N$ with $d(x_n, x) < \delta$ for $n \ge N$. For $n \ge N$ we get $d(f(x_n), f(x)) < \varepsilon$. So $f(x_n) \to f(x)$.

Conversely, let $f$ not be continuous at $x$. Then some $\varepsilon > 0$ has no $\delta$. So for each $n$ the number $\delta = 1/n$ fails, and there is a point $x_n$ with $d(x_n, x) < 1/n$ and $d(f(x_n), f(x)) \ge \varepsilon$. The sequence $(x_n)$ converges to $x$, and $(f(x_n))$ does not converge to $f(x)$.
:::

::: lean prop:mcont-sequential
:::

The sequence form makes the rules for combining continuous maps short.

::: proposition prop:mcont-composition (Compositions and combinations)
1. Let $f \colon X \to Y$ be continuous at $x$ and let $g \colon Y \to Z$ be continuous at $f(x)$, where $Z$ is a metric space. Then $g \circ f$ is continuous at $x$. So the composition of two continuous maps is continuous.
2. Let $f, g \colon X \to \mathbb{R}$ be continuous at $x$. Then $f + g$, $fg$, $\max(f, g)$ and $\min(f, g)$ are continuous at $x$, and so is $f/g$ when $g$ has no zero.
:::

::: proof
1. Let $x_n \to x$. Then $f(x_n) \to f(x)$ by @prop:mcont-sequential, and so $g(f(x_n)) \to g(f(x))$, again by @prop:mcont-sequential.
2. Let $x_n \to x$. Then $f(x_n) \to f(x)$ and $g(x_n) \to g(x)$, and the limit laws for real sequences give the limits of $f(x_n) + g(x_n)$, $f(x_n) g(x_n)$ and $f(x_n)/g(x_n)$. For the maximum, use $\max(a, b) = \tfrac12 (a + b + |a - b|)$ and the continuity of the absolute value.
:::

::: lean prop:mcont-composition
:::

## Examples

The first examples come from the metric itself. Each of them satisfies an inequality of the form $d(f(x), f(y)) \le L\, d(x, y)$. Such a map is continuous, with $\delta = \varepsilon / L$ at each point. @sec:mcont-uniform calls these maps Lipschitz maps.

::: example ex:mcont-distance (Distances)
Let $A$ be a nonempty set of $X$. The map $x \mapsto d(x, A)$ from $X$ to $\mathbb{R}$ is continuous, since $|d(x, A) - d(y, A)| \le d(x, y)$ by @prop:ms-distance-to-set-lipschitz. For $A = \{ p \}$, the map $x \mapsto d(x, p)$ is continuous. So the open ball $B(p, r)$ and the closed ball are the sets where a continuous function is less than $r$, and at most $r$.
:::

::: example ex:mcont-coordinates (Coordinates and maps into $\mathbb{R}^m$)
The coordinate map $x \mapsto x_j$ from $\mathbb{R}^m$ to $\mathbb{R}$ is continuous, since $|x_j - y_j| \le d_2(x, y)$. With @prop:mcont-composition, each polynomial in $x_1, \dots, x_m$ is a continuous function on $\mathbb{R}^m$, and so is each quotient of polynomials away from the zeros of the denominator. A map $f = (f_1, \dots, f_m)$ from $X$ to $\mathbb{R}^m$ is continuous exactly when each $f_j$ is continuous. One direction is the composition with the coordinate maps, and the other follows from $d_2(f(x), f(y)) \le \sum_j |f_j(x) - f_j(y)|$.
:::

The next two examples are maps on the space $C[a, b]$ of the continuous functions on $[a, b]$. Its points are functions, and each map below assigns a number to a function. Chapter 1 gave this space two metrics: the uniform distance $d_\infty$ and the integral distance $d_1$ (@thm:ms-uniform-distance, @prop:ms-l1-distance and @eq:ms-l1-uniform).

::: example ex:mcont-evaluation (Evaluation at a point)
Fix $t \in [a, b]$, and let $e_t(f) = f(t)$ for $f \in C[a, b]$. For the uniform distance, $|e_t(f) - e_t(g)| = |f(t) - g(t)| \le d_\infty(f, g)$, so $e_t$ is continuous.

For the integral distance $d_1$, the map $e_t$ is continuous at no point. Let $g_n$ be the tent function with $g_n(t) = 1$ that falls linearly to $0$ at $t \pm 1/n$ and is $0$ outside. Then $d_1(g_n, 0) \le 1/n$, so $g_n \to 0$ for $d_1$, while $e_t(g_n) = 1$ for each $n$. So $e_t$ is not continuous at $0$, and adding a fixed $f$ to each $g_n$ shows the same at $f$.
:::

So the same map can be continuous for one metric and not for another. A small $d_1(f, g)$ allows a tall narrow spike of $f - g$, and evaluation at $t$ sees the spike.

::: example ex:mcont-integral (The integral)
Let $I(f) = \int_a^b f(t)\, dt$ for $f \in C[a, b]$. Then
$$ |I(f) - I(g)| \le \int_a^b |f(t) - g(t)|\, dt = d_1(f, g) \le (b - a)\, d_\infty(f, g) . $$
So $I$ is continuous for both metrics. Continuity of the integral for $d_\infty$ is a form of the theorem of N1 on the integral of a uniform limit (@thm:uniform-limit-integral).
:::

::: check chk:mcont-continuity
1. Show that the map $(x, y) \mapsto x^2 y - \sin(xy)$ from $\mathbb{R}^2$ to $\mathbb{R}$ is continuous.
2. Let $f(x) = 1$ for $x \ge 0$ and $f(x) = 0$ for $x < 0$. Find a sequence $x_n \to 0$ with $f(x_n) \not\to f(0)$. Is the restriction of $f$ to $\mathbb{Z}$ continuous?
3. Show that the map $f \mapsto \max_{[a, b]} f$ from $C[a, b]$ with $d_\infty$ to $\mathbb{R}$ is continuous.
:::
