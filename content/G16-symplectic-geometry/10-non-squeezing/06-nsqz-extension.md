---
title: The extension of the Hamiltonian
---

We want a critical point of the action with a positive value. The function $H$ has compact support, so far from the origin its action has no control. This section replaces $H$ by a function $K$ that grows like a quadratic form. It then proves two estimates that make a saddle visible.

In this section and the next two, $n \ge 1$, $m > \pi$ and $H$ are as in @thm:nsqz-periodic. We make choices one after the other, and each of them depends only on earlier ones. The list at the end of the section repeats them in order.

## Preparations

*The number $\varepsilon$.* Choose $\varepsilon$ with $0 < \varepsilon < \pi$ and $\pi + \varepsilon < m$. This is possible since $m > \pi$.

*The point.* Let $H = m$ near the point $z_0$. The cylinder $Z(1)$ is connected and contains $0$ and $z_0$. By @thm:darb-transitive there is a symplectomorphism $\psi$ of $Z(1)$ with $\psi(0) = z_0$. It is the identity outside a compact subset of $Z(1)$, so it extends to $\mathbb{R}^{2n}$ by the identity. The function $H \circ \psi$ has all properties of $H$, and it is $m$ near $0$. By the computation in @eq:nsqz-carry the map $\psi$ carries the orbits of $H \circ \psi$ to the orbits of $H$, with the same time. So it is enough to prove @thm:nsqz-periodic for $H \circ \psi$. We write $H$ for this function from now on. Take $\delta$ with $0 < \delta \le 1$ and $H = m$ for $|z| < \delta$.

