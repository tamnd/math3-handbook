---
title: Norms, tails and small sets
---

This section draws four consequences from @thm:hypc-main. The first two are about real functions of low degree. The last two are about a set $A \subseteq \{-1, 1\}^n$, with $\alpha = \mu(A)$ and its indicator $1_A$, with the values $0$ and $1$.

## Norms of polynomials

::: proposition prop:hypc-norms (Norms of a function of degree k) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $f : \{-1, 1\}^n \to \mathbb{R}$ have degree at most $k$.

1. For $2 \le q < \infty$, $\lVert f \rVert_q \le (q - 1)^{k/2} \lVert f \rVert_2$.
2. For $1 < p \le 2$, $\lVert f \rVert_2 \le (p - 1)^{-k/2} \lVert f \rVert_p$.
3. $\lVert f \rVert_2 \le e^k \lVert f \rVert_1$.
:::

::: proof
1. Let $\rho = 1/\sqrt{q - 1}$ and $g = \sum_S \rho^{-|S|} \hat{f}(S) \chi_S$. Then $T_\rho g = f$, and by Parseval's identity $\lVert g \rVert_2 \le \rho^{-k} \lVert f \rVert_2$. Part 1 of @thm:hypc-main with the pair $(2, q)$ gives $\lVert f \rVert_q = \lVert T_\rho g \rVert_q \le \lVert g \rVert_2 \le (q - 1)^{k/2} \lVert f \rVert_2$.
2. Let $p' = p/(p - 1) \ge 2$, so that $p' - 1 = 1/(p - 1)$. Hölder's inequality and part 1 with $q = p'$ give $\lVert f \rVert_2^2 = \mathbb{E}[f \cdot f] \le \lVert f \rVert_p \lVert f \rVert_{p'} \le \lVert f \rVert_p (p - 1)^{-k/2} \lVert f \rVert_2$. If $f \ne 0$, divide by $\lVert f \rVert_2$.
3. Let $f \ne 0$ and $0 < \varepsilon < 1$, and put $p = 1 + \varepsilon$ and $\theta = 2/p - 1 = (1 - \varepsilon)/(1 + \varepsilon)$. Write $\lvert f \rvert^p = \lvert f \rvert^{p \theta} \lvert f \rvert^{p (1 - \theta)}$ and apply Hölder's inequality with the exponents $1/(p \theta)$ and $2/(p (1 - \theta))$, which are conjugate since $p \theta + p (1 - \theta)/2 = 1$. This gives $\lVert f \rVert_p \le \lVert f \rVert_1^\theta \lVert f \rVert_2^{1 - \theta}$. With part 2,
$$ \lVert f \rVert_2 \le \varepsilon^{-k/2} \lVert f \rVert_1^\theta \lVert f \rVert_2^{1 - \theta} , \qquad \text{so} \qquad \lVert f \rVert_2 \le \exp\Big( \frac{k}{2} \cdot \frac{1 + \varepsilon}{1 - \varepsilon} \ln \frac{1}{\varepsilon} \Big) \lVert f \rVert_1 . $$
As $\varepsilon \to 1$, $\ln(1/\varepsilon)/(1 - \varepsilon) \to 1$, so the exponent tends to $k$.
:::

Part 3 says that the mean of $\lvert f \rvert$ is at least $e^{-k} \lVert f \rVert_2$. So a function of low degree cannot have nearly all its $L^2$ mass on a set whose probability is much smaller than $e^{-2k}$. The function $\prod_{i \le k} (1 + x_i) = 2^k \cdot 1_{\{x_1 = \dots = x_k = 1\}}$ has $\lVert f \rVert_1 = 1$ and $\lVert f \rVert_2 = 2^{k/2}$. So the best constant in part 3 lies between $\sqrt{2}^{\,k}$ and $e^k$. The lemma of Bonami by itself gives $3^k$ (@exr:hypc-three-k).

## Tails of polynomials

::: proposition prop:hypc-tail (Tails of a function of degree k) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $k \ge 1$, let $f : \{-1, 1\}^n \to \mathbb{R}$ have degree at most $k$ and $f \ne 0$, and let $t \ge (2e)^{k/2}$. Then
$$ \Pr\big[ \lvert f(x) \rvert \ge t \lVert f \rVert_2 \big] \le \exp\Big( -\frac{k}{2e} \, t^{2/k} \Big) . $$
:::

::: proof
Let $q = t^{2/k}/e$, so that $q \ge 2$ and $t = (e q)^{k/2}$. By Markov's inequality (@thm:markov-inequality) for $\lvert f \rvert^q$ and part 1 of @prop:hypc-norms,
$$ \Pr\big[ \lvert f \rvert \ge t \lVert f \rVert_2 \big] \le \frac{\lVert f \rVert_q^q}{t^q \lVert f \rVert_2^q} \le \Big( \frac{(q - 1)^{k/2}}{(e q)^{k/2}} \Big)^q \le e^{-k q/2} = \exp\Big( -\frac{k}{2e} t^{2/k} \Big) . $$
:::

For $k = 1$ the bound is $\exp(-t^2/(2e))$. Hoeffding's inequality (@thm:hoeffding) gives $2 \exp(-t^2/2)$ for a linear form, so the constant in the exponent is weaker, but the shape $e^{-c t^2}$ is the same. For $k = 2$ and $t = 30$ the bound is $e^{-30/e} \approx 1.6 \cdot 10^{-5}$. The inequality of Markov (@thm:markov-inequality) for $f^2$ gives only $1/t^2 \approx 1.1 \cdot 10^{-3}$. For each fixed $k$ the tail decays like $\exp(-c \, t^{2/k})$, faster than each power of $t$.

## Small sets under noise

A set $A$ of small measure $\alpha$ and a $\rho$-correlated pair $(x, y)$: how likely is it that both points lie in $A$? If $x$ and $y$ were independent, the answer would be $\alpha^2$. If $y = x$, it would be $\alpha$. For a subcube of codimension $m$, the set of points with $x_1 = \dots = x_m = 1$, the answer is $((1 + \rho)/4)^m$, since each of the $m$ coordinate pairs must be $(1, 1)$.

::: proposition prop:hypc-small-set (Small sets expand under noise) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $A \subseteq \{-1, 1\}^n$ with $\alpha = \mu(A)$, let $0 \le \rho \le 1$, and let $(x, y)$ be a $\rho$-correlated pair. Then
$$ \Pr[x \in A, \ y \in A] = \operatorname{Stab}_\rho[1_A] \le \alpha^{2/(1 + \rho)} . $$
So $\Pr[y \in A \mid x \in A] \le \alpha^{(1 - \rho)/(1 + \rho)}$ if $\alpha > 0$.
:::

::: proof
The first equality is @def:nstb-noise-operator for $f = 1_A$. For $\rho = 0$ the two points are independent, and both sides are $\alpha^2$. For $\rho > 0$ apply part 2 of @thm:hypc-main with $f = g = 1_A$ and $r = s = \rho$. Since $\lVert 1_A \rVert_{1 + \rho} = \alpha^{1/(1 + \rho)}$, it gives the bound $\alpha^{2/(1 + \rho)}$. Divide by $\alpha$ for the second form.
:::

This is the **small-set expansion** of the noisy cube. For $\rho < 1$ the exponent $(1 - \rho)/(1 + \rho)$ is positive. So if $A$ is small, the noisy copy of a point of $A$ leaves $A$ with probability close to $1$. The bound is exact at $\rho = 0$ and at $\rho = 1$. In between, the bound for a subcube of codimension $m$ is at most $e^{0.06 m}$ times the true value, by the calculation below with $m$ in place of $10$.

@fig:hypc-small-sets compares the two sides for $\alpha = 2^{-10}$. At $\rho = \frac{1}{2}$, $\operatorname{Stab}_\rho[1_A] \approx 5.50 \cdot 10^{-5}$ and the bound is $\approx 9.69 \cdot 10^{-5}$. With $\ln$ of the ratio as $10 \, g(1 + \rho)$, where $g(s) = 2 \ln 2 - 2 \ln 2/s - \ln s$, the largest ratio is at $s = 2 \ln 2$, that is $\rho \approx 0.386$, and it is $e^{10 \, g(2 \ln 2)} \approx 1.82$.

::: figure fig:hypc-small-sets {fig=d9-hypc-small-sets width=0.85}
For a subcube $A$ of codimension $10$, so $\alpha = 2^{-10}$: the base-$2$ logarithm of $\operatorname{Stab}_\rho[1_A] = ((1 + \rho)/4)^{10}$ (solid) and of the bound $\alpha^{2/(1 + \rho)}$ (dashed) of @prop:hypc-small-set, for $0 \le \rho \le 1$. The two curves meet at $\rho = 0$ and $\rho = 1$, and the bound is never more than $1.82$ times the true value.
:::

## The level-k inequality

A small set has little Fourier weight at the low levels, beyond the weight $\alpha^2$ at level $0$. Write $W^{\le k}[f] = \sum_{\lvert S \rvert \le k} \hat{f}(S)^2$.

::: proposition prop:hypc-level-k (The level-k inequality) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $k \ge 1$, and let $A \subseteq \{-1, 1\}^n$ with $0 < \alpha = \mu(A) \le e^{-k/2}$. Then
$$ W^{\le k}[1_A] \le \Big( \frac{2e}{k} \ln \frac{1}{\alpha} \Big)^k \alpha^2 . $$
:::

::: proof
Let $L = \ln(1/\alpha) \ge k/2$, and let $0 < \rho \le 1$. By @prop:nstb-stability and @prop:hypc-small-set,
$$ \rho^k \, W^{\le k}[1_A] \le \sum_{\lvert S \rvert \le k} \rho^{\lvert S \rvert} \hat{1}_A(S)^2 \le \operatorname{Stab}_\rho[1_A] \le \alpha^{2/(1 + \rho)} \le \alpha^{2 (1 - \rho)} , $$
since $1/(1 + \rho) \ge 1 - \rho$ and $\alpha \le 1$. So $W^{\le k}[1_A] \le \alpha^2 \exp(k \ln(1/\rho) + 2 \rho L)$. Take $\rho = k/(2L) \le 1$. Then the exponent is $k \ln(2L/k) + k$, and $\alpha^2 \exp(k \ln(2L/k) + k) = (2 e L/k)^k \alpha^2$.
:::

This is the **level-$k$ inequality**. For each $A$ the total weight is $\sum_S \hat{1}_A(S)^2 = \alpha$, which is much more than $\alpha^2$ when $\alpha$ is small. The inequality says that the levels up to $k$ carry only $\alpha^2$ times a power of $\ln(1/\alpha)$. For $k = 1$ it bounds $W^1[1_A] \le 2e \, \alpha^2 \ln(1/\alpha)$. The best constant there is $2$ in place of $2e$ (@exr:hypc-level-one-sharp), and by [@odonnell2014, Section 5.4] the Hamming balls show that $2$ cannot be lowered.

@fig:hypc-levels uses the balls of $101$ bits. For $t = 21$, a program gives $\alpha \approx 0.0230$ and $W^1[1_A] \approx 0.00297$, the bound $2e \alpha^2 \ln(1/\alpha) \approx 0.0109$, and $2 \alpha^2 \ln(1/\alpha) \approx 0.00400$. For $t = 1$, where $A$ is the set where the majority is $1$, $W^1[1_A] = \frac{1}{4} W^1[\mathrm{Maj}_{101}] \approx 0.160$.

::: figure fig:hypc-levels {fig=d9-hypc-levels width=0.85}
The weight $W^1[1_A]$ for the Hamming balls $A = \{x : x_1 + \dots + x_{101} \ge t\}$, with $t = 1, 5, 9, \dots, 41$ (dots), against $\alpha = \mu(A)$, on logarithmic scales. The dashed curve is the bound $2e \, \alpha^2 \ln(1/\alpha)$ of @prop:hypc-level-k with $k = 1$. The solid curve is $2 \alpha^2 \ln(1/\alpha)$. The dots come closer to the solid curve as $\alpha$ gets smaller.
:::

::: check chk:hypc-consequences

1. Use part 1 of @prop:hypc-norms to bound $\mathbb{E}[f^6]$ for $f$ of degree $2$ with $\mathbb{E}[f^2] = 1$.
2. Compute $\Pr[x \in A, \ y \in A]$ for the subcube $A = \{x_1 = x_2 = 1\}$ and $\rho = \frac{1}{2}$, and compare it with $\alpha^{2/(1 + \rho)}$.
3. Why does the proof of @prop:hypc-level-k need $\alpha \le e^{-k/2}$?
:::
