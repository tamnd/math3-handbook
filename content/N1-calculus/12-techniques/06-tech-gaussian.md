---
title: The Gaussian integral
---

The bell curve $y = e^{-x^2}$ is the shape of the normal distribution of probability. Its antiderivatives have no formula, as @sec:tech-table said. Yet the whole area under it has a closed form: it is $\sqrt \pi$. @fig:tech-gaussian shows the area. The usual proof squares the integral and passes to polar coordinates in the plane, which needs integrals in two variables. We give a proof with one variable. It uses an integral that depends on a parameter $t$, and differentiates it with respect to $t$.

::: figure fig:tech-gaussian {fig=n1-gaussian width=0.9}
The bell curve $y = e^{-x^2}$ on $[-3, 3]$, with the region under it shaded. The whole area is $\sqrt \pi \approx 1.77245$. The part over $[-3, 3]$ is about $1.77241$, so the two tails beyond $\pm 3$ add less than $10^{-4}$. The dashed curve $e^{-x}$ lies above the bell curve for $x \ge 1$ and bounds the right tail.
:::

The integral converges. On $[0, 1]$ the function is continuous, and on $[1, \infty)$ it is at most $e^{-x}$, as in part 1 of @ex:tech-comparisons. So $\int_0^\infty e^{-x^2} \, dx$ converges, and since $e^{-x^2}$ is even, so does $\int_{-\infty}^{0}$, with the same value.

## Differentiation under the integral sign

Let $h(t, x)$ be a function of two real variables. For a fixed $x$, write $\dot h(t, x)$ and $\ddot h(t, x)$ for the first and the second derivative of the function $t \mapsto h(t, x)$. The following lemma lets us differentiate $\int_a^b h(t, x) \, dx$ with respect to $t$ inside the integral. Its hypothesis on $\ddot h$ is strong, but it is easy to check in our application.

::: lemma lem:tech-differentiate-under (Differentiation under the integral sign)
Let $J$ be an open interval, and let $h : J \times [a, b] \to \mathbb{R}$. Suppose that

1. for each $x \in [a, b]$, the function $t \mapsto h(t, x)$ is twice differentiable on $J$;
2. for each $t \in J$, the functions $x \mapsto h(t, x)$ and $x \mapsto \dot h(t, x)$ are continuous on $[a, b]$;
3. there is a constant $M$ with $\lvert \ddot h(t, x) \rvert \le M$ for all $t \in J$ and $x \in [a, b]$.

Then $H(t) = \int_a^b h(t, x) \, dx$ is differentiable on $J$, with $H'(t) = \int_a^b \dot h(t, x) \, dx$.
:::

::: proof
Fix $t \in J$ and $x \in [a, b]$, and let $s \ne 0$ with $t + s \in J$. Let $g(\tau) = h(\tau, x)$. By the mean value theorem (@thm:mean-value) there is a $\tau$ between $t$ and $t + s$ with $g(t + s) - g(t) = s \, g'(\tau)$. The derivative $g'$ has the derivative $g''$ with $\lvert g'' \rvert \le M$, so $\lvert g'(\tau) - g'(t) \rvert \le M \lvert \tau - t \rvert \le M \lvert s \rvert$ by @prop:mvt-lipschitz. Thus
$$ \big\lvert h(t + s, x) - h(t, x) - s \, \dot h(t, x) \big\rvert = \lvert s \rvert \, \lvert g'(\tau) - g'(t) \rvert \le M s^2 . $$
This holds for each $x \in [a, b]$. The three functions of $x$ are continuous, so they are integrable, and the order property of @thm:integral-properties gives
$$ \Big\lvert H(t + s) - H(t) - s \int_a^b \dot h(t, x) \, dx \Big\rvert \le M s^2 (b - a) . $$
We divide by $\lvert s \rvert$. The difference quotient $\frac{H(t + s) - H(t)}{s}$ differs from $\int_a^b \dot h(t, x) \, dx$ by at most $M \lvert s \rvert (b - a)$, which tends to 0 as $s \to 0$.
:::

::: lean lem:tech-differentiate-under
:::

## The value of the integral

