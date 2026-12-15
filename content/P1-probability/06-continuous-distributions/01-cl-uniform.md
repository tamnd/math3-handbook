---
title: The uniform law
---

A shop rounds each price to the nearest cent. The error of the rounding lies between $-\frac12$ and $\frac12$ cent, and no part of this interval is favoured. A bus comes every 10 minutes, and you come to the stop at a time that has nothing to do with the timetable. Your wait lies between 0 and 10 minutes, and again no part of the interval is favoured. Both results are uniform on an interval.

## The definition

Chapter 1 built the uniform probability on an interval as a probability space (@def:uniform-interval). Here we treat it as the law of a random variable.

::: definition def:uniform-law (Uniform distribution)
Let $a < b$ be real numbers. A random variable $X$ has the **uniform distribution** on $[a, b]$ if it has the density
$$ f(x) = \begin{cases} \dfrac{1}{b - a} , & a \le x \le b , \\[1ex] 0 , & \text{otherwise.} \end{cases} $$
We write $X \sim \operatorname{Unif}(a, b)$.
:::

The density is constant on $[a, b]$, and its integral is $(b - a) \cdot \frac{1}{b - a} = 1$. The values of a density at single points do not change any probability (@prop:rv-density-facts). So the open interval $(a, b)$ gives the same law, and we do not separate the two cases. Integration of the density gives the distribution function
$$ F(x) = \begin{cases} 0 , & x < a , \\ \dfrac{x - a}{b - a} , & a \le x \le b , \\ 1 , & x > b . \end{cases} $$ {#eq:cl-uniform-cdf}
@fig:cl-uniform shows the two functions for $\operatorname{Unif}(1, 4)$. The probability of a piece of the interval is its length divided by $b - a$, wherever the piece is.

::: figure fig:cl-uniform {fig=p1-uniform-density width=1}
The uniform law on $[1, 4]$. (a) The density, with the value $\frac13$ on $[1, 4]$; the shaded area over $[2, 3]$ is $\mathbb{P}(2 \le X \le 3) = \frac13$. (b) The distribution function, a straight ramp from 0 at 1 to 1 at 4; from 2 to 3 it rises by $\frac13$.
:::

Examples of uniform variables:

- the rounding error of a price, $\operatorname{Unif}(-\frac12, \frac12)$ in cents;
- the wait for a bus that comes every 10 minutes, $\operatorname{Unif}(0, 10)$, when we come at a random time;
- the angle of a spinner, $\operatorname{Unif}(0, 2\pi)$;
- the output of a random number generator, $\operatorname{Unif}(0, 1)$, as an idealization of its many values.

A non-example: there is no uniform law on the whole line $\mathbb{R}$. A constant density $c$ on $\mathbb{R}$ has the integral $\infty$ if $c > 0$ and $0$ if $c = 0$, never 1. In the same way there is no uniform law on $[0, \infty)$. A "random real number" with all values equally likely does not exist.

## Facts about the uniform law

::: proposition prop:cl-uniform-facts (Facts about the uniform law)
Let $X \sim \operatorname{Unif}(a, b)$.

1. For $a \le c \le d \le b$, $\mathbb{P}(c \le X \le d) = \dfrac{d - c}{b - a}$.
2. If $U \sim \operatorname{Unif}(0, 1)$, then $a + (b - a) U \sim \operatorname{Unif}(a, b)$.
3. $\mathbb{E}[X] = \dfrac{a + b}{2}$ and $\operatorname{Var}(X) = \dfrac{(b - a)^2}{12}$.
:::

::: proof
1. By @prop:rv-density-facts, the probability is $\int_c^d \frac{dx}{b - a} = \frac{d - c}{b - a}$.
2. Apply @thm:density-transform with $I = (0, 1)$ and $g(u) = a + (b - a) u$. The density of $U$ is 1 on $I$, and $g'(u) = b - a \neq 0$. So $J = (a, b)$, the inverse is $h(y) = (y - a)/(b - a)$, and $h'(y) = 1/(b - a)$. The theorem gives the density $1 \cdot \frac{1}{b - a}$ on $(a, b)$, and 0 elsewhere.
3. First let $U \sim \operatorname{Unif}(0, 1)$. Then $\mathbb{E}[U] = \int_0^1 u \, du = \frac12$, and $\mathbb{E}[U^2] = \int_0^1 u^2 \, du = \frac13$ by @thm:lotus. So $\operatorname{Var}(U) = \frac13 - \frac14 = \frac1{12}$ by @prop:variance-formula. By part 2, $X$ has the same law as $a + (b - a) U$, and the mean and the variance depend only on the law. Linearity (@thm:linearity-expectation) gives $\mathbb{E}[X] = a + \frac{b - a}{2} = \frac{a + b}{2}$, and @prop:variance-formula gives $\operatorname{Var}(X) = (b - a)^2 \cdot \frac1{12}$.
:::

The mean is the midpoint, as symmetry suggests. The standard deviation is $(b - a)/\sqrt{12} \approx 0.29 \, (b - a)$. For the bus, the mean wait is 5 minutes, and the standard deviation is about 2.9 minutes. Part 2 also works in the other direction: if $X \sim \operatorname{Unif}(a, b)$, then $(X - a)/(b - a) \sim \operatorname{Unif}(0, 1)$. So each uniform law is a stretched and moved copy of $\operatorname{Unif}(0, 1)$, the standard uniform law.

::: example ex:cl-uniform-stick (A worked example: the nearer end)
A point $X$ is uniform on a stick of length 1, which is $[0, 1]$. Let $D$ be the distance from $X$ to the nearer end. Find the law of $D$ and its mean.

The distance is $D = \min(X, 1 - X)$, with values in $[0, \frac12]$. For $0 \le d \le \frac12$, the event $\{D \le d\}$ is $\{X \le d\} \cup \{X \ge 1 - d\}$, a union of two disjoint pieces of length $d$. So $F_D(d) = 2d$ on $[0, \frac12]$, with $F_D = 0$ below and $F_D = 1$ above. This is @eq:cl-uniform-cdf with $a = 0$ and $b = \frac12$, so $D \sim \operatorname{Unif}(0, \frac12)$, and $\mathbb{E}[D] = \frac14$. The longer piece of the broken stick is $1 - D$, with the mean $\frac34$.
:::

::: pitfall pit:cl-uniform-functions (A function of a uniform variable is rarely uniform)
If $U \sim \operatorname{Unif}(0, 1)$, then $2U$ and $3 - U$ are uniform, but $U^2$ is not. Its distribution function is $\mathbb{P}(U^2 \le y) = \mathbb{P}(U \le \sqrt y) = \sqrt y$ for $0 \le y \le 1$, so $U^2$ is more often small than large. Only affine maps keep a law uniform. Other monotone maps change the density by the factor $\lvert h'(y) \rvert$ of @thm:density-transform.
:::

::: check chk:cl-uniform
1. The rounding error $E$ of a price is $\operatorname{Unif}(-\frac12, \frac12)$ in cents. Find $\mathbb{P}(\lvert E \rvert > 0.4)$ and the standard deviation of $E$.
2. A bus comes every 15 minutes, and you come at a random time. Find the probability that you wait more than 10 minutes, and the mean wait.
3. Let $X \sim \operatorname{Unif}(0, 2)$. Find $\mathbb{E}[X^3]$ and the law of $1 - X/2$.
:::
