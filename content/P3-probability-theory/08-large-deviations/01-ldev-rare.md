---
title: Rare events decay exponentially
---

This section computes the tail $\mathbb{P}(S_n \ge xn)$ of the number of heads exactly, and finds that it decays like $e^{-n I(x)}$ with an explicit function $I$. The central limit theorem gets the exponent wrong.

## Coins far from the mean

Let $S_n$ be the number of heads in $n$ tosses of a fair coin, so $\mathbb{P}(S_n = k) = \binom{n}{k} 2^{-n}$. The tail $\mathbb{P}(S_n \ge xn)$ is a finite sum, but its terms are far below the smallest floating point numbers for large $n$. The Go function `BinomialTail` adds the logarithms of the terms, relative to the largest one, and so it keeps the full relative accuracy. For $x = 0.6$ it gives the following table. The column "normal" is the approximation $1 - \Phi(2(x - \frac12)\sqrt{n})$ of the central limit theorem, and the column "Chernoff" is the bound of @ex:lln-chernoff-coin.

| $n$ | $10$ | $50$ | $100$ | $200$ | $500$ | $1000$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(S_n \ge 0.6n)$ | $0.37695$ | $0.10132$ | $0.028444$ | $0.0028426$ | $4.4700 \times 10^{-6}$ | $1.3642 \times 10^{-10}$ |
| $-\frac1n \log \mathbb{P}(S_n \ge 0.6n)$ | $0.0976$ | $0.0458$ | $0.0356$ | $0.0293$ | $0.0246$ | $0.0227$ |
| normal | $0.26354$ | $0.07865$ | $0.022750$ | $0.0023389$ | $3.8721 \times 10^{-6}$ | $1.2698 \times 10^{-10}$ |
| Chernoff | $0.8176$ | $0.3654$ | $0.13351$ | $0.017826$ | $4.2426 \times 10^{-5}$ | $1.7999 \times 10^{-9}$ |