*The quadratic form.* For $M > 0$ let
$$ q(z) = |z_1|^2 + \frac1{M^2}\sum_{j = 2}^n|z_j|^2 = \sum_{j = 1}^n\mu_j|z_j|^2 , \qquad \mu_1 = 1 , \quad \mu_2 = \dots = \mu_n = \frac1{M^2} . $$ {#eq:nsqz-q}
On the compact support of $H$ the number $|z_1|^2$ has a maximum less than $1$, and the other coordinates are bounded. So we can choose $M \ge 2$ such that the support of $H$ lies in $\{ q < 1 \}$. The set $\{ q < 1 \}$ is a long ellipsoid in $Z(1)$. In the notation of @eq:slin-ellipsoid it is $E(\pi, \pi M^2, \dots, \pi M^2)$.

## The new function

*The function $f$.* Let $h$ be the step of @lem:pou-step, and let
$$ f(s) = m + (\pi + \varepsilon)\int_1^s h\Bigl(\frac{v - 1}{\ell}\Bigr)dv , \qquad \ell = 2\Bigl(\frac m{\pi + \varepsilon} - 1\Bigr) > 0 . $$ {#eq:nsqz-f}
It is smooth, with $f = m$ for $s \le 1$ and $0 \le f' \le \pi + \varepsilon$. For $s \ge 1 + \ell$ the slope is $\pi + \varepsilon$. Since $h(t) + h(1 - t) = 1$, the integral of $h(\frac{v - 1}\ell)$ from $1$ to $1 + \ell$ is $\frac\ell2$. So $f(1 + \ell) = m + (\pi + \varepsilon)\frac\ell2 = (\pi + \varepsilon)(1 + \ell)$, by the choice of $\ell$. The difference $f(s) - (\pi + \varepsilon)s$ does not rise, and it is $0$ for $s \ge 1 + \ell$. So
$$ f(s) \ge (\pi + \varepsilon)s \ \text{ for } s \ge 1 , \qquad f(s) = (\pi + \varepsilon)s \ \text{ for } s \ge 1 + \ell . $$ {#eq:nsqz-f-bounds}
Here the condition $m > \pi + \varepsilon$ is necessary. If $m < \pi + \varepsilon$, then a function with $f(1) = m$ and $f' \le \pi + \varepsilon$ stays below the line $(\pi + \varepsilon)s$ for all $s \ge 1$. @fig:nsqz-extension shows $f$ and the line.

::: figure fig:nsqz-extension {fig=g16-nsqz-extension width=0.95}
The extended function for $m = 3.5$ and $\varepsilon = .2$. (a) The graph of $K$ over $q$ along the axis of $z_1$. For $q < 1$ it is $m - H$, blue, and for $q > 1$ it is $f(q)$, orange. The dashed line is $\pi q$. (b) The part near $q = 1$. There $f$ lies above the line $(\pi + \varepsilon)q$, thin, and joins it at $q = 1 + \ell$.
:::

*The function $K$.* Put
$$ K(z) = \begin{cases} m - H(z) & \text{if } q(z) \le 1 , \\ f(q(z)) & \text{if } q(z) \ge 1 . \end{cases} $$ {#eq:nsqz-extended-function}
Near the set $\{ q = 1 \}$ we have $H = 0$. So on an open neighborhood of $\{ q \ge 1 \}$ both $f(q)$ and $K$ agree, and $K$ is smooth.

::: lemma lem:nsqz-bounds (Four properties of $K$) {lean="none: depends on the smooth step and the cutoff functions of this volume"}
Let $C = m/\delta^4 + 2\pi$. For all $z \in \mathbb{R}^{2n}$:

1. $K(z) \ge 0$;
2. $K(z) \le C|z|^4$;
3. $K(z) \ge (\pi + \varepsilon)(q(z) - 1)$;
4. $\nabla K(z) = 2(\pi + \varepsilon)(\mu_1z_1, \dots, \mu_nz_n) + b(z)$, where $b$ is a smooth map with compact support.
:::

::: proof
*Part 1.* For $q \le 1$ this is $H \le m$. For $q \ge 1$ we have $f \ge m > 0$.

*Part 2.* If $|z| < \delta$, then $q(z) \le |z|^2 < 1$ and $K(z) = m - m = 0$. If $|z| \ge \delta$ and $q(z) \le 1$, then $K(z) \le m \le m|z|^4/\delta^4$, since $H \ge 0$. If $q(z) \ge 1$, then $|z|^2 \ge q(z) \ge 1$. By $f' \le \pi + \varepsilon < 2\pi$ we get $K(z) \le m + 2\pi q(z) \le m|z|^4 + 2\pi|z|^4 \le C|z|^4$.

*Part 3.* For $q \le 1$ the right side is at most $0$, and we use part 1. For $q \ge 1$ this follows from @eq:nsqz-f-bounds.

*Part 4.* For $q \ge 1 + \ell$ we have $K = (\pi + \varepsilon)q$, and its gradient is the first term. So $b$ is $0$ outside the compact set $\{ q \le 1 + \ell \}$.
:::

## Orbits outside have no positive action

::: lemma lem:nsqz-outside (Action outside) {lean="none: Mathlib has no action functional on loops"}
Let $x$ be a smooth loop with $x' = X_K(x)$. If $x$ is constant, or if $q(x(t)) \ge 1$ for some $t$, then $\Phi(x) \le 0$.
:::

::: proof
If $x$ is constant, then $\Phi(x) = -K(x) \le 0$ by @lem:nsqz-bounds.

Otherwise we may move the time such that $q_0 = q(x(0)) \ge 1$. On an open set that contains $\{ q \ge 1 \}$ we have $K = f(q)$. There the equation $x' = -i\nabla K(x)$ says that $x_j' = -2if'(q(x))\mu_jx_j$ for each $j$. Put
$$ y_j(t) = e^{-2if'(q_0)\mu_jt}\,x_j(0) . $$ {#eq:nsqz-outside-orbits}
The coordinates turn with different speeds, but no $|y_j|$ changes. So $q(y(t)) = q_0 \ge 1$ for all $t$, and $y$ solves the same equation. By uniqueness $x = y$. Now $\langle ix', x\rangle = \sum_j2f'(q_0)\mu_j|x_j|^2 = 2f'(q_0)q_0$. By @lem:nsqz-action
$$ \Phi(x) = f'(q_0)q_0 - f(q_0) \le (\pi + \varepsilon)q_0 - f(q_0) \le 0 . $$
The last step is @eq:nsqz-f-bounds.
:::

::: corollary cor:nsqz-enough (What remains to be shown) {lean="none: Mathlib has no action functional on loops"}
If there is a smooth loop $x$ with $x' = X_K(x)$ and $\Phi(x) > 0$, then @thm:nsqz-periodic holds for $H$.
:::

::: proof
By @lem:nsqz-outside $x$ is not constant, and $q(x(t)) < 1$ for all $t$. On the open set $\{ q < 1 \}$ we have $K = m - H$, so $X_K = -X_H$. Let $y(t) = x(-t)$. Then $y'(t) = -X_K(x(-t)) = X_H(y(t))$. So $y$ is an orbit of $H$ with the period $1$, and it is not constant.
:::

## Two estimates

Let $e(t) = (e^{-2\pi it}, 0, \dots, 0)$. It lies in $E_N^+$ for each $N \ge 1$, and $\lVert e \rVert^2 = 2\pi$. Let
$$ S_0 = \frac{\pi}{2C} , \qquad \beta = \frac{\pi^2}{4C} , \qquad \nu = \min\Bigl(\varepsilon, \frac12, \frac{\pi + \varepsilon}{M^2}\Bigr) , \qquad \rho = \sqrt{\frac{\pi + \varepsilon}{\nu}} . $$ {#eq:nsqz-constants}
The sphere $\Gamma_N$ and the half ball $\Sigma_N$ are the sets
$$ \begin{aligned} \Gamma_N &= \Bigl\{ x \in E_N^+ : \sum_{k = 1}^{N}k|x_k|^2 = S_0 \Bigr\} , \\ \Sigma_N &= \bigl\{ y + se : y \in E_N^- \oplus E^0 ,\ \lVert y \rVert \le \rho ,\ 0 \le s \le \rho \bigr\} . \end{aligned} $$ {#eq:nsqz-gamma-sigma}
The first is the sphere of the radius $\sqrt{2\pi S_0}$ in $E_N^+$. The second lies in the space $E_N^- \oplus E^0 \oplus \mathbb{R}e$. Its boundary $\partial\Sigma_N$ in this space consists of the points with $s = 0$, $s = \rho$ or $\lVert y \rVert = \rho$. The word *half ball* is a picture for this product of a ball and an interval.

::: lemma lem:nsqz-linking-values (Values on the sphere and on the half ball) {lean="none: depends on the extended function of this section"}
For each $N \ge 1$:

1. $\Phi \ge \beta > 0$ on $\Gamma_N$;
2. $\Phi \le 0$ on $\partial\Sigma_N$;
3. $\Phi \le \pi\rho^2$ on $\Sigma_N$.
:::

::: proof
*Part 1.* Let $x \in \Gamma_N$. By @eq:nsqz-quadratic-part, by part 2 of @lem:nsqz-bounds and by @lem:nsqz-l4,
$$ \Phi(x) \ge \pi S_0 - C\int|x|^4\,dt \ge \pi S_0 - CS_0^2 = \frac{\pi^2}{2C} - \frac{\pi^2}{4C} = \beta . $$

*Parts 2 and 3.* Let $x = y + se \in \Sigma_N$ with $y = y^- + y_0$. The quadratic part of $\Phi$ is $\pi s^2 - \frac12\lVert y^- \rVert^2$. Since $K \ge 0$, we get $\Phi(x) \le \pi s^2 \le \pi\rho^2$, which is part 3. If $s = 0$, the same estimate gives $\Phi(x) \le 0$.

It remains to look at the points with $s = \rho$ or $\lVert y \rVert = \rho$. The form $q$ is a sum over the coordinates $z_j$ with the weights $\mu_j$. Terms with different $k$ are orthogonal in each coordinate, so there are no mixed terms:
$$ \int q(x(t))\,dt = \sum_{k}q(x_k) \ge s^2 + q(y_0) \ge s^2 + \frac{|y_0|^2}{M^2} . $$ {#eq:nsqz-no-mixed}
With part 3 of @lem:nsqz-bounds,
$$ \begin{aligned} \Phi(x) &\le \pi s^2 - \tfrac12\lVert y^- \rVert^2 - (\pi + \varepsilon)\Bigl(s^2 + \frac{|y_0|^2}{M^2} - 1\Bigr) \\ &= -\varepsilon s^2 - \tfrac12\lVert y^- \rVert^2 - \frac{\pi + \varepsilon}{M^2}|y_0|^2 + (\pi + \varepsilon) \\ &\le -\nu\bigl(s^2 + \lVert y \rVert^2\bigr) + (\pi + \varepsilon) . \end{aligned} $$ {#eq:nsqz-far-part}
If $s = \rho$ or $\lVert y \rVert = \rho$, then the last line is at most $-\nu\rho^2 + (\pi + \varepsilon) = 0$.
:::

The slope $\pi + \varepsilon$ is used here: a quadratic form of the slope $\pi$ would only cancel the term $\pi s^2$, and nothing would push $\Phi$ below $0$ for large $s$. So $m > \pi$ gives room for a function that beats the action of the loop $e$.

::: example ex:nsqz-constants (The constants for one function)
Let $n = 2$ and $m = 3.5$. Let $H$ be a function of $|z|$ that is $3.5$ for $|z| \le \frac12$ and $0$ for $|z|^2 \ge .9$, and that falls between. Take $\varepsilon = .2$, $\delta = \frac12$ and $M = 2$. Then $\pi + \varepsilon = 3.3416$ and $\ell = .0948$. Further $C = 56 + 2\pi = 62.28$, $S_0 = .0252$ and $\beta = .0396$. The least of the three numbers in $\nu$ is $\varepsilon = .2$, so $\rho^2 = 16.71$ and $\pi\rho^2 = 52.49$. So we look for a critical value between $.0396$ and $52.49$. The estimates are generous. They only need to be positive and finite, and free of $N$.
:::

## The order of the choices

The given objects are $n$, $m$ and $H$. The choices are:

1. $\varepsilon$ with $0 < \varepsilon < \pi$ and $\pi + \varepsilon < m$;
2. the map $\psi$, and then $\delta \le 1$ with $H = m$ for $|z| < \delta$;
3. $M \ge 2$, such that the support of $H$ lies in $\{ q < 1 \}$;
4. $\ell$ and $f$ by @eq:nsqz-f, which fix $K$ and the map $b$;
5. $C$ from $m$ and $\delta$, then $S_0$ and $\beta$ from $C$;
6. $\rho$ from $\varepsilon$ and $M$;
7. the numbers $\kappa$ and $B_0$ of @sec:nsqz-linking, from $\varepsilon$, $M$ and $b$;
8. $N \ge 1$, which is arbitrary, and which goes to infinity in @sec:nsqz-limit.

No number in the first seven lines depends on $N$. No estimate needs a large $N$.

::: check chk:nsqz-extension
1. Which part of @lem:nsqz-bounds uses $H \ge 0$, and which uses $H \le m$?
2. Let $n = 1$. Which loops are the orbits of period $1$ of $K$ with $q \ge 1 + \ell$?
3. Why is $\Phi$ not at most $0$ on all of $\Sigma_N$?
4. Find $\beta$ if $m = 4$ and $\delta = 1$. Can $\delta = 1$ occur for a function $H$ as in @thm:nsqz-periodic?
:::