::: theorem thm:gaussian-integral (The Gaussian integral)
$$ \int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt \pi . $$ {#eq:tech-gaussian}
:::

::: proof
For a real $t$ let
$$ G(t) = \Big( \int_0^t e^{-x^2} \, dx \Big)^2 , \qquad H(t) = \int_0^1 \frac{e^{-t^2 (1 + x^2)}}{1 + x^2} \, dx . $$
We show that $G + H$ is constant, and then we let $t \to \infty$.

By the first form of the fundamental theorem (@thm:ftc-first) and the chain rule, $G'(t) = 2 e^{-t^2} \int_0^t e^{-x^2} \, dx$.

For $H$, let $h(t, x) = e^{-t^2 (1 + x^2)}/(1 + x^2)$. By @thm:exp-derivative and the chain rule,
$$ \dot h(t, x) = -2t \, e^{-t^2 (1 + x^2)} , \qquad \ddot h(t, x) = \big( 4t^2 (1 + x^2) - 2 \big) e^{-t^2 (1 + x^2)} . $$
On $J = (-T, T)$ and for $x \in [0, 1]$ we have $\lvert \ddot h \rvert \le 8T^2 + 2$, since the exponential factor is at most 1. The other hypotheses of @lem:tech-differentiate-under hold, because $h$ and $\dot h$ are built from continuous functions. Since $T$ is arbitrary, the lemma gives for each real $t$
$$ H'(t) = -2t \int_0^1 e^{-t^2} e^{-t^2 x^2} \, dx = -2 e^{-t^2} \int_0^1 t \, e^{-(tx)^2} \, dx = -2 e^{-t^2} \int_0^t e^{-u^2} \, du . $$
The last step is the substitution $u = tx$ (@cor:ftc-linear-substitution) for $t \ne 0$, and both sides are 0 for $t = 0$. So $G'(t) + H'(t) = 0$ for all $t$, and $G + H$ is constant by @prop:zero-derivative-constant. At $t = 0$ we get
$$ G(t) + H(t) = G(0) + H(0) = 0 + \int_0^1 \frac{dx}{1 + x^2} = \arctan 1 = \frac\pi4 , $$
with $\arctan 1 = \pi/4$ from Chapter 16.

Now let $t \to \infty$. Since $e^{-t^2 (1 + x^2)} \le e^{-t^2}$, we have $0 \le H(t) \le e^{-t^2} \cdot \frac\pi4$, which tends to 0. So $G(t) \to \frac\pi4$. The integral $\int_0^t e^{-x^2} \, dx$ is positive for $t > 0$, and it is $\sqrt{G(t)}$, which tends to $\frac{\sqrt \pi}{2}$ by the continuity of the square root. Thus $\int_0^\infty e^{-x^2} \, dx = \frac{\sqrt \pi}{2}$. By symmetry the integral over $(-\infty, 0]$ has the same value, and the sum is $\sqrt \pi$.
:::

The function $H$ is the trick of the proof. At $t = 0$ it is a known integral, and as $t \to \infty$ it vanishes. In between, the sum $G + H$ does not change. The volume on calculus in several variables gives the proof with polar coordinates, where $\big( \int e^{-x^2} \, dx \big)^2$ becomes the integral of $e^{-(x^2 + y^2)}$ over the plane.

::: example ex:tech-normal-density (The normal density)
The density of the standard normal distribution is $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$. For $b > 0$, the substitution $x = \sqrt 2 \, u$ (@cor:ftc-linear-substitution) gives $\int_0^b e^{-x^2/2} \, dx = \sqrt 2 \int_0^{b/\sqrt 2} e^{-u^2} \, du$. As $b \to \infty$, this tends to $\sqrt 2 \cdot \frac{\sqrt \pi}{2}$. So $\int_{-\infty}^{\infty} e^{-x^2/2} \, dx = \sqrt{2\pi}$, and $\int_{-\infty}^{\infty} \varphi = 1$. The total probability is 1, as it must be. The volume on probability builds on this.
:::

::: example ex:tech-gaussian-numbers (How large is the tail?)
The tail beyond 3 is small. For $x \ge 3$ we have $x^2 \ge 3x$, so by @prop:improper-comparison
$$ \int_3^\infty e^{-x^2} \, dx \le \int_3^\infty e^{-3x} \, dx = \frac{e^{-9}}{3} \approx 4.1 \times 10^{-5} . $$
So $\int_{-3}^{3} e^{-x^2} \, dx$ differs from $\sqrt \pi$ by less than $8.3 \times 10^{-5}$. The true difference is about $3.9 \times 10^{-5}$.
:::

::: check chk:tech-gaussian
1. Compute $\int_{-\infty}^{\infty} e^{-4x^2} \, dx$.
2. Compute $\int_0^\infty x e^{-x^2} \, dx$ with an antiderivative. Why is this integral easier than @eq:tech-gaussian?
3. In the proof of @thm:gaussian-integral, where do we use that $t$ may be negative, and could the proof avoid it?
:::
