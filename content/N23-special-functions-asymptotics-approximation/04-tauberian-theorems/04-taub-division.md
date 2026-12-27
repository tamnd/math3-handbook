---
title: Division on a compact set of frequencies
---

## Kernels with transforms of compact support

Wiener's theorem starts from a mean $k * h$ and needs other means $g * h$, for a bounded measurable function $h$ and for $k, g \in L^1(\mathbb{R})$. If $g = k * u$ with $u \in L^1(\mathbb{R})$, then $g * h = u * (k * h)$, and we know enough. So the question is: which functions $g$ in $L^1(\mathbb{R})$ are of the form $k * u$? For the transforms the equation is $\hat g = \hat k \hat u$, so we must divide by $\hat k$ and stay among the transforms of functions in $L^1(\mathbb{R})$. This section does the division when $\hat g$ is 0 outside a compact interval. First we need functions whose transforms are triangles and trapezoids.

::: definition def:taub-fejer-kernel (Fejér kernel on the line) {lean="none: Mathlib has no Fejér kernel"}
For $\lambda > 0$ let
$$ F_\lambda(x) = \lambda \Big( \frac{\sin \pi \lambda x}{\pi \lambda x} \Big)^2 \quad (x \ne 0) , \qquad F_\lambda(0) = \lambda . $$
:::

