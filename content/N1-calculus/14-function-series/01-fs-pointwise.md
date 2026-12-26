---
title: Pointwise convergence and what it loses
---

The partial sums of the geometric series are the polynomials $s_n(x) = 1 + x + \cdots + x^{n-1}$. By @prop:ser-geometric, for each fixed $x$ with $|x| < 1$ the numbers $s_n(x)$ tend to $1/(1 - x)$. So we have a sequence of functions $s_1, s_2, s_3, \dots$, and at each point of $(-1, 1)$ their values form a convergent sequence of numbers. The first definition asks for exactly this.

::: definition def:pointwise-convergence (Pointwise convergence)
Let $D \subseteq \mathbb{R}$, and let $f_n : D \to \mathbb{R}$ for $n = 1, 2, 3, \dots$ and $f : D \to \mathbb{R}$ be functions. The sequence $(f_n)$ **converges pointwise** to $f$ on $D$ when $f_n(x) \to f(x)$ for each $x \in D$. Written out with @def:sequence-limit: for each $x \in D$ and each $\varepsilon > 0$ there is an $N$ such that
$$ |f_n(x) - f(x)| < \varepsilon \quad\text{for all } n \ge N . $$ {#eq:fs-pointwise}
Then $f$ is the pointwise limit of $(f_n)$, and we write $f_n \to f$ on $D$.
:::

::: lean def:pointwise-convergence
:::

The $N$ in @eq:fs-pointwise may depend on $\varepsilon$ and on $x$. A pointwise limit is unique, because the limit of each sequence of numbers $f_n(x)$ is unique.

::: example ex:fs-pointwise (Pointwise limits)
1. $f_n(x) = x^n$ on $[0, 1]$. For $0 \le x < 1$, $x^n \to 0$ by @prop:geometric-sequence-limit, and $1^n = 1$. So the limit is $f(x) = 0$ for $0 \le x < 1$ and $f(1) = 1$, the function of @fig:fs-xn-pointwise. The $N$ depends on $x$: $x^n < 0.1$ holds from $n = 4$ on at $x = 0.5$, from $n = 22$ on at $x = 0.9$, and from $n = 230$ on at $x = 0.99$.
2. $f_n(x) = x/n$ on $\mathbb{R}$. For each fixed $x$, $x/n \to 0$, so $f_n \to 0$ on $\mathbb{R}$.
3. $s_n(x) = 1 + x + \cdots + x^{n-1}$ on $(-1, 1)$. Here $s_n \to f$ with $f(x) = 1/(1 - x)$.
:::

A non-example: $f_n(x) = x^n$ on $[0, 2]$ does not converge pointwise, because $x^n \to \infty$ for $x > 1$. On $[-1, 1]$ it does not converge either, because $(-1)^n$ has no limit. The domain is part of the statement.

Inequalities at each point pass to the limit. This is the part of the structure that pointwise convergence keeps.

::: proposition prop:fs-pointwise-keeps (What pointwise limits keep)
Let $f_n \to f$ and $g_n \to g$ pointwise on $D$.

1. $f_n + g_n \to f + g$ and $f_n g_n \to fg$ pointwise on $D$.
2. If $f_n(x) \le g_n(x)$ for all $n$ and all $x \in D$, then $f(x) \le g(x)$ for all $x \in D$.
3. If each $f_n$ is increasing on $D$, then $f$ is increasing on $D$.
:::

::: proof
Fix $x \in D$. Part 1 is @thm:limit-algebra for the sequences $(f_n(x))$ and $(g_n(x))$. Part 2 is @prop:limit-preserves-le for the same sequences. For part 3, let $x < y$ in $D$. Then $f_n(x) \le f_n(y)$ for all $n$, and part 2, used for the two points, gives $f(x) \le f(y)$.
:::

::: lean prop:fs-pointwise-keeps
:::

Strict inequalities do not pass: $x^n > 0$ for $x \in (0, 1)$ and all $n$, but the limit there is 0. Three other properties are lost, and each loss has a simple example.

The first loss is continuity. Each $x^n$ is continuous on $[0, 1]$, and the pointwise limit is not continuous at 1. The loss is a question about the order of two limits. Take the limit in $x$ first and then in $n$:
$$ \lim_{n \to \infty} \lim_{x \to 1^-} x^n = \lim_{n \to \infty} 1 = 1 , \qquad \lim_{x \to 1^-} \lim_{n \to \infty} x^n = \lim_{x \to 1^-} 0 = 0 . $$ {#eq:fs-two-orders}
Continuity of the limit at 1 would make the two results equal.

The second loss is the integral. For $n \ge 1$ let $g_n$ be the tent on $[0, 1/n]$ with its peak $2n$ at $1/(2n)$:
$$ g_n(x) = \begin{cases} 4n^2 x & 0 \le x \le \tfrac{1}{2n} , \\ 4n - 4n^2 x & \tfrac{1}{2n} \le x \le \tfrac1n , \\ 0 & \tfrac1n \le x \le 1 . \end{cases} $$
Each $g_n$ is continuous, and its graph bounds a triangle of base $1/n$ and height $2n$, so $\int_0^1 g_n = 1$ in the sense of @def:riemann-integral. But $g_n \to 0$ pointwise on $[0, 1]$: $g_n(0) = 0$ for all $n$, and for $x > 0$ we have $g_n(x) = 0$ as soon as $1/n \le x$. So
$$ \lim_{n \to \infty} \int_0^1 g_n = 1 \ne 0 = \int_0^1 \lim_{n \to \infty} g_n . $$
@fig:fs-moving-bump shows the tents and the values at one point.

::: figure fig:fs-moving-bump {fig=n1-moving-bump width=1}
(a) The tents $g_1$, $g_2$ and $g_4$. Each is twice as high and half as wide as the one before, so each has area 1. (b) The values $g_n(0.3)$ for $n = 1, \dots, 10$: they are $1.2$, $3.2$, $1.2$ and then 0, since $0.3$ lies outside $[0, 1/n]$ for $n \ge 4$. The integrals stay on the dashed line at 1.
:::

The third loss is the derivative. Let $f_n(x) = x^n/n$ on $[0, 1]$. Then $0 \le f_n(x) \le 1/n$, so $f_n \to 0$. With the derivative of @def:derivative, $f_n'(x) = x^{n-1}$. This tends to the function with a jump of the first example, and at $x = 1$ we get $f_n'(1) = 1$ for all $n$, while the limit function 0 has the derivative 0. So the limit of the derivatives is not the derivative of the limit.

::: pitfall pit:fs-n-depends-on-x
In @eq:fs-pointwise the $N$ is chosen after $x$. Do not assume that one $N$ works for all $x$. For $x^n$ on $[0, 1)$ and $\varepsilon = 0.1$, no $N$ works at all points: for each $N$ the point $x = 0.1^{1/N}$ lies in $[0, 1)$ and has $x^N = 0.1$. The proofs that fail in the three losses above all fail at this step.
:::

::: check chk:fs-pointwise
1. Find the pointwise limit of $f_n(x) = \dfrac{nx}{1 + nx}$ on $[0, \infty)$. Is it continuous?
2. Find the pointwise limit of $f_n(x) = \dfrac{1}{1 + nx^2}$ on $\mathbb{R}$.
3. Give a sequence of continuous functions on $[0, 1]$ that tends to 0 at each point and has $\int_0^1 f_n = n$ for each $n$.
:::
