---
title: Landau's lemma
---

A power series has a singular point on the circle that bounds its disc of convergence. For Dirichlet series this is false. The alternating series @eq:ands-alternating converges for $\sigma > 0$ only. But its function $(1 - 2^{1 - s}) \zeta(s)$ is holomorphic on the whole plane, by @eq:gz-eta and @thm:gz-functional-equation: the zero of the first factor at 1 cancels the pole. So no point stops the function, and still the series diverges for $\sigma < 0$.

@fig:ands-landau compares it with $\zeta(\sigma)$, which has a pole at the end of its half-plane.

::: figure fig:ands-landau {fig=t3-ands-landau width=1}
(a) The function $\zeta(\sigma)$ for real $\sigma > 1$. It has no bound near $\sigma = 1$, the abscissa of its series (dashed). (b) The function of the alternating series. The series diverges for $\sigma < 0$ (dotted part of the curve), but the function is smooth at $0$ and at $1$.
:::

Landau proved in 1905 that the signs make the difference. A function $F$, holomorphic for $\sigma > \sigma_c$, is called regular at the point $\sigma_c$ if there are a disc with the centre $\sigma_c$ and a holomorphic function on it that is equal to $F$ in the part $\sigma > \sigma_c$ of the disc. Otherwise $F$ has a singularity at $\sigma_c$.

