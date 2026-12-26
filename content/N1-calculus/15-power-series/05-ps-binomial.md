---
title: The binomial series
---

For a natural number $m$ the binomial theorem gives $(1 + x)^m = \sum_{n=0}^m \binom{m}{n} x^n$ with
$$ \binom{m}{n} = \frac{m(m - 1) \cdots (m - n + 1)}{n!} . $$
The numerator makes sense for every real $m$. For $m = -1$ the quotient is $(-1)^n$, and $\sum (-1)^n x^n = (1 + x)^{-1}$ for $|x| < 1$. So the formula works for the exponent $-1$ as an infinite series. This section proves it for every rational exponent.

::: definition def:ps-binomial-series (Binomial series)
For a real number $\alpha$ and an integer $n \ge 0$, the binomial coefficient is
$$ \binom{\alpha}{n} = \frac{\alpha(\alpha - 1) \cdots (\alpha - n + 1)}{n!} , \qquad \binom{\alpha}{0} = 1 . $$
The **binomial series** with the exponent $\alpha$ is the power series $\sum_{n=0}^\infty \binom{\alpha}{n} x^n$.
:::

::: lean def:ps-binomial-series
:::

For $\alpha = \frac12$ the coefficients are $1, \frac12, -\frac18, \frac{1}{16}, -\frac{5}{128}, \frac{7}{256}, \dots$, and for $\alpha = -\frac12$ they are $\binom{-1/2}{n} = (-1)^n \binom{2n}{n}/4^n$, that is $1, -\frac12, \frac38, -\frac{5}{16}, \dots$. For a natural number $\alpha = m$ the factor $m - m$ makes all coefficients with $n > m$ zero, and the series is the polynomial of the binomial theorem.

::: lemma lem:ps-binomial-radius (The radius of the binomial series)
If $\alpha$ is not a natural number, the binomial series has the radius 1.
:::

::: proof
No factor $\alpha - k$ is zero, so all coefficients are $\ne 0$, and
$$ \frac{\bigl|\binom{\alpha}{n+1}\bigr|}{\bigl|\binom{\alpha}{n}\bigr|} = \frac{|\alpha - n|}{n + 1} \to 1 . $$
@prop:ps-ratio-radius gives $R = 1$.
:::

::: lean lem:ps-binomial-radius
:::

For a rational $\alpha = p/q$, with integers $p$ and $q \ge 1$, and for $x > -1$, we write $(1 + x)^{p/q}$ for the positive $q$-th root of $(1 + x)^p$, as in @sec:int-inverse.

::: theorem thm:binomial-series (Binomial series)
Let $\alpha = p/q$ be rational, with integers $p$ and $q \ge 1$. Then
$$ (1 + x)^{\alpha} = \sum_{n=0}^\infty \binom{\alpha}{n} x^n \qquad\text{for } |x| < 1 . $$ {#eq:ps-binomial}
:::

::: proof
If $\alpha$ is a natural number, this is the binomial theorem. Otherwise let $B(x)$ be the sum of the series on $(-1, 1)$, which exists by @lem:ps-binomial-radius.

Step 1: $(1 + x) B'(x) = \alpha B(x)$. By @thm:power-series-differentiable, $B'(x) = \sum_{n \ge 0} (n + 1) \binom{\alpha}{n+1} x^n$, and $x B'(x) = \sum_{n \ge 0} n \binom{\alpha}{n} x^n$. Add the two series. The coefficient of $x^n$ is
$$ (n + 1) \binom{\alpha}{n+1} + n \binom{\alpha}{n} = (\alpha - n) \binom{\alpha}{n} + n \binom{\alpha}{n} = \alpha \binom{\alpha}{n} , $$
since $(n + 1)\binom{\alpha}{n+1} = (\alpha - n)\binom{\alpha}{n}$ by the definition.

Step 2: $B(x)^q = (1 + x)^p$. Let $u(x) = B(x)^q (1 + x)^{-p}$ on $(-1, 1)$. The power $(1 + x)^{-p}$ with an integer exponent has the derivative $-p(1 + x)^{-p-1}$, by @thm:derivative-rules and the quotient rule when $-p < 0$. By the product rule, the chain rule (@thm:chain-rule) and Step 1,
$$ u'(x) = B(x)^{q-1} (1 + x)^{-p-1} \bigl( q (1 + x) B'(x) - p B(x) \bigr) = B(x)^{q-1} (1 + x)^{-p-1} (q\alpha - p) B(x) = 0 , $$
since $q\alpha = p$. By @prop:zero-derivative-constant, $u$ is constant on $(-1, 1)$, and $u(0) = B(0)^q = 1$. So $B(x)^q = (1 + x)^p$.