This is the analog on $\mathbb{R}$ of the [[fejer-kernel]] on the circle. It satisfies
$$ F_\lambda \ge 0 , \qquad \int_{\mathbb{R}} F_\lambda \, dx = 1 , \qquad \hat F_\lambda(\xi) = \max \Big( 0, 1 - \frac{|\xi|}{\lambda} \Big) . $$ {#eq:taub-triangle}
For the proof let $\Delta(x) = \max(0, 1 - |x|)$. This is the convolution of the indicator of $[-\frac12, \frac12]$ with itself. So its transform is $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2 = F_1(\xi)$, by @ex:ftr-four and @thm:ftr-convolution. Both $\Delta$ and $F_1$ are integrable, even and continuous, and inversion (@thm:ftr-inversion) gives $\hat F_1 = \Delta$. Then $F_\lambda(x) = \lambda F_1(\lambda x)$ has the transform $\Delta(\xi/\lambda)$ by @prop:ftr-rules. The integral of $F_\lambda$ is $\hat F_\lambda(0) = 1$.

Let $g \in L^1(\mathbb{R})$. The transform of $F_\lambda * g$ is $\hat F_\lambda \hat g$, and it is 0 outside $[-\lambda, \lambda]$. For large $\lambda$ this function is close to $g$:
$$ \lVert F_\lambda * g - g \rVert_1 \to 0 \qquad (\lambda \to \infty) . $$ {#eq:taub-fejer-approximation}
Indeed $F_\lambda$ has the integral 1, so by @thm:fub-tonelli the norm is at most
$$ \int F_\lambda(y) \, \lVert g(\cdot - y) - g \rVert_1 \, dy = \int F_1(y) \, \Big\lVert g \Big( \cdot - \frac y\lambda \Big) - g \Big\rVert_1 \, dy . $$
The norm under the integral is at most $2 \lVert g \rVert_1$, and it tends to 0 for each $y$ by @prop:lsp-translation. Dominated convergence (@thm:mct-dominated) ends the proof.

The transform of $F_\lambda$ is 1 only at one point. For a division we need a transform that is 1 on a whole interval. For $r > 0$ let
$$ V_r = 2 F_{2r} - F_r , \qquad V_{r, \xi_0}(x) = e^{2\pi i x \xi_0} V_r(x) . $$ {#eq:taub-trapezoid}
The first is the analog of the [[vallee-poussin-kernel]]. From @eq:taub-triangle we see that $\hat V_r(\xi) = 1$ for $|\xi| \le r$, that $\hat V_r(\xi) = 0$ for $|\xi| \ge 2r$, and that $\hat V_r$ is linear in between (@fig:taub-trapezoid). The transform of $V_{r, \xi_0}$ is $\hat V_r(\xi - \xi_0)$, the same trapezoid around $\xi_0$. Moreover $\lVert V_{r, \xi_0} \rVert_1 = \lVert V_r \rVert_1 \le 3$ for each $r$, and $V_r(x) = r V_1(rx)$.

::: figure fig:taub-trapezoid {fig=n23-taub-trapezoid width=0.8}
The triangle $\hat F_r$ (dotted), the triangle $2 \hat F_{2r}$ (dashed), and their difference $\hat V_r$ (solid). The trapezoid is 1 on $[-r, r]$ and 0 outside $[-2r, 2r]$.
:::

## The transform is nearly constant near a point

The function $\hat k$ is continuous, so on a short interval around $\xi_0$ it is close to the constant $\hat k(\xi_0)$. We need this in a stronger sense, in the norm of $L^1$ and not only for the values of the transforms.

::: lemma lem:taub-local (A narrow trapezoid) {lean="none: Mathlib has no kernels with trapezoids as Fourier transforms"}
Let $k \in L^1(\mathbb{R})$ and $\xi_0 \in \mathbb{R}$. Then
$$ \lVert k * V_{r, \xi_0} - \hat k(\xi_0) V_{r, \xi_0} \rVert_1 \to 0 \qquad (r \to 0+) . $$
:::

::: proof
For $x \in \mathbb{R}$ we have
$$ (k * V_{r, \xi_0})(x) - \hat k(\xi_0) V_{r, \xi_0}(x) = \int k(y) \, e^{2\pi i (x - y) \xi_0} \big( V_r(x - y) - V_r(x) \big) \, dy . $$
Let $\omega(a) = \int |V_1(x - a) - V_1(x)| \, dx$. Since $V_r(x) = r V_1(rx)$, the integral of $|V_r(x - y) - V_r(x)|$ over $x$ is $\omega(ry)$. By @thm:fub-tonelli the norm in the lemma is at most $\int |k(y)| \, \omega(ry) \, dy$. Here $\omega \le 6$, and $\omega(ry) \to 0$ as $r \to 0+$ for each $y$ by @prop:lsp-translation. So dominated convergence with the bound $6 |k|$ gives the limit 0.
:::

The proof uses that $V_r$ becomes wide and flat as $r \to 0$. A wide function changes little when it is shifted, and $k * V_r$ is a mean of shifted copies.

## The division

::: lemma lem:taub-division (Wiener's division lemma) {lean="none: Mathlib has no division theorem for Fourier transforms of integrable functions"}
Let $A \ge 0$, and let $g \in L^1(\mathbb{R})$ with $\hat g(\xi) = 0$ for $|\xi| > A$.

1. Let $k \in L^1(\mathbb{R})$ with $\hat k(\xi) \ne 0$ for all $\xi \in [-A, A]$. Then there is $u \in L^1(\mathbb{R})$ with $g = k * u$.
2. Let $\mathcal{K} \subseteq L^1(\mathbb{R})$ be a set such that for each $\xi \in [-A, A]$ there is $k \in \mathcal{K}$ with $\hat k(\xi) \ne 0$. Then there are finitely many functions $k_1, \dots, k_J \in \mathcal{K}$ and $u_1, \dots, u_J \in L^1(\mathbb{R})$ with $g = k_1 * u_1 + \dots + k_J * u_J$.
:::

::: proof
Part 1 is part 2 for the set $\mathcal{K} = \{k\}$, with $u = u_1 + \dots + u_J$. We prove part 2. First we divide near one point by a geometric series. Then we cover $[-A, A]$ by finitely many short intervals and cut $g$ into pieces.

*Step 1. Let $\hat k(\xi_0) \ne 0$. There is $r > 0$ such that each $G \in L^1(\mathbb{R})$ with $\hat G = 0$ outside $[\xi_0 - r, \xi_0 + r]$ is of the form $G = k * u$ with $u \in L^1(\mathbb{R})$.* Let $V = V_{r, \xi_0}$ and
$$ w = V - \frac{1}{\hat k(\xi_0)} \, k * V . $$
By @lem:taub-local we can choose $r$ with $q = \lVert w \rVert_1 < 1$. Let $w^{*n}$ be the convolution of $n$ copies of $w$, and let
$$ E = G + w * G + w^{*2} * G + w^{*3} * G + \cdots . $$
The norm of the term with $w^{*n}$ is at most $q^n \lVert G \rVert_1$ (@prop:lsp-young-convolution). So the series converges in $L^1(\mathbb{R})$ (@thm:lsp-riesz-fischer), and $E = G + w * E$. For the transforms this says $(1 - \hat w) \hat E = \hat G$, where $|\hat w| \le q < 1$.

For $|\xi - \xi_0| \le r$ we have $\hat V(\xi) = 1$, so $1 - \hat w(\xi) = \hat k(\xi) / \hat k(\xi_0)$, and $\hat k(\xi) \hat E(\xi) = \hat k(\xi_0) \hat G(\xi)$. For $|\xi - \xi_0| > r$ we have $\hat G(\xi) = 0$, so $\hat E(\xi) = 0$, and the same equation holds. Let $u = E / \hat k(\xi_0)$. Then $k * u$ and $G$ have the same transform, so $k * u = G$ by @cor:ftr-injective.

*Step 2.* If $A = 0$, then $\hat g$ is continuous and 0 except perhaps at one point. So $\hat g = 0$ and $g = 0$, and we take $J = 1$, $u_1 = 0$. Let $A > 0$. For each $c \in [-A, A]$ choose $k_c \in \mathcal{K}$ with $\hat k_c(c) \ne 0$, and let $r_c$ be the number $r$ of step 1 for $k_c$ and $\xi_0 = c$. The open intervals with the centers $c$ and the half lengths $\frac12 r_c$ cover the compact set $[-A, A]$. So finitely many of them cover it, with the centers $c_1, \dots, c_J$. Choose an integer $N \ge 1$ such that $\eta = \frac AN$ is at most $\frac12 r_{c_j}$ for each $j$.

For $m = -N, \dots, N$ let $G_m = \big( e^{2\pi i x m \eta} F_\eta \big) * g$. Its transform is
$$ \hat G_m(\xi) = \max \Big( 0, 1 - \frac{|\xi - m \eta|}{\eta} \Big) \, \hat g(\xi) . $$ {#eq:taub-pieces}
For $|\xi| \le A$ the point $\xi$ lies between two neighbors $m\eta$ and $(m + 1)\eta$. The two triangles there have the sum 1, and all others are 0 (@fig:taub-division). So $\sum_m \hat G_m = \hat g$, and $\sum_m G_m = g$ by @cor:ftr-injective.

Each point $m \eta$ lies in one of the chosen intervals, so $|m \eta - c_j| < \frac12 r_{c_j}$ for some $j = j(m)$. Then $\hat G_m$ is 0 outside $[c_j - r_{c_j}, c_j + r_{c_j}]$, because $\eta \le \frac12 r_{c_j}$. By step 1, $G_m = k_{c_j} * v_m$ with $v_m \in L^1(\mathbb{R})$. We add over $m$ and collect the terms with the same $j$. This gives the claim with $k_j = k_{c_j}$ and $u_j = \sum_{j(m) = j} v_m$.
:::

::: figure fig:taub-division {fig=n23-taub-division width=0.85}
The division for $\hat k(\xi) = \frac{2}{1 + 4\pi^2 \xi^2}$ (thick) and a transform $\hat g$ (thin) that is 0 outside $[-A, A]$ with $A = \frac12$. The triangles below have the centers $m\eta$ with $\eta = \frac A4$, and their sum is 1 on $[-A, A]$. Each product of $\hat g$ with a triangle is divided by $\hat k$ separately.
:::

This is **Wiener's division lemma**. It is related to [[wiener-lemma]] of N7, and the geometric series is the same idea. Wiener's lemma is about the circle. It says that $1/f$ has an absolutely convergent Fourier series if $f$ has one and has no zero, so one can divide everywhere at once. On the line this is impossible. The transform $\hat k$ tends to 0 at infinity by @thm:ftr-riemann-lebesgue, so $1/\hat k$ is not bounded. The space $L^1(\mathbb{R})$ has no unit for the convolution, and the constant 1 is not a transform. Therefore the lemma asks that $\hat g$ is 0 outside a compact interval.

::: example ex:taub-exponential (Division by the transform of $e^{-|x|}$)
Let $k(x) = e^{-|x|}$. Its transform $\hat k(\xi) = \frac{2}{1 + 4 \pi^2 \xi^2}$ has no zero (@ex:ftr-four). To divide by $\hat k$ is to multiply by $\frac12 (1 + 4 \pi^2 \xi^2)$, and this is a differential operator. If $g$ has two continuous derivatives and $g, g', g''$ are integrable, then $g = k * u$ with
$$ u = \tfrac12 (g - g'') . $$
So here $\hat g$ need not have compact support. But some condition is needed. For $g(x) = e^{-2|x|}$ we have $\hat g(\xi) = \frac{1}{1 + \pi^2 \xi^2}$ and
$$ \frac{\hat g(\xi)}{\hat k(\xi)} = \frac{1 + 4 \pi^2 \xi^2}{2 (1 + \pi^2 \xi^2)} = 2 - \frac{3}{2 (1 + \pi^2 \xi^2)} \to 2 \qquad (|\xi| \to \infty) . $$
No $u \in L^1(\mathbb{R})$ has this transform, by @thm:ftr-riemann-lebesgue. After smoothing the division works: $F_\lambda * g = k * u_\lambda$ with $u_\lambda = 2 F_\lambda - \frac32 F_\lambda * g$. As $\lambda \to \infty$, $F_\lambda * g \to g$ in $L^1(\mathbb{R})$, while $u_\lambda$ does not converge in $L^1(\mathbb{R})$.
:::

::: check chk:taub-division
1. What is $\hat V_r \big( \frac{3r}{2} \big)$?
2. Let $k$ be the indicator of $[0, 1]$. For which $A$ can we use part 1 of @lem:taub-division?
3. Where does step 1 of the proof use that $\hat G = 0$ outside $[\xi_0 - r, \xi_0 + r]$?
:::
