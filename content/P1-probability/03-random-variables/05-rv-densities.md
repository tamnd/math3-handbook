---
title: Densities
---

Throw a dart at a round board of radius 1, so that the point is uniform in the disc, and let $R$ be its distance to the centre. Each single value of $R$ has the probability 0, so a pmf is no help. But a short interval has a probability. The dart lands at a distance at most $r$ when it lands in the disc of radius $r$, so $F_R(r) = \frac{\pi r^2}{\pi} = r^2$ for $0 \le r \le 1$. The thin ring between the radii $r$ and $r + h$ has the probability
$$ F_R(r + h) - F_R(r) = 2rh + h^2 \approx 2r \cdot h . $$
So near $r$ the probability is about $2r$ per unit of length. The function $f(r) = 2r$ is a density of probability, in the way that mass per length is the density of a wire. A probability is then an integral of the density, as a mass is.

## Random variables with a density

::: definition def:density (Density)
A **density** of a random variable $X$ is a function $f : \mathbb{R} \to [0, \infty)$ that is Riemann integrable on each bounded interval, with
$$ F_X(x) = \int_{-\infty}^{x} f(t) \, dt \qquad \text{for each } x \in \mathbb{R} . $$
We write $f_X$ for a density of $X$, and say that $X$ has a density, or that $X$ is continuous. A density is also called a probability density.
:::

::: lean def:density
:::

The integral is an improper [[riemann-integral]] over a half-line (N1, Chapter 12). The function $f$ may also be unbounded near finitely many points, as long as the improper integrals converge. Letting $x \to \infty$ and using part 3 of @thm:cdf-properties gives $\int_{-\infty}^{\infty} f(t) \, dt = 1$.

::: proposition prop:rv-density-facts (Probabilities from a density)
Let $X$ have the density $f$. Then:

1. $\mathbb{P}(a < X \le b) = \int_a^b f(t) \, dt$ for all $a < b$;
2. $F_X$ is continuous, so $\mathbb{P}(X = x) = 0$ for each $x$, and the four intervals with the ends $a$ and $b$ all have the probability $\int_a^b f(t) \, dt$;
3. at each point $x$ where $f$ is continuous, $F_X$ is differentiable and $F_X'(x) = f(x)$.

Conversely, let $F$ be the distribution function of $X$. If $F$ is continuous, and differentiable with a continuous derivative except at finitely many points, then $f = F'$, with any values at those points, is a density of $X$.
:::

::: proof
1. By the definition, $F_X(b) - F_X(a) = \int_{-\infty}^{b} f - \int_{-\infty}^{a} f = \int_a^b f$.

2. For $h > 0$, part 1 gives $F_X(x + h) - F_X(x) = \int_x^{x + h} f$, and this tends to 0 as $h \to 0$, because an integral over a shrinking interval of an integrable function tends to 0 (N1, Chapter 11). The same holds from the left. So $F_X$ is continuous, and part 4 of @thm:cdf-properties gives $\mathbb{P}(X = x) = 0$. Adding or removing an end point then changes no probability.

3. This is the fundamental theorem of calculus (N1, Chapter 11), applied to $x \mapsto \int_{a}^{x} f(t) \, dt$ for any $a < x$.

For the converse, let the exceptional points be $c_1 < \cdots < c_m$. On each interval between them, $F$ has the continuous derivative $f$, so the fundamental theorem gives $F(y) - F(x) = \int_x^y f$ for $x < y$ in that interval. Both sides are continuous in $x$ and $y$, so the formula holds on the closed interval too, and adding the pieces gives it for all $x < y$. Let $x \to -\infty$: then $F(x) \to 0$, and so $F(y) = \int_{-\infty}^{y} f$.
:::

::: lean prop:rv-density-facts
:::

Part 1 says that a probability is an area under the graph of the density. @fig:rv-density-area shows it for the waiting time of @sec:rv-distribution-functions, whose distribution function $1 - e^{-t}$ has the derivative $e^{-t}$ for $t > 0$.

::: figure fig:rv-density-area {fig=p1-density-area width=1.0}
The waiting time $T$ with the density $f(t) = e^{-t}$ for $t \ge 0$. (a) The probability $\mathbb{P}(0.5 < T \le 1.5)$ is the shaded area $e^{-0.5} - e^{-1.5} \approx 0.383$. (b) The same number is the rise $F(1.5) - F(0.5)$ of the distribution function.
:::

