---
title: Wiener's Tauberian theorem
---

## The theorem

Let $h$ be a bounded measurable function on $\mathbb{R}$, with real or complex values, and let $k \in L^1(\mathbb{R})$. The convolution $(k * h)(x) = \int k(x - y) h(y) \, dy$ exists for each $x$. If $h(x) \to c$ as $x \to \infty$, then $(k * h)(x) = \int k(y) h(x - y) \, dy \to c \int k = c \hat k(0)$ by dominated convergence. Wiener's theorem goes from one kernel to all others.

::: theorem thm:taub-wiener (Wiener's Tauberian theorem) {lean="none: Mathlib has no Tauberian theorem of Wiener for integrable functions on the real line"}
Let $k \in L^1(\mathbb{R})$ with $\hat k(\xi) \ne 0$ for all $\xi \in \mathbb{R}$, let $h \colon \mathbb{R} \to \mathbb{C}$ be bounded and measurable, and let $c \in \mathbb{C}$. If
$$ (k * h)(x) \to c \, \hat k(0) \qquad (x \to \infty) , $$
then $(g * h)(x) \to c \, \hat g(0)$ as $x \to \infty$ for each $g \in L^1(\mathbb{R})$.
:::

::: proof
This is @cor:taub-wiener-family for the set $\mathcal{K} = \{k\}$. We prove the corollary directly, and its proof does not use the theorem.
:::

::: corollary cor:taub-wiener-family (Wiener's theorem for a family of kernels) {lean="none: Mathlib has no Tauberian theorem of Wiener for integrable functions on the real line"}
Let $\mathcal{K} \subseteq L^1(\mathbb{R})$ be a set such that for each $\xi \in \mathbb{R}$ there is $k \in \mathcal{K}$ with $\hat k(\xi) \ne 0$. Let $h \colon \mathbb{R} \to \mathbb{C}$ be bounded and measurable, and let $c \in \mathbb{C}$. If $(k * h)(x) \to c \, \hat k(0)$ as $x \to \infty$ for each $k \in \mathcal{K}$, then $(g * h)(x) \to c \, \hat g(0)$ as $x \to \infty$ for each $g \in L^1(\mathbb{R})$.
:::

::: proof
The plan has four lines.

- We subtract $c$ from $h$, so that all limits become 0.
- If $\hat g$ is 0 outside a compact interval, then $g$ is a sum of functions $k * u$ by the division lemma.
- For $g = k * u$ the claim follows from $g * h = u * (k * h)$.
- A general $g$ is the limit of the functions $F_\lambda * g$ in $L^1(\mathbb{R})$, and $h$ is bounded.

*Step 1.* The function $h - c$ is bounded, and $(k * (h - c))(x) = (k * h)(x) - c \hat k(0)$. So we can replace $h$ by $h - c$, and we assume that $c = 0$. Let $|h| \le M$.

*Step 2. The claim for $g = k * u$ with $k \in \mathcal{K}$ and $u \in L^1(\mathbb{R})$.* The integral of $|k(y - z) u(z) h(x - y)|$ over $y$ and $z$ is at most $M \lVert k \rVert_1 \lVert u \rVert_1$. So we can change the order of integration (@thm:fub-fubini) and get $(g * h)(x) = \int u(z) \, (k * h)(x - z) \, dz$. For each $z$ the factor $(k * h)(x - z)$ tends to 0 as $x \to \infty$, and it is bounded by $M \lVert k \rVert_1$. By @thm:mct-dominated the integral tends to 0.

*Step 3. The claim for $g$ with $\hat g = 0$ outside some $[-A, A]$.* By part 2 of @lem:taub-division, $g$ is a finite sum of functions $k_j * u_j$ with $k_j \in \mathcal{K}$. Step 2 applies to each of them.

*Step 4. General $g$.* Let $\varepsilon > 0$. By @eq:taub-fejer-approximation there is $\lambda$ with $\lVert F_\lambda * g - g \rVert_1 \le \varepsilon$. The transform of $F_\lambda * g$ is 0 outside $[-\lambda, \lambda]$, so step 3 applies to it. Since $|(g * h)(x) - ((F_\lambda * g) * h)(x)| \le M \varepsilon$ for all $x$, the upper limit of $|(g * h)(x)|$ as $x \to \infty$ is at most $M \varepsilon$. This holds for each $\varepsilon > 0$.
:::

This is **Wiener's Tauberian theorem**. The condition on $\hat k$ cannot be left out, not even at a single point.

::: example ex:taub-zero (A kernel with a zero of its transform)
Let $k$ be the indicator of $[0, 1]$. Then $(k * h)(x) = \int_{x-1}^{x} h(y) \, dy$ is the mean of $h$ over the last unit of time. The transform is
$$ \hat k(\xi) = \int_0^1 e^{-2\pi i x \xi} \, dx = e^{-\pi i \xi} \, \frac{\sin \pi \xi}{\pi \xi} , $$
and it is 0 at each integer $\xi \ne 0$. Let $h(x) = e^{2 \pi i x}$. This function is bounded, and $k * h = 0$, because each mean is over a full period. But for $g \in L^1(\mathbb{R})$ with $\hat g(1) \ne 0$ we have $(g * h)(x) = \hat g(1) e^{2\pi i x}$, and this has no limit.

The real part $\cos 2\pi x$ is bounded, uniformly continuous and hence slowly decreasing. So the mean over intervals of length 1 does not control even such a smooth function. If we also know the means over intervals of length $\sqrt2$, then the family form applies. The transform of the indicator of $[0, \sqrt2]$ is 0 only at the points $\frac{m}{\sqrt2}$ with integers $m \ne 0$, and none of them is an integer.
:::

## Translates of one function

The theorem has an equivalent form without $h$. It is about the translates $k(\cdot - y)$ of one function.

::: theorem thm:taub-closure (Wiener's theorem on translates) {lean="none: Mathlib has no theorem of Wiener on the closed span of translates in L^1"}
Let $k \in L^1(\mathbb{R})$. The finite linear combinations of the translates $k(\cdot - y)$, $y \in \mathbb{R}$, with complex coefficients are dense in $L^1(\mathbb{R})$ if and only if $\hat k(\xi) \ne 0$ for all $\xi \in \mathbb{R}$.
:::

::: proof
*A zero prevents density.* Let $\hat k(\xi_0) = 0$. The transform of $k(\cdot - y)$ is $e^{-2\pi i y \xi} \hat k(\xi)$, so the transform of each linear combination $v$ is 0 at $\xi_0$. For $g(x) = e^{2\pi i x \xi_0} F_1(x)$ we have $\hat g(\xi_0) = 1$. Hence $1 = |\hat g(\xi_0) - \hat v(\xi_0)| \le \lVert g - v \rVert_1$ for each $v$.

*Without a zero the combinations are dense.* Let $g \in L^1(\mathbb{R})$ and $\varepsilon > 0$. By @eq:taub-fejer-approximation and @lem:taub-division there is $u \in L^1(\mathbb{R})$ with $\lVert g - k * u \rVert_1 \le \varepsilon$. By @thm:lsp-dense there is a step function $v$ with $\lVert u - v \rVert_1 \le \varepsilon$, and then $\lVert k * u - k * v \rVert_1 \le \varepsilon \lVert k \rVert_1$. So it is enough to approximate $k * v$ for the indicator $v$ of an interval $[a, b)$. Divide it into $n$ intervals $[y_{j-1}, y_j)$ of the length $\frac{b - a}{n}$. Then
$$ (k * v)(x) - \sum_{j=1}^{n} \frac{b - a}{n} \, k(x - y_j) = \sum_{j=1}^{n} \int_{y_{j-1}}^{y_j} \big( k(x - y) - k(x - y_j) \big) \, dy . $$
By @thm:fub-tonelli the norm in $L^1(\mathbb{R})$ is at most $(b - a) \sup \{ \lVert k(\cdot - z) - k \rVert_1 : |z| \le \frac{b - a}{n} \}$. This tends to 0 as $n \to \infty$ by @prop:lsp-translation.
:::

Chapter 11 of N7 states this theorem without a proof, and it derives the Tauberian theorem from it (@sec:gelf-tauberian). The way there goes through the maximal ideals of a [[banach-algebra]]. In $L^2(\mathbb{R})$ the question is much easier, and the answer is different: $\hat k$ may have zeros, if they form a set of measure 0 (@exr:taub-closure-l2).

## Pitt's form

Wiener's theorem gives the limits of all means of $h$. For the limit of $h$ itself we use short means, and we need that $h$ does not fall quickly.

::: theorem thm:taub-pitt (Pitt's theorem) {lean="none: Mathlib has no Tauberian theorem of Wiener for integrable functions on the real line"}
Let $h \colon \mathbb{R} \to \mathbb{R}$ be bounded, measurable and slowly decreasing at $+\infty$, and let $c \in \mathbb{R}$. Suppose that one of these conditions holds.

1. There is $k \in L^1(\mathbb{R})$ with $\hat k(\xi) \ne 0$ for all $\xi \in \mathbb{R}$ and $(k * h)(x) \to c \, \hat k(0)$ as $x \to \infty$.
2. There is a set $\mathcal{K} \subseteq L^1(\mathbb{R})$ such that $(k * h)(x) \to c \, \hat k(0)$ as $x \to \infty$ for each $k \in \mathcal{K}$, and such that for each $\xi \in \mathbb{R}$ some $k \in \mathcal{K}$ has $\hat k(\xi) \ne 0$.

Then $h(x) \to c$ as $x \to \infty$.
:::

::: proof
Let $\varepsilon > 0$, and let $\delta$ and $X$ be as in @def:taub-slowly-decreasing. By @thm:taub-wiener or @cor:taub-wiener-family we know the limits for the kernels $\frac1\delta \mathbf{1}_{[-\delta, 0]}$ and $\frac1\delta \mathbf{1}_{[0, \delta]}$, which have the integral 1:
$$ \frac1\delta \int_x^{x + \delta} h(y) \, dy \to c , \qquad \frac1\delta \int_{x - \delta}^{x} h(y) \, dy \to c \qquad (x \to \infty) . $$
For $x \ge X$ and $x \le y \le x + \delta$ we have $h(x) \le h(y) + \varepsilon$. The mean over $y$ gives $h(x) \le \frac1\delta \int_x^{x+\delta} h \, dy + \varepsilon$, so the upper limit of $h$ is at most $c + \varepsilon$. For $x \ge X + \delta$ and $x - \delta \le y \le x$ we have $h(x) \ge h(y) - \varepsilon$. In the same way the lower limit of $h$ is at least $c - \varepsilon$. Since $\varepsilon$ is arbitrary, $h(x) \to c$.
:::

This is **Pitt's theorem**, in the form that we need. To use it for a concrete problem we check three things: $h$ is bounded, $h$ is slowly decreasing, and $\hat k$ has no zero. The first one is easy to forget.

::: pitfall pit:taub-bounded (An unbounded function)
Let $a_n = (-1)^n n$ and $h(u) = s(e^u)$ with $s(t) = \sum_{0 \le n \le t} a_n$. By @eq:taub-abel-convolution the Abel means are $k * h$ with a kernel $k$ whose transform has no zero, as we shall see in @prop:taub-abel-kernel. They tend to $-\frac14$. If Wiener's theorem held for this $h$, then the arithmetic means $\frac1t \int_0^t s(y) \, dy$ would tend to $-\frac14$ too. But they come close to $0$ and to $-\frac12$ again and again. The theorem does not apply, because $|h|$ is as large as $\frac12 e^u$.
:::

::: check chk:taub-wiener
1. Let $h$ be bounded and measurable, and let $\int_{\mathbb{R}} e^{-|x - y|} h(y) \, dy \to 6$ as $x \to \infty$. What is the limit of $\int_x^{x+1} h(y) \, dy$?
2. Let $h$ be bounded and uniformly continuous. Is a condition like "slowly decreasing" still needed to go from the means to $h(x) \to c$?
3. Which part of @thm:taub-closure shows that the translates of $\mathbf{1}_{[0, 1]}$ do not have dense linear combinations?
:::
