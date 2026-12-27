---
title: The Möbius function
---

The values $\mu(n)$ are $1$, $-1$ and 0. Up to $10^6$ there are 607 926 numbers with $\mu(n) \ne 0$. The two signs almost cancel: the sum is 212.

::: definition def:anpt-mertens-function (Mertens function)
The **Mertens function** is $M(x) = \sum_{n \le x} \mu(n)$ for real $x \ge 1$.
:::

| $x$ | $M(x)$ | largest $\lvert M(y) \rvert$ for $y \le x$ | $\sum_{n \le x} \frac{\mu(n)}{n}$ | $\sum_{n \le x} \frac{\Lambda(n) - 1}{n}$ |
| --- | --- | --- | --- | --- |
| $10$ | $-1$ | 2 | $0.090476$ | $-1.234318$ |
| $10^2$ | $1$ | 4 | $0.031132$ | $-1.201753$ |
| $10^3$ | $2$ | 12 | $0.004412$ | $-1.156719$ |
| $10^4$ | $-23$ | 43 | $-0.002083$ | $-1.152967$ |
| $10^5$ | $-48$ | 132 | $-0.000487$ | $-1.153884$ |
| $10^6$ | $212$ | 368 | $0.000201$ | $-1.154834$ |

The fourth column seems to tend to 0, and the last one to a number near $-1.1544$. Compare it with $2\gamma = 1.154431\ldots$

::: theorem thm:anpt-mobius (Three sums with $\mu$ and $\Lambda$)
(a) $M(x) = o(x)$ for $x \to \infty$.

(b) The series $\sum_{n = 1}^\infty \frac{\mu(n)}{n}$ converges, and its sum is 0.

(c) The series $\sum_{n = 1}^\infty \frac{\Lambda(n) - 1}{n}$ converges, and its sum is $-2\gamma$.
:::

::: proof
(a) The numbers $a_n = 1 + \mu(n)$ are 0, 1 or 2, so $a_n \ge 0$ and $A(x) = \lfloor x \rfloor + M(x) = O(x)$. The series is $F(s) = \zeta(s) + \frac{1}{\zeta(s)}$ by @prop:ands-first-series. In the proof of @lem:anpt-log-derivative we saw that $g(s) = (s - 1)\, \zeta(s)$ has no zero on an open set $U$ that contains all $s$ with $\sigma \ge 1$. So $\frac{1}{\zeta(s)} = \frac{s - 1}{g(s)}$ is holomorphic on $U$, and so is $F(s) - \frac{1}{s - 1}$. By @thm:anpt-tauberian $\lfloor x \rfloor + M(x) \sim x$. So $\frac{M(x)}{x} \to 0$.

(b) First we show that the series converges. Partial summation with the terms $\mu(n)$ and the function $\frac1t$ gives $\sum_{n \le x} \frac{\mu(n)}{n} = \frac{M(x)}{x} + \int_1^x \frac{M(t)}{t^2}\, dt$. The first term tends to 0 by (a). The integral converges by part (a) of @thm:anpt-tauberian with $a_n = \mu(n)$ and $c = 0$: this part needs no sign, and $\frac{1}{\zeta(s)}$ is holomorphic on $U$.

Now the value. We know that the series $\sum \mu(n) n^{-s}$ converges at $s = 1$. By @thm:ands-convergence it converges uniformly for real $s$ in $[1, 2]$, so its sum is continuous there. For $s > 1$ the sum is $\frac{1}{\zeta(s)}$. So $\sum \frac{\mu(n)}{n} = \lim_{s \to 1} \frac{1}{\zeta(s)} = 0$.

