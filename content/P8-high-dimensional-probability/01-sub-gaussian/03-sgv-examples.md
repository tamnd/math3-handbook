---
title: Norms of known variables
---

For a given law the norm is the solution of one equation. The function $s \mapsto \mathbb{E}\exp(X^2/s^2)$ decreases, and the norm is the place where it passes the level 2.

::: example ex:sgv-norms (Four norms)
1. Let $\varepsilon$ be a random sign, so $\varepsilon = \pm 1$ with probability $\frac{1}{2}$ each. Then $\varepsilon^2 = 1$, and $e^{1/s^2} = 2$ gives $\lVert \varepsilon \rVert_{\psi_2} = 1/\sqrt{\log 2} \approx 1.2011$.
2. Let $g$ be a standard Gaussian variable. By the integral in the proof of @thm:sgv-equivalence, $\mathbb{E}\exp(g^2/s^2) = (1 - 2/s^2)^{-1/2}$ for $s^2 > 2$. This is 2 when $1 - 2/s^2 = \frac{1}{4}$, so $\lVert g \rVert_{\psi_2} = \sqrt{8/3} \approx 1.6330$. A Gaussian variable with mean 0 and variance $\sigma^2$ has the norm $\sigma\sqrt{8/3}$.
3. Let $X$ take the values $a$ and $-a$ with probability $q$ each, and the value 0 otherwise, for $0 < q \le \frac{1}{2}$. Then $1 - 2q + 2q\,e^{a^2/s^2} = 2$ gives
$$ \lVert X \rVert_{\psi_2} = \frac{a}{\sqrt{\log(1 + \frac{1}{2q})}} . $$ {#eq:sgv-three-points}
4. Let $X$ be uniform on $[-1, 1]$. The equation $\int_0^1 e^{x^2/s^2}\,dx = 2$ has no solution in closed form. The program of @sec:sgv-computing gives $0.7727$, and @exr:sgv-uniform solves the equation with a series.
:::

Look at the third law for a small $q$. Its standard deviation is $a\sqrt{2q}$, which is much smaller than its norm: for $a = 1$ and $q = 0.05$ the two numbers are $0.316$ and $0.646$. The sub-Gaussian norm sees rare large values, and the variance hardly sees them. This gap is the reason for the inequalities of Bernstein and Bennett later in this chapter. @fig:sgv-psi2 shows the first, the second and the fourth law.

::: figure fig:sgv-psi2 {fig=p8-sgv-psi2 width=0.8}
The function $s \mapsto \mathbb{E}\exp(X^2/s^2)$ for the uniform law on $[-1, 1]$ (left curve), a random sign (middle) and a standard Gaussian variable (right). Each curve passes the level 2 (dashed) at the sub-Gaussian norm: $0.773$, $1.201$ and $1.633$. The Gaussian curve goes to infinity at $s = \sqrt{2}$.
:::

## It is a norm

::: proposition prop:sgv-norm (Rules for the sub-Gaussian norm)
1. If variables that are equal almost surely are identified, then the sub-Gaussian variables on a probability space form a vector space, and $\lVert \cdot \rVert_{\psi_2}$ is a norm on it. If $|X| \le |Y|$ almost surely, then $\lVert X \rVert_{\psi_2} \le \lVert Y \rVert_{\psi_2}$.
2. If $|X| \le M$ almost surely, then $\lVert X \rVert_{\psi_2} \le M/\sqrt{\log 2}$.
3. $\mathbb{E}[X^2] \le \lVert X \rVert_{\psi_2}^2$.
4. $\lVert X - \mathbb{E}[X] \rVert_{\psi_2} \le 2\lVert X \rVert_{\psi_2}$.
:::

::: proof
1. We saw after the definition that only $X = 0$ has the norm 0. The rule $\lVert aX \rVert_{\psi_2} = |a|\,\lVert X \rVert_{\psi_2}$ and the monotonicity follow from the definition. For the triangle inequality, let $a = \lVert X \rVert_{\psi_2}$ and $b = \lVert Y \rVert_{\psi_2}$ be positive and finite. The function $x \mapsto e^{x^2}$ is convex, and it is increasing for $x \ge 0$. So
$$ \exp\Big(\frac{(X + Y)^2}{(a + b)^2}\Big) \le \exp\Big(\Big(\frac{a}{a + b}\cdot\frac{|X|}{a} + \frac{b}{a + b}\cdot\frac{|Y|}{b}\Big)^2\Big) \le \frac{a}{a + b}\,e^{X^2/a^2} + \frac{b}{a + b}\,e^{Y^2/b^2} . $$
By @eq:sgv-attained the mean of the right side is at most 2, so $\lVert X + Y \rVert_{\psi_2} \le a + b$.
2. For $s = M/\sqrt{\log 2}$ we have $\exp(X^2/s^2) \le e^{\log 2} = 2$.
3. For $K = \lVert X \rVert_{\psi_2} > 0$, the inequality $1 + x \le e^x$ gives $1 + \mathbb{E}[X^2]/K^2 \le \mathbb{E}\exp(X^2/K^2) \le 2$.
4. Let $K = \lVert X \rVert_{\psi_2} > 0$ and $m = \mathbb{E}[X]$. Jensen's inequality for the convex function $x \mapsto e^{x^2/K^2}$ gives $e^{m^2/K^2} \le 2$. So the constant variable $m$ has a norm of at most $K$, and the triangle inequality gives $\lVert X - m \rVert_{\psi_2} \le 2K$.
:::

Part 4 lets us subtract the mean from a variable at the price of a factor 2. This step is called centring, and it comes before every use of the bound $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$. The bound is false without it. @fig:sgv-centring shows both cases for a coin. The variable $1 + \varepsilon$ has the values 0 and 2, the mean 1 and the norm $K = 2/\sqrt{\log 3} \approx 1.908$. Near $\lambda = 0$ its moment generating function is $1 + \lambda + O(\lambda^2)$, and $e^{K^2\lambda^2}$ is only $1 + O(\lambda^2)$.

::: figure fig:sgv-centring {fig=p8-sgv-centring width=1.0 panels=2}
Centring. (a) For a random sign, $\mathbb{E}[e^{\lambda\varepsilon}] = \cosh\lambda$ (solid) lies below $e^{\lambda^2/2}$ (dashed), and far below $e^{K^2\lambda^2}$ with $K^2 = 1/\log 2$ (dotted). (b) For the variable $1 + \varepsilon$ with the mean 1, the function $\frac{1}{2}(1 + e^{2\lambda})$ (solid) is above $e^{K^2\lambda^2}$ (dotted) for $0 < \lambda < 0.317$, although $K = 1.908$ is its norm.
:::

::: pitfall pit:sgv-variance-norm (The norm is not the standard deviation)
Part 3 has no converse. For the three-point law with $a = 1/\sqrt{2q}$ the variance is 1 for every $q$, but by @eq:sgv-three-points the norm tends to infinity as $q \to 0$. A theorem whose constant depends on $K$ needs a bound for $K$, and a bound for the variance does not give one.
:::

::: check chk:sgv-examples
1. Find $\lVert X \rVert_{\psi_2}$ for $X$ with the values 1 and 0, each with probability $\frac{1}{2}$, and for $X - \frac{1}{2}$.
2. A Gaussian variable has the mean 3 and the variance 4. Bound its sub-Gaussian norm.
3. Why is $\mathbb{E}\exp(X^2/s^2)$ a decreasing function of $s$, and what is its limit for $s \to \infty$ if $X$ is sub-Gaussian?
:::
