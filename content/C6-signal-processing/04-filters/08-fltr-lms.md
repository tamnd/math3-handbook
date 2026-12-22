---
title: A filter that learns
---

The Wiener filter needs the covariances. In a loudspeaker telephone they are not known, and they change when somebody moves a chair. The voice $x$ from the far end comes out of the loudspeaker, runs through the room and enters the microphone as an echo. We know $x$ and we hear the microphone signal $d$. If we knew the taps of the room, we could compute the echo and subtract it. We let a filter learn them.

## One step for each sample

All numbers in this section are real. We collect the last $L$ input samples in the column $x_n = (x[n], x[n-1], \dots, x[n-L+1])^{\mathsf T}$. A filter with the taps $h \in \mathbb{R}^L$ gives the output $h^{\mathsf T} x_n$. We want to make $f(h) = \frac12\, \mathbb{E}\, (d[n] - h^{\mathsf T} x_n)^2$ small. The gradient of $f$ is $-\mathbb{E}\big[ (d[n] - h^{\mathsf T} x_n)\, x_n \big]$, and we cannot compute this mean. Stochastic gradient descent replaces a mean by one sample (@def:sgd-method). We do the same and take the sample of the present moment.

::: definition def:fltr-lms (Least mean squares algorithm)
Let $\mu > 0$ be the step, and let $h_0 \in \mathbb{R}^L$. The **least mean squares algorithm**, or LMS algorithm, computes for $n = 0, 1, 2, \dots$
$$ e[n] = d[n] - h_n^{\mathsf T} x_n , \qquad h_{n+1} = h_n + \mu\, e[n]\, x_n . $$ {#eq:fltr-lms}
:::

::: algorithm alg:fltr-lms (Learning filter)
**Input:** the input $x$, the wanted signal $d$, the number $L$ of taps and the step $\mu$.

1. $h \leftarrow 0$
2. for each time $n$: $e[n] \leftarrow d[n] - \sum_{k=0}^{L-1} h[k]\, x[n-k]$, with $x[n - k] = 0$ for $n < k$
3. then $h[k] \leftarrow h[k] + \mu\, e[n]\, x[n-k]$ for $0 \le k < L$

**Output:** the errors $e$ and the last taps $h$.
:::

```go file=examples/C6/filters/lms.go region=lms
h, e = make([]float64, L), make([]float64, len(x))
for n := range x {
	e[n] = d[n]
	for k := 0; k < L && k <= n; k++ {
		e[n] -= h[k] * x[n-k]
	}
	for k := 0; k < L && k <= n; k++ {
		h[k] += mu * e[n] * x[n-k]
	}
}
return h, e
```

One sample costs $2L + 1$ multiplications, about twice the price of the filter itself. In the telephone the output is $e$: the microphone signal without the part that comes from $x$.

## How large may the step be?

The analysis is clean if the pairs $(x_n, d[n])$ are independent for different $n$. For a real filter this is not true, since $x_n$ and $x_{n+1}$ share $L - 1$ samples. The result still describes the behavior well for small steps.

::: proposition prop:fltr-lms-mean (The mean of the taps)
Let the pairs $(x_n, d[n])$, $n \ge 0$, be independent with the same law, with finite second moments. Let $R = \mathbb{E}\, [x_n x_n^{\mathsf T}]$ be positive definite, and put $h^* = R^{-1}\, \mathbb{E}\, [d[n]\, x_n]$. For a fixed start $h_0$ the taps of @eq:fltr-lms satisfy
$$ \mathbb{E}\, h_n - h^* = (I - \mu R)^n\, (h_0 - h^*) . $$ {#eq:fltr-lms-mean}
So $\mathbb{E}\, h_n \to h^*$ for every start $h_0$ if and only if $0 < \mu < \frac{2}{\lambda_{\max}}$, where $\lambda_{\max}$ is the largest eigenvalue of $R$.
:::

By @eq:fltr-wiener the vector $h^*$ is the Wiener filter with the taps $0, \dots, L-1$.

::: proof
Write the step as $h_{n+1} = h_n + \mu\, d[n]\, x_n - \mu\, x_n x_n^{\mathsf T} h_n$. The taps $h_n$ depend only on the pairs with an index smaller than $n$, so they are independent of $(x_n, d[n])$. By induction $\mathbb{E}\, \lVert h_n \rVert < \infty$, because $\mathbb{E}\, \lVert x_n x_n^{\mathsf T} h_n \rVert \le \mathbb{E}\, \lVert x_n \rVert^2\, \mathbb{E}\, \lVert h_n \rVert$. The mean of a product of independent variables is the product of the means (@thm:expectation-product-independent). So
$$ \mathbb{E}\, h_{n+1} = \mathbb{E}\, h_n + \mu R h^* - \mu R\, \mathbb{E}\, h_n , $$
and this is $\mathbb{E}\, h_{n+1} - h^* = (I - \mu R)(\mathbb{E}\, h_n - h^*)$.

The symmetric matrix $R$ has an orthonormal basis of eigenvectors (@thm:spectral-real). In the direction of an eigenvector with the eigenvalue $\lambda > 0$ the error is multiplied by $1 - \mu\lambda$ in every step. All these powers tend to $0$ if and only if $\lvert 1 - \mu\lambda \rvert < 1$ for every eigenvalue, that is, $0 < \mu\lambda < 2$.
:::

The slowest direction has the smallest eigenvalue. If $\lambda_{\max}$ is much larger than $\lambda_{\min}$, the step must be small for the first and is then far too small for the second. The largest eigenvalue is at most the trace, $\lambda_{\max} \le L\, \mathbb{E}\, x[n]^2$. So $\mu < \frac{2}{L\, \mathbb{E}\, x[n]^2}$ is a safe choice for the mean, and it needs only the power of the input.

## The mean is not enough

A mean can tend to $0$ while the values themselves grow. Let us compute the mean square for white normal input. The entries of $x_n$ are independent standard normal variables, so $R = I$. Let $d[n] = h^{*\mathsf T} x_n + v[n]$ with noise $v[n]$ of mean $0$ and variance $\sigma^2$, independent of everything else. Put $u_n = h_n - h^*$. Then $u_{n+1} = (I - \mu\, x_n x_n^{\mathsf T}) u_n + \mu\, v[n]\, x_n$. For a fixed vector $u$ we have $\mathbb{E}\, (x_n^{\mathsf T} u)^2 = \lVert u \rVert^2$ and $\mathbb{E}\, \lVert x_n \rVert^2 (x_n^{\mathsf T} u)^2 = (L + 2) \lVert u \rVert^2$. For the second mean, turn the axes so that $u$ lies along the first one. Then use $\mathbb{E}\, z^4 = 3$ for a standard normal $z$ and $\mathbb{E}\, z^2 = 1$ for the other $L - 1$ entries. Together
$$ \mathbb{E}\, \lVert u_{n+1} \rVert^2 = \big( 1 - 2\mu + (L + 2)\, \mu^2 \big)\, \mathbb{E}\, \lVert u_n \rVert^2 + \mu^2 \sigma^2 L . $$ {#eq:fltr-lms-square}
The factor is smaller than $1$ only for $0 < \mu < \frac{2}{L + 2}$. For $L = 8$ this is $0.2$, while @prop:fltr-lms-mean allows every step below $2$.

For a step below $\frac{2}{L+2}$ the mean square distance tends to the fixed point of @eq:fltr-lms-square,
$$ \frac{\mu\, \sigma^2 L}{2 - (L + 2)\, \mu} . $$ {#eq:fltr-lms-floor}
So with noise the taps never come to rest. A small step learns slowly and ends close to $h^*$. A large step learns fast and stays farther away.

::: pitfall pit:fltr-lms-mean (Convergence of the mean)
The bound $\frac{2}{\lambda_{\max}}$ is a statement about $\mathbb{E}\, h_n$. In one run with a step between $\frac{2}{L+2}$ and $2$ the taps can explode, and only the mean over many runs is well behaved for the first steps. Use a step that is several times smaller than the bound.
:::

::: example ex:fltr-echo (An echo canceled in 500 steps)
The room has the echo path $h^* = (0, 0, 0.5, 0, 0, -0.25, 0, 0.125)$: three reflections after 2, 5 and 7 samples. The input is white normal noise with the variance $1$, and the start is $h_0 = 0$, at the distance $0.573$ from $h^*$. First there is no other noise. The distance $\lVert h_n - h^* \rVert$ in one run is

| Steps | $\mu = 0.02$ | $\mu = 0.1$ | $\mu = 0.4$ |
| --- | --- | --- | --- |
| 50 | $0.223$ | $0.0120$ | $2.0 \cdot 10^4$ |
| 100 | $0.0642$ | $5.6 \cdot 10^{-4}$ | $1.1 \cdot 10^9$ |
| 200 | $0.00783$ | $7.8 \cdot 10^{-8}$ | |
| 500 | $1.6 \cdot 10^{-5}$ | $2.6 \cdot 10^{-17}$ | |

For $\mu = 0.02$ the mean of the taps shrinks by $0.98^{500} = 4.1 \cdot 10^{-5}$ in 500 steps. This predicts a distance of $2.3 \cdot 10^{-5}$, close to what we see. The step $0.4$ is below the bound for the mean, but above $0.2$, and the run explodes.

Now a second person speaks into the microphone. We model this voice by noise with the standard deviation $\sigma = 0.1$. By @eq:fltr-lms-floor the distance settles near $\sqrt{0.00089} = 0.030$ for $\mu = 0.02$ and near $\sqrt{0.008} = 0.089$ for $\mu = 0.1$. @fig:fltr-lms shows both runs, and they agree with these numbers.
:::

::: figure fig:fltr-lms {fig=c6-fltr-lms width=1}
The distance of the taps from the echo path on a logarithmic scale. (a) Without noise, for the steps $0.02$, $0.1$ and $0.4$. (b) With noise of the standard deviation $0.1$ in the microphone, for the steps $0.02$ and $0.1$.
:::

The learning filter needs no design at all. It pays for this with an error that never disappears. In a room that changes, this is a good bargain: the same steps that keep the taps restless also let them follow the change.

::: check chk:fltr-lms
1. Let $L = 1$, $x[n] = 1$ and $d[n] = 3$ for all $n$. Write down $h_n$ for $h_0 = 0$. For which $\mu$ does it tend to $3$, and which $\mu$ is fastest?
2. The input gets twice as loud. How must you change $\mu$?
3. Why does the learning filter fail for the input $x = 0$? Which hypothesis of @prop:fltr-lms-mean is broken?
:::