(c) Let $a_n = \Lambda(n) - 1$. Then $A(x) = \psi(x) - \lfloor x \rfloor = O(x)$, and the series is $-\frac{\zeta'(s)}{\zeta(s)} - \zeta(s)$. By @lem:anpt-log-derivative this is holomorphic on an open set that contains all $s$ with $\sigma \ge 1$, and its value at 1 is $-2\gamma$. So part (a) of @thm:anpt-tauberian applies with $c = 0$, and $\int_1^\infty \frac{A(t)}{t^2}\, dt$ converges. Also $\frac{A(x)}{x} \to 0$ by the prime number theorem. As in (b), partial summation shows that the series converges, and @thm:ands-convergence shows that its sum is the limit $-2\gamma$ of the function for $s \to 1$.
:::

::: pitfall pit:anpt-abel
In (b) and (c) the order is important. The limit $\frac{1}{\zeta(s)} \to 0$ for $s \to 1$ does not show that $\sum \frac{\mu(n)}{n}$ converges. For $a_n = (-1)^{n + 1}$ the function $\sum a_n n^{-s}$ tends to $\frac12$ for $s \to 0$, but the series $1 - 1 + 1 - \cdots$ diverges. The value of the function gives the sum only after you know that the series converges.
:::

## The way back

Each part of the theorem gives the prime number theorem back, so all of these statements have the same strength.

Suppose (c), and let $L(x) = \sum_{n \le x} \frac{\Lambda(n) - 1}{n}$ with the limit $\ell$. Partial summation with the function $t$ gives $\psi(x) - \lfloor x \rfloor = x L(x) - \int_1^x L(t)\, dt$. Both terms on the right are $\ell x + o(x)$. So $\psi(x) \sim x$. The value of $\ell$ plays no role. In the same way $M(x) = x\, m(x) - \int_1^x m(t)\, dt$ with $m(x) = \sum_{n \le x} \frac{\mu(n)}{n}$, so (b) gives (a).

The step from (a) to $\psi(x) \sim x$ is longer, since $\mu$ and $\Lambda$ are different functions. The bridge is the identity
$$ \Lambda(n) - 1 = \sum_{ab = n} \mu(a)\, f(b) - 2\gamma\, \varepsilon(n) , \qquad f = \log - \tau + 2\gamma , $$ {#eq:anpt-mobius-bridge}
where $\varepsilon(1) = 1$ and $\varepsilon(n) = 0$ for $n > 1$. It holds because $\mu * \log = \Lambda$, $\mu * \tau = \mathbf{1}$ and $\mu * \mathbf{1} = \varepsilon$. By @eq:ands-log-factorial and @thm:ands-divisor the sum of $f(b)$ up to $x$ is only $O(\sqrt x)$. So the hyperbola method (@lem:ands-hyperbola) can use the small sums of $\mu$ and the small sums of $f$ together. You do this in @exr:anpt-mobius-to-psi.

## How small is M(x)?

The table has six values of $M(x)$, and @fig:anpt-mobius has all values up to $10^6$.

::: figure fig:anpt-mobius {fig=t3-anpt-mobius width=0.95}
The Mertens function $M(x)$ for $x \le 10^6$, and the curves $\sqrt x$ and $-\sqrt x$ (dashed). In this range $\lvert M(x) \rvert < \sqrt x$ for all $x > 1$.
:::

The picture shows much more than $M(x) = o(x)$. What can we conclude? A bound $M(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ for every $\varepsilon > 0$ would show that the integral $\frac{1}{\zeta(s)} = s \int_1^\infty M(x)\, x^{-s - 1}\, dx$ converges for $\sigma > \frac12$. Then $\zeta(s)$ would have no zero there. This is the Riemann hypothesis, and it has no refereed proof as of December 2026. A preprint of OpenAI, dated December 11, 2026, claims a proof [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it. Chapter 12 comes back to $M(x)$, and it shows that a table up to $10^6$ is weak evidence.

::: check chk:anpt-mobius
1. Compute $M(10)$ and $\sum_{n \le 10} \frac{\mu(n)}{n}$ by hand.
2. The mean value of $\mu(n)$ is 0. What does this say about the squarefree numbers with an even number and with an odd number of prime factors?
3. Which constant do you get in (c) if you replace $\Lambda(n) - 1$ by $\Lambda(n) - 1 - \mu(n)$?
:::
