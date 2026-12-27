---
title: Scales and expansions
---

## Order symbols and scales

We compare functions near a point. Let $D$ be a set of real or complex numbers, and let $z_0$ be a limit point of $D$. If $D$ is not bounded, $z_0 = \infty$ is also allowed, and "near $\infty$" means $|z| > r$ for some $r$. Let $f$ and $g$ be complex functions on $D$. As $z \to z_0$ in $D$, we write

- $f = O(g)$ if there is a constant $C$ with $|f(z)| \le C |g(z)|$ for all $z \in D$ near $z_0$, $z \ne z_0$;
- $f = o(g)$ if for each $\varepsilon > 0$ we have $|f(z)| \le \varepsilon |g(z)|$ for all $z \in D$ near $z_0$, $z \ne z_0$. How near may depend on $\varepsilon$.

If $g$ has no zeros near $z_0$, the first statement says that $\frac fg$ is bounded there, and the second one says that $\frac fg \to 0$.

::: definition def:asxp-scale (Asymptotic scale) {lean="none: Mathlib has the order symbols but no scales"}
An **asymptotic scale** as $z \to z_0$ in $D$ is a sequence $\varphi_0, \varphi_1, \varphi_2, \dots$ of functions on $D$ with two properties:

1. for each $n$, $\varphi_n(z) \ne 0$ for all $z \in D$ near $z_0$, $z \ne z_0$;
2. $\varphi_{n+1} = o(\varphi_n)$ as $z \to z_0$ in $D$, for each $n \ge 0$.
:::

The powers $1, x, x^2, \dots$ are a scale as $x \to 0$, and the powers $1, \frac1x, \frac1{x^2}, \dots$ are a scale as $x \to \infty$. More generally the powers $x^{-\lambda_n}$ are a scale as $x \to \infty$ if $\lambda_0 < \lambda_1 < \cdots$ are real. If $\varphi_n$ is a scale and $g$ has no zeros near $z_0$, then $g \varphi_n$ is a scale. @fig:asxp-scale compares three scales at infinity.

::: figure fig:asxp-scale {fig=n23-asxp-scale width=1}
Three asymptotic scales as $x \to \infty$. Each curve is the graph of $\ln \varphi_n$ against $\ln x$, for $e \le x \le e^5$. Left: $\varphi_n = (\ln x)^{-n}$ for $n = 0, \dots, 4$. Middle: $\varphi_n = x^{-n}$ for $n = 0, \dots, 4$. Right: $\varphi_n = e^{-n \sqrt x}$ for $n = 0, 1, 2$. In each scale the distance between two neighbors tends to infinity, but in the left scale it is still only $1.6$ at $x = 148$.
:::

## Expansions

