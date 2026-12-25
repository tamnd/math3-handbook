---
title: Random features
---

An exact kernel method stores the $n \times n$ Gram matrix, with $10^{10}$ entries for $n = 10^5$. A linear method on $D$ features costs about $n D^2$ operations and $n D$ numbers. This section builds random features $z(x) \in \mathbb{R}^D$ with $\langle z(x), z(y) \rangle \approx k(x, y)$ for the Gaussian kernel, and bounds the error.

## Bochner's theorem

A kernel on $\mathbb{R}^p$ is shift invariant if $k(x, y) = \kappa(x - y)$ for a function $\kappa$, as the Gaussian kernel is. Such kernels are averages of cosines.

::: proposition prop:krn-bochner (Bochner) {lean="none: Mathlib has the characteristic functions of measures, but not the theorem of Bochner that every continuous positive definite function is one"}
Let $\kappa \colon \mathbb{R}^p \to \mathbb{R}$ be continuous and even, with $\kappa(0) = 1$. Then $k(x, y) = \kappa(x - y)$ is a positive definite kernel if and only if there is a probability distribution $P$ on $\mathbb{R}^p$ with $\kappa(\delta) = \mathbb{E} \cos \langle w, \delta \rangle$ for $w \sim P$.
:::

Bochner proved the theorem in 1932 [@bochner1932]. For the Gaussian kernel of width $\sigma$, $P$ is the normal distribution with mean 0 and covariance $\sigma^{-2} I$. We prove this case directly. If $w$ has this law, then $\langle w, \delta \rangle$ is normal with mean 0 and variance $s^2 = \lVert \delta \rVert^2 / \sigma^2$, so it has the law of $s Z$ with $Z$ standard normal. The even moments are $\mathbb{E} Z^{2m} = (2m)! / (2^m m!)$, and the series of the cosine gives
$$ \mathbb{E} \cos(s Z) = \sum_{m \ge 0} \frac{(-1)^m s^{2m} \, \mathbb{E} Z^{2m}}{(2m)!} = \sum_{m \ge 0} \frac{(-s^2 / 2)^m}{m!} = e^{-s^2/2} = \exp\Big( -\frac{\lVert \delta \rVert^2}{2 \sigma^2} \Big) . $$ {#eq:krn-cos-normal}
The sum and the expectation may be exchanged, since the sum of the absolute values of the terms is $\cosh(s Z)$, which has a finite mean.

## Random Fourier features

::: definition def:krn-random-features (Random Fourier features)
Let $\sigma > 0$ and $D \ge 1$. Draw $w_1, \dots, w_D$ independent from the normal distribution with mean 0 and covariance $\sigma^{-2} I$ on $\mathbb{R}^p$, and $b_1, \dots, b_D$ independent and uniform on $[0, 2\pi)$, independent of the $w_j$. The **random Fourier features** of $x \in \mathbb{R}^p$ are
$$ z(x) = \sqrt{2 / D} \, \big( \cos(\langle w_1, x \rangle + b_1), \dots, \cos(\langle w_D, x \rangle + b_D) \big) . $$
:::

::: lean def:krn-random-features
:::

::: theorem thm:krn-random-features (Random features for a fixed pair) {lean="none: this library has only the average over the phase, not the mean over the frequencies and the tail bound"}
Let $k$ be the Gaussian kernel of width $\sigma$, and fix $x, y \in \mathbb{R}^p$. Then $\mathbb{E} \langle z(x), z(y) \rangle = k(x, y)$, and for each $\varepsilon > 0$
$$ \mathbb{P}\big( |\langle z(x), z(y) \rangle - k(x, y)| \ge \varepsilon \big) \le 2 \exp(-D \varepsilon^2 / 8) . $$
:::

::: proof
Write $\langle z(x), z(y) \rangle = \frac1D \sum_j X_j$ with $X_j = 2 \cos(\langle w_j, x \rangle + b_j) \cos(\langle w_j, y \rangle + b_j)$. By the rule $2 \cos u \cos v = \cos(u - v) + \cos(u + v)$,
$$ X_j = \cos \langle w_j, x - y \rangle + \cos\big(\langle w_j, x + y \rangle + 2 b_j\big) . $$
For each fixed $c$, the mean of $\cos(c + 2 b)$ over $b$ uniform on $[0, 2\pi)$ is 0, since the integral covers two full periods. So the second term has mean 0, and by @eq:krn-cos-normal with $\delta = x - y$ the first has mean $k(x, y)$. The $X_j$ are independent, with the mean $k(x, y)$ and values in $[-2, 2]$. Hoeffding's inequality (@thm:hoeffding) with $b - a = 4$ gives the bound $2 \exp(-2 D \varepsilon^2 / 16)$.
:::

The bound for one pair asks for $D \ge 8 \ln(2/\delta) / \varepsilon^2$ to reach the error $\varepsilon$ with probability at least $1 - \delta$. The union bound over all $n^2$ pairs of the data asks for $D \ge 8 \ln(2 n^2 / \delta) / \varepsilon^2$, which grows only with $\ln n$. Rahimi and Recht proved a bound for all pairs of a set at once [@rahimi2007]. For a compact set $M \subset \mathbb{R}^p$ of diameter $\operatorname{diam} M$, and $\sigma_p^2 = \mathbb{E} \lVert w \rVert^2 = p / \sigma^2$,
$$ \mathbb{P}\Big( \sup_{x, y \in M} |\langle z(x), z(y) \rangle - k(x, y)| \ge \varepsilon \Big) \le 2^8 \Big( \frac{\sigma_p \operatorname{diam} M}{\varepsilon} \Big)^2 \exp\Big( -\frac{D \varepsilon^2}{4 (p + 2)} \Big) . $$
We state this bound without proof.

::: algorithm alg:krn-rff (Random Fourier features)
Input: the width $\sigma$, the number $D$ of features, a seed, the points $x_1, \dots, x_n$.
1. for $j = 1, \dots, D$: draw $w_j$ with independent normal coordinates of standard deviation $1/\sigma$, then $b_j$ uniform on $[0, 2\pi)$
2. for each point: $z(x_i) \leftarrow \sqrt{2/D} \, (\cos(\langle w_j, x_i \rangle + b_j))_{j = 1, \dots, D}$
3. run a linear method on the rows $z(x_i)$
:::

```go file=examples/C5/kernel/rff.go region=krn-rff
for i, x := range X {
    Z[i] = make([]float64, D)
    for j, w := range f.W {
        Z[i][j] = c * math.Cos(Linear(w, x)+f.B[j])
    }
}
```

@fig:krn-features draws the estimate of $k(x, 0)$ along a line through the origin, for the width 1 and three numbers of features (seed 20261225). On the 300 points of the rings, the largest error over all $300^2$ pairs is 0.916 with $D = 10$, 0.327 with $D = 100$, 0.095 with $D = 1000$ and 0.034 with $D = 10\,000$. Each tenfold increase of $D$ divides the error by about $\sqrt{10}$, as the bound predicts.

::: figure fig:krn-features {fig=c5-krn-features width=0.95}
The Gaussian kernel $k(x, 0) = e^{-t^2/2}$ of width 1 at $x = (t, 0)$, $0 \le t \le 4$, and its estimates $\langle z(x), z(0) \rangle$ (seed 20261225). With 10 features the estimate falls to about $-0.85$. With 100 it lies 0.07 to 0.13 above the curve, and with 1000 within 0.05 of it.
:::

@exr:krn-tumour-cv compares random features with the exact kernel on the tumours. Chapter 10 of this volume studies random projections $x \mapsto G x$ by a Gaussian matrix $G$ (@def:jll-random-projection). The features above are such a projection followed by a shift and a cosine. Both chapters bound the error for one pair by an exponential tail and take a union bound over the pairs, as in @thm:jll-lemma, so the dimension grows with $\ln n$.

::: check chk:krn-random-features
1. Why must the phases $b_j$ be random? Find $\mathbb{E} \langle z(x), z(y) \rangle$ when all $b_j = 0$.
2. How many features does the bound for one pair ask for with $\varepsilon = 0.05$ and $\delta = 0.01$?
3. What is $\langle z(x), z(x) \rangle$ on average, and can it differ from 1?
:::
