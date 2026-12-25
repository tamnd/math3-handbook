---
title: Functions of a random variable
---

A shop measures the length $X$ of a part in centimetres, and the report gives it in millimetres, as $10X$. A physicist knows the speed $V$ of a particle and wants its energy $\frac12 m V^2$. In both cases a new random variable $Y = g(X)$ comes from an old one, and we want the distribution of $Y$ from that of $X$.

## The new variable is a random variable

The first question is whether $g(X)$ is a random variable at all. For $Y = g(X)$, the event $\{Y \le y\}$ is $\{X \in B\}$ with $B = g^{-1}((-\infty, y])$, the [[preimage]] of a half-line. So it is enough that each such $B$ is a set on which $\mathbb{P}(X \in B)$ makes sense.

::: proposition prop:rv-function-of-rv (Functions of a random variable)
Let $X$ be a random variable and $g : \mathbb{R} \to \mathbb{R}$. If $g$ is continuous, or monotone, then $g(X)$ is a random variable.
:::

::: proof
The [[composition]] $g \circ X$ is a function on $\Omega$. By @prop:rv-halflines it is enough to show that $\{g(X) \le y\}$ is an event for each $y$. Let $B = g^{-1}((-\infty, y])$, so that $\{g(X) \le y\} = X^{-1}(B)$. Since $X$ is a random variable, $X^{-1}(B)$ is an event whenever $B$ is a Borel set.

If $g$ is nondecreasing and $x \in B$, then each $x' < x$ has $g(x') \le g(x) \le y$, so $x' \in B$. So $B$ is an interval unbounded to the left, or $\emptyset$, or $\mathbb{R}$. For a nonincreasing $g$ the same argument gives an interval unbounded to the right. Intervals are Borel sets.

If $g$ is continuous, the complement $U = g^{-1}((y, \infty))$ of $B$ is an open set, and each open subset of $\mathbb{R}$ is a countable union of open intervals with rational ends. So $U$ is a Borel set, and so is $B$.
:::

::: lean prop:rv-function-of-rv
:::

A function that is continuous except at finitely many points, such as the integer part $\lfloor x \rfloor$, also gives a random variable: split $\mathbb{R}$ into finitely many intervals and use the argument on each.

## Distribution functions first

The safe method finds $F_Y$ from the definition: write $\{Y \le y\}$ as an event about $X$, and compute its probability. The simplest case is a linear map.

::: example ex:rv-linear (A linear change of scale)
Let $Y = aX + b$ with $a > 0$. Then $\{Y \le y\} = \{X \le \frac{y - b}{a}\}$, so
$$ F_Y(y) = F_X\left(\frac{y - b}{a}\right) . $$
If $X$ has a continuous density $f_X$, then by the chain rule for the [[derivative]], $f_Y(y) = \frac{1}{a} f_X\left(\frac{y - b}{a}\right)$. For the part measured in centimetres, $Y = 10X$ has the density $\frac{1}{10} f_X(\frac{y}{10})$: the graph is ten times wider and ten times lower, so the area stays 1.
:::

For $a < 0$ the inequality turns around: $\{Y \le y\} = \{X \ge \frac{y - b}{a}\}$, and @exr:rv-linear-density asks for $F_Y$ and $f_Y$ in that case.

::: example ex:rv-square (The square of a uniform point)
Let $X$ be uniform on $[-1, 1]$, with the density $\frac12$ there, and let $Y = X^2$. For $0 < y \le 1$,
$$ F_Y(y) = \mathbb{P}(-\sqrt{y} \le X \le \sqrt{y}) = \frac{2\sqrt{y}}{2} = \sqrt{y} . $$
So $F_Y = 0$ on $(-\infty, 0]$, $F_Y(y) = \sqrt{y}$ on $[0, 1]$, and $F_Y = 1$ on $[1, \infty)$. This function is continuous with a continuous derivative except at 0 and 1, so by @prop:rv-density-facts
$$ f_Y(y) = \frac{1}{2\sqrt{y}} \qquad \text{for } 0 < y < 1 , $$
and $f_Y = 0$ elsewhere. @fig:rv-density-transform shows why: two pieces of the $x$-axis go to each piece of the $y$-axis, and near $y = 0$ the map squeezes a long piece into a short one.
:::

::: figure fig:rv-density-transform {fig=p1-density-transform width=1.0}
The square $Y = X^2$ of a point $X$ uniform on $[-1, 1]$. (a) The density $f_X = \frac12$ on $[-1, 1]$, with the set $\{X^2 \le \frac14\} = \{-\frac12 \le X \le \frac12\}$ shaded. (b) The map $x \mapsto x^2$ sends both shaded halves to $[0, \frac14]$. (c) The density $f_Y(y) = \frac{1}{2\sqrt y}$, with the same probability $\frac12$ shaded over $[0, \frac14]$.
:::

## The change of variables formula

When $g$ is strictly monotone and smooth, the distribution function method gives one formula for all cases.

