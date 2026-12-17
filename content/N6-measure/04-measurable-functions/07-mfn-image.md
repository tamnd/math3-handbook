---
title: Image measures
---

A measurable map carries a measure from one space to another. We measure a set in the new space by the measure of its preimage. This section starts with the square map on $[0, 1]$, then gives the definition, and ends with the distribution function of a measurable function.

## The square map

Let $T(x) = x^2$ on $[0, 1]$, with Lebesgue measure $m$ on $[0, 1]$. Pick a point $x$ at random, uniformly, and look at $y = x^2$. Where does $y$ fall? For $0 \le t \le 1$,
$$ \{ x \in [0, 1] : x^2 \le t \} = [0, \sqrt{t}] , $$
so $y \le t$ on a set of measure $\sqrt{t}$. Define $\nu(B) = m(T^{-1}(B))$ for Borel sets $B \subseteq [0, 1]$. Then for $0 < a < b \le 1$,
$$ \nu([a, b]) = \sqrt{b} - \sqrt{a} = \int_a^b \frac{dy}{2 \sqrt{y}} . $$
So $\nu$ has the density $\frac{1}{2 \sqrt{y}}$, which is large near $0$. The four quarters of $[0, 1]$ go to the intervals $[0, \frac{1}{16}]$, $[\frac{1}{16}, \frac14]$, $[\frac14, \frac{9}{16}]$ and $[\frac{9}{16}, 1]$. Each of them has $\nu$-measure $\frac14$, and the first is the shortest. @fig:mfn-image shows this.

::: figure fig:mfn-image {fig=n6-mfn-image width=0.95}
Left: the graph of $y = x^2$ on $[0, 1]$. The four quarters of the $x$-axis go to four intervals of the $y$-axis, each of $\nu$-measure $\frac14$. Right: the density $\frac{1}{2\sqrt{y}}$ of $\nu$, with the same four intervals. Each strip under the curve has area $\frac14$.
:::

## The definition

::: definition def:mfn-image (Image measure)
Let $(X, \mathcal{A}, \mu)$ be a measure space, $(Y, \mathcal{B})$ a measurable space, and $T : X \to Y$ a measurable map. The **image measure** of $\mu$ under $T$ is
$$ T_*\mu(B) = \mu(T^{-1}(B)), \qquad B \in \mathcal{B} . $$
Other names are the push-forward of $\mu$ and the distribution of $T$.
:::

The set $T^{-1}(B)$ is in $\mathcal{A}$ because $T$ is measurable, so the definition makes sense. In the example above, $\nu = T_*m$.

::: proposition prop:mfn-image-measure
In @def:mfn-image, $T_*\mu$ is a measure on $(Y, \mathcal{B})$ with $T_*\mu(Y) = \mu(X)$. If $S : Y \to Z$ is a second measurable map, then $(S \circ T)_*\mu = S_*(T_*\mu)$.
:::

::: proof
First $T_*\mu(\varnothing) = \mu(\varnothing) = 0$ and $T_*\mu(Y) = \mu(X)$. If $B_1, B_2, \dots$ are disjoint sets in $\mathcal{B}$, their preimages are disjoint, and the preimage of the union is the union of the preimages. So
$$ T_*\mu\Big(\bigcup_n B_n\Big) = \mu\Big(\bigcup_n T^{-1}(B_n)\Big) = \sum_n \mu(T^{-1}(B_n)) = \sum_n T_*\mu(B_n) . $$
For the last claim, $(S \circ T)^{-1}(C) = T^{-1}(S^{-1}(C))$ for each $C$.
:::

Here are four examples on $\mathbb{R}$, with Lebesgue measure $m$.

1. Translation. Let $T(x) = x + c$. Then $T^{-1}(B) = B - c$, and $m(B - c) = m(B)$ by @prop:omeas-translate-line. So $T_*m = m$: translation does not change Lebesgue measure.
2. Dilation. Let $T(x) = r x$ with $r \ne 0$. Then $T^{-1}(B) = r^{-1} B$, so $T_*m = |r|^{-1} m$. The map $x \mapsto 2x$ spreads the mass over twice the length, so each set gets half the measure.
3. A constant map. If $T(x) = c$ for all $x$ and $\mu$ is any measure, then $T^{-1}(B)$ is $X$ when $c \in B$ and $\varnothing$ when not. So $T_*\mu = \mu(X) \, \delta_c$, a multiple of the [[dirac-measure|Dirac measure]] at $c$.
4. The quantile map. Let $F$ be a distribution function and $G$ its quantile function on $(0, 1)$. By @prop:omeas-quantile, $G^{-1}(B)$ is a Borel set and $m(G^{-1}(B)) = \mu_F(B)$. In the words of this chapter, $G$ is a measurable map and $G_*m = \mu_F$. So each Borel probability on $\mathbb{R}$ is an image of Lebesgue measure on $(0, 1)$.

