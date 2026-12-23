---
title: Limits and continuity
---

Let $D \subseteq \mathbb{R}^n$ and $\mathbf{f} \colon D \to \mathbb{R}^m$. The definitions of N1 carry over with norms in place of absolute values. A point $\mathbf{a}$ is an [accumulation point]{.idx} of $D$ if each ball $B(\mathbf{a}, r)$ contains a point of $D$ other than $\mathbf{a}$. The point $\mathbf{a}$ need not lie in $D$. For example, $\mathbf{0}$ is an accumulation point of $\mathbb{R}^2 \setminus \{\mathbf{0}\}$.

::: definition def:top-function-limit (Limit of a function of several variables)
Let $\mathbf{a}$ be an accumulation point of $D$. The function $\mathbf{f}$ has the limit $\mathbf{L} \in \mathbb{R}^m$ at $\mathbf{a}$, and we write $\lim_{\mathbf{x} \to \mathbf{a}} \mathbf{f}(\mathbf{x}) = \mathbf{L}$, if for each $\varepsilon > 0$ there is a $\delta > 0$ such that $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{L} \rVert < \varepsilon$ for all $\mathbf{x} \in D$ with $0 < \lVert \mathbf{x} - \mathbf{a} \rVert < \delta$.
:::

::: lean def:top-function-limit
:::

::: definition def:continuous-rn (Continuity in $\mathbb{R}^n$)
The function $\mathbf{f}$ is continuous at $\mathbf{a} \in D$ if for each $\varepsilon > 0$ there is a $\delta > 0$ such that $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{a}) \rVert < \varepsilon$ for all $\mathbf{x} \in D$ with $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$. It is continuous on $D$ if it is continuous at each point of $D$.
:::

::: lean def:continuous-rn
:::

At an accumulation point $\mathbf{a}$ of $D$ that lies in $D$, continuity means $\lim_{\mathbf{x} \to \mathbf{a}} \mathbf{f}(\mathbf{x}) = \mathbf{f}(\mathbf{a})$. In terms of balls, $\mathbf{f}$ maps the points of $D$ in $B(\mathbf{a}, \delta)$ into $B(\mathbf{f}(\mathbf{a}), \varepsilon)$. @fig:top-surface-continuous shows this for a function of two variables, whose graph is a surface.

::: figure fig:top-surface-continuous {fig=n2-surface-continuous width=0.7}
The graph $z = f(x, y)$ of a continuous function of two variables over the square $[-1, 1]^2$, drawn as a net of curves. The points $\mathbf{x}$ of a small disc around $\mathbf{a}$ in the plane have values $f(\mathbf{x})$ close to $f(\mathbf{a})$, so the part of the graph over the disc stays near the point $(\mathbf{a}, f(\mathbf{a}))$.
:::

The proof of the sequential criterion of N1 (@thm:sequential-criterion) works word for word with norms.

::: proposition prop:top-sequential-criterion (Sequential criterion in $\mathbb{R}^n$)
The function $\mathbf{f} \colon D \to \mathbb{R}^m$ is continuous at $\mathbf{a} \in D$ if and only if $\mathbf{f}(\mathbf{x}_k) \to \mathbf{f}(\mathbf{a})$ for each sequence $(\mathbf{x}_k)$ in $D$ with $\mathbf{x}_k \to \mathbf{a}$. In the same way, $\lim_{\mathbf{x} \to \mathbf{a}} \mathbf{f}(\mathbf{x}) = \mathbf{L}$ if and only if $\mathbf{f}(\mathbf{x}_k) \to \mathbf{L}$ for each sequence in $D \setminus \{\mathbf{a}\}$ that converges to $\mathbf{a}$.
:::

::: lean prop:top-sequential-criterion
:::

::: proposition prop:top-continuity-rules (Building continuous functions)
1. A map $\mathbf{f} = (f_1, \dots, f_m) \colon D \to \mathbb{R}^m$ is continuous at $\mathbf{a}$ if and only if each component $f_i$ is.
2. Sums, products and quotients (where the denominator is not 0) of continuous functions $D \to \mathbb{R}$ are continuous.
3. If $\mathbf{f}$ is continuous at $\mathbf{a}$ and $\mathbf{g}$ is continuous at $\mathbf{f}(\mathbf{a})$, then $\mathbf{g} \circ \mathbf{f}$ is continuous at $\mathbf{a}$.
4. Linear maps, the coordinate functions $\mathbf{x} \mapsto x_i$ and the norm $\mathbf{x} \mapsto \lVert \mathbf{x} \rVert$ are continuous on $\mathbb{R}^n$.
:::

::: proof
Parts 1 to 3 follow from the sequential criterion with @prop:coordinatewise-convergence and the algebra of limits of N1 (@thm:limit-algebra). Linear maps are continuous by @prop:linear-maps-continuous, and $\mathbf{x} \mapsto x_i$ is the linear map $\mathbf{x} \mapsto \mathbf{e}_i \cdot \mathbf{x}$. For the norm, $\big| \lVert \mathbf{x} \rVert - \lVert \mathbf{a} \rVert \big| \le \lVert \mathbf{x} - \mathbf{a} \rVert$, so $\delta = \varepsilon$ works.
:::

