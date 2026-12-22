---
title: The impulse response
---

A linear map between finite-dimensional spaces is known when we know it on a basis. An LTI system needs even less. One output is enough, because the other basis signals are shifts of the first one.

## One knock

::: definition def:ltis-impulse-response (Unit impulse, impulse response)
The **unit impulse** is the signal $\delta$ with $\delta[0] = 1$ and $\delta[n] = 0$ for $n \ne 0$. The **impulse response** of an LTI system $T$, defined on a space that contains $\delta$, is the signal $h = T\delta$.
:::

The average of three neighbors has $h[n] = \frac13$ for $n = -1, 0, 1$ and $h[n] = 0$ for the other $n$. The weights $\frac14, \frac12, \frac14$ are their own impulse response, with $h[-1] = \frac14$, $h[0] = \frac12$ and $h[1] = \frac14$. For the recursion we compute. Rest means $h[n] = 0$ for $n < 0$. Then $h[0] = 0.1$, and after the time $0$ the input is $0$, so $h[1] = 0.09$, $h[2] = 0.081$, and
$$ h[n] = 0.1 \cdot 0.9^n \quad \text{for } n \ge 0, \qquad h[n] = 0 \quad \text{for } n < 0 . $$ {#eq:ltis-geometric}
The samples add up to $0.1 \cdot \frac{1}{1 - 0.9} = 1$. The knock dies out slowly, and no later sample is exactly $0$.

Why is this one output enough? The shifted impulse $S^k\delta$ is $1$ at the time $k$ and $0$ elsewhere. A finite signal is a finite sum of them,
$$ x = \sum_k x[k]\, S^k\delta . $$ {#eq:ltis-sum-of-impulses}
Linearity and time invariance now give the output:
$$ Tx = \sum_k x[k]\, T S^k \delta = \sum_k x[k]\, S^k h , \qquad (Tx)[n] = \sum_k x[k]\, h[n-k] . $$ {#eq:ltis-sum-of-responses}
Each input sample $x[k]$ starts a copy of $h$ at the time $k$, with the height $x[k]$, and the output is the sum of the copies. @fig:ltis-impulse shows this for an input with three samples.

::: figure fig:ltis-impulse {fig=c6-ltis-impulse width=1}
Left column: the input $x = (1, 2, -1)$ at the times $0, 1, 2$, split into three shifted impulses. Right column: each impulse gives a shifted response of the recursion $y[n] = 0.7\, y[n-1] + x[n]$ with the same factor, and the sum of the three responses at the top is the output for $x$.
:::

## All bounded systems on $\ell^p$ are convolutions

For an infinite signal, @eq:ltis-sum-of-impulses is an infinite sum. Can we still exchange $T$ with the sum? In $\ell^p$ with $p < \infty$ the answer is yes, as soon as $T$ is bounded, that is, $\lVert Tx \rVert_p \le C \lVert x \rVert_p$ for a constant $C$. The smallest such $C$ is the norm $\lVert T \rVert$.

::: theorem thm:ltis-convolution (Bounded LTI systems are convolutions)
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

The last part of the proof uses that the finite signals are [[dense-subset|dense]] in $\ell^p$. The same argument shows that an LTI system on $\ell^p$ is determined by one signal, its answer to one knock.

## A system that no convolution describes

The finite signals are not dense in $\ell^\infty$. The constant signal $1$ has the distance at least $1$ from each of them. So the proof stops at $p = \infty$, and the statement is false there.

A [[banach-limit]] $L$ gives a number $L(u_1, u_2, \dots)$ to each bounded real sequence. It is linear, it is nonnegative on nonnegative sequences, it is $1$ on the constant $1$, and it does not change when the first term is removed (@def:hahn-banach-limit). By @thm:hahn-banach-limit-exists such an $L$ exists, and it equals the limit of every convergent sequence. For a complex sequence we apply $L$ to the real and the imaginary part.

::: proposition prop:ltis-banach-limit (A system with impulse response 0)
Let $L$ be a Banach limit. For $x \in \ell^\infty$ let $Tx$ be the constant signal with the value $L(x[1], x[2], x[3], \dots)$. Then $T \colon \ell^\infty \to \ell^\infty$ is linear, bounded with the norm $1$, and time-invariant. Its impulse response is $0$, but $T$ maps the constant signal $1$ to itself.
:::

The idea is that a Banach limit looks only at the far future of $x$. A knock is over by then, and a shift does not change the far future. @exr:ltis-banach-limit asks for the proof. The system $T$ and the zero system have the same impulse response, so on $\ell^\infty$ the impulse response does not determine the system. No formula shows the values of $T$ on every bounded signal, since the existence of $L$ rests on the Hahn-Banach theorem. A system that someone builds uses finitely many samples at a time, and @eq:ltis-convolution-sum describes it. So from here on we start from the impulse response $h$ and study the system that it defines.

::: check chk:ltis-impulse
1. Find the impulse response of $y[n] = x[n] - x[n-1]$ and of $y[n] = x[n-3]$.
2. A system on $\ell^2$ is bounded and LTI, and its response to $\delta$ is $h = (1, 1)$ at the times $0$ and $1$. What is its response to the input $(2, 0, 5)$ at the times $0, 1, 2$?
3. Let $T$ be the system of @prop:ltis-banach-limit. What is $Tx$ for $x[n] = 3 + 2^{-\lvert n \rvert}$, and what does @eq:ltis-convolution-sum give with $h = 0$?
:::
