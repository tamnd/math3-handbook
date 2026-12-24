---
title: $\pi$ is not a Liouville number
---

How near can fractions be to $\pi$? For $\pi^2$ a double integral gives good fractions. We use
$$ \zeta(2) = \sum_{n=1}^{\infty}\frac{1}{n^2} = \frac{\pi^2}{6} = \iint_{[0,1]^2}\frac{dx\,dy}{1-xy} . $$ {#eq:dliu-zeta-integral}
The sum is computed in N5 (@prop:res-basel). The integral is improper at the corner $(1, 1)$, and N2 computes it (@exr:mult-basel). In this section $d_n$ is the least common multiple of $1, 2, \dots, n$, and
$$ \delta = \Bigl(\frac{\sqrt5-1}{2}\Bigr)^5 = 0.0901\ldots, \qquad \log\frac1\delta = 2.4060\ldots $$

::: theorem thm:dliu-beukers (Beukers's fractions for $\zeta(2)$) {lean="none: not in Mathlib"}
For $n \geq 1$ let $b_n = \sum_{k=0}^{n}\binom nk^2\binom{n+k}k$. There are rational numbers $a_n$ with $d_n^2a_n \in \mathbb{Z}$ and
$$ \bigl\lvert b_n\zeta(2) - a_n\bigr\rvert^{1/n} \to \delta \quad (n \to \infty), \qquad 1 \leq b_n \leq \varphi\,\delta^{-n}, \qquad \varphi = \frac{1+\sqrt5}{2} . $$
The number $b_n\zeta(2) - a_n$ has the sign $(-1)^n$, so it is not $0$.
:::

::: proof
*The function.* Let
$$ P_n(x) = \frac{1}{n!}\frac{d^n}{dx^n}\bigl(x^n(1-x)^n\bigr) = \sum_{k=0}^{n}(-1)^k\binom nk\binom{n+k}kx^k . $$ {#eq:dliu-legendre}
It is a Legendre polynomial, moved to $[0, 1]$. Let
$$ I_n = \iint_{[0,1]^2}\frac{P_n(x)(1-y)^n}{1-xy}\,dx\,dy . $$ {#eq:dliu-beukers}
The absolute value of the integrand is at most a constant times $\frac{1}{1-xy}$, so the improper integral exists.

*The value.* Let $r, s \geq 0$. For $K \geq 1$ the integral of $x^ry^s\frac{1-(xy)^K}{1-xy}$ over the square is $\sum_{k<K}\frac{1}{(k+r+1)(k+s+1)}$. The rest is at most $\iint\frac{(xy)^K}{1-xy} = \zeta(2) - \sum_{k<K}\frac{1}{(k+1)^2}$, by @eq:dliu-zeta-integral, and tends to $0$. So
$$ \iint_{[0,1]^2}\frac{x^ry^s}{1-xy}\,dx\,dy = \sum_{k=0}^{\infty}\frac{1}{(k+r+1)(k+s+1)} . $$
For $r = s$ this is $\zeta(2) - \sum_{i=1}^{r}\frac{1}{i^2}$. For $r > s$ it is a telescoping sum with the value $\frac{1}{r-s}\sum_{i=s+1}^{r}\frac1i$, and for $r < s$ exchange $r$ and $s$. If $r, s \leq n$, then $i$ and $\lvert r-s\rvert$ divide $d_n$. So $d_n^2$ times each finite sum is an integer. Now expand $P_n(x)(1-y)^n$ into powers. The terms with $r = s = k$ have the coefficient $(-1)^k\binom nk\binom{n+k}k \cdot (-1)^k\binom nk$. Together they give $b_n\zeta(2)$ minus a rational number. Hence $I_n = b_n\zeta(2) - a_n$ with $d_n^2a_n \in \mathbb{Z}$.

*The size.* For fixed $y \in [0, 1)$ integrate by parts $n$ times with respect to $x$. The boundary terms are $0$, because $x^n(1-x)^n$ has zeros of order $n$ at $0$ and $1$. The $n$th derivative of $\frac{1}{1-xy}$ is $\frac{n!\,y^n}{(1-xy)^{n+1}}$. So
$$ I_n = (-1)^n\iint_{[0,1]^2}w(x, y)^n\frac{dx\,dy}{1-xy}, \qquad w(x, y) = \frac{x(1-x)y(1-y)}{1-xy} . $$ {#eq:dliu-positive-integral}
The integrand is positive inside the square, which gives the sign.

*The maximum of $w$.* Let $xy = v^2$ with $0 < v < 1$. Then $x + y \geq 2v$, so $(1-x)(1-y) = 1 - (x+y) + v^2 \leq (1-v)^2$ and
$$ w(x, y) \leq \frac{v^2(1-v)^2}{1-v^2} = \frac{v^2(1-v)}{1+v} . $$
The logarithmic derivative of the right side is $\frac2v - \frac{2}{1-v^2}$. It changes its sign from plus to minus at the root $v_0 = \frac{\sqrt5-1}{2}$ of $1 - v^2 = v$. There $1 - v_0 = v_0^2$ and $1 + v_0 = 1/v_0$, so the maximum is $v_0^5 = \delta$, and $w$ takes it at $x = y = v_0$.

*The limit.* By @eq:dliu-positive-integral, $\lvert I_n\rvert \leq \delta^n\zeta(2)$. For the other direction let $0 < \eta < \delta$. Since $w$ is continuous, $w > \delta - \eta$ on a small square around $(v_0, v_0)$. Let $E$ be its area. As $\frac{1}{1-xy} \geq 1$, we get $\lvert I_n\rvert \geq (\delta-\eta)^nE$. So $\lvert I_n\rvert^{1/n}$ is at most $\delta\,\zeta(2)^{1/n}$ and at least $(\delta-\eta)E^{1/n}$. The limits for $n \to \infty$ are $\delta$ and $\delta - \eta$, and $\eta$ was arbitrary.

*The denominators.* Let $t > 1$ and $u = t^{-2}$. In a product of three sums with positive terms keep only the terms with equal $k$:
$$ b_n = \sum_{k=0}^{n}\binom nkt^k \cdot \binom nkt^k \cdot \binom{n+k}ku^k \leq (1+t)^n(1+t)^n(1-u)^{-n-1} . $$
For $t = \varphi$ we have $1 + t = \varphi^2$ and $1 - u = 1/\varphi$. So $b_n \leq \varphi^{4n}\varphi^{n+1} = \varphi\,\delta^{-n}$. The term $k = 0$ gives $b_n \geq 1$.
:::

@fig:dliu-beukers shows why only the maximum of $w$ matters for large $n$.

::: figure fig:dliu-beukers {fig=t8-dliu-beukers width=0.95}
The integrand $w^n/(1-xy)$ on the unit square for $n = 1$ and $n = 5$. The curves are the levels $0.2$, $0.4$, $0.6$ and $0.8$ of its least upper bound. For $n = 1$ this bound belongs to the corner $(1, 1)$. For large $n$ the mass collects near $(v_0, v_0)$ with $v_0 = 0.618\ldots$
:::

::: example ex:dliu-zeta-fractions (The first fractions)
The numbers $b_0, \dots, b_4$ are $1, 3, 19, 147, 1251$. The fractions $a_n/b_n$ for $n = 1, \dots, 4$ are
$$ \frac53, \qquad \frac{125}{76}, \qquad \frac{8705}{5292}, \qquad \frac{10975}{6672} . $$
Their distances from $\zeta(2) = 1.644934\ldots$ are about $0.022$, $0.00020$, $0.0000017$ and $0.000000014$. Each step gives about two more decimals.
:::

## The least common multiple

The number $a_n$ is not an integer, and $d_n^2$ makes it one. How large is $d_n$? By definition $\log d_n = \psi(n)$ with Chebyshev's function $\psi(x) = \sum_{p^k \leq x}\log p$ (@def:cheb-theta-psi, @exr:cheb-lcm).

::: lemma lem:dliu-lcm (Chebyshev's upper bound) {lean="none: Mathlib has only weaker bounds for the functions of Chebyshev"}
There is an absolute constant $C$ such that for all real $x \geq 2$
$$ \psi(x) \leq 1.1056\,x + C\log^2x . $$
In particular $d_n \leq e^{1.1056n + C\log^2n}$ for $n \geq 2$.
:::

::: proof
For $x > 0$ let $T(x) = \log(\lfloor x\rfloor!)$. In $\lfloor x\rfloor!$ the prime $p$ has the exponent $\sum_k\lfloor x/p^k\rfloor$ (@thm:cheb-legendre-formula). Since $\lfloor x/p^k\rfloor$ counts the $j \geq 1$ with $p^k \leq x/j$, we get $T(x) = \sum_{j \geq 1}\psi(x/j)$. Chebyshev's combination is
$$ T(x) - T\bigl(\tfrac x2\bigr) - T\bigl(\tfrac x3\bigr) - T\bigl(\tfrac x5\bigr) + T\bigl(\tfrac x{30}\bigr) = \sum_{j=1}^{\infty}\varepsilon_j\,\psi\bigl(\tfrac xj\bigr) . $$ {#eq:dliu-chebyshev}
Here $\varepsilon_j$ is $1$ minus the number of the divisors $2, 3, 5$ of $j$, plus $1$ if $30 \mid j$. It depends only on $j$ modulo $30$. It is $1$ for $j = 1, 7, 11, 13, 17, 19, 23, 29$. It is $-1$ for $j = 6, 10, 12, 15, 18, 20, 24, 30$, and it is $0$ for the other $j \leq 30$. So the nonzero signs alternate: $1$ at $j = 1$, $-1$ at $6$, $1$ at $7$, $-1$ at $10$, and so on. The function $\psi$ does not decrease. Hence the sum in @eq:dliu-chebyshev is at least $\psi(x) - \psi(x/6)$.

For the size of $T$ let $y \geq 1$, and compare $\sum_{k \leq y}\log k$ with $\int_1^y\log u\,du = y\log y - y + 1$. The difference is at most $\log y$, so $\lvert T(y) - y\log y + y\rvert \leq 1 + \log y$. Let $x \geq 30$ and use this for all five terms. Since $1 - \frac12 - \frac13 - \frac15 + \frac1{30} = 0$, the terms $x\log x$ and $x$ cancel. This leaves
$$ \psi(x) - \psi\bigl(\tfrac x6\bigr) \leq A_0x + 5(1+\log x), \qquad A_0 = \frac{\log2}2 + \frac{\log3}3 + \frac{\log5}5 - \frac{\log30}{30} = 0.92129\ldots $$

This holds for every real $x \geq 30$. Apply it to $x, x/6, x/36, \dots$ as long as the number is at least $30$. There are at most $1 + \log x$ steps, and the last number is less than $30$. Add the inequalities:
$$ \psi(x) \leq A_0x\Bigl(1 + \frac16 + \frac1{36} + \dots\Bigr) + 5(1+\log x)^2 + \psi(30) . $$
The geometric series has the sum $\frac65$, and $\frac65A_0 = 1.10555\ldots < 1.1056$. For $x \geq 2$ the other terms are at most $C\log^2x$, and for $2 \leq x < 30$ so is $\psi(x) \leq \psi(30)$.
:::

By the prime number theorem $\frac1n\log d_n \to 1$. @fig:dliu-lcm agrees with this, but our proof does not need it.

::: figure fig:dliu-lcm {fig=t8-dliu-lcm width=0.85}
The values $\frac1n\log d_n$ for $n \leq 400$, with the lines at Chebyshev's constants $0.92129$ and $1.10555$. The largest value is $1.0388\ldots$ at $n = 113$.
:::

## The exponent of $\pi^2$

::: theorem thm:dliu-pi-squared (A measure for $\pi^2$) {lean="none: not in Mathlib"}
The number $\pi^2$ is irrational, and $\mu(\pi^2) \leq 24.7$.
:::

::: proof
*Integers.* We want one base $r$ for the upper and the lower bound. The size of $d_n^2$ is not known exactly, so we fill it up. Let $D = 2.2112$ and
$$ k_n = \bigl\lceil e^{Dn}/d_n^2\bigr\rceil, \qquad e^{Dn} \leq k_nd_n^2 \leq e^{Dn} + d_n^2 . $$
By @lem:dliu-lcm, $d_n^2 \leq e^{Dn + 2C\log^2n}$, so $k_nd_n^2 = e^{Dn(1+o(1))}$. The numbers $k_nd_n^2b_n$ and $k_nd_n^2a_n$ are integers.

*The lemma.* Write $\Lambda = \log(1/\delta) = 2.40605\ldots$ By @thm:dliu-beukers,
$$ \bigl\lvert k_nd_n^2b_n\zeta(2) - k_nd_n^2a_n\bigr\rvert = e^{-(\Lambda-D)n(1+o(1))}, \qquad k_nd_n^2b_n \leq e^{(\Lambda+D)n(1+o(1))} . $$
Since $D < \Lambda$, @lem:dliu-sequence applies with $r = e^{-(\Lambda-D)}$ and $R = e^{\Lambda+D}$. So $\zeta(2)$ is irrational, and
$$ \mu(\zeta(2)) \leq 1 + \frac{\Lambda+D}{\Lambda-D} = 24.695\ldots $$

*From $\zeta(2)$ to $\pi^2$.* If $\lvert\zeta(2) - \frac pq\rvert > cq^{-\nu}$ for all $p$ and $q \geq 1$, then $\lvert\pi^2 - \frac pq\rvert = 6\lvert\zeta(2) - \frac{p}{6q}\rvert > 6c\,(6q)^{-\nu}$. So by @prop:dliu-measure-exponent, $\mu(\pi^2) \leq \mu(\zeta(2))$.
:::

@fig:dliu-two-bounds shows the irrationality of $\zeta(2)$ without the lemma. If $\zeta(2)$ had the denominator $q$, then $d_n^2\lvert b_n\zeta(2) - a_n\rvert$ would be at least $1/q$ for each $n$. But it tends to $0$.

::: figure fig:dliu-two-bounds {fig=t8-dliu-two-bounds width=0.85}
The logarithm of $d_n^2\lvert b_n\zeta(2) - a_n\rvert$ for $n \leq 24$ (dots), its upper bound $\log(d_n^2\delta^n\zeta(2))$, and the lower bound $-\log q$ that would hold if $\zeta(2)$ had the denominator $q = 1000$. At $n = 10$ the upper bound is less than $-\log q$, which is impossible.
:::

::: corollary cor:dliu-pi-measure (A measure for $\pi$) {lean="none: not in Mathlib"}
The number $\pi$ is not a Liouville number, and $\mu(\pi) \leq 49.4$.
:::

::: proof
Let $\nu > 24.7$. By @prop:dliu-measure-exponent there is $c > 0$ with $\lvert\pi^2 - P/Q\rvert > cQ^{-\nu}$ for all $P$ and $Q \geq 1$. Take $p/q$ with $\lvert\pi - p/q\rvert < 1$. Then $\lvert\pi + p/q\rvert < 8$, and with $P = p^2$ and $Q = q^2$
$$ \Bigl\lvert\pi - \frac pq\Bigr\rvert = \frac{\lvert\pi^2 - p^2/q^2\rvert}{\lvert\pi + p/q\rvert} > \frac{c}{8q^{2\nu}} . $$
For the other fractions the error is at least $1$. So $\pi$ has a measure of irrationality with the exponent $2\nu$ for each $\nu > 24.7$, and $\mu(\pi) \leq 49.4$.
:::

::: remark rem:dliu-pnt (With the prime number theorem)
The prime number theorem is stated without proof in T1 (@rem:cheb-pnt). It gives $d_n = e^{n(1+o(1))}$. Then $d_n^2b_n$ and $d_n^2a_n$ need no factor $k_n$, and $D = 2$ gives $\mu(\pi^2) \leq 1 + \frac{\Lambda+2}{\Lambda-2} \leq 11.86$. The best refereed bound for $\pi$ itself is $\mu(\pi) \leq 7.1033$, by Zeilberger and Zudilin [@zeilbergerzudilin2020]. A preprint of 2026 claims that $\mu(\pi) = 2$ [@openai2026h]. It is not refereed.
:::

::: check chk:dliu-zeta-two
1. Why does the proof of @thm:dliu-pi-squared need the limit of $\lvert I_n\rvert^{1/n}$ and not only an upper bound?
2. Compute $I_1 = 3\zeta(2) - 5$ from @eq:dliu-beukers with $P_1(x) = 1 - 2x$.
3. Why does it matter that $2 \cdot 1.1056 < 2.4060$?
:::