::: lean prop:top-continuity-rules
:::

So each polynomial in $x_1, \dots, x_n$ is continuous on $\mathbb{R}^n$, and each quotient of polynomials is continuous where its denominator is not 0. With the elementary functions of N1, such as $\exp$ and $\sin$ (@def:exp, @def:sin), compositions such as $f(x, y) = \exp(-x^2 - y^2) \sin(xy)$ are continuous on $\mathbb{R}^2$.

## Limits along lines are not enough

In one variable, a point can be approached from two sides. In the plane it can be approached along each line through it, and along curves too. A limit must hold for all of these at once.

::: example ex:top-limit-along-lines (A limit along each line, but no limit)
Let $f(x, y) = \dfrac{x y^2}{x^2 + y^4}$ for $(x, y) \ne (0, 0)$. On the axes $f = 0$. On the line $y = mx$ with $m \ne 0$,
$$ f(x, mx) = \frac{m^2 x^3}{x^2 + m^4 x^4} = \frac{m^2 x}{1 + m^4 x^2} \to 0 \quad (x \to 0) . $$
So $f$ tends to 0 along each line through the origin. On the parabola $x = y^2$, however, $f(y^2, y) = y^4 / (2y^4) = 1/2$ for each $y \ne 0$. The points $(1/k^2, 1/k)$ tend to $(0, 0)$ and their values are $1/2$, while the points $(1/k, 0)$ tend to $(0, 0)$ with values 0. By @prop:top-sequential-criterion, $f$ has no limit at the origin. @fig:top-limit-along-lines shows the values along three lines and along the parabola.
:::

::: figure fig:top-limit-along-lines {fig=n2-limit-along-lines width=0.75}
The values of $f(x, y) = x y^2 / (x^2 + y^4)$ at the points $(t, mt)$ of three lines, for $m = 1/2, 1, 2$, as functions of $t$. Each curve tends to 0 as $t \to 0$, and each has the largest value $1/2$. At the points $(t^2, t)$ of the parabola $x = y^2$, the value is $1/2$ for each $t \ne 0$.
:::

To prove that a limit exists, bound the function by something that tends to 0. For $g(x, y) = x^2 y / (x^2 + y^2)$ we have $x^2 \le x^2 + y^2$, so $|g(x, y)| \le |y| \le \lVert (x, y) \rVert$. Thus $\lim_{(x, y) \to (0, 0)} g(x, y) = 0$, with $\delta = \varepsilon$. Polar coordinates $x = r\cos\theta$, $y = r\sin\theta$ often give such a bound: here $g = r \cos^2\theta \sin\theta$, and $|g| \le r$.

## Open sets and continuous functions

Continuous functions give a fast way to prove that a set is open or closed.

::: proposition prop:top-preimages (Preimages of open and closed sets)
Let $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^m$ be continuous. If $U \subseteq \mathbb{R}^m$ is open, then $\mathbf{f}^{-1}(U) = \{\mathbf{x} : \mathbf{f}(\mathbf{x}) \in U\}$ is open. If $F \subseteq \mathbb{R}^m$ is closed, then $\mathbf{f}^{-1}(F)$ is closed.
:::

::: proof
Let $\mathbf{a} \in \mathbf{f}^{-1}(U)$. Since $U$ is open, there is an $\varepsilon > 0$ with $B(\mathbf{f}(\mathbf{a}), \varepsilon) \subseteq U$. Continuity gives a $\delta > 0$ such that $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$ implies $\mathbf{f}(\mathbf{x}) \in B(\mathbf{f}(\mathbf{a}), \varepsilon) \subseteq U$. So $B(\mathbf{a}, \delta) \subseteq \mathbf{f}^{-1}(U)$. For closed sets, the complement of $\mathbf{f}^{-1}(F)$ is $\mathbf{f}^{-1}$ of the complement of $F$, which is open.
:::

::: lean prop:top-preimages
:::

For a continuous $g \colon \mathbb{R}^n \to \mathbb{R}$ and a number $c$, the set $\{g < c\}$ is open and the sets $\{g \le c\}$ and $\{g = c\}$ are closed, since $(-\infty, c)$ is open and $(-\infty, c]$ and $\{c\}$ are closed in $\mathbb{R}$. With @prop:top-unions-intersections, the set $\{(x, y) : x^2 + y^2 < 4, \ y > x^2\}$ is open, as an intersection of two such sets. The set $\{g = c\}$ is a [level set]{.idx} of $g$. For $n = 2$ it is a level curve, as on a map of heights. @fig:top-level-sets shows level curves of $x^2 - y^2$. Chapter 5 shows that the gradient of $g$ is orthogonal to its level sets.

::: figure fig:top-level-sets {fig=n2-level-sets width=0.55}
Level curves $x^2 - y^2 = c$ for $c = -2, -1, 0, 1, 2$. For $c \ne 0$ they are hyperbolas, and for $c = 0$ the level set is the pair of lines $y = \pm x$. Each level set is closed, by @prop:top-preimages.
:::

::: check chk:top-continuity
1. Where is $f(x, y) = (x + y)/(x - y)$ continuous?
2. Does $\dfrac{x^2 - y^2}{x^2 + y^2}$ have a limit at $(0, 0)$? Compare the two axes.
:::
