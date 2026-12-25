---
title: Convolution of sequences
---

## Slide, multiply, add

::: definition def:ltis-convolution (Convolution of sequences)
Let $x$ and $h$ be signals such that $\sum_k \lvert x[k]\, h[n-k] \rvert < \infty$ for every $n \in \mathbb{Z}$. The **convolution of sequences** $x$ and $h$ is the signal
$$ (x * h)[n] = \sum_{k \in \mathbb{Z}} x[k]\, h[n-k] . $$ {#eq:ltis-convolution}
If the condition fails for some $n$, we say that $x * h$ does not exist.
:::

::: lean def:ltis-convolution
:::

A system of the form $x \mapsto x * h$ is called a [filter]{.idx}, and $h$ is its impulse response. A filter is LTI on every space of signals on which the sums converge.

In @fig:ltis-impulse the output is a sum of shifted copies of $h$. We can also compute one output value at a time. Write $h$ backward, put its origin at the time $n$, multiply it with the input sample by sample, and add. For the next output value, move the reversed response one step to the right (@fig:ltis-convolution).

::: figure fig:ltis-convolution {fig=c6-ltis-convolution width=1}
One output value as a sum of products. Top: the input $x$. Middle: the reversed response $h[n-k]$ as a function of $k$, for $n = 2$ on the left and for $n = 5$ on the right. Bottom: the output, with the value at the time $n$ marked.
:::

## The rules

::: proposition prop:ltis-convolution-rules (Rules for the convolution) {lean="none: this library has only that the convolution is commutative and that the unit impulse does not change a signal, not Young's inequality and the other rules"}
Let $1 \le p \le \infty$, $g, h \in \ell^1$ and $x \in \ell^p$.

(a) $h * x$ exists, it lies in $\ell^p$, and $\lVert h * x \rVert_p \le \lVert h \rVert_1\, \lVert x \rVert_p$ (Young's inequality).

(b) $h * x = x * h$, $\delta * x = x$, and $h * x$ is linear in $h$ and in $x$.

(c) $S(h * x) = (Sh) * x = h * (Sx)$, and $S^k x = (S^k\delta) * x$.

(d) $(g * h) * x = g * (h * x)$, and $g * h \in \ell^1$.
:::

::: proof
(a) The sample $\lvert x[n-k] \rvert$ is at most $\lVert x \rVert_\infty \le \lVert x \rVert_p$, so $\sum_k \lvert h[k]\, x[n-k] \rvert \le \lVert h \rVert_1 \lVert x \rVert_p$ for every $n$, and $h * x$ exists. For the norm, look at the partial sums $\sum_{\lvert k \rvert \le K} \lvert h[k] \rvert\, \lvert S^k x \rvert$, where $\lvert S^k x \rvert$ is the signal of the sizes. Each $S^k$ keeps the norm. By Minkowski's inequality the partial sums have norms at most $\lVert h \rVert_1 \lVert x \rVert_p$. They increase with $K$ at each $n$, so the limit has the same bound, by monotone convergence for $p < \infty$ and directly for $p = \infty$. The limit is at least $\lvert h * x \rvert$ at each $n$.

(b) Put $j = n - k$ in the sum. The other claims follow from the definition.

(c) All three signals have the value $\sum_k h[k]\, x[n-1-k]$ at the time $n$. The last formula follows with $h = \delta$, applied $\lvert k \rvert$ times.

(d) By (a) with $p = 1$, $g * h \in \ell^1$. For each $n$ both sides are the double sum $\sum_{j, k} g[j]\, h[k]\, x[n-j-k]$, added in two different orders. The sum of the sizes is at most $\lVert g \rVert_1 \lVert h \rVert_1 \lVert x \rVert_\infty$. So @thm:fub-fubini for the counting measure allows both orders.
:::

Part (a) is @prop:lsp-young-convolution with sums. By (d), two filters one after the other are one filter with the impulse response $g * h$, and by (b) their order does not matter.

::: pitfall pit:ltis-associativity (Three signals that do not associate)
Let $\mathbf 1$ be the constant signal $1$, let $d = \delta - S\delta$ be the response of the difference $x[n] - x[n-1]$, and let $u$ be the [unit step]{.idx}, with $u[n] = 1$ for $n \ge 0$ and $u[n] = 0$ for $n < 0$. Then $\mathbf 1 * d = \mathbf 1 - S \mathbf 1 = 0$, so $(\mathbf 1 * d) * u = 0$. But $d * u = u - Su = \delta$, so $\mathbf 1 * (d * u) = \mathbf 1$. All four products exist, because each sum has at most two terms that are not $0$. The rule fails since the double sum does not converge absolutely. The product $\mathbf 1 * u$ does not exist at all.
:::

## Causal, finite, infinite

The average of three neighbors needs the sample $x[n+1]$ at the time $n$. While the record arrives, a machine does not have it yet.

::: definition def:ltis-causal (Causal systems, finite and infinite responses)
A **causal system** is a system $T$ such that for each $n$, $(Tx)[n] = (Tz)[n]$ whenever $x[k] = z[k]$ for all $k \le n$. A filter has a **finite impulse response** (FIR) if its $h$ is a finite signal, and an **infinite impulse response** (IIR) otherwise. The numbers $h[k]$ of an FIR filter are its [taps]{.idx}.
:::

::: lean def:ltis-causal
:::

A filter is causal if and only if $h[n] = 0$ for all $n < 0$. Then only the $k \le n$ count in @eq:ltis-convolution. Conversely, for $n < 0$ the signals $\delta$ and $0$ agree at all times $k \le n$, so a causal system has $h[n] = 0$. A causal FIR filter of [order]{.idx} $M$ has the $M + 1$ taps $h[0], \dots, h[M]$. Every FIR filter becomes causal when we delay it enough: $\frac13(x[n] + x[n-1] + x[n-2])$ is the average of three, one step later.

::: example ex:ltis-polynomial (A finite filter as a product of polynomials)
Give the finite signal $(h[0], \dots, h[M])$ the polynomial $H(t) = h[0] + h[1] t + \dots + h[M] t^M$. The coefficient of $t^n$ in $X(t) H(t)$ is $\sum_k x[k] h[n-k]$. So finite signals convolve as their polynomials multiply. For instance $(1 + 2t + 3t^2)(1 + t) = 1 + 3t + 5t^2 + 3t^3$ gives $(1, 2, 3) * (1, 1) = (1, 3, 5, 3)$.

The causal weights $\frac14, \frac12, \frac14$ give $\frac14 + \frac12 t + \frac14 t^2 = \big(\frac{1 + t}{2}\big)^2$. So this smoother is the average of two neighbors, applied twice. By the fundamental theorem of algebra, each FIR filter of order $M \ge 1$ is a chain of $M$ filters with two taps.
:::

## Running a filter

Our recursion has an infinite response, yet each step costs two multiplications. The general form uses taps $b_0, \dots, b_M$ on the input and coefficients $a_1, \dots, a_N$ on the earlier outputs.

::: algorithm alg:ltis-filter (Run a finite or recursive filter)
Input: a signal $x[0], \dots, x[K-1]$, taps $b_0, \dots, b_M$ and coefficients $a_1, \dots, a_N$ (with $N = 0$ for an FIR filter).
1. for $n = 0, 1, \dots, K - 1$:
2. | set $y[n] = \sum_{k} b_k\, x[n-k]$ over the $k$ with $0 \le k \le \min(M, n)$
3. | add $\sum_j a_j\, y[n-j]$ over the $j$ with $1 \le j \le \min(N, n)$ to $y[n]$
4. return $y[0], \dots, y[K-1]$
:::

The function `Filter` in `examples/C6/lti/` follows the algorithm. The entry `a[j-1]` holds $a_j$.

```go file=examples/C6/lti/lti.go region=filter
y := make([]float64, len(x))
for n := range x {
    for k := 0; k < len(b) && k <= n; k++ {
        y[n] += b[k] * x[n-k]
    }
    for j := 1; j <= len(a) && j <= n; j++ {
        y[n] += a[j-1] * y[n-j]
    }
}
return y
```

::: remark rem:ltis-many-solutions (One equation, many outputs)
If $y$ solves $y[n] = 0.9\,y[n-1] + 0.1\,x[n]$ for all $n \in \mathbb{Z}$, then so does $y[n] + c \cdot 0.9^n$ for every constant $c$. These terms grow without bound as $n \to -\infty$. So for a bounded $x$ exactly one solution is bounded, namely $h * x$. We mean this one by the output of the recursion. For an input that starts at some time, it is the start from rest.
:::

::: check chk:ltis-convolution
1. Compute $(1, 0, 2) * (1, 1, 1)$, both from the time $0$, by the reversed response and by polynomials.
2. Which of the three smoothers in @eq:ltis-three are causal? Which are FIR?
:::