::: definition def:asxp-expansion (Asymptotic expansion) {lean="none: Mathlib has the order symbols but no asymptotic expansions"}
Let $(\varphi_n)$ be an asymptotic scale as $z \to z_0$ in $D$, let $f$ be a function on $D$, and let $a_0, a_1, \dots$ be complex numbers. The series $\sum a_n \varphi_n$ is an **asymptotic expansion** of $f$ as $z \to z_0$ in $D$, written
$$ f \sim \sum_{n=0}^{\infty} a_n \varphi_n \qquad (z \to z_0 \text{ in } D) , $$
if for each integer $N \ge 0$
$$ f - \sum_{n=0}^{N-1} a_n \varphi_n = O(\varphi_N) \qquad (z \to z_0 \text{ in } D) . $$ {#eq:asxp-expansion}
:::

The constant in @eq:asxp-expansion may depend on $N$, and so may the size of the neighborhood of $z_0$. The definition asks nothing about convergence. For $N = 0$ the sum is empty, and the condition is $f = O(\varphi_0)$.

Many books write the condition with $o$. The two forms agree. The series is an expansion of $f$ exactly if
$$ f - \sum_{n=0}^{N-1} a_n \varphi_n = o(\varphi_{N-1}) \qquad \text{for each } N \ge 1 . $$ {#eq:asxp-little-o}
One direction is clear, because $O(\varphi_N)$ is $o(\varphi_{N-1})$ for a scale. For the other direction take @eq:asxp-little-o with $N + 1$ in place of $N$. It says that $f - \sum_{n<N} a_n \varphi_n = a_N \varphi_N + o(\varphi_N)$, and the right side is $O(\varphi_N)$. So the error after $N$ terms is not only of the size of the next term. It is equal to the next term, up to $o(\varphi_N)$.

The word *uniformly* needs care when $D$ is a sector. If the expansion holds "uniformly for $\alpha < \arg z < \beta$", then the constants and the neighborhoods for all $N$ are the same for all directions of the sector. This is @def:asxp-expansion for $D$ equal to the sector. If it holds "uniformly in each smaller closed sector", then each closed sector $\alpha' \le \arg z \le \beta'$ with $\alpha < \alpha' \le \beta' < \beta$ has its own constants. They can grow when $\alpha' \to \alpha$ or $\beta' \to \beta$.

::: example ex:asxp-integral (The integral S)
By @eq:asxp-euler-remainder, $S(x) \sim \sum_{n \ge 0} (-1)^n n! \, x^n$ as $x \to 0$ in $[0, \infty)$. Here the constant for the error after $N$ terms is $N!$, and the bound holds for all $x \ge 0$. With $y = \frac1x$ the statement becomes $S(1/y) \sim \sum_{n \ge 0} (-1)^n n! \, y^{-n}$ as $y \to \infty$. We can pass between 0 and $\infty$ in this way whenever we like.
:::

A Taylor series is an expansion too. If $f$ has derivatives of all orders on an interval around 0, Taylor's formula gives $f(x) \sim \sum \frac{f^{(n)}(0)}{n!} x^n$ as $x \to 0$, even if the Taylor series diverges for each $x \ne 0$, and also if it converges to another function.

If $g$ has no zeros near $z_0$, we write $f \sim g \sum a_n \varphi_n$ for $f \sim \sum a_n \, (g \varphi_n)$. This is the same as $\frac fg \sim \sum a_n \varphi_n$. For example $E(x) = \int_x^\infty \frac{e^{-u}}{u} \, du$ satisfies $E(x) = \frac{e^{-x}}{x} S \big( \frac1x \big)$ for $x > 0$, by the substitution $u = x + t$. So
$$ \int_x^\infty \frac{e^{-u}}{u} \, du \sim \frac{e^{-x}}{x} \Big( 1 - \frac1x + \frac{2!}{x^2} - \frac{3!}{x^3} + \cdots \Big) , \qquad x \to \infty . $$ {#eq:asxp-e-one}

## What is unique, and what is not

::: proposition prop:asxp-unique (Uniqueness of the coefficients) {lean="none: Mathlib has no asymptotic expansions"}
Let $(\varphi_n)$ be an asymptotic scale as $z \to z_0$ in $D$. If $f \sim \sum a_n \varphi_n$, then for each $N \ge 0$
$$ a_N = \lim_{z \to z_0} \frac{f(z) - \sum_{n=0}^{N-1} a_n \varphi_n(z)}{\varphi_N(z)} \qquad (z \to z_0 \text{ in } D) . $$ {#eq:asxp-coefficients}
So a function has at most one asymptotic expansion in a given scale.
:::

::: proof
By @eq:asxp-little-o with $N + 1$ in place of $N$, the numerator is $a_N \varphi_N + o(\varphi_N)$. We divide by $\varphi_N$, which has no zeros near $z_0$, and get @eq:asxp-coefficients. The number $a_0$ is a limit that contains only $f$ and $\varphi_0$. If $a_0, \dots, a_{N-1}$ are known, then @eq:asxp-coefficients gives $a_N$. So $f$ and the scale determine all coefficients.
:::

The scale is part of the statement. As $x \to \infty$,
$$ \frac{1}{1 + x} \sim \sum_{n=1}^{\infty} (-1)^{n-1} x^{-n} \qquad \text{and} \qquad \frac{1}{1 + x} \sim \sum_{n=1}^{\infty} (x - 1) \, x^{-2n} , $$
because $\frac{1}{1 + x} = \frac{x - 1}{x^2 - 1}$. The scales are $x^{-n}$ and $(x - 1) x^{-2n}$, and both series even converge for $x > 1$.

The function is *not* unique. For $x \to \infty$ we have $x^N e^{-x} \to 0$ for each $N$. So $e^{-x} = O(x^{-N})$ for each $N$, and all its coefficients in the scale $x^{-n}$ are 0. If $f \sim \sum a_n x^{-n}$, then also $f + e^{-x} \sim \sum a_n x^{-n}$. The expansion does not see a term that is smaller than each $\varphi_N$. We say that $e^{-x}$ is *beyond all orders* of the scale $x^{-n}$.

::: pitfall pit:asxp-equal (The sign is not an equality)
The formula $f \sim \sum a_n \varphi_n$ does not say that $f$ is the sum of the series. The series can diverge. It can also converge to a function that is not $f$, as for $f = e^{-x}$, where the sum is 0. And do not mix the two uses of the sign $\sim$. The statement $f \sim \sum 0 \cdot \varphi_n$ is allowed, but no quotient $\frac f0$ tends to 1.
:::

::: check chk:asxp-definition
1. Is $\varphi_n(x) = x^{-n} (2 + \sin x)$ a scale as $x \to \infty$? Is $x^{-n} (1 + \sin x)$ one?
2. Find the expansion of $\frac{1}{x - 2} + e^{-\sqrt x}$ in powers of $\frac1x$ as $x \to \infty$.
3. Let $f(x) \sim \sum a_n x^n$ as $x \to 0$ in $(0, \infty)$, and let $f$ be real. Why are all $a_n$ real?
:::