## The distribution function of a function

Let $f$ be a measurable function on $(X, \mathcal{A}, \mu)$. The distribution function of $f$ is
$$ \lambda_f(t) = \mu\{ x : |f(x)| > t \}, \qquad t \ge 0 . $$
It is the image measure of $\mu$ under $|f|$, evaluated on the half-lines: $\lambda_f(t) = |f|_*\mu((t, \infty])$. The function $\lambda_f$ forgets where $f$ is large and keeps only how much of the space has $|f|$ above each level. Chapter 7 proves the layer-cake formula, which computes the integral of $|f|$ from $\lambda_f$ alone.

For an example, let $\mu = m$ on $[0, 1]$, and let $f(x) = 2x$ on $[0, \frac12]$, $f(x) = 1$ on $[\frac12, \frac34]$ and $f(x) = 4x - 2$ on $[\frac34, 1]$. For $0 \le t < 1$, $f(x) > t$ exactly when $x > \frac{t}{2}$, so $\lambda_f(t) = 1 - \frac{t}{2}$. For $1 \le t < 2$, $f(x) > t$ exactly when $x > \frac{t + 2}{4}$, so $\lambda_f(t) = \frac{2 - t}{4}$. And $\lambda_f(t) = 0$ for $t \ge 2$. At $t = 1$ the value falls from $\frac12$ to $\frac14$. The size of the jump is $\frac14 = m\{f = 1\}$, the length of the flat piece of $f$. @fig:mfn-distribution shows $f$ and $\lambda_f$.

::: figure fig:mfn-distribution {fig=n6-mfn-distribution width=0.95}
Left: the function $f$ on $[0, 1]$, with a flat piece at height $1$ on $[\frac12, \frac34]$. Right: its distribution function $\lambda_f(t) = m\{f > t\}$. It decreases, it is continuous from the right, and it jumps down by $\frac14$ at $t = 1$, the height of the flat piece.
:::

::: proposition prop:mfn-distribution-function
The function $\lambda_f$ is decreasing and continuous from the right on $[0, \infty)$. If $\lambda_f(t_0) < \infty$ for some $t_0$, then $\lambda_f(t) \to \mu\{|f| = \infty\}$ as $t \to \infty$.
:::

::: proof
If $s < t$ then $\{|f| > t\} \subseteq \{|f| > s\}$, so $\lambda_f(t) \le \lambda_f(s)$. Fix $t$. As $n$ increases, the sets $\{|f| > t + \frac1n\}$ increase, and their union is $\{|f| > t\}$. By continuity from below in @thm:salg-continuity, $\lambda_f(t + \frac1n) \to \lambda_f(t)$. Since $\lambda_f$ is decreasing, this gives continuity from the right. For the last claim, the sets $\{|f| > n\}$ with $n \ge t_0$ decrease, the first has finite measure, and their intersection is $\{|f| = \infty\}$. Continuity from above finishes the proof.
:::

The jumps of $\lambda_f$ come from the flat pieces of $|f|$: $\lambda_f$ jumps at $t$ exactly when $\mu\{|f| = t\} > 0$, and then the jump is $\mu\{|f| = t\}$ (@exr:mfn-distribution-jumps).

::: check chk:mfn-image
1. Let $T(x) = 2x$ on $[0, 1]$ with Lebesgue measure. Find $T_*m([0, 1])$ and $T_*m([1, 2])$.
2. Let $\mu = \delta_0 + \delta_1$ on $\mathbb{R}$ and $T(x) = x^2 - x$. Find $T_*\mu$.
3. Find $\lambda_f$ for $f = \mathbf{1}_{[0, 1]} + 2 \cdot \mathbf{1}_{[1, 4]}$ on $\mathbb{R}$ with Lebesgue measure.
:::