::: example ex:rv-density-examples (Densities)
1. A point uniform in $[a, b]$, with $a < b$, has the density $f(x) = \frac{1}{b - a}$ on $[a, b]$ and $f(x) = 0$ elsewhere. This is the uniform distribution on $[a, b]$.
2. For $\lambda > 0$, the function $f(t) = \lambda e^{-\lambda t}$ for $t \ge 0$, and $f(t) = 0$ for $t < 0$, is a density with the distribution function $1 - e^{-\lambda t}$ for $t \ge 0$. This is the exponential distribution with the rate $\lambda$. The waiting time $T$ above has $\lambda = 1$.
3. The distance $R$ of the dart to the centre has $F_R(r) = r^2$ on $[0, 1]$. This $F_R$ is continuous, with a continuous derivative except at 0 and 1, so $f_R(r) = 2r$ on $[0, 1]$, and 0 elsewhere, is a density.
:::

## What a density is not

A density is not a probability. The uniform distribution on $[0, \frac12]$ has the density 2 on that interval. A density can even be unbounded: $f(x) = \frac{1}{2\sqrt{x}}$ on $(0, 1]$ is a density, since $\int_0^1 \frac{dx}{2\sqrt x} = 1$, and we meet it in @sec:rv-transformations. What is true is that $f(x) \cdot h$ is about the probability of a short interval of length $h$ at $x$, when $f$ is continuous at $x$.

A density is not unique either. If we change $f$ at finitely many points, no integral changes, so the new function is a density of $X$ too. So we say "a density" and not "the density", although we often pick the simplest one.

Not every random variable has a density. A discrete random variable has none: by part 2 of @prop:rv-density-facts, a random variable with a density has $\mathbb{P}(X = x) = 0$ for each $x$. The wait $W$ at the traffic light has none either, because $\mathbb{P}(W = 0) = \frac13$. More surprising, a continuous distribution function need not come from a density. @fig:rv-cantor shows a distribution function that Georg Cantor described in 1884 [@cantor1884]. It is continuous and rises from 0 to 1. But it is constant on intervals of total length 1, so its derivative is 0 outside a set of length 0. A density would have to agree with this derivative, and then its integral would be 0, not 1. @exr:rv-cantor builds a random variable with this distribution function and proves that it has no density.

::: figure fig:rv-cantor {fig=p1-cantor-function width=0.8}
The Cantor distribution function. It is constant at $\frac12$ on $[\frac13, \frac23]$, at $\frac14$ and $\frac34$ on the middle thirds of $[0, \frac13]$ and $[\frac23, 1]$, and so on. It has no jumps, but it rises only on a set of total length 0.
:::

::: example ex:rv-density-constant (A worked example: finding a constant)
Let $f(x) = c x (1 - x)$ for $0 \le x \le 1$ and $f(x) = 0$ elsewhere. Find $c$ so that $f$ is a density, then $F$, and the probabilities $\mathbb{P}(X > \frac12)$ and $\mathbb{P}(X \le \frac14)$.

The function must have the integral 1. Since $\int_0^1 x(1 - x) \, dx = \frac12 - \frac13 = \frac16$, we need $c = 6$. For $0 \le x \le 1$,
$$ F(x) = \int_0^x 6t(1 - t) \, dt = 3x^2 - 2x^3 , $$
with $F = 0$ to the left and $F = 1$ to the right. Then $\mathbb{P}(X > \frac12) = 1 - F(\frac12) = 1 - \frac34 + \frac14 = \frac12$, as the symmetry of $f$ about $\frac12$ says. And $\mathbb{P}(X \le \frac14) = 3 \cdot \frac{1}{16} - 2 \cdot \frac{1}{64} = \frac{5}{32}$.
:::

::: pitfall pit:rv-density-value (Reading a density as a probability)
"The density at 0.3 is 1.26" does not mean "$\mathbb{P}(X = 0.3) = 1.26$". That probability is 0. A density value has the unit "probability per unit of $x$", and only its integral over an interval is a probability. If you change the unit of $x$ from metres to centimetres, every density value is divided by 100, while every probability stays the same.
:::

::: check chk:rv-densities
1. Find $c$ so that $f(x) = c e^{-2\lvert x \rvert}$ is a density on $\mathbb{R}$, and find $\mathbb{P}(X > 1)$.
2. Let $F(x) = x^3$ on $[0, 1]$, with $F = 0$ to the left and $F = 1$ to the right. Find a density, and $\mathbb{P}(\frac12 < X < 1)$.
3. Does the random variable $\min(T, 1)$ have a density, where $T$ is the waiting time with rate 1?
:::
