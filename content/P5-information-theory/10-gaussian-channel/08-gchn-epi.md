---
title: Sums and entropy power
---

Add two independent variables. The sum should be at least as uncertain as each of them, because the other summand works like noise. For normal laws more is true: the variances add up. This section proves the first statement and looks at a stronger one, which holds the second.

## A sum has more entropy

::: proposition prop:gchn-sum (Entropy of a sum) {lean="none: not in Mathlib"}
Let $X$ and $Y$ be independent with tame densities. Then $X + Y$ has a tame density, and
$$ h(X + Y) \ge \max \big( h(X), h(Y) \big) . $$ {#eq:gchn-sum}
:::

::: proof
*The density.* Let $f_X \le K$ and $f_Y \le K$, and let $S = X + Y$. By @thm:convolution-density $S$ has the density $f_S(s) = \int f_X(s - y) f_Y(y) \, dy \le K$. It is continuous, because
$$ |f_S(s + d) - f_S(s)| \le K \int |f_X(u + d) - f_X(u)| \, du \to 0 \qquad \text{for } d \to 0 . $$
To see the limit, take $L$ so large that $|X| > L$ has a small chance. The part outside of $[-L - 1, L + 1]$ is then small for all $|d| \le 1$. Inside, $f_X$ is bounded and has finitely many jumps, so this part goes to 0. And $\mathbb{E} S^2 \le 2 \, \mathbb{E} X^2 + 2 \, \mathbb{E} Y^2$ is finite.

*A positive density.* The density $f_S$ may be 0 at some places. So let $0 < \varepsilon < 1$, let $\varphi$ be the density of $\mathcal{N}(0, 1)$, and
$$ g = (1 - \varepsilon) f_S + \varepsilon \varphi . $$
This density is positive, continuous and bounded, and it is at least $\varepsilon \varphi$. So $|\log g(s)| \le a + b s^2$ for some numbers $a$ and $b$.

*One value of $Y$.* Fix $y$. The variable $X + y$ has the tame density $f_X(s - y)$ and the entropy $h(X)$, by @prop:gchn-scaling. By @lem:gchn-tame and @lem:gchn-divergence, with $g$ as the second density,
$$ - \int f_X(s - y) \log g(s) \, ds \ge h(X) . $$ {#eq:gchn-one-value}

*The mean over $Y$.* Multiply by $f_Y(y)$ and integrate. The pair $(X, Y)$ has the joint density $f_X(x) f_Y(y)$, and $\log g(X + Y)$ has a finite mean. So by @thm:jd-lotus the left side becomes $-\mathbb{E} \log g(S)$. Hence
$$ h(X) \le - \int f_S(s) \log g(s) \, ds \le - \int f_S(s) \log \big( (1 - \varepsilon) f_S(s) \big) \, ds = h(S) - \log(1 - \varepsilon) . $$
For $\varepsilon \to 0$ this is $h(X) \le h(S)$. The same holds with $X$ and $Y$ exchanged.
:::

The difference $h(X + Y) - h(X)$ is the information that the sum gives about $Y$. For normal noise we have met it as @eq:gchn-information.

## Entropy power

A normal variable with the variance $\sigma^2$ has $2^{2h} = 2 \pi e \sigma^2$. So $2^{2h(X)}$ measures a power, and one calls $\frac1{2 \pi e} 2^{2h(X)}$ the *entropy power* of $X$. It is the variance of the normal law with the same entropy as $X$. By @thm:gchn-gaussian-maximum it is at most $\operatorname{Var} X$.

For independent variables the variances add up. The entropy powers do at least as well. For independent $X$ and $Y$ with tame densities the **entropy power inequality** says that
$$ 2^{2h(X + Y)} \ge 2^{2h(X)} + 2^{2h(Y)} , $$ {#eq:gchn-epi}
with equality exactly if both laws are normal. Shannon stated it in 1948. We do not prove it. The first complete proof is due to Stam [@stam1959], and Rioul compares several proofs [@rioul2011]. Since both terms on the right are positive, @eq:gchn-epi is stronger than @prop:gchn-sum.

::: example ex:gchn-two-uniforms (Two uniform variables)
Let $X$ and $Y$ be independent and uniform on $[0, 1]$, so $h(X) = h(Y) = 0$. @prop:gchn-sum gives $h(X + Y) \ge 0$. The entropy power inequality gives $2^{2h(X+Y)} \ge 2$, so $h(X + Y) \ge 0.5$. The sum has a triangular density on $[0, 2]$, and $h(X + Y) = \frac12 \log e = 0.721$ (@exr:gchn-triangle). So $2^{2h(X + Y)} = e = 2.718$.
:::

::: example ex:gchn-uniform-input (The price of a flat input)
Let the input $X$ of a Gaussian channel be uniform on an interval around 0 with $\mathbb{E} X^2 = P$. The interval has the length $\sqrt{12P}$, so $2^{2h(X)} = 12P$. By @eq:gchn-epi
$$ I(X; Y) = h(X + Z) - h(Z) \ge \frac12 \log \frac{12 P + 2 \pi e N}{2 \pi e N} = \frac12 \log \Big( 1 + 0.703 \, \frac PN \Big) . $$
Compare this with $C$. The loss is less than $\frac12 \log \frac{2 \pi e}{12} = 0.255$ bits for each use, for every ratio $\frac PN$. Many fine levels with equal distances come near to this input.
:::

The inequality has a relative in geometry. For two bodies $A$ and $B$ in $\mathbb{R}^n$ let $A + B$ be the set of all sums $a + b$. The Brunn-Minkowski inequality says that the $n$-th root of the volume of $A + B$ is at least the sum of the $n$-th roots of the volumes of $A$ and $B$. Two balls give equality. So among bodies with given volumes the balls have the smallest sum. This fact is behind the isoperimetric inequality, where the ball has the smallest surface for its volume. In the same way, normal laws have the smallest $h(X + Y)$ among all laws with given entropies. The normal law plays the role of the ball. Rioul's paper names the works that prove both inequalities by one method [@rioul2011].

::: check chk:gchn-epi
1. Let $X$ and $Y$ be independent with the law $\mathcal{N}(0, 1)$. Compute both sides of @eq:gchn-sum and both sides of @eq:gchn-epi.
2. Let $h(X) = 1$ and $h(Y) = 0$, with $X$ and $Y$ independent and tame. Which lower bounds for $h(X + Y)$ do @prop:gchn-sum and @eq:gchn-epi give?
3. Why does the proof of @prop:gchn-sum use $g$ and not $f_S$ itself?
4. Let $Y = -X$ with $X$ uniform on $[0, 1]$. What happens to $h(X + Y)$, and which hypothesis fails?
:::
