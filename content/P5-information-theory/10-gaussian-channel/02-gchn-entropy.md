---
title: The entropy of a density
---

For a random variable with the values $x_1, x_2, \ldots$ the entropy is $-\sum_k p(x_k) \log p(x_k)$. A variable with a density takes each value with the chance 0, so this sum says nothing. We replace the probabilities by the density and the sum by an integral, and afterwards we ask what the result means.

As before $0 \log 0 = 0$. The function $t \mapsto t \log t$ is then continuous for $t \ge 0$.

::: definition def:gchn-differential-entropy (Differential entropy) {lean="none: a new tie, not in Mathlib"}
Let $X$ have the density $f$. If the integral of $f \, |\log f|$ over $\mathbb{R}$ converges, the **differential entropy** of $X$ is
$$ h(X) = - \int_{-\infty}^{\infty} f(x) \log f(x) \, dx . $$ {#eq:gchn-entropy}
:::

The densities of this book are continuous, except for finitely many places in each bounded interval. Two such densities of the same $X$ agree at each place where both are continuous, by part 3 of @prop:rv-density-facts. So they give the same integral, and $h(X)$ depends only on the law of $X$.

::: example ex:gchn-three-laws (Three laws)
1. *Uniform on $[a, b]$.* Here $f = \frac1{b - a}$ on the interval, so $h(X) = \log(b - a)$. For the interval $[0, \frac18]$ this is $-3$.
2. *Exponential with the mean $m$.* Here $f(x) = \frac1m e^{-x/m}$ for $x \ge 0$. So $-\log f(x) = \log m + \frac xm \log e$, and the mean of this is $h(X) = \log m + \log e = \log(em)$. For $m = 1$ it is 1.443.
3. *Normal, $\mathcal{N}(\mu, \sigma^2)$ with $\sigma > 0$.* Here $-\log f(x) = \frac12 \log(2 \pi \sigma^2) + \frac{(x - \mu)^2}{2 \sigma^2} \log e$. The mean of $(X - \mu)^2$ is $\sigma^2$, so
$$ h(X) = \frac12 \log(2 \pi \sigma^2) + \frac12 \log e = \frac12 \log(2 \pi e \sigma^2) . $$ {#eq:gchn-normal-entropy}
For $\sigma = 1$ it is 2.047.
:::

A negative entropy is new. It is no error, and the next statement shows where it comes from.

::: proposition prop:gchn-scaling (Shift and scale) {lean="none: not in Mathlib"}
Let $h(X)$ exist, and let $a \ne 0$ and $b$ be real numbers. Then $h(aX + b)$ exists, and
$$ h(aX + b) = h(X) + \log |a| . $$ {#eq:gchn-scaling}
:::

::: proof
The variable $U = aX + b$ has the density $f_U(u) = \frac1{|a|} f\big( \frac{u - b}a \big)$. This is the substitution $u = ax + b$ in the integrals for the distribution function. The same substitution gives
$$ - \int f_U(u) \log f_U(u) \, du = - \int f(x) \big( \log f(x) - \log |a| \big) \, dx = h(X) + \log |a| , $$
because the integral of $f$ is 1. With absolute values under the integral it gives the convergence.
:::

So the value of $h$ depends on the unit. A length in metres has a differential entropy that is smaller by $\log 100 = 6.644$ than the same length in centimetres. An entropy of letters does not change if we rename the letters. Hence $h(X)$ is not the number of bits that describe $X$. That number is infinite.

## What it measures

Real numbers are written down with finitely many digits. So look at $X$ after rounding. Cut the line into cells of the width $\Delta$, and let $X^\Delta$ be the cell in which $X$ lies. This is a random variable with a finite or countable set of values, and it has an entropy in the sense of @def:entr-entropy. @fig:gchn-quantization shows a density and the law of the rounded value.

::: figure fig:gchn-quantization {fig=p5-gchn-quantization width=1.0 panels=2}
Left: a density on $[10, 30]$, cut into cells of the width 2. Right: the law of the rounded value. Each bar is the area of one cell. Its height is about 2 times the height of the density, and this factor 2 is the reason for the term $-\log \Delta$.
:::

::: theorem thm:gchn-quantization (The entropy of a rounded value) {lean="none: not in Mathlib"}
Let the density $f$ of $X$ be continuous on $[a, b]$ and 0 outside. For each $\Delta > 0$ choose a grid of cells $[c + k\Delta, \, c + (k + 1)\Delta)$ with $k \in \mathbb{Z}$, where $c$ may depend on $\Delta$. Then
$$ H(X^\Delta) = h(X) - \log \Delta + r(\Delta) \qquad \text{with } r(\Delta) \to 0 \text{ for } \Delta \to 0 . $$ {#eq:gchn-quantization}
:::

::: proof
Let $u(t) = -t \log t$. The function $u(f(x))$ is continuous on $[a, b]$, so $h(X) = \int_a^b u(f(x)) \, dx$ exists. Let $K$ be the largest value of $f$, let $\Delta < b - a$, and let $p_k$ be the chance of the cell $k$.

*Inner cells.* These lie in $[a, b]$. By the mean value theorem for integrals $p_k = \Delta f(x_k)$ for a point $x_k$ of the closed cell. Hence
$$ - p_k \log p_k = \Delta \, u(f(x_k)) - p_k \log \Delta . $$
The sum of $\Delta \, u(f(x_k))$ over the inner cells is a Riemann sum for the integral of $u(f(x))$ over the union of these cells. Outside of this union there are at most two pieces of $[a, b]$, each shorter than $\Delta$. So the sum tends to $h(X)$ for $\Delta \to 0$, for any choice of the grids, because $u(f(x))$ is bounded and uniformly continuous on $[a, b]$.

*End cells.* At most two cells with a positive chance are not inner cells. Each of them has a chance of at most $K\Delta$. So their terms $u(p_k)$ tend to 0. The inner cells together have a chance between $1 - 2K\Delta$ and 1, so $-\log \Delta \sum p_k$ over the inner cells differs from $-\log \Delta$ by at most $2K\Delta \, |\log \Delta|$. This tends to 0 too. The sum of all parts is @eq:gchn-quantization.
:::

With $\Delta = 2^{-n}$ we keep $n$ binary digits after the point, and the entropy is about $h(X) + n$ bits. The uniform law on $[0, \frac18]$ is the simplest case. The first three digits are always 0, and the others are fair. So $n \ge 3$ digits have the entropy $n - 3$, and the entropy $-3$ counts the digits that are known. The theorem also says how to read a difference: if $h(X) - h(Y) = 2$, then $X$ needs about 2 bits more than $Y$ at each fine precision.

::: example ex:gchn-temperature (A temperature with one decimal)
The temperature at noon lies between 10 and 30 degrees, with the density $f(x) = \frac3{40} \big( 1 - \frac{(x - 20)^2}{100} \big)$. A program gives $h(X) = 4.1415$. A thermometer rounds to a tenth of a degree. The theorem suggests $4.1415 + \log 10 = 7.4634$ bits for one value. The exact entropy of the 201 rounded values is 7.4635. If the thermometer shows only whole degrees, the estimate is 4.1415, and the exact value is 4.1492.
:::

## The densities of this book

The integral @eq:gchn-entropy can diverge, at a high peak of $f$ or far out. We fix a class of densities for which this does not happen. A function on $\mathbb{R}$ is *piecewise continuous* if each bounded interval has at most finitely many jumps, with finite limits from both sides, and the function is continuous elsewhere.

::: definition def:gchn-tame (Tame density) {lean="none: a class of densities of this book"}
We call a density $f$ *tame* if

1. $f$ is piecewise continuous,
2. $f$ is bounded, and
3. the second moment $\int x^2 f(x) \, dx$ is finite.
:::

::: lemma lem:gchn-tame (Tame densities have an entropy) {lean="none: not in Mathlib"}
Let $f$ be a tame density.

1. The integral of $f \, |\log f|$ converges. So $h(X)$ exists for each $X$ with a tame density.
2. Let $g$ be a positive piecewise continuous function with $|\log g(x)| \le a + b x^2$ for numbers $a$ and $b$. Then the integral of $f \, |\log g|$ converges.
:::

::: proof
Part 2 follows from the finite second moment. For part 1 let $f \le K$ with $K \ge 1$. *Peaks.* Where $f(x) \ge 1$, we have $0 \le f \ln f \le f \ln K$, and the integral of this part is at most $\ln K$.

*Tails.* Let $0 < f(x) < 1$. There are two cases. If $f(x) \ge e^{-|x|}$, then $f \ln \frac1f \le |x| \, f(x)$. If $f(x) < e^{-|x|}$, we use a bound for $0 < t < 1$. The inequality $\ln s \le s - 1$ with $s = \frac1{\sqrt t}$ gives $t \ln \frac1t = 2 t \ln s \le 2 \sqrt t$. So $f \ln \frac1f \le 2 e^{-|x|/2}$ in this case. Both bounds have a finite integral, since $|x| \le 1 + x^2$.
:::

Part 1 of the definition makes sure that the integrals over bounded intervals exist. The bound handles the peaks, and the second moment handles the tails. All densities from here to the end of the book are tame, unless we say something else. Uniform, exponential and normal densities are tame. @exr:gchn-infinite-value looks at densities that are not, and there $h$ can be $-\infty$.

::: check chk:gchn-entropy
1. Compute $h(X)$ for the uniform law on $[0, 1]$. What does the value say about a rounded number with 10 binary digits after the point?
2. A normal variable has the variance $4$. Compute $h(X)$ in two ways, by @eq:gchn-normal-entropy and by @prop:gchn-scaling.
3. The lengths of screws have the density $f$, measured in millimetres, and $h(X) = -2$. Is this possible? What is the value if we measure in micrometres?
4. Which of the three conditions of @def:gchn-tame does the density $\frac1{x^2}$ on $[1, \infty)$ violate?
:::
