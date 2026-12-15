---
title: Exercises
---

::: exercise exr:tay-polynomial-practice {level=1}
Find the Taylor polynomial $T_3$ of each function at the given point.

1. $x^4$ at $a = 1$.
2. $1/x$ at $a = 1$.
3. $\sqrt x$ at $a = 4$.
4. $(1 + x)^{-2}$ at $a = 0$.
:::

::: exercise exr:tay-cbrt-bound {level=1}
1. Find $T_2$ of $\sqrt[3]{1 + x}$ at 0.
2. Use @cor:tay-bound to bound the error of $T_2(0.1)$ as an approximation of $\sqrt[3]{1.1}$.
3. Compare the bound with the true error. A calculator gives $\sqrt[3]{1.1} = 1.0322801\ldots$.
:::

::: exercise exr:tay-second-test-practice {level=1}
Find the critical points of each function, and decide with @thm:second-derivative-test which are local maxima and which are local minima. Say where the test gives no answer.

1. $x^4 - 4x^3 + 4x^2$.
2. $x^3 - 3x$.
3. $x^5$.
4. $x^4$.
:::

::: exercise exr:tay-o-practice {level=1}
Decide which statements are true as $x \to 0$, and give a reason.

1. $x^3 + x^4 = o(x^2)$.
2. $x^2 = O(x^3)$.
3. $x^2/(1 + x) = O(x^2)$.
4. $|x|^{3/2} = o(x)$.
5. $o(x^2) + o(x^3) = o(x^3)$.
:::

::: exercise exr:tay-sin-cubic {level=2 source=spivak2008}
Use the derivatives of $\sin$ from Chapter 16.

1. Prove that $|\sin x - (x - x^3/6)| \le 0.5^5/120 < 2.7 \times 10^{-4}$ for $|x| \le 0.5$.
2. A calculator gives $\sin 0.5 = 0.4794255\ldots$. Compare the true error at $0.5$ with the bound.
3. Why does the bound use the power 5 and not the power 4?
:::

::: exercise exr:tay-limits {level=2}
Compute the limits with Taylor polynomials and @thm:taylor-peano. Use the derivatives of $\exp$, $\sin$ and $\cos$ from Chapter 16.

1. $\displaystyle\lim_{x \to 0} \frac{\sin x - x}{x^3}$.
2. $\displaystyle\lim_{x \to 0} \frac{1 - \cos x}{x^2}$.
3. $\displaystyle\lim_{x \to 0} \frac{\exp(x) - 1 - x}{x^2}$.
4. $\displaystyle\lim_{x \to 0} \frac{\sqrt[3]{1 + x} - 1 - x/3}{x^2}$.
:::

::: exercise exr:tay-derivatives-from-series {level=2}
1. Let $f(x) = 1/(1 + x^2)$. Find $f^{(10)}(0)$ and $f^{(11)}(0)$ with @ex:tay-uniqueness.
2. Let $g(x) = x^2/(1 - x^3)$. Find the Taylor polynomial $T_9$ of $g$ at 0 with @prop:taylor-uniqueness, and find $g^{(8)}(0)$.
:::

::: exercise exr:tay-inequalities {level=2}
Use the derivatives of $\exp$, $\sin$ and $\cos$ from Chapter 16. Prove the inequalities with @thm:taylor-lagrange.

1. $\exp(x) \ge 1 + x$ for all real $x$, with equality only at 0.
2. $\cos x \ge 1 - x^2/2$ for all real $x$.
3. $\sin x \ge x - x^3/6$ for all $x \ge 0$.
:::

::: exercise exr:tay-compute-e {level=2 compute=true}
Write a program that computes $e$ to 50 decimals with a proved bound.

1. Compute $s_n = \sum_{k=0}^{n} 1/k!$ as an exact fraction, for example with Python's `fractions.Fraction`.
2. Use @eq:tay-e-error to find the smallest $n$ with $3/(n+1)! < 10^{-51}$.
3. Print the decimals of $s_n$ and of $s_n + 3/(n+1)!$, and read off the first 50 decimals of $e$ that the two numbers share.
4. Explain why the bound $3/(n+1)! < 10^{-50}$ is not enough to be sure of the 50th decimal in general.
:::

::: exercise exr:tay-higher-test {level=3}
Let $n \ge 2$, let $f$ be $n - 1$ times differentiable on an open interval that contains $c$, and let $f^{(n)}(c)$ exist. Let $f'(c) = f''(c) = \dots = f^{(n-1)}(c) = 0$ and $f^{(n)}(c) \ne 0$.

1. If $n$ is even and $f^{(n)}(c) > 0$, prove that $f$ has a strict local minimum at $c$.
2. If $n$ is even and $f^{(n)}(c) < 0$, prove that $f$ has a strict local maximum at $c$.
3. If $n$ is odd, prove that $f$ has no local extremum at $c$.
4. Apply the test at 0 to $x^5 - x^4$ and to $x^3 + x^5$.
:::

::: exercise exr:tay-e-irrational {level=3}
This is the proof that $e$ is irrational that Fourier gave.

1. Let $s_n = \sum_{k=0}^{n} 1/k!$. Prove that $n!\, s_n$ is an integer for each $n$.
2. Use @eq:tay-e-error to prove that $0 < n!\,(e - s_n) < 3/(n + 1)$.
3. Assume $e = p/q$ with integers $p, q \ge 1$. Apply 2 with $n = \max(q, 2)$, and get a contradiction.
:::

::: exercise exr:tay-log-series {level=3}
Use the logarithm $\ln$ from Chapter 16, with $\ln 1 = 0$ and $\ln'(x) = 1/x$ for $x > 0$. Let $f(x) = \ln(1 + x)$ on $(-1, \infty)$.

1. Prove that $f^{(k)}(x) = (-1)^{k-1} (k - 1)!\, (1 + x)^{-k}$ for $k \ge 1$, and find $T_n$ at 0.
2. Use the Lagrange form to prove that $R_n(x) \to 0$ as $n \to \infty$ for $0 \le x \le 1$. Deduce that $\ln 2 = 1 - \tfrac12 + \tfrac13 - \tfrac14 + \cdots$.
3. Show that the Lagrange form does not give $R_n(x) \to 0$ for $x = -0.9$ by this argument.
4. Use the Cauchy form to prove that $|R_n(x)| \le |x|^{n+1}/(1 + x)$ for $-1 < x < 0$, and so $R_n(x) \to 0$.
:::

::: exercise exr:tay-bump {level=3}
Let $g(x) = \exp(-1/x)$ for $x > 0$ and $g(x) = 0$ for $x \le 0$. Use the facts about $\exp$ from Chapter 16.

1. Prove that $g$ is smooth on $\mathbb{R}$ and that $g^{(k)}(0) = 0$ for all $k$. Follow @ex:tay-flat.
2. Prove that $h(x) = g(x)\, g(1 - x)$ is smooth, positive on $(0, 1)$, and 0 outside $(0, 1)$.
3. Prove that $H(x) = g(x)/\big(g(x) + g(1 - x)\big)$ is smooth, with $H = 0$ on $(-\infty, 0]$, $H = 1$ on $[1, \infty)$, and $0 < H < 1$ on $(0, 1)$.
:::

::: exercise exr:tay-borel {level=4 source=borel1895}
Let $(a_k)_{k \ge 0}$ be any sequence of real numbers. Prove that there is a smooth function $f$ on $\mathbb{R}$ with $f^{(k)}(0) = a_k$ for all $k$. This is Borel's theorem of 1895. The Taylor series of $f$ at 0 may diverge for all $x \ne 0$, as for $a_k = (k!)^2$.
:::
