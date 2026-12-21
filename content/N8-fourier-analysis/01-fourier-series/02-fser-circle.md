---
title: Functions on the circle
---

A function with the period $2\pi$ is fixed by its values on any interval of length $2\pi$. It is cleaner to view it as a function on a space where the period is built in. This section sets up that space, its measure and its spaces $L^p$.

## The circle and its measure

Let $\mathbb{T} = \mathbb{R} / 2\pi\mathbb{Z}$, the real line with two numbers identified when they differ by a multiple of $2\pi$. The map $\theta \mapsto e^{i \theta}$ identifies $\mathbb{T}$ with the circle group $\{z \in \mathbb{C} : |z| = 1\}$ of N6. A function on $\mathbb{T}$ is the same as a function on $\mathbb{R}$ with the period $2\pi$, and we use both views. @fig:fser-circle shows one function in both.

::: figure fig:fser-circle {fig=n8-fser-circle width=0.9}
The function $f(\theta) = 1 + 0.5 \cos \theta + 0.3 \sin 2\theta$. Left: on $[-\pi, \pi]$, where the two end values agree, $f(-\pi) = f(\pi) = 0.5$. Right: on the circle, drawn as the radius $1 + 0.4 f(\theta)$ in the direction $e^{i \theta}$. The two end points of the interval become one point of the circle.
:::

A function $f$ on $\mathbb{T}$ is continuous when it is continuous as a periodic function on $\mathbb{R}$. For a function on $[-\pi, \pi]$ this asks for continuity on the interval and $f(-\pi) = f(\pi)$. The space of the continuous functions on $\mathbb{T}$ is $C(\mathbb{T})$, with the norm $\lVert f \rVert_\infty = \sup |f|$. A function is $C^k$ on $\mathbb{T}$ when its periodic extension has $k$ continuous derivatives on $\mathbb{R}$.

The measure on $\mathbb{T}$ is $d\theta / 2\pi$: a set $E \subseteq [-\pi, \pi)$ has the measure $m(E)/2\pi$, so the whole circle has the measure $1$. By @prop:rmk-haar-examples, arc length is a Haar measure on the circle group (see @fig:rmk-haar-circle), and our measure is arc length divided by $2\pi$. So it is invariant under rotation. For integrals this means that any interval of length $2\pi$ gives the same value:
$$ \frac{1}{2\pi} \int_{a}^{a + 2\pi} f(\theta) \, d\theta = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) \, d\theta , \qquad \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta - a) \, d\theta = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) \, d\theta , $$ {#eq:fser-shift}
for $f$ integrable on $[-\pi, \pi]$ and extended with the period $2\pi$. For the first, write $a = 2\pi k + b$ with $-\pi \le b < \pi$, so the integral runs over $[b, b + 2\pi]$. The part over $[\pi, b + 2\pi]$ equals the part over $[-\pi, b]$, by the substitution $\theta \mapsto \theta - 2\pi$. The second follows from the first by the substitution $\theta \mapsto \theta + a$.

## The spaces $L^p(\mathbb{T})$

For $1 \le p < \infty$, $L^p(\mathbb{T})$ is the space of the measurable functions with the period $2\pi$ and
$$ \lVert f \rVert_p = \Big( \frac{1}{2\pi} \int_{-\pi}^{\pi} |f(\theta)|^p \, d\theta \Big)^{1/p} < \infty , $$
with functions equal almost everywhere identified. $L^\infty(\mathbb{T})$ has the essential supremum. As spaces of functions on $[-\pi, \pi]$ these are the spaces $L^p[-\pi, \pi]$ of N6. Only the norm carries the factor $\frac{1}{2\pi}$, so each is a Banach space, and $C(\mathbb{T})$ is dense in each for $p < \infty$.

Since the measure has the mass $1$, the norms increase with $p$ (@prop:lsp-inclusions):
$$ \lVert f \rVert_1 \le \lVert f \rVert_2 \le \lVert f \rVert_\infty . $$
So $L^\infty(\mathbb{T}) \subseteq L^2(\mathbb{T}) \subseteq L^1(\mathbb{T})$. The largest space $L^1(\mathbb{T})$ is where the Fourier coefficients make sense. The space $L^2(\mathbb{T})$ has the inner product $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f} g$. By @thm:hilb-trig-complete, the functions $e_n(\theta) = e^{i n \theta}$, $n \in \mathbb{Z}$, form a complete orthonormal system of it.

## Translation

For $a \in \mathbb{R}$ and $f$ on $\mathbb{T}$, the translate $f(\theta - a)$ is again a function on $\mathbb{T}$. By @eq:fser-shift it has the same norm in each $L^p(\mathbb{T})$. Translation is continuous in $L^p$ for $p < \infty$, as on $\mathbb{R}^n$.

::: lemma lem:fser-translation (Continuity of translation on the circle)
Let $1 \le p < \infty$ and $f \in L^p(\mathbb{T})$. Then $\lVert f(\cdot - a) - f \rVert_p \to 0$ as $a \to 0$.
:::

::: proof
Let $F$ be equal to the periodic function $f$ on $[-2\pi, 2\pi]$ and $0$ outside. Then $F \in L^p(\mathbb{R})$, since $\int |F|^p = 2 \int_{-\pi}^{\pi} |f|^p$. Let $|a| \le \pi$. For $\theta \in [-\pi, \pi]$ the point $\theta - a$ lies in $[-2\pi, 2\pi]$, so $f(\theta - a) = F(\theta - a)$ and $f(\theta) = F(\theta)$. With $\tau_h F(x) = F(x + h)$ as in N6,
$$ \lVert f(\cdot - a) - f \rVert_p^p = \frac{1}{2\pi} \int_{-\pi}^{\pi} |F(\theta - a) - F(\theta)|^p \, d\theta \le \frac{1}{2\pi} \lVert \tau_{-a} F - F \rVert_{L^p(\mathbb{R})}^p . $$
The right side tends to $0$ as $a \to 0$, by @prop:lsp-translation.
:::

::: pitfall
The lemma fails for $p = \infty$. Let $f$ be the square wave and $0 < a < \pi$. On $(0, a)$ the translate $f(\theta - a)$ is $-1$ while $f(\theta) = 1$, so $\lVert f(\cdot - a) - f \rVert_\infty = 2$ for every such $a$. In the sup norm only the continuous functions have continuous translation, since a continuous function on $\mathbb{T}$ is uniformly continuous.
:::

::: check chk:fser-circle
1. Which of $\theta^2$, $e^\theta$, $\cos(\theta / 2)$ and $|\sin \theta|$, given on $[-\pi, \pi]$, extend to continuous functions on $\mathbb{T}$?
2. Find $\lVert f \rVert_1$, $\lVert f \rVert_2$ and $\lVert f \rVert_\infty$ for the square wave and for the triangle wave $|\theta|$.
3. For the square wave and $0 < a < \pi$, find $\lVert f(\cdot - a) - f \rVert_1$. Check that it tends to $0$ as $a \to 0$.
:::