::: theorem thm:density-transform (Density of a monotone function)
Let $X$ have a density $f_X$ that is 0 outside an open interval $I$ and continuous on $I$. Let $g : I \to \mathbb{R}$ have a continuous derivative with $g'(x) \neq 0$ for all $x \in I$. Let $J = g(I)$ and let $h : J \to I$ be the [[inverse-function]] of $g$. Then $Y = g(X)$ has the density
$$ f_Y(y) = f_X(h(y)) \, \lvert h'(y) \rvert \qquad \text{for } y \in J , $$
and $f_Y(y) = 0$ for $y \notin J$.
:::

::: proof
Since $g'$ is continuous and never 0 on the interval $I$, it has one sign, by the intermediate value theorem (N1, Chapter 5). So $g$ is strictly monotone and [[injective]], $J$ is an open interval, and $h$ has the continuous derivative $h'(y) = 1 / g'(h(y))$ (N1, Chapter 7).

Let $g$ be increasing, and fix $y \in J$ and a point $c \in I$. Then $\{Y \le y\} = \{X \le h(y)\}$, so
$$ F_Y(y) = \mathbb{P}(X \le c) + \int_c^{h(y)} f_X(x) \, dx = \mathbb{P}(X \le c) + \int_{g(c)}^{y} f_X(h(s)) \, h'(s) \, ds , $$
by the substitution $x = h(s)$ (N1, Chapter 12). The integrand is continuous on $J$, so $F_Y$ has the derivative $f_X(h(y)) h'(y)$ on $J$, by the fundamental theorem. Below $J$, $F_Y = 0$, and above $J$, $F_Y = 1$.

If $g$ is decreasing, $\{Y \le y\} = \{X \ge h(y)\}$, and the same steps give the derivative $-f_X(h(y)) h'(y)$, with $h' < 0$. In both cases the derivative is $f_X(h(y)) \lvert h'(y) \rvert$.

The function $F_Y$ is continuous on $\mathbb{R}$: inside $J$ it is differentiable, and at an end point of $J$ it tends to 0 or 1 by the continuity of probability. It has a continuous derivative except at the at most two end points of $J$, so by the converse in @prop:rv-density-facts this derivative is a density of $Y$.
:::

::: lean thm:density-transform
:::

The factor $\lvert h'(y) \rvert$ is the stretch of the map. Where $g$ squeezes a long interval into a short one, the same probability sits on less length, so the density goes up. A good check of a result is that it integrates to 1.

::: example ex:rv-exponential-from-uniform (A worked example: exponential from uniform)
Let $U$ be uniform on $(0, 1)$, let $\lambda > 0$, and let $Y = -\frac{1}{\lambda} \ln U$. Find the distribution of $Y$.

Here $I = (0, 1)$ and $g(u) = -\frac{1}{\lambda} \ln u$ has $g'(u) = -\frac{1}{\lambda u} < 0$. It maps $I$ onto $J = (0, \infty)$, with the inverse $h(y) = e^{-\lambda y}$ and $h'(y) = -\lambda e^{-\lambda y}$. By @thm:density-transform, for $y > 0$,
$$ f_Y(y) = 1 \cdot \lvert -\lambda e^{-\lambda y} \rvert = \lambda e^{-\lambda y} , $$
and $f_Y = 0$ for $y \le 0$. So $Y$ has the exponential distribution with rate $\lambda$. A computer that makes uniform numbers can therefore make exponential ones, and @sec:rv-quantiles turns this idea into a general method.
:::

## Discrete random variables

For a discrete $X$ there is no derivative to compute, and the method is shorter. If $X$ takes the values $x_1, x_2, \ldots$, then $Y = g(X)$ takes the values $g(x_k)$, and
$$ p_Y(y) = \sum_{k \,:\, g(x_k) = y} p_X(x_k) . $$
For example, if $X$ is uniform on $\{-2, -1, 0, 1, 2\}$, then $X^2$ has $p(0) = \frac15$, $p(1) = \frac25$ and $p(4) = \frac25$. Values of $X$ with the same image pool their probabilities.

::: pitfall pit:rv-transform-branches (Missing the stretch, or the second branch)
A common wrong answer for $Y = X^2$ above is $f_Y(y) = f_X(\sqrt y) = \frac12$. It leaves out two things. The factor $\lvert h'(y) \rvert = \frac{1}{2\sqrt{y}}$ is missing, and the branch $x = -\sqrt{y}$ is missing too. @thm:density-transform holds only for a $g$ that is one to one. For any other $g$, go back to $F_Y$, or split the domain into pieces on which $g$ is monotone and add the results.
:::

::: check chk:rv-transformations
1. Let $X$ be uniform on $[0, 1]$. Find the density of $Y = 3X + 2$.
2. Let $X$ be exponential with rate 1. Find the distribution function of $\sqrt{X}$.
3. Let $X$ take the values $-1, 0, 1, 2$ with the probabilities $0.1, 0.2, 0.3, 0.4$. Find the pmf of $\lvert X \rvert$.
:::
