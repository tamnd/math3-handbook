---
title: Removing noise by a threshold
---

A smoothing filter removes noise, but it also blurs the jumps. We now use a basis in which the signal has few large coefficients. The noise has a different shape: it spreads over all coefficients evenly.

Let $y = f + \sigma z$, where $f \in \mathbb{R}^N$ is the signal, $\sigma > 0$ and $z_1, \dots, z_N$ are independent standard normal variables. This is white noise in the sense of Section 1.7. Let $g_1, \dots, g_N$ be an orthonormal basis of $\mathbb{R}^N$, and let $\theta_i = \langle g_i, f \rangle$. The coefficients of $y$ are $c_i = \theta_i + \sigma w_i$ with $w_i = \langle g_i, z \rangle$. Each $w_i$ is a sum of independent normal variables with the variance $\sum_n g_i(n)^2 = 1$, so it is standard normal too (@ex:jd-normal-sum).

So every coefficient carries noise of the same size. If we know a level that the noise seldom exceeds, we can set to $0$ what lies below it.

::: proposition prop:sprs-largest-noise (The largest of N normal variables)
Let $N \ge 2$ and let $w_1, \dots, w_N$ be standard normal variables. Then
$$ \mathbb{P}\Big( \max_i |w_i| > \sqrt{2 \log N} \Big) \le \frac{1}{\sqrt{\pi \log N}} . $$ {#eq:sprs-largest-noise}
:::

The proof bounds the tail of one normal variable and adds $N$ of these bounds (@exr:sprs-largest-noise). It does not need independence. For $N = 1024$ the level is $3.7233$ and the bound for the probability is $0.2143$. For independent variables the probability is $0.1824$.

Let $\lambda = \sigma \sqrt{2 \log N}$. **Wavelet thresholding** applies [[soft-thresholding|soft thresholding]] (@def:prox-soft-thresholding) at the level $\lambda$ to the coefficients of a wavelet basis:
$$ \hat f = \sum_i S_\lambda(c_i) \, g_i , \qquad S_\lambda(c) = \operatorname{sign}(c) \max(|c| - \lambda, 0) . $$ {#eq:sprs-threshold}
By @prop:prox-soft-thresholding the vector of the $S_\lambda(c_i)$ minimizes $\frac12 \lVert u - c \rVert^2 + \lambda \lVert u \rVert_1$. So the method looks for a vector near $c$ with a small 1-norm.

## Comparison with an oracle

How good can such a rule be? Suppose that an *oracle* tells us which $\theta_i$ have $|\theta_i| > \sigma$. We keep $c_i$ for these indices, with the mean square error $\sigma^2$ for each. We put $0$ for the others, with the error $\theta_i^2$. The total is $\sum_i \min(\theta_i^2, \sigma^2)$. No choice of indices that is made before we see the data gives a smaller mean. Thresholding knows nothing about $\theta$, and it is worse only by a factor of about $2 \log N$.

::: theorem thm:sprs-oracle (Donoho and Johnstone)
Let $N \ge 2$, $c_i = \theta_i + \sigma w_i$ with standard normal variables $w_1, \dots, w_N$, and $\lambda = \sigma \sqrt{2 \log N}$. Then
$$ \mathbb{E} \sum_{i=1}^{N} \big( S_\lambda(c_i) - \theta_i \big)^2 \le (2 \log N + 1) \Big( \sigma^2 + \sum_{i=1}^{N} \min(\theta_i^2, \sigma^2) \Big) . $$ {#eq:sprs-oracle}
:::

::: proof
Dividing $c$, $\theta$ and $\lambda$ by $\sigma$, we may assume $\sigma = 1$ and $\lambda = \sqrt{2 \log N}$. Let $w$ be a standard normal variable, $\theta \in \mathbb{R}$ and $R(\theta) = \mathbb{E}(S_\lambda(\theta + w) - \theta)^2$. We prove two bounds.

First, $R(\theta) \le 1 + \lambda^2$. Write $S_\lambda(\theta + w) = \theta + w - b(w)$. Here $b(w)$ is $\theta + w$ cut off at $\pm \lambda$, so $|b| \le \lambda$, and $b$ is an increasing function. So $w \, (b(w) - b(0)) \ge 0$, and with $\mathbb{E} w = 0$ we get $\mathbb{E}\, w b(w) \ge 0$. Hence
$$ R(\theta) = \mathbb{E}(w - b(w))^2 = 1 - 2 \, \mathbb{E} \, w b(w) + \mathbb{E} \, b(w)^2 \le 1 + \lambda^2 . $$ {#eq:sprs-risk-large}

Second, $R(\theta) \le \frac1N + \theta^2$. For this we show
$$ (S_\lambda(\theta + w) - \theta)^2 \le \max\big( S_\lambda(w)^2, \theta^2 \big) . $$ {#eq:sprs-risk-cases}
If $S_\lambda(\theta + w) = 0$, the left side is $\theta^2$. If $\theta + w > \lambda$, the left side is $(w - \lambda)^2$. For $w \ge \lambda$ this is $S_\lambda(w)^2$, and for $w < \lambda$ we have $0 < \lambda - w < \theta$, so it is less than $\theta^2$. The case $\theta + w < -\lambda$ is symmetric. It remains to bound $\mathbb{E} S_\lambda(w)^2$. Let $\varphi$ be the standard normal density. For $u \ge 0$, $\varphi(\lambda + u) = e^{-\lambda^2/2} e^{-\lambda u} \varphi(u) \le \frac1N \varphi(u)$, so
$$ \mathbb{E} S_\lambda(w)^2 = 2 \int_0^\infty u^2 \varphi(\lambda + u) \, du \le \frac2N \int_0^\infty u^2 \varphi(u) \, du = \frac1N . $$ {#eq:sprs-risk-zero}

Together, $R(\theta) \le (1 + \lambda^2) \big( \frac1N + \min(\theta^2, 1) \big)$: use the first bound for $|\theta| > 1$ and the second one for $|\theta| \le 1$. The sum over $i$ is the claim, since $1 + \lambda^2 = 2 \log N + 1$.
:::

For example, let $N = 1024$, $\sigma = 1$, and let $20$ coefficients be $8$ and the others $0$. The raw data have the mean square error $1024$. Thresholding has the error $1004 \cdot 0.000021 + 20 \cdot 14.8629 = 297.3$, and the theorem gives $14.863 \cdot 21 = 312.1$. The oracle has the error $20$. So nearly the whole error comes from the large coefficients: soft thresholding moves each of them by $\lambda$ toward $0$. Hard thresholding keeps the values above the level as they are. It has less of this error, but its result jumps when a coefficient crosses the level.

## The program

In practice $\sigma$ is unknown. The finest level holds half of the coefficients, and for a signal with few jumps nearly all of them are almost pure noise. For a normal variable with standard deviation $\sigma$ the median of the size is $0.6745\,\sigma$. So the [[median]] of the sizes on this level, divided by $0.6745$, is an estimate of $\sigma$. A few large coefficients hardly change a median.

::: algorithm alg:sprs-denoise (Wavelet thresholding with an estimated level)
`Haar` returns the coefficients in the Haar basis of $\mathbb{R}^n$ for a power $n$ of $2$. First comes the coefficient of the constant vector, which is not changed, and the finest level fills the second half.

```go file=examples/C6/sparse/sparse.go region=denoise
n := len(y)
c := Haar(y)
sigma = Median(c[n/2:]) / 0.6745
level = sigma * math.Sqrt(2*math.Log(float64(n)))
for i := 1; i < n; i++ {
    c[i] = Soft(c[i], level)
}
return InverseHaar(c), sigma, level
```
:::

The two transforms need about $2n$ additions and $2n$ multiplications each.

::: example ex:sprs-block (Eight values by hand)
Let $y = (3, 5, 4, 8, 13, 11, 7, 5)$ and take the level $2$. The coefficients are $\frac{56}{\sqrt8} = 19.80$ for the constant, $\frac{20 - 36}{\sqrt8} = -5.66$, then $\frac{8 - 12}{2} = -2$ and $\frac{24 - 12}{2} = 6$. On the finest level they are $\frac{1}{\sqrt2}(-2, -4, 2, 2) = (-1.41, -2.83, 1.41, 1.41)$.

Thresholding gives $-3.66$, then $0$ and $4$, then $(0, -0.83, 0, 0)$. The inverse transform is
$$ \hat f = (5.71, 5.71, 5.12, 6.29, 10.29, 10.29, 6.29, 6.29) . $$
The mean $7$ is kept. The small differences are gone, and the large ones are smaller than before.
:::

::: figure fig:sprs-threshold {fig=c6-sprs-threshold width=0.95}
Left: the signal of @fig:sprs-coefficients at $1024$ points with noise of $\sigma = 0.5$. Middle: its Haar coefficients and the level $\pm 1.85$. Seven coefficients larger than $8$ are not drawn. Right: the result, with the signal in gray.
:::

For the record in @fig:sprs-threshold the program estimates $\sigma$ as $0.4966$. It keeps $21$ of the $1023$ coefficients that it tests. The squared error falls from $253.7$ to $73.5$. The oracle bound @eq:sprs-oracle gives $128.4$ for its mean. The result is a staircase where the signal is a ramp, because each Haar function is one. A smoother wavelet gives a smoother result there.

::: check chk:sprs-denoising
1. What does the method return if all coefficients except the first are below the level?
2. By which amount does soft thresholding change a coefficient that is much larger than $\lambda$?
3. The record in @fig:sprs-threshold has $\lambda = 1.85$. What does $\lambda$ become if we multiply the record by $10$?
4. Why would the standard deviation of the finest coefficients be a worse estimate of $\sigma$ than the median?
:::
