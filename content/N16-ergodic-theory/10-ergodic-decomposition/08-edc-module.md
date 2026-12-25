---
title: Functions of the factor as scalars
---

Chapter 11 uses linear algebra in which the functions of the factor play the role of the numbers. The spaces are standard, $\pi$ is a factor map, $\mathcal{Y} = \pi^{-1}\mathcal{C}$ and $\lambda = \mu \times_{\mathcal{Y}} \mu$. The functions are complex.

For $f, g \in L^2(\mu)$ the product $f \overline{g}$ is integrable. The function $\mathbb{E}[f \overline{g} \mid \mathcal{Y}]$ is the **conditional scalar product** of $f$ and $g$. Its value at $x$ is the scalar product in $L^2(\mu_x)$, and its integral is $\langle f, g \rangle$. For a bounded $\mathcal{Y}$-measurable $h$ we have $\mathbb{E}[h f \overline{g} \mid \mathcal{Y}] = h \, \mathbb{E}[f \overline{g} \mid \mathcal{Y}]$, so $h$ is a scalar.

::: proposition prop:edc-conditional-cs (Conditional inequality of Cauchy and Schwarz)
Let $\mathcal{Y}$ be a sub-σ-algebra of any probability space, and let $f, g \in L^2(\mu)$. Then almost everywhere
$$ \big\lvert \mathbb{E}[f \overline{g} \mid \mathcal{Y}] \big\rvert^2 \le \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}] \; \mathbb{E}[\lvert g \rvert^2 \mid \mathcal{Y}] . $$ {#eq:edc-cs}
:::

::: proof
Write $a = \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}]$, $b = \mathbb{E}[\lvert g \rvert^2 \mid \mathcal{Y}]$ and $c = \mathbb{E}[f \overline{g} \mid \mathcal{Y}]$. For each complex number $s$, almost everywhere
$$ 0 \le \mathbb{E}[\lvert f - s g \rvert^2 \mid \mathcal{Y}] = a - 2 \operatorname{Re}(\overline{s} c) + \lvert s \rvert^2 b . $$
One null set is enough for all $s$ with rational real and imaginary parts. The right side is continuous in $s$, so outside this null set it is at least $0$ for all $s \in \mathbb{C}$. Take such a point. If $b > 0$, put $s = \frac cb$. This gives $a - \frac{\lvert c \rvert^2}{b} \ge 0$. If $b = 0$, then $2 \operatorname{Re}(\overline{s} c) \le a$ for all $s$, so $c = 0$.
:::

As for numbers, the triangle inequality for $f \mapsto \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}]^{1/2}$ follows.

A function of two points of one fiber acts on each fiber like a matrix.

