---
title: Weyl's theorem on polynomials
---

A real sequence $u_0, u_1, u_2, \dots$ is [[equidistributed-sequence|equidistributed]] modulo $1$ if the share of the $n < N$ with $u_n \bmod 1$ in $[a, b)$ tends to $b - a$ for all $0 \le a < b \le 1$ (@def:erg-equidistributed). A polynomial such as $\frac{n^2}{4}$ takes finitely many values modulo $1$. One irrational coefficient changes this.

::: theorem thm:uqe-weyl-polynomial (Weyl's theorem on polynomials)
Let $p(t) = c_d t^d + \dots + c_1 t + c_0$ be a real polynomial, and let at least one of the coefficients $c_1, \dots, c_d$ be irrational. Then the sequence $p(0), p(1), p(2), \dots$ is equidistributed modulo $1$.
:::

::: proof
*The first coefficient is irrational.* Let $c_d$ be irrational, $d \ge 1$. Put $p_d = p$ and take differences $p_{i-1}(t) = p_i(t + 1) - p_i(t)$ for $i = d, \dots, 1$. If $p_i$ has the first term $c \, t^i$, then $p_{i-1}$ has the first term $i c \, t^{i-1}$. So $p_0$ is the constant $\alpha = d! \, c_d$, and it is irrational. The points $q_n = (p_1(n), p_2(n), \dots, p_d(n)) \bmod 1$ of $\mathbb{T}^d$ satisfy $q_{n+1} = F_d(q_n)$ with the map $F_d$ of @prop:uqe-tower. By this proposition and @thm:erg-unique-uniform $A_N f(q_0) \to \int f \, dm$ for each $f \in C(\mathbb{T}^d)$. We take $f(x) = e^{2\pi i l x_d}$ with an integer $l \ne 0$ and get $\frac1N \sum_{n < N} e^{2\pi i l p(n)} \to 0$. This is Weyl's criterion (@thm:erg-weyl), so $p(n)$ is equidistributed modulo $1$.

*The general case.* Let $j \ge 1$ be the largest index for which $c_j$ is irrational, and let $s \ge 1$ be a common denominator of $c_{j+1}, \dots, c_d$, with $s = 1$ if $j = d$. For $0 \le r < s$ look at the numbers $n = si + r$ with $i \ge 0$. For $h > j$ the difference $(si + r)^{h} - r^{h}$ is a multiple of $s$, and $c_{h} s$ is an integer. So modulo $1$ the terms of degree greater than $j$ do not depend on $i$. The others form a polynomial in $i$ of degree $j$ with the first coefficient $c_j s^j$, which is irrational. By the first case $p(si + r)$ with $i = 0, 1, 2, \dots$ is equidistributed modulo $1$, for each $r$. The numbers $n < N$ split into these $s$ progressions, and the share of each of them tends to $\frac1s$. So $p(n)$ is equidistributed modulo $1$.
:::

The factor $d!$ is easy to forget. For $p(n) = n^2 \sqrt2$ the rotation number is $2\sqrt2$, not $\sqrt2$.

::: corollary cor:uqe-leading-digits (Leading digits)
Let $b \ge 2$ be an integer that is not a power of $10$, and let $k \ge 1$. The share of the $n \le N$ for which $b^{n^k}$ has the leading digit $d$ tends to $\log_{10}(1 + \frac1d)$.
:::

::: proof
The number $\log_{10} b$ is irrational. For if $b^s = 10^r$ with $r, s \ge 1$, then $b = 2^u 5^v$ with $us = r = vs$, so $u = v$ and $b = 10^u$. By @thm:uqe-weyl-polynomial $n^k \log_{10} b$ is equidistributed modulo $1$. The leading digit is $d$ exactly if this number modulo $1$ lies in $[\log_{10} d, \log_{10}(d + 1))$.
:::

So among the numbers $2^{n^2}$ the digit $1$ has the limit share $\log_{10} 2 = 0.3010\ldots$

## How even are the squares?

The star discrepancy $D_N^*$ of $u_1, \dots, u_N$ is the largest difference between the share of the points in $[0, t)$ and the length $t$, over all $t$ (@eq:erg-discrepancy). A sequence is equidistributed exactly if $D_N^* \to 0$.

| $N$ | $100$ | $1000$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- |
| $D_N^*$ of $n^2 \sqrt2$ | $0.0748$ | $0.0195$ | $0.0064$ | $0.0029$ |
| $D_N^*$ of $n \sqrt2$ | $0.0147$ | $0.0017$ | $0.0003$ | $0.00003$ |
| $\frac{1}{\sqrt N}$ | $0.1$ | $0.0316$ | $0.01$ | $0.0032$ |

For the squares the discrepancy has the size of $\frac{1}{\sqrt N}$, as for random points (@fig:uqe-weyl). Weyl's theorem gives no rate, and no rate holds for all irrational $\alpha$. T19 treats the rate for numbers such as $\sqrt2$.

::: figure fig:uqe-weyl {fig=n16-uqe-weyl width=0.95}
Left: the points $n^2\sqrt2 \bmod 1$ for $n \le 60$, joined in their order by chords of the circle. Right: the star discrepancy of $n^2\sqrt2$ and of $n\sqrt2$ for $N$ up to $10^4$, on logarithmic scales, with the dashed line $\frac{1}{\sqrt N}$.
:::

::: check chk:uqe-weyl
1. Which rotation number $\alpha$ belongs to $p(n) = \frac{\sqrt2}{6} n^3$?
2. Is $\frac{n^3}{3} + n\sqrt5$ equidistributed modulo $1$? Which $s$ does the proof take?
3. The numbers $n! \, e$ are not equidistributed modulo $1$: their distance to the nearest integer tends to $0$. Why is this no contradiction to the theorem?
:::
