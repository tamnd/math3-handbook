---
title: Mean zero makes a difference
---

Let $f \in L^1(\mathbb{R})$ be $0$ outside $[-r, r]$. For $|x| > r$ we have by @lem:hht-away, which holds for $p = 1$ too by @thm:hht-kolmogorov,
$$ Hf(x) = \frac1\pi \int \frac{f(y)}{x - y} \, dy = \frac{1}{\pi x} \int f \, dy + \frac{1}{\pi x} \int \frac{y f(y)}{x - y} \, dy . $$ {#eq:hhs-tail}
For $|x| \ge 2r$ the second term is at most $\frac{2r}{\pi x^2} \lVert f \rVert_1$. So $Hf$ is integrable at infinity if and only if $\int f = 0$.

Without compact support $\int f = 0$ is necessary too, as Section 8.5 shows.

## How large is the norm?

Let $f_N = 1_{[0, 1]} - 1_{[N, N+1]}$ with $N \ge 1$. All these functions have the norm $2$ in $L^1$ and the integral $0$. With $L(t) = t \log |t|$, $L(0) = 0$, we have
$$ Hf_N(x) = \frac1\pi \log \Big| \frac{x (x - N - 1)}{(x - 1)(x - N)} \Big| = F'(x) , \qquad F(x) = \frac1\pi \big( L(x) - L(x - 1) - L(x - N) + L(x - N - 1) \big) . $$ {#eq:hhs-antiderivative}
The function $F$ is continuous with limit $0$ at $\pm\infty$. The transform is $0$ where the quotient is $-1$, that is, at $x_{1, 2} = \frac12 (N + 1 \mp \sqrt{N^2 + 1})$. It is positive between these points and negative outside $[x_1, x_2]$. By symmetry $F(x_1) = - F(x_2)$. So
$$ \lVert Hf_N \rVert_1 = 4 F(x_2) = \frac4\pi \big( \log N + 1 + \log 2 \big) + o(1) \qquad (N \to \infty) . $$ {#eq:hhs-growth}
For the last step, $x_2 - N - \frac12 \to 0$. So $L(x_2) - L(x_2 - 1) = \log N + 1 + o(1)$, and the other two terms of $\pi F(x_2)$ tend to $2 \cdot \frac12 \log 2$.

For $N = 10$, $100$ and $1000$ the norms are $5.0886$, $8.0193$ and $10.9510$. The two differences are $2.9307$ and $2.9317$, near $\frac4\pi \log 10 = 2.9317$ (@fig:hhs-growth). Each block has a tail of the size $\frac{1}{\pi |x|}$ on both sides, up to the distance $N$. These four tails give the factor $\frac4\pi$.

::: figure fig:hhs-growth {fig=n13-hhs-growth width=0.95}
The norm of $Hf_N$ in $L^1(\mathbb{R})$ against $\log_{10} N$ for $N = 1, 2, 4, \dots, 2^{20}$. The straight line is $\frac4\pi (\log N + 1 + \log 2)$.
:::

So an integral $0$ alone gives no bound on $\lVert Hf \rVert_1$. We look for a space with a norm that grows for $f_N$, but only like $\log N$. This space is $H^1(\mathbb{R})$. It does not contain all integrable functions with the integral $0$, as @ex:hhs-not-hardy shows.

In complex analysis the Hardy spaces consist of analytic functions in the disc, and N29 treats them. In this chapter $H^1(\mathbb{R}^n)$ is always the Hardy space of functions on $\mathbb{R}^n$. The Sobolev space with the same letter is $W^{1,2}(\mathbb{R}^n)$ here.

::: check chk:hhs-opening
1. For which $c$ is the transform of $1_{[0, 1]} - c \, 1_{[0, 4]}$ integrable?
2. Compute $\lVert Hf_1 \rVert_1$ from @eq:hhs-growth, where $x_2 = 1 + \frac{\sqrt2}{2}$.
3. Find the leading term of $Hf_N(x)$ for $x \to \infty$.
:::