Step 3: $B(x) > 0$. Since $(1 + x)^p > 0$, Step 2 gives $B(x) \ne 0$ on $(-1, 1)$. The function $B$ is continuous by @thm:ps-uniform, and $B(0) = 1 > 0$. If $B(x) < 0$ at some $x$, @thm:intermediate-value would give a zero of $B$ between 0 and $x$. So $B(x) > 0$, and $B(x)$ is the positive $q$-th root of $(1 + x)^p$.
:::

::: lean thm:binomial-series
:::

The theorem holds for every real $\alpha$, with $(1 + x)^\alpha$ the real power of Chapter 16, and the same proof works there with $u(x) = B(x)(1 + x)^{-\alpha}$. @fig:ps-binomial draws the partial sums for $\alpha = \frac12$.

::: figure fig:ps-binomial {fig=n1-binomial-series width=1}
The binomial series for $\sqrt{1 + x}$. The partial sums of degree 1, 2, 5 and 10 approach $\sqrt{1 + x}$ on $(-1, 1)$, slowly near $x = -1$, where the graph has a vertical tangent. For $x > 1$ they swing away from the function, which is smooth there.
:::

::: example ex:ps-sqrt2 (The square root of 2)
At $x = 1$ the series for $\sqrt 2$ converges slowly. A better start is $2 = \frac{49}{25} \cdot \frac{50}{49}$, which gives
$$ \sqrt 2 = \frac75 \sqrt{1 + \tfrac{1}{49}} = \frac75 \Bigl(1 + \frac{1}{2 \cdot 49} - \frac{1}{8 \cdot 49^2} + \frac{1}{16 \cdot 49^3} - \cdots\Bigr) . $$
From $n = 1$ on, the terms alternate in sign, and they decrease in absolute value, since the ratio of two terms is $\frac{|1/2 - n|}{n + 1} \cdot \frac{1}{49} < 1$. So by @thm:alternating-series-test the error after the term of degree $n$ is at most the absolute value of the next term, times $\frac75$.

| $n$ | $\frac75 S_n$ | error | bound |
| --- | --- | --- | --- |
| 1 | $1.414285714\dots$ | $7.2 \times 10^{-5}$ | $7.3 \times 10^{-5}$ |
| 2 | $1.414212827\dots$ | $7.3 \times 10^{-7}$ | $7.4 \times 10^{-7}$ |
| 3 | $1.414213571\dots$ | $9.4 \times 10^{-9}$ | $9.5 \times 10^{-9}$ |
| 4 | $1.414213562\dots$ | $1.3 \times 10^{-10}$ | $1.4 \times 10^{-10}$ |

Each term gains about two digits, because each term has one more factor $\frac{1}{49}$.
:::

Outside $[-1, 1]$ the series diverges by @lem:ps-binomial-radius, unless $\alpha$ is a natural number, although $(1 + x)^\alpha$ is smooth for all $x > -1$. To find a root of a large number, first scale the number near 1, as in @ex:ps-sqrt2.

::: pitfall pit:ps-binomial-coefficient
If $\alpha$ is not a natural number, $\binom{\alpha}{n}$ is not a count of subsets, and it can be negative. Compute it with the rule $\binom{\alpha}{n+1} = \binom{\alpha}{n} \frac{\alpha - n}{n + 1}$, not with factorials.
:::

::: check chk:ps-binomial
1. Write the first four terms of the binomial series for $(1 + x)^{1/3}$.
2. Use the series for $(1 + x)^{-1/2}$ to give the first three terms of a power series for $1/\sqrt{1 - x^2}$.
3. Why does the series for $\sqrt{1 + x}$ not give $\sqrt{10}$ at $x = 9$? How can you rewrite $\sqrt{10}$ so that it does?
:::