The second row falls slowly towards a limit. In @fig:ldev-opening the logarithm of the tail is nearly a straight line in $n$, and the slope of the line is $-I(0.6)$, with
$$ I(x) = x \log (2x) + (1 - x) \log \big(2(1 - x)\big) , \qquad 0 \le x \le 1 . $$ {#eq:ldev-coin-rate}
Here $I(0.6) = 0.6 \log 1.2 + 0.4 \log 0.8 = 0.020136$. This is the number $D(0.6 \,\|\, 0.5)$ of @ex:lln-chernoff-coin.

::: figure fig:ldev-opening {fig=p3-ldev-opening width=1.0 panels=2}
The tail $p_n = \mathbb{P}(S_n \ge xn)$ for a fair coin, for $x = 0.6$ and $x = 0.8$. (a) $\log_{10} p_n$ against $n$: the exact tail (dots), the normal approximation (dashed) and the Chernoff bound $e^{-n I(x)}$ (solid). (b) The exponent $-\frac1n \log p_n$ (dots), which tends to $I(x)$ (solid line). The normal approximation has the exponent $2(x - \frac12)^2$ in the limit (dashed line), which is too small for $x = 0.8$.
:::

## Exponential decay with an explicit exponent

The Chernoff bound gives $\mathbb{P}(S_n \ge xn) \le e^{-n I(x)}$ for $x \ge \frac12$ (@thm:chernoff-bound). A lower bound of the same form needs only one term of the sum.

::: example ex:ldev-coin-bounds (Both bounds for a fair coin)
Let $\frac12 \le x < 1$, let $k = \lceil xn \rceil$ be the least integer with $k \ge xn$, and let $y = k/n$. We claim
$$ \frac{1}{n + 1} \, e^{-n I(y)} \le \mathbb{P}(S_n \ge xn) \le e^{-n I(x)} . $$ {#eq:ldev-coin-bounds}
The right side is the Chernoff bound. For the left side, compare the fair coin with the coin that gives heads with the probability $y$. A short computation gives
$$ 2^{-n} = y^k (1 - y)^{n - k} \, e^{-n I(y)} , $$
since $\log$ of the right side is $k \log y + (n - k) \log (1 - y) - k \log (2y) - (n - k) \log (2(1 - y)) = -n \log 2$. So
$$ \mathbb{P}(S_n \ge xn) \ge \mathbb{P}(S_n = k) = \binom{n}{k} y^k (1 - y)^{n - k} \, e^{-n I(y)} . $$
The factor $\binom{n}{k} y^k (1 - y)^{n - k}$ is the mass at $k$ of the binomial law with $n$ trials and the success probability $y = k/n$. Its masses increase up to $k$ and decrease after $k$, since the ratio of the masses at $j + 1$ and $j$ is $\frac{(n - j) y}{(j + 1)(1 - y)}$, which is at least $1$ exactly when $j + 1 \le k + y$. So the mass at $k$ is the largest of $n + 1$ masses with the sum $1$, and it is at least $1/(n + 1)$.
:::

Since $y \to x$ and $I$ is continuous on $[0, 1]$, the two sides of @eq:ldev-coin-bounds give
$$ \lim_{n \to \infty} \frac1n \log \mathbb{P}(S_n \ge xn) = -I(x) , \qquad \frac12 \le x \le 1 . $$ {#eq:ldev-coin-limit}
For $x = 1$ this is the exact value $\mathbb{P}(S_n = n) = 2^{-n}$, and $I(1) = \log 2$. Factors that are powers of $n$, such as $1/(n + 1)$, cause the slow approach in the table: $\frac1n \log (n + 1)$ is still $0.0069$ at $n = 1000$. A finer count with Stirling's formula (@thm:stirling) shows that the true factor is of the order $1/\sqrt{n}$, as @fig:lln-chernoff of P1 suggests.

## What the central limit theorem says

The central limit theorem describes $S_n$ on the scale $\sqrt{n}$: $\mathbb{P}(S_n \ge \frac n2 + \frac{a}{2}\sqrt{n}) \to 1 - \Phi(a)$ for each fixed $a$. The event $\{S_n \ge xn\}$ with $x > \frac12$ is on the scale $n$: here $a = 2(x - \frac12)\sqrt{n} \to \infty$, and the theorem says only that the probability tends to $0$. The normal tail $1 - \Phi(a)$ behaves like $e^{-a^2/2}$, which is $e^{-2n(x - 1/2)^2}$. So the normal approximation has the exponent $2(x - \frac12)^2$ in place of $I(x)$. The Taylor series of @eq:ldev-coin-rate at $\frac12$ is
$$ I(x) = 2 \Big(x - \frac12\Big)^2 + \frac43 \Big(x - \frac12\Big)^4 + \cdots , $$
so the two exponents agree to the second order. At $x = 0.6$ they are $0.020136$ and $0.02$, and the normal approximation is good up to $n = 1000$. At $x = 0.8$ they are $0.192745$ and $0.18$, and the error grows exponentially:

| $n$ | $50$ | $100$ | $200$ | $500$ | $1000$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(S_n \ge 0.8n)$ | $1.1931 \times 10^{-5}$ | $5.5795 \times 10^{-10}$ | $1.6920 \times 10^{-18}$ | $8.2981 \times 10^{-44}$ | $8.2250 \times 10^{-86}$ |
| normal | $1.1045 \times 10^{-5}$ | $9.8659 \times 10^{-10}$ | $1.0760 \times 10^{-17}$ | $2.4232 \times 10^{-41}$ | $1.4078 \times 10^{-80}$ |
| ratio | $0.926$ | $1.77$ | $6.36$ | $292$ | $1.71 \times 10^5$ |

From $n = 500$ on, the normal approximation is even larger than the Chernoff bound, which is an upper bound for the true value. The central limit theorem is a statement about deviations of the order $\sqrt{n}$, and it says nothing reliable about deviations of the order $n$.

::: pitfall pit:ldev-clt-tails (The normal approximation in the far tail)
A small relative error in the exponent becomes a large factor: $e^{n(0.192745 - 0.18)} = e^{12.7}$ for $n = 1000$. Use the normal approximation for $\mathbb{P}(S_n \ge \frac n2 + a\sqrt{n})$ with $a$ of moderate size, and the rate function $I$ for $\mathbb{P}(S_n \ge xn)$ with $x$ fixed.
:::

The rest of the chapter answers three questions. Where does $I$ come from for other laws? Is the Chernoff bound always sharp in the exponent? And what replaces the single term $\mathbb{P}(S_n = k)$ in the lower bound when the law is not a coin?

::: check chk:ldev-rare
1. Compute $I(0.7)$ from @eq:ldev-coin-rate, and use @eq:ldev-coin-bounds to bound $\mathbb{P}(S_{100} \ge 70)$ above and below.
2. By symmetry, what is $\lim \frac1n \log \mathbb{P}(S_n \le 0.4 n)$?
3. For $x = 0.6$, how large must $n$ be so that the Chernoff bound is below $10^{-6}$?
:::
