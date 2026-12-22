---
title: One theorem in many forms
---

The function $\pi(x)$ counts each prime with the weight 1. The function $\psi(x) = \sum_{n \le x} \Lambda(n)$ counts the powers of $p$ with the weight $\log p$. The second looks less natural, but its main term is $x$, and its Dirichlet series is $-\frac{\zeta'(s)}{\zeta(s)}$. So we prove the theorem for $\psi$ and carry it over.

## Four statements

At $x = 10^6$ we have $\psi(x) = 999\,586.60$ and $\theta(x) = 998\,484.18$. The difference is about $1102$, not far from $\sqrt x = 1000$. In general a prime $p \le x$ has $\big\lfloor \frac{\log x}{\log p} \big\rfloor$ powers up to $x$, so its total weight in $\psi(x)$ is at most $\log x$. With $\pi(x) \le \frac{4x}{\log x}$ for $x \ge 2$ (@thm:cheb-bounds, and @ex:ands-theta-pi for real $x$) we get
$$ 0 \le \psi(x) \le \pi(x) \log x \le 4x . $$ {#eq:anpt-psi-bound}
Only the primes $p \le \sqrt x$ have a second power up to $x$. So for $x \ge 4$
$$ 0 \le \psi(x) - \theta(x) \le \pi(\sqrt x) \log x \le \frac{4 \sqrt x}{\log \sqrt x} \log x = 8 \sqrt x , $$ {#eq:anpt-psi-theta}
and the difference is 0 for $x < 4$.

::: proposition prop:anpt-equivalents (Forms of the prime number theorem)
Let $p_n$ be the $n$th prime. The following statements are equivalent, for $x \to \infty$ and $n \to \infty$.

(a) $\pi(x) \sim \frac{x}{\log x}$.

(b) $\theta(x) \sim x$.

(c) $\psi(x) \sim x$.

(d) $p_n \sim n \log n$.
:::

::: proof
By @ex:ands-theta-pi, $\frac{\theta(x)}{x} = \frac{\pi(x) \log x}{x} + O\big( \frac{1}{\log x} \big)$. So (a) and (b) are equivalent. By @eq:anpt-psi-theta, $\frac{\psi(x)}{x} = \frac{\theta(x)}{x} + O\big( \frac{1}{\sqrt x} \big)$. So (b) and (c) are equivalent.

Suppose (a), and take $x = p_n$. Then $\pi(p_n) = n$ and so $n = \frac{p_n}{\log p_n} (1 + o(1))$. The logarithm of this equation is $\log n = \log p_n - \log \log p_n + o(1)$. So $\log n \sim \log p_n$. The product of the two relations is $n \log n \sim p_n$.

Suppose (d). For $x \ge 2$ let $n = \pi(x)$, so that $p_n \le x < p_{n + 1}$. Both ends are $\sim n \log n$, because $(n + 1) \log(n + 1) \sim n \log n$. So $x \sim n \log n$. As before this gives $\log x \sim \log n$, and $n \sim \frac{x}{\log n} \sim \frac{x}{\log x}$.
:::

::: example ex:anpt-nth-prime (The 10 000th prime)
The main term for $n = 10^4$ is $10^4 \log 10^4 = 92\,103$. The 10 000th prime is $104\,729$, which is $1.1371$ times as large. For $n = 10, 100, 1000$ the quotients are $1.2595$, $1.1748$ and $1.1464$. They come down slowly, since the proof replaced $\log p_n$ by $\log n$ and the difference is about $\log \log n$. With this term, $n(\log n + \log \log n - 1)$ is $104\,307$, and the error is $0.4$ percent.
:::

## An error term moves too

Suppose that you know how small $\psi(x) - x$ is. What do you know about $\pi(x)$? The right partner of $\pi(x)$ is then $\operatorname{li}(x)$ and not $\frac{x}{\log x}$.

::: proposition prop:anpt-transfer (From ψ to π with an error)
Let $E \colon [2, \infty) \to [0, \infty)$ be Riemann integrable on each bounded interval, and suppose that $\psi(x) = x + O(E(x))$ for $x \ge 2$. Then for $x \ge 2$
$$ \pi(x) = \operatorname{li}(x) + O\Big( \frac{E(x) + \sqrt x}{\log x} + \int_2^x \frac{E(t)}{t \log^2 t}\, dt \Big) . $$ {#eq:anpt-transfer}
The constant depends only on the constant of the hypothesis.
:::

::: proof
Let $R(x) = \theta(x) - x$. Partial summation with the terms $\log p$ and the function $\frac{1}{\log t}$ gives
$$ \pi(x) = \frac{\theta(x)}{\log x} + \int_2^x \frac{\theta(t)}{t \log^2 t}\, dt . $$
Integration by parts gives $\operatorname{li}(x) = \frac{x}{\log x} - \frac{2}{\log 2} + \int_2^x \frac{t}{t \log^2 t}\, dt$. The difference is exact:
$$ \pi(x) - \operatorname{li}(x) = \frac{R(x)}{\log x} + \frac{2}{\log 2} + \int_2^x \frac{R(t)}{t \log^2 t}\, dt . $$ {#eq:anpt-transfer-exact}
By @eq:anpt-psi-theta, $R(t) = O(E(t) + \sqrt t)$. The part $\sqrt t$ gives the integral $\int_2^x \frac{dt}{\sqrt t \log^2 t}$. We cut it at $\sqrt x$. The first part is at most $\frac{2 x^{1/4}}{\log^2 2}$, and the second at most $\frac{2 \sqrt x}{\log^2 \sqrt x} = \frac{8 \sqrt x}{\log^2 x}$. Both are $O\big( \frac{\sqrt x}{\log x} \big)$, and so is the constant $\frac{2}{\log 2}$.
:::

At $x = 10^6$ the three terms on the right of @eq:anpt-transfer-exact are $-109.7$, $2.9$ and $-21.7$, and the sum is $-128.5$. Here $R(x) = -1515.8$, and most of it is the missing $\theta(x) - \psi(x)$. So the squares of the primes are the main reason why $\operatorname{li}(x)$ is larger than $\pi(x)$ in the table.

Two cases come later. If $E(x) = \sqrt x \log^2 x$, then the integral is at most $2 \sqrt x$, and $\pi(x) = \operatorname{li}(x) + O(\sqrt x \log x)$. Chapter 7 shows that the Riemann hypothesis gives this. If $E(x) = \frac{x}{\log^2 x}$, then $\pi(x) = \operatorname{li}(x) + O\big( \frac{x}{\log^3 x} \big)$ (@exr:anpt-transfer-log).

## The expansion of li

How far is $\operatorname{li}(x)$ from $\frac{x}{\log x}$? Integration by parts gave the next term, and we can repeat it.

::: proposition prop:anpt-li-expansion (Expansion of the logarithmic integral)
Let $K \ge 1$ be an integer. For $x \ge 2$
$$ \operatorname{li}(x) = \sum_{k = 1}^K \frac{(k - 1)!\, x}{\log^k x} + O_K\Big( \frac{x}{\log^{K + 1} x} \Big) . $$ {#eq:anpt-li-expansion}
In particular $\operatorname{li}(x) \sim \frac{x}{\log x}$, and the prime number theorem is also equivalent to $\pi(x) \sim \operatorname{li}(x)$.
:::

::: proof
For $k \ge 1$ integration by parts gives
$$ \int_2^x \frac{dt}{\log^k t} = \frac{x}{\log^k x} - \frac{2}{\log^k 2} + k \int_2^x \frac{dt}{\log^{k + 1} t} . $$
We start with $k = 1$ and use the formula $K$ times. The result is the sum of the statement, a constant that depends on $K$, and the integral $K! \int_2^x \frac{dt}{\log^{K + 1} t}$. We cut this integral at $\sqrt x$. Up to $\sqrt x$ it is at most $\frac{\sqrt x}{\log^{K + 1} 2}$, and from there on at most $\frac{x}{\log^{K + 1} \sqrt x} = \frac{2^{K + 1} x}{\log^{K + 1} x}$. All of this is $O_K\big( \frac{x}{\log^{K + 1} x} \big)$.
:::

@fig:anpt-li shows that three terms are much better than one. Are 25 terms better than three? For $x = 10^6$ the partial sums are as follows.

| $K$ | 1 | 2 | 3 | 6 | 12 | 14 | 20 | 25 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sum | 72 382.4 | 77 621.6 | 78 380.1 | 78 609.7 | 78 626.5 | 78 627.9 | 78 634.5 | 78 678.3 |

The true value is $78\,626.5$. The quotient of term $k + 1$ and term $k$ is $\frac{k}{\log x}$. So the terms get smaller while $k < \log x = 13.8$, and then they grow without bound. For each fixed $x$ the infinite series diverges. The proposition speaks about a fixed $K$ and $x \to \infty$, and for this it is enough.

::: figure fig:anpt-li {fig=t3-anpt-li width=0.9}
The sum of the first $K$ terms of the expansion, divided by $\operatorname{li}(x)$, for $K = 1$ (solid), $K = 2$ (dashed) and $K = 3$ (dotted). The horizontal axis is logarithmic.
:::

::: check chk:anpt-equivalents
1. Which prime powers does $\psi(100)$ count that $\theta(100)$ does not? How many are there?
2. Show that $\log p_n \sim \log n$ follows from $n \le p_n \le n^2$ for $n \ge 2$, without the prime number theorem.
3. Find a constant $a$ such that $\frac{x}{\log x - a} = \frac{x}{\log x} + \frac{x}{\log^2 x} + O\big( \frac{x}{\log^3 x} \big)$ for large $x$.
:::
