---
title: A map that keeps each circle
---

Let $T(x, y) = (x, y + x)$ on the torus $\mathbb{T}^2$. It is a [[skew-product|skew product]] of the identity with rotations, so it keeps Lebesgue measure $m$ (@prop:mps-skew). Each circle $\{x\} \times \mathbb{T}$ is mapped to itself, and there $T$ is the rotation by $x$ (@fig:edc-opening). The system is not ergodic: the set $[0, \frac12) \times \mathbb{T}$ is invariant and has the measure $\frac12$.

For irrational $x$ the rotation by $x$ is uniquely ergodic (@thm:erg-rotation). So for each continuous $f$ and each $y$
$$ A_N f(x, y) = \frac1N \sum_{n = 0}^{N - 1} f(x, y + nx) \to \int_0^1 f(x, t) \, dt \qquad (x \notin \mathbb{Q}) . $$ {#eq:edc-opening}
The limit is not the integral of $f$ over the torus. It is the mean of $f$ over the circle of the starting point. For rational $x$ an orbit is finite, and the limit is the mean over the orbit. But the rational circles together have the measure $0$.

What is the σ-algebra $\mathcal{I}$ of the invariant sets here? For continuous $f$, @thm:bkh-birkhoff and @eq:edc-opening show that $\mathbb{E}[f \mid \mathcal{I}](x, y) = \int_0^1 f(x, t) \, dt$ almost everywhere. This is a function of $x$. The continuous functions are dense in $L^1(m)$, and conditional expectation is a contraction there (@prop:cexp-contraction). So $\mathbb{E}[f \mid \mathcal{I}]$ is almost everywhere a function of $x$ for each integrable $f$. Take $f = 1_A$ with $A \in \mathcal{I}$: up to a null set, $A$ is a union of circles.

So the system is a family of ergodic rotations, one for almost every $x$, and the measure $m$ is the mean of the measures $\delta_x \times m$ on the circles:
$$ m(A) = \int_0^1 (\delta_x \times m)(A) \, dx . $$ {#eq:edc-circles}
Here $\delta_x$ is the [[dirac-measure|Dirac measure]], and the second $m$ is Lebesgue measure on the circle.

For a general system we know only the σ-algebra $\mathcal{I}$. Its sets need not come with coordinates, and a single part has the measure $0$ as a rule. Is every system still put together from ergodic systems in this way?

The answer is yes for standard spaces. First we make a measure on the part of $x$ from the numbers $\mathbb{E}[f \mid \mathcal{I}](x)$. This works for each σ-algebra $\mathcal{Y} \subseteq \mathcal{B}$. Then the pointwise ergodic theorem shows that almost all of these measures are ergodic.

::: check chk:edc-opening
1. For the map of this section, what are the limits of the averages of $f(x, y) = \cos 2\pi(y + 3x)$ for irrational $x$ and for $x = 0$?
2. Let $g(x, y) = x$. What is $\mathbb{E}[g \mid \mathcal{I}]$?
3. Is there a point $(x, y)$ whose orbit is dense in the torus?
:::
