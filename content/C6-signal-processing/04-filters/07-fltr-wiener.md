---
title: The best filter against noise
---

A hum has a known frequency. The noise of a sensor fills all frequencies, and so does the signal. No filter can separate them completely. Here we find the filter whose output is closest to the signal on average.

## Signals with a random law

::: definition def:fltr-wide-sense (Wide-sense stationary sequence)
A family $(x[n])_{n \in \mathbb{Z}}$ of real or complex random variables with $\mathbb{E}\, \lvert x[n] \rvert^2 < \infty$ is **a wide-sense stationary sequence** if the mean $m = \mathbb{E}\, x[n]$ does not depend on $n$, and
$$ c_x[k] = \mathbb{E}\big[ (x[n+k] - m)\, \overline{(x[n] - m)} \big] $$ {#eq:fltr-autocovariance}
does not depend on $n$ for any $k \in \mathbb{Z}$. The signal $c_x$ is its [autocovariance]{.idx}.
:::

The definition speaks only about means and covariances, and not about the whole law of the sequence. From now on all means are $0$. Then $c_x[k] = \mathbb{E}\big[ x[n+k]\, \overline{x[n]} \big]$, and $c_x[0]$ is the mean power. By the Cauchy-Schwarz inequality $\lvert c_x[k] \rvert \le c_x[0]$, and $c_x[-k] = \overline{c_x[k]}$.

White noise with the variance $\sigma^2$ has $c_w = \sigma^2 \delta$. Our second example is the signal of the noisy record from the front matter. Let $w$ be white noise with the variance $1$, and let
$$ x[n] = 0.9\, x[n-1] + \sqrt{0.19}\, w[n] , \qquad \text{that is} \quad x[n] = \sqrt{0.19} \sum_{j \ge 0} 0.9^j\, w[n-j] . $$ {#eq:fltr-signal}
Then $c_x[k] = 0.19 \sum_{j \ge 0} 0.9^{j}\, 0.9^{j+k} = 0.9^k$ for $k \ge 0$, so $c_x[k] = 0.9^{\lvert k \rvert}$. Neighbors are close to each other, and samples 20 steps apart have only the covariance $0.12$.

::: definition def:fltr-power-spectrum (Power spectral density)
Let $x$ be wide-sense stationary with $c_x \in \ell^1$. Its **power spectral density** is the continuous function
$$ S_x(\omega) = \hat c_x(\omega) = \sum_{k \in \mathbb{Z}} c_x[k]\, e^{-ik\omega} . $$ {#eq:fltr-density}
:::

The name fits, for three reasons. First, $S_x \ge 0$. For white noise and mean $0$ this is clear, and in general
$$ \frac1N\, \mathbb{E}\, \Big\lvert \sum_{n=0}^{N-1} x[n]\, e^{-in\omega} \Big\rvert^2 = \sum_{\lvert k \rvert < N} \Big( 1 - \frac{\lvert k \rvert}{N} \Big)\, c_x[k]\, e^{-ik\omega} \;\longrightarrow\; S_x(\omega) \qquad (N \to \infty), $$ {#eq:fltr-mean-periodogram}
because $c_x$ is summable. The left side is not negative. At the bins it is the mean of the periodogram (@def:fftp-periodogram), so a periodogram is an estimate of $S_x$.

Second, the mean power is the mean of the density: $c_x[0] = \frac{1}{2\pi} \int_{-\pi}^{\pi} S_x(\omega)\, d\omega$. Third, a filter $h \in \ell^1$ changes the density by its squared gain. The output $y = h * x$ is wide-sense stationary with $c_y = h * \tilde h * c_x$, where $\tilde h[n] = \overline{h[-n]}$, and so
$$ S_y = \lvert \hat h \rvert^2\, S_x . $$ {#eq:fltr-filtered-density}

White noise has the constant density $\sigma^2$. For $c_x[k] = 0.9^{\lvert k \rvert}$ two geometric series give
$$ S_x(\omega) = \frac{0.19}{1.81 - 1.8 \cos \omega} , $$ {#eq:fltr-signal-density}
which falls from $19$ at $\omega = 0$ to $\frac{1}{19}$ at $\omega = \pi$. Noise that has more power at low frequencies is sometimes called colored.

## The normal equations

We observe a sequence $y$, and we want to know another number $d[n]$. For example, $y = x + w$ is the noisy record and $d = x$ is the signal. Or $d[n] = y[n+1]$ is the next value, and we predict it. We allow a finite set $F$ of taps and estimate $d[n]$ by $\sum_{k \in F} h[k]\, y[n-k]$. If $F$ has negative numbers, the filter uses later samples.

::: theorem thm:fltr-wiener (The best filter with given taps)
Let $y$ be wide-sense stationary, let $\mathbb{E}\, \lvert d[n] \rvert^2 = P < \infty$, and suppose that $g[k] = \mathbb{E}\big[ d[n]\, \overline{y[n-k]} \big]$ does not depend on $n$. All means are $0$. Let $F \subset \mathbb{Z}$ be finite. The taps $h[k]$, $k \in F$, make the error $\mathbb{E}\, \big\lvert d[n] - \sum_{k \in F} h[k]\, y[n-k] \big\rvert^2$ as small as possible if and only if
$$ \sum_{j \in F} c_y[k - j]\, h[j] = g[k] \qquad \text{for all } k \in F . $$ {#eq:fltr-wiener}
Such taps exist, and the smallest error is $P - \sum_{k \in F} h[k]\, \overline{g[k]}$. The taps are unique if the matrix $(c_y[k-j])_{k, j \in F}$ is positive definite.
:::

This best filter is **the Wiener filter** for the taps in $F$.

::: proof
Fix $n$. The random variables with finite mean square form a Hilbert space with the inner product $\langle u, v \rangle = \mathbb{E}\, [\overline{u}\, v]$. The combinations of the $y[n-k]$, $k \in F$, are a subspace of finite dimension. So there is exactly one closest point $\hat d$ to $d[n]$ in it, and $\hat d$ is the point for which $d[n] - \hat d$ is orthogonal to all $y[n-k]$:
$$ \mathbb{E}\Big[ \Big( d[n] - \sum_{j \in F} h[j]\, y[n-j] \Big)\, \overline{y[n-k]} \Big] = 0 \qquad (k \in F). $$
Here $\mathbb{E}\big[ y[n-j]\, \overline{y[n-k]} \big] = c_y[k - j]$, and this is @eq:fltr-wiener. The equations do not contain $n$.

The error is orthogonal to $\hat d$. So its mean square is $\mathbb{E}\big[ (d[n] - \hat d)\, \overline{d[n]} \big] = P - \sum_k h[k]\, \overline{g[k]}$, since $\mathbb{E}\big[ y[n-k]\, \overline{d[n]} \big] = \overline{g[k]}$. A positive definite matrix is invertible, so then the taps are unique.
:::

If $F$ consists of consecutive numbers, the matrix is a Toeplitz matrix (@def:fftp-toeplitz). For $L$ taps there are methods with about $L^2$ operations instead of the $L^3$ of elimination [@golubvanloan2013, Section 4.7], and Chapter 3 solves such systems with fast transforms.

Let $y = x + w$, where $w$ is white noise with the variance $\sigma^2$ that is uncorrelated with $x$. Then $c_y = c_x + \sigma^2 \delta$, and for $d = x$ we have $g = c_x$. The matrix is positive definite, because $\mathbb{E}\, \lvert \sum_k a_k\, y[n-k] \rvert^2 \ge \sigma^2 \sum_k \lvert a_k \rvert^2$. If $0 \in F$, the equation for $k = 0$ gives a short formula for the error. The left side is $\sum_j c_x[-j]\, h[j] + \sigma^2 h[0]$, and $c_x[-j] = \overline{g[j]}$. So
$$ \mathbb{E}\, \lvert x[n] - \hat x[n] \rvert^2 = c_x[0] - \sum_j h[j]\, \overline{g[j]} = \sigma^2\, h[0] . $$ {#eq:fltr-error-tap}

::: example ex:fltr-three-tap-wiener (Three taps for the noisy record)
Let $c_x[k] = 0.9^{\lvert k \rvert}$, $\sigma^2 = 1$ and $F = \{-1, 0, 1\}$. The equations are
$$ \begin{pmatrix} 2 & 0.9 & 0.81 \\ 0.9 & 2 & 0.9 \\ 0.81 & 0.9 & 2 \end{pmatrix} \begin{pmatrix} h[-1] \\ h[0] \\ h[1] \end{pmatrix} = \begin{pmatrix} 0.9 \\ 1 \\ 0.9 \end{pmatrix} . $$
By symmetry $h[-1] = h[1]$. The first two rows become $2.81\, h[1] + 0.9\, h[0] = 0.9$ and $1.8\, h[1] + 2\, h[0] = 1$. The solution is $(0.225, 0.2975, 0.225)$, and the error is $0.2975$.

The record itself has the error $1$. The average of three neighbors has the error $0.38$. The taps of the Wiener filter add up to $0.7475$ and not to $1$. It pays to pull the estimate toward the mean $0$, because a part of each number is noise.
:::

More taps help, but less and less:

| Taps | $\{0\}$ | $-1$ to $1$ | $-2$ to $2$ | $-4$ to $4$ | $-10$ to $10$ | $0$ to $2$ |
| --- | --- | --- | --- | --- | --- | --- |
| Error | $0.5$ | $0.2975$ | $0.24608$ | $0.22206$ | $0.21796$ | $0.32983$ |

The last column is a causal filter. It cannot wait for the next samples, and it is worse than the symmetric filter with three taps.

A prediction uses the same theorem. For the signal @eq:fltr-signal without noise, let $d[n] = x[n+1]$ and $F = \{0, \dots, L-1\}$. Then $g[k] = c_x[k+1] = 0.9\, c_x[k]$, so $h = (0.9, 0, \dots, 0)$. The best linear prediction is $0.9$ times the last value, and the error is $1 - 0.81 = 0.19$. The older values do not help.

## All taps allowed

With all $k \in \mathbb{Z}$ the equations @eq:fltr-wiener become a convolution, $c_y * h = c_x$. On the side of the frequencies this is a product, and we can solve it at each frequency separately.

::: proposition prop:fltr-wiener-infinite (The Wiener filter with all taps)
Let $x$ and $w$ be wide-sense stationary with mean $0$, $c_x, c_w \in \ell^1$, and $\mathbb{E}\big[ x[n]\, \overline{w[k]} \big] = 0$ for all $n, k$. Let $S_x + S_w > 0$ at every frequency, and let $y = x + w$. There is exactly one $h \in \ell^1$ with the smallest error $\mathbb{E}\, \lvert x[n] - (h * y)[n] \rvert^2$. Its response and its error are
$$ \hat h = \frac{S_x}{S_x + S_w} , \qquad \frac{1}{2\pi} \int_{-\pi}^{\pi} \frac{S_x\, S_w}{S_x + S_w}\, d\omega . $$ {#eq:fltr-wiener-response}
:::

The proof is @exr:fltr-wiener-infinite, and its idea is short. The error sequence is $(\delta - h) * x - h * w$. By @eq:fltr-filtered-density its density is
$$ \lvert 1 - \hat h \rvert^2 S_x + \lvert \hat h \rvert^2 S_w = (S_x + S_w)\, \Big\lvert \hat h - \frac{S_x}{S_x + S_w} \Big\rvert^2 + \frac{S_x\, S_w}{S_x + S_w} . $$ {#eq:fltr-complete-square}
Only the first term depends on $h$. We can make it $0$ if the quotient in @eq:fltr-wiener-response is the transform of a sequence in $\ell^1$. This is what Wiener's lemma provides (@thm:gelf-wiener).

The response is easy to read. Where the signal is much stronger than the noise, $\hat h$ is close to $1$. Where the noise is stronger, it is close to $0$. The transition is not a design choice, it follows from the two spectra.

::: example ex:fltr-wiener-all (All taps for the noisy record)
With @eq:fltr-signal-density and $S_w = 1$ we get
$$ \hat h(\omega) = \frac{0.19}{2 - 1.8 \cos \omega} , \qquad h[k] = 0.217945 \cdot \rho^{\lvert k \rvert} , \quad \rho = \frac{2 - \sqrt{0.76}}{1.8} = 0.626789 . $$
The gain falls from $0.95$ at $\omega = 0$ to $0.05$ at $\omega = \pi$. Because $S_w = 1$, the error is the mean of $\hat h$. This is $h[0] = \frac{0.19}{\sqrt{0.76}} = 0.217945$, as in @eq:fltr-error-tap. So 21 taps lose almost nothing, and no linear filter removes more than about four fifths of the noise. @fig:fltr-wiener shows the record, the output and the spectra.
:::

::: figure fig:fltr-wiener {fig=c6-fltr-wiener width=1}
(a) 150 samples of the noisy record and the signal (thin dark line). (b) The output of the Wiener filter with 21 taps and the same signal. (c) The densities of the signal and of the noise, and the response of the filter with all taps, on a logarithmic scale.
:::

A causal filter with all past samples is a harder problem, because the frequencies no longer separate. Wiener solved it by factoring the spectrum. Chapter 5 shows how to factor a spectrum with finitely many covariances.

::: check chk:fltr-wiener
1. The sequence $x[n] = \cos(\omega_0 n + \varphi)$ has a random phase $\varphi$, uniform on $[0, 2\pi]$. Find its mean and its autocovariance. Does it have a power spectral density in the sense of @def:fltr-power-spectrum?
2. White noise with the variance $1$ goes through the filter $(\frac12, \frac12)$. Find the density of the output at $0$ and at $\pi$.
3. What is $\hat h$ in @eq:fltr-wiener-response if $x$ and $w$ have proportional spectra, $S_w = 3 S_x$?
:::