::: theorem thm:ands-landau (Landau's lemma)
Let $F(s) = \sum a_n n^{-s}$ have a finite abscissa of convergence $\sigma_c$, and suppose that $a_n$ is real and $a_n \ge 0$ for all large $n$. Then $F$ has a singularity at the real point $s = \sigma_c$.
:::

The plan is this. If $F$ is regular at $\sigma_c$, then a Taylor series with a centre to the right of $\sigma_c$ converges a little to the left of $\sigma_c$. All terms of this Taylor series are $\ge 0$, so the series can be ordered back into a Dirichlet series, and it converges to the left of $\sigma_c$.

::: proof
A finite number of terms $a_n n^{-s}$ is a holomorphic function on $\mathbb{C}$. Without these terms the series has the same $\sigma_c$. So we may suppose $a_n \ge 0$ for all $n$.

Suppose that $F$ is regular at $\sigma_c$. Then $F$ extends to a holomorphic function on the open set $U$ that consists of the half-plane $\sigma > \sigma_c$ and of a disc with the centre $\sigma_c$. Let $b = \sigma_c + 1$. The closed disc $\lvert s - b \rvert \le 1$ touches the line $\sigma = \sigma_c$ only at $\sigma_c$, so it lies in $U$. It is compact, so there is a $\delta > 0$ such that the disc $\lvert s - b \rvert < 1 + 2\delta$ lies in $U$ too. By @thm:cif-analytic the Taylor series at $b$ converges to $F$ in this disc. With @thm:ands-convergence its value at the real point $c = b - 1 - \delta = \sigma_c - \delta$ is
$$ F(c) = \sum_{k = 0}^\infty \frac{F^{(k)}(b)}{k!} (c - b)^k = \sum_{k = 0}^\infty \frac{(b - c)^k}{k!} \sum_{n = 1}^\infty \frac{(\log n)^k a_n}{n^b} . $$ {#eq:ands-landau-taylor}
The two factors $(-1)^k$ have cancelled, so every term of the double sum is $\ge 0$. For all $N$ and $K$ we have
$$ \sum_{n \le N} \frac{a_n}{n^b} \sum_{k \le K} \frac{(b - c)^k (\log n)^k}{k!} = \sum_{k \le K} \frac{(b - c)^k}{k!} \sum_{n \le N} \frac{(\log n)^k a_n}{n^b} \le F(c) , $$
since we leave out only terms $\ge 0$. Fix $N$ and let $K \to \infty$. The inner sum on the left tends to $e^{(b - c) \log n} = n^{b - c}$, so $\sum_{n \le N} a_n n^{-c} \le F(c)$ for every $N$. The partial sums with terms $\ge 0$ are bounded, so the series converges at $c < \sigma_c$. This contradicts the definition of $\sigma_c$.
:::

This is **Landau's lemma**. The signs worked at one place: they made the partial sums of the double series at most $F(c)$.

::: remark rem:ands-landau-use
In practice you use the lemma in this form. Let $a_n \ge 0$ for all large $n$, let the series converge somewhere, and let $F$ extend to a function that is holomorphic at each point of the real half-line $\sigma > \beta$. Then $\sigma_c \le \beta$. So the series converges for $\sigma > \beta$, and $F$ is holomorphic on this whole half-plane. A statement on the real axis gives one on complex numbers.
:::

## The form for integrals

The integral formula @eq:ands-integral-formula has the sums $A(x)$ in place of the coefficients. A lemma for such integrals is even more useful, since $A(x)$ can have one sign when the $a_n$ do not. For real $s$, let $\int_1^\infty A(x) x^{-s - 1}\, dx$ be an improper Riemann integral. If $A(x)$ has one sign for $x \ge x_0$, then convergence at $s$ gives convergence at all larger real numbers. The infimum of these $s$ is the abscissa of convergence of the integral.

::: corollary cor:ands-landau-integral (Landau's lemma for integrals)
Let $A \colon [1, \infty) \to \mathbb{R}$ be Riemann integrable on each bounded interval, and suppose that there is an $x_0 \ge 1$ such that $A(x) \ge 0$ for all $x \ge x_0$, or $A(x) \le 0$ for all $x \ge x_0$. Let the integral
$$ I(s) = \int_1^\infty \frac{A(x)}{x^{s + 1}}\, dx $$
have the finite abscissa of convergence $\beta$. Then $I$ is holomorphic for $\sigma > \beta$, and it has a singularity at $s = \beta$.
:::

::: proof
Let $A(x) \ge 0$ for $x \ge x_0$; otherwise take $-A$. On a bounded interval $[u, v]$ the function $A$ is bounded, and $x^{-s} = \sum_k \frac{(-s \log x)^k}{k!}$ converges uniformly in $x$. So
$$ \int_u^v \frac{A(x)}{x^{s + 1}}\, dx = \sum_{k = 0}^\infty \frac{(-s)^k}{k!} \int_u^v \frac{A(x) (\log x)^k}{x}\, dx $$
is a power series in $s$ that converges for all $s$, and it is an entire function. This holds for $[1, x_0]$, where $A$ may take both signs. So we may leave out this part and write $I$ for the integral from $x_0$.

Let $\sigma_1 > \beta$. For $\sigma \ge \sigma_1$ and $v > u \ge x_0$ the integral from $u$ to $v$ is at most $\int_u^\infty A(x) x^{-\sigma_1 - 1}\, dx$ in absolute value, and this tends to 0 for $u \to \infty$. So the entire functions $\int_{x_0}^v A(x) x^{-s - 1}\, dx$ converge uniformly for $\sigma \ge \sigma_1$. By @thm:cif-weierstrass $I$ is holomorphic for $\sigma > \beta$, and
$$ I^{(k)}(s) = \int_{x_0}^\infty \frac{A(x) (-\log x)^k}{x^{s + 1}}\, dx . $$

Now suppose that $I$ is regular at $\beta$. As in the proof of @thm:ands-landau, with $b = \beta + 1$ there is a $\delta > 0$ such that the Taylor series of $I$ at $b$ converges at $c = \beta - \delta$. For every $v > x_0$
$$ \int_{x_0}^v \frac{A(x)}{x^{c + 1}}\, dx = \sum_{k = 0}^\infty \frac{(b - c)^k}{k!} \int_{x_0}^v \frac{A(x) (\log x)^k}{x^{b + 1}}\, dx \le \sum_{k = 0}^\infty \frac{(b - c)^k}{k!}\, (-1)^k I^{(k)}(b) = I(c) , $$
where the first equation is the exponential series for $x^{b - c}$ on a bounded interval, and the inequality holds because $A(x) (\log x)^k \ge 0$. So the integral over $[x_0, v]$ is bounded for $v \to \infty$, and it increases with $v$. It converges at $c < \beta$, a contradiction.
:::

Chapter 7 uses the corollary for $A(x) = \psi(x) - x \pm c \sqrt x$. Its integral is known from $\frac{\zeta'}{\zeta}$ and has no singularity on the real line to the right of $\frac12$. If $A(x)$ had one sign for large $x$, then $\zeta(s)$ could have no zero with $\sigma > \frac12$. So a bound from one side for a real function removes complex zeros.

::: check chk:ands-landau
1. The function $\frac{\zeta(2s)}{\zeta(s)}$ of $\lambda(n)$ is holomorphic at $s = 1$. Does Landau's lemma tell you anything about this series?
2. Let $a_n \ge 0$, and let $F$ be an entire function. What is $\sigma_c$?
3. Where did the proof of @thm:ands-landau use that $\sigma_c$ is finite?
:::
