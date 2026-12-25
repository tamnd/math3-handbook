---
title: The impulse response
---

We know a linear map on a finite-dimensional space when we know it on a basis. For an LTI system one output is enough.

## One knock

::: definition def:ltis-impulse-response (Unit impulse, impulse response)
The **unit impulse** is the signal $\delta$ with $\delta[0] = 1$ and $\delta[n] = 0$ for $n \ne 0$. The **impulse response** of an LTI system $T$, defined on a space that contains $\delta$, is the signal $h = T\delta$.
:::

::: lean def:ltis-impulse-response
:::

The average of three neighbors has $h[n] = \frac13$ for $n = -1, 0, 1$ and $h[n] = 0$ for the other $n$. The recursion starts from rest, so $h[n] = 0$ for $n < 0$ and $h[0] = 0.1$. After the time $0$ the input is $0$, so $h[n] = 0.1 \cdot 0.9^n$ for $n \ge 0$. These samples add up to $1$.

The shifted impulse $S^k\delta$ is $1$ at the time $k$ and $0$ elsewhere. So a finite signal is the finite sum $x = \sum_k x[k]\, S^k\delta$. Linearity and time invariance give the output, since $TS = ST$ implies $TS^{-1} = S^{-1}T$:
$$ Tx = \sum_k x[k]\, T S^k \delta = \sum_k x[k]\, S^k h , \qquad (Tx)[n] = \sum_k x[k]\, h[n-k] . $$ {#eq:ltis-sum-of-responses}
Each input sample $x[k]$ starts a copy of $h$ at the time $k$, with the height $x[k]$, and the output is the sum of the copies. See @fig:ltis-impulse.

::: figure fig:ltis-impulse {fig=c6-ltis-impulse width=1}
Left column: the input $x = (1, 2, -1)$ at the times $0, 1, 2$, split into three shifted impulses. Right column: each impulse gives a shifted response of the recursion $y[n] = 0.7\, y[n-1] + x[n]$ with the same factor, and the sum of the three responses at the top is the output for $x$.
:::

## All bounded systems on $\ell^p$ are convolutions

For an infinite signal the sum over $k$ is infinite. Can we still exchange $T$ with it? In $\ell^p$ with $p < \infty$ we can, as soon as $T$ is bounded, that is, $\lVert Tx \rVert_p \le C \lVert x \rVert_p$ for a constant $C$. The smallest such $C$ is the norm $\lVert T \rVert$.

::: theorem thm:ltis-convolution (Bounded LTI systems are convolutions) {lean="none: Mathlib has lp spaces, but not the duality of l^p and l^q with the norm of the impulse response, nor the convergence of the convolution sum for a bounded system on l^p"}
Let $1 \le p < \infty$, and let $T \colon \ell^p \to \ell^p$ be linear, bounded and time-invariant, with the impulse response $h = T\delta$. Let $q$ be the conjugate exponent, $\frac1p + \frac1q = 1$. Then $h \in \ell^p \cap \ell^q$ with $\lVert h \rVert_q \le \lVert T \rVert$. For every $x \in \ell^p$ and every $n$ the sum
$$ (Tx)[n] = \sum_{k \in \mathbb{Z}} x[k]\, h[n-k] $$ {#eq:ltis-convolution-sum}
converges absolutely and has this value.
:::

::: proof
For a finite $x$, @eq:ltis-convolution-sum is @eq:ltis-sum-of-responses. Also $h = T\delta \in \ell^p$.

*The bound for $h$.* Fix $n$ and put $g[k] = h[n-k]$. For each finite $x$,
$$ \Big\lvert \sum_k x[k]\, g[k] \Big\rvert = \lvert (Tx)[n] \rvert \le \lVert Tx \rVert_p \le \lVert T \rVert\, \lVert x \rVert_p . $$ {#eq:ltis-functional-bound}
For $p = 1$ and $q = \infty$, take $x = S^k\delta$ to get $\lvert g[k] \rvert \le \lVert T \rVert$ for every $k$. For $p > 1$, let $N \ge 1$ and choose $x[k] = \overline{g[k]}\, \lvert g[k] \rvert^{q-2}$ for the $k$ with $\lvert k \rvert \le N$ and $g[k] \ne 0$, and $x[k] = 0$ for the others. Put $A = \sum_{\lvert k \rvert \le N} \lvert g[k] \rvert^q$. The sum in @eq:ltis-functional-bound is $A$. Since $(q-1)p = q$, we have $\lVert x \rVert_p = A^{1/p}$. So $A \le \lVert T \rVert A^{1/p}$, which gives $A^{1/q} \le \lVert T \rVert$. Let $N \to \infty$ to get $\lVert g \rVert_q \le \lVert T \rVert$. The signal $g$ is $h$ reversed and moved, so $\lVert h \rVert_q = \lVert g \rVert_q$.

*Every $x \in \ell^p$.* By Hölder's inequality the sum in @eq:ltis-convolution-sum converges absolutely. Let $x_N[k] = x[k]$ for $\lvert k \rvert \le N$ and $x_N[k] = 0$ otherwise. Since $p < \infty$, the number $\lVert x - x_N \rVert_p^p = \sum_{\lvert k \rvert > N} \lvert x[k] \rvert^p$ tends to $0$. So $\lvert (Tx)[n] - (Tx_N)[n] \rvert \le \lVert T \rVert\, \lVert x - x_N \rVert_p \to 0$. On the other side, $(Tx_N)[n] = \sum_{\lvert k \rvert \le N} x[k] h[n-k]$ tends to the full sum.
:::

The last part of the proof uses that the finite signals are [[dense-subset|dense]] in $\ell^p$.

## A system that no convolution describes

The finite signals are not dense in $\ell^\infty$, since the constant signal $1$ has the distance at least $1$ from each of them. At $p = \infty$ the statement is false.

A [[banach-limit]] $L$ gives a number $L(u_1, u_2, \dots)$ to each bounded real sequence. It is linear, nonnegative on nonnegative sequences and $1$ on the constant $1$, and it does not change when the first term is removed (@def:hahn-banach-limit). Such an $L$ exists, and it equals the limit of every convergent sequence (@thm:hahn-banach-limit-exists). For complex sequences we apply $L$ to both parts.

::: proposition prop:ltis-banach-limit (A system with impulse response 0) {lean="none: Mathlib has no Banach limits, which need the Hahn-Banach theorem with a shift-invariant functional on l^infinity"}
Let $L$ be a Banach limit. For $x \in \ell^\infty$ let $Tx$ be the constant signal with the value $L(x[1], x[2], x[3], \dots)$. Then $T \colon \ell^\infty \to \ell^\infty$ is linear, bounded with the norm $1$, and time-invariant. Its impulse response is $0$, but $T$ maps the constant signal $1$ to itself.
:::

A Banach limit looks only at the far future of $x$. A knock is over by then, and a shift does not change the far future. @exr:ltis-banach-limit asks for the proof. So on $\ell^\infty$ the impulse response does not determine the system. From here on we start from the response $h$ and study the system that it defines.

::: check chk:ltis-impulse
1. Find the impulse response of $y[n] = x[n] - x[n-1]$ and of $y[n] = x[n-3]$.
2. A system on $\ell^2$ is bounded and LTI, and its response to $\delta$ is $h = (1, 1)$ at the times $0$ and $1$. What is its response to the input $(2, 0, 5)$ at the times $0, 1, 2$?
3. Let $T$ be the system of @prop:ltis-banach-limit. What is $Tx$ for $x[n] = 3 + 2^{-\lvert n \rvert}$, and what does @eq:ltis-convolution-sum give with $h = 0$?
:::