::: definition def:edc-convolution (Convolution over a factor)
Let $H$ be a bounded measurable function on $X \times X$, and let $f \in L^2(\mu)$. Then
$$ (H * f)(x) = \int H(x, x') \, f(x') \, d\mu_x(x') . $$ {#eq:edc-convolution}
:::

Only the values of $H$ on $X \times_Y X$ matter. For $H = 1$ we get $\mathbb{E}[f \mid \mathcal{Y}]$. For the map of @ex:edc-skew over its first coordinate and $H = e^{2\pi i(y - y')}$, the function $H * f$ is $e^{2\pi i y} \int_0^1 f(x, t) \, e^{-2\pi i t} \, dt$, one term of a Fourier series on each circle.

::: proposition prop:edc-convolution (Rules for the convolution)
Let $\lVert H \rVert_\infty$ be the norm of $H$ in $L^\infty(\lambda)$.

1. $H * f$ is defined almost everywhere and measurable, and $\lvert H * f \rvert^2 \le \lVert H \rVert_\infty^2 \, \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}]$. Changes of $H$ on a null set of $\lambda$ and of $f$ on a null set of $\mu$ change $H * f$ only on a null set.
2. $H * (hf) = h \, (H * f)$ almost everywhere for each bounded $\mathcal{Y}$-measurable $h$.
3. If $T$ and $S$ are invertible, then $U(H * f) = \big( H \circ (T \times T) \big) * (Uf)$ almost everywhere.
:::

::: proof
*Part 1.* We have $f \in L^2(\mu_x)$ for almost every $x$. If $H = 0$ almost everywhere for $\lambda$, then $\int \int \lvert H(x, x') \rvert \, d\mu_x(x') \, d\mu(x) = 0$ by @prop:edc-relative. So for almost every $x$ we have $H(x, x') = 0$ for $\mu_x$-almost every $x'$, and $H * f = 0$. For $f$ use part 1 of @lem:edc-constant. So we may suppose $\lvert H \rvert \le \lVert H \rVert_\infty$ everywhere. The inequality of Cauchy and Schwarz in $L^2(\mu_x)$ gives the bound. For $H = 1_{A \times B}$ and bounded $f$ the function is $1_A(x) \int_B f \, d\mu_x$, which is measurable. The π-λ theorem and uniform limits give all bounded $H$. A general $f$ is a limit of bounded functions $f 1_{\{\lvert f \rvert \le n\}}$, with dominated convergence in $L^1(\mu_x)$.

*Part 2.* For almost every $x$ we have $h(x') = h(x)$ for $\mu_x$-almost every $x'$, by @lem:edc-constant.

*Part 3.* By @thm:edc-disintegration $\mu_{Tx} = T_*\mu_x$ for almost every $x$. So $(H * f)(Tx) = \int H(Tx, Tx') \, f(Tx') \, d\mu_x(x')$.
:::

The last two results are about a kernel $H$ that is invariant under $T \times T$.

::: lemma lem:edc-kernel-detects (A kernel finds a function)
Let $T$ and $S$ be invertible and $T$ ergodic. Let $H$ be bounded with $H \circ (T \times T) = H$ almost everywhere for $\lambda$, and suppose that $H$ is not equal almost everywhere to a constant. Then some bounded $g$ has $F = H * g - \mathbb{E}[H * g \mid \mathcal{Y}] \ne 0$. Moreover $F = H' * g$ for a bounded $H'$ with $H' \circ (T \times T) = H'$ almost everywhere.
:::

::: proof
Let $k(x') = \int H(z, x') \, d\mu_{x'}(z)$. For almost every $x$ we have $\mu_z = \mu_x$ for $\mu_x$-almost every $z$ (@lem:edc-constant). So by Fubini's theorem
$$ \mathbb{E}[H * g \mid \mathcal{Y}](x) = \int \int H(z, x') \, g(x') \, d\mu_x(x') \, d\mu_x(z) = \int k(x') \, g(x') \, d\mu_x(x') . $$
So $F = H' * g$ with $H'(x, x') = H(x, x') - k(x')$, and $\lvert H' \rvert \le 2 \lVert H \rVert_\infty$ almost everywhere. For almost every $x'$, part 4 of @thm:edc-disintegration and the invariance of $H$ give
$$ k(Tx') = \int H(Tz, Tx') \, d\mu_{x'}(z) = \int H(z, x') \, d\mu_{x'}(z) = k(x') . $$
So $H'$ is invariant too. Since $T$ is ergodic, $k$ is constant almost everywhere.

Suppose that $H' * g = 0$ for all bounded $g$. Take for $g$ a countable set of continuous functions that is dense in $C(K)$, where $K$ is a compact metric space that contains $X$. For almost every $x$ then $\int H'(x, x') g(x') \, d\mu_x(x') = 0$ for all these $g$, so $H'(x, x') = 0$ for $\mu_x$-almost every $x'$. By @prop:edc-relative $H = k(x')$ almost everywhere for $\lambda$. This is a constant, against the hypothesis.
:::

Without the invariance the lemma is false. For $H(x, x') = k(x')$ the function $H * g = \mathbb{E}[k g \mid \mathcal{Y}]$ belongs to the factor for each $g$.

::: lemma lem:edc-kernel-compact (The orbit is almost finite on each fiber)
Let $T$ and $S$ be invertible, let $H$ be bounded with $H \circ (T \times T) = H$ almost everywhere for $\lambda$, let $g$ be bounded, $F = H * g$ and $0 < \varepsilon < 1$.

1. There are a set $B \in \mathcal{Y}$ with $\mu(B) > 1 - \varepsilon$ and bounded functions $g_1, \dots, g_r$ such that for almost every $x \in B$
$$ \min_{j \le r} \lVert U^n F - g_j \rVert_{L^2(\mu_x)} < \varepsilon \qquad \text{for all } n \in \mathbb{Z} . $$ {#eq:edc-net}
2. If $T$ is ergodic, there are such functions for which @eq:edc-net holds for almost every $x \in X$.
:::

::: proof
*Part 1.* Let $\lvert g \rvert \le c$ with $c > 0$. Finite sums $K(x, x') = \sum_{i \le s} a_i(x) \, b_i(x')$ with bounded $a_i, b_i$ are dense in $L^2(\lambda)$. Choose one with $\int \lvert H - K \rvert^2 \, d\lambda < \frac{\varepsilon^3}{4c^2}$. Let $q(x) = \int \int \lvert H - K \rvert^2 \, d\mu_x \, d\mu_x$ and $B = \{ q \le \frac{\varepsilon^2}{4c^2} \}$. The function $q$ is $\mathcal{Y}$-measurable, and $\int q \, d\mu = \int \lvert H - K \rvert^2 \, d\lambda$. So $\mu(B) > 1 - \varepsilon$ by Markov's inequality.

By part 3 of @prop:edc-convolution $U^n F = H * (U^n g)$. For $x \in B$ and $\lvert f \rvert \le c$, the inequality of Cauchy and Schwarz gives $\lVert (H - K) * f \rVert_{L^2(\mu_x)}^2 \le c^2 q(x) \le \frac{\varepsilon^2}4$. So for almost every $x \in B$ and all $n$, the function $U^n F$ has at most the distance $\frac\varepsilon2$ from $K * (U^n g) = \sum_i a_i \, \mathbb{E}[b_i \, U^n g \mid \mathcal{Y}]$. The coefficients are constant for $\mu_x$, and they have a bound that depends only on $c$ and the $b_i$. So the vector of the coefficients lies in a bounded set of $\mathbb{C}^s$. This set has a finite net $v^{(1)}, \dots, v^{(r)}$ so fine that $g_j = \sum_i v^{(j)}_i a_i$ has the claimed property.

*Part 2.* For almost every $x$ there is a least $m(x) \ge 0$ with $T^{m(x)} x \in B$, by ergodicity. Up to null sets $m$ is $\mathcal{Y}$-measurable, so it is constant for almost every $\mu_x$. Replace $g_j$ by $g'_j(x) = g_j(T^{m(x)} x)$. With $m = m(x)$, @eq:edc-fiber-norm gives $\lVert U^n F - g'_j \rVert_{L^2(\mu_x)} = \lVert U^{n - m} F - g_j \rVert_{L^2(\mu_{T^m x})}$, and for some $j$ this is less than $\varepsilon$.
:::

::: check chk:edc-module
1. Let $\mathcal{Y} = \{\emptyset, X\}$. What do @eq:edc-cs and @eq:edc-convolution say?
2. Let $\mathcal{Y} = \mathcal{B}$. What is $H * f$?
3. Let $H = e^{2\pi i (y - y')}$ and take the map $(x, y) \mapsto (x + \alpha, y + x)$ of @ex:edc-skew. Show that $H$ is invariant, and find $g$ with $H * g = e^{2\pi i y}$.
:::
