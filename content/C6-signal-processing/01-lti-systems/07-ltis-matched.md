---
title: Finding a known shape in noise
---

A radar sends a short signal and waits for its echo. The echo is weak, and noise covers it. The receiver knows the shape of the signal and does not know when it comes back. Which filter should the record go through, so that the echo stands out most?

## Correlation of signals

A natural idea is to slide the known shape along the record and to measure the agreement at each position.

::: definition def:ltis-correlation (Correlation)
Let $x, y \in \ell^2$. The **cross-correlation** of $x$ and $y$ is the signal
$$ r_{xy}[k] = \sum_{n \in \mathbb{Z}} x[n+k]\, \overline{y[n]} . $$ {#eq:ltis-correlation}
The **autocorrelation** of $x$ is $r_x = r_{xx}$.
:::

The sum converges absolutely by the Cauchy-Schwarz inequality, and $\lvert r_{xy}[k] \rvert \le \lVert x \rVert_2 \lVert y \rVert_2$. In terms of the inner product, $r_{xy}[k] = \langle S^k y, x \rangle$: move $y$ by $k$ steps and compare it with $x$. If $x$ contains a copy of $y$ that begins $k$ steps later, then $r_{xy}[k]$ is large. The conjugate falls on the shape $y$, not on the record $x$. For real signals it changes nothing. For $y = e^{i\alpha} x$ the conjugate gives $r_{xy}[0] = e^{-i\alpha} \lVert x \rVert_2^2$, and without it the sum could be $0$ for a signal compared with itself, as for $x = (1, i)$.

A correlation is a convolution with one signal reversed. Put
$$ \tilde y[n] = \overline{y[-n]}, \qquad \text{so that} \qquad r_{xy} = x * \tilde y . $$ {#eq:ltis-reversed}
On the side of the transforms, the reversal with the conjugate gives $\hat{\tilde y} = \overline{\hat y}$.

::: proposition prop:ltis-autocorrelation (Autocorrelation)
Let $x \in \ell^2$.

(a) $r_x[0] = \lVert x \rVert_2^2$ and $r_x[-k] = \overline{r_x[k]}$.

(b) For all $k$,
$$ r_x[k] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \lvert \hat x(\omega) \rvert^2\, e^{ik\omega}\, d\omega . $$
If $x \in \ell^1$, then $r_x \in \ell^1$ and its transform is $\lvert \hat x \rvert^2$.

(c) $\lvert r_x[k] \rvert \le r_x[0]$. If $x \ne 0$, the inequality is strict for every $k \ne 0$.
:::

@exr:ltis-autocorrelation asks for the proof. The statement on the line is @prop:plch-autocorrelation. By (b), the autocorrelation keeps the energy at each frequency and forgets the phase. So different signals can have the same autocorrelation. By (c), a signal always agrees best with itself at the shift $0$. How much better depends on the signal.

## White noise

The noise is a family of random variables, one for each time. We ask little of it: no value is preferred, all times have the same strength, and different times have no linear relation.

::: definition def:ltis-white-noise (White noise)
**White noise** with the variance $\sigma^2 > 0$ is a family of random variables $(w[n])_{n \in \mathbb{Z}}$, real or complex, with $\mathbb{E}\, \lvert w[n] \rvert^2 = \sigma^2$, $\mathbb{E}\, w[n] = 0$, and
$$ \mathbb{E}\big[ w[n]\, \overline{w[k]} \big] = 0 \quad \text{for } n \ne k . $$ {#eq:ltis-white}
:::

For real variables, @eq:ltis-white says that $w[n]$ and $w[k]$ are [[uncorrelated]] (@def:covariance). Independent variables with mean $0$ and the same variance are an example, and they need not be normal. The name comes from light: white light has the same strength at every frequency. Chapter 5 gives this a precise meaning.

What does a filter do to white noise? For a finite $h$ the output at the time $n$ is the sum $\sum_k h[k]\, w[n-k]$. When we multiply out the square, only the terms with equal times have a mean different from $0$, as in @thm:variance-of-sum. So
$$ \mathbb{E}\, \lvert (h * w)[n] \rvert^2 = \sigma^2 \sum_k \lvert h[k] \rvert^2 = \sigma^2\, \lVert h \rVert_2^2 . $$ {#eq:ltis-noise-gain}
For $h \in \ell^2$ the partial sums over $\lvert k \rvert \le K$ are a Cauchy sequence in mean square, by the same formula. The space of random variables with finite second moment is complete (@thm:lsp-riesz-fischer). So the sum converges in mean square, and @eq:ltis-noise-gain holds. This is the meaning of $h * w$ from here on. The average of three neighbors multiplies the variance by $\frac13$, the weights $\frac14, \frac12, \frac14$ by $\frac38$, and the recursion by $\frac{1}{19}$.

## The best filter

Let the record be $s + w$, a known signal and white noise. A filter gives $h * s + h * w$. We want the signal part at the time $0$ to be large compared with the noise there. A signal of finite energy has $(h * s)[0] = \sum_k h[k]\, s[-k]$, which converges by the Cauchy-Schwarz inequality.

::: theorem thm:ltis-matched-filter (Matched filter)
Let $s \in \ell^2$ with $s \ne 0$, and let $w$ be white noise with the variance $\sigma^2$. For every $h \in \ell^2$ with $h \ne 0$,
$$ \frac{\lvert (h * s)[0] \rvert^2}{\mathbb{E}\, \lvert (h * w)[0] \rvert^2} \le \frac{\lVert s \rVert_2^2}{\sigma^2} . $$ {#eq:ltis-matched-bound}
Equality holds if and only if $h[n] = c\, \overline{s[-n]}$ for all $n$, with a constant $c \ne 0$.
:::

::: proof
With $\tilde s[n] = \overline{s[-n]}$ we have $(h * s)[0] = \sum_k h[k]\, s[-k] = \sum_k \overline{\tilde s[k]}\, h[k] = \langle \tilde s, h \rangle$. By the Cauchy-Schwarz inequality, $\lvert (h * s)[0] \rvert^2 \le \lVert \tilde s \rVert_2^2\, \lVert h \rVert_2^2 = \lVert s \rVert_2^2\, \lVert h \rVert_2^2$. By @eq:ltis-noise-gain the denominator is $\sigma^2 \lVert h \rVert_2^2 > 0$. Divide to get @eq:ltis-matched-bound. The Cauchy-Schwarz inequality is an equality exactly when $h$ is a multiple of $\tilde s$, and the multiple is not $0$ because $h \ne 0$.
:::

The filter with $h = \tilde s$, or a multiple of it, is the **matched filter** for $s$. By @eq:ltis-reversed its output for a record $y$ is the correlation $r_{ys}$. So the natural idea was right: sliding the shape along the record is the best a filter can do.

The bound depends on $s$ only through its energy. Two signals of the same energy can be found equally well, a short high one and a long low one. If the signal comes $k_0$ steps later, the output moves by $k_0$ steps too, so the best time to look is $k_0$. For a signal with the samples $s[0], \dots, s[M]$ the matched filter needs the future. The filter $h[n] = \overline{s[M-n]}$ is causal and gives the same output $M$ steps later.

::: algorithm alg:ltis-matched (Find a known shape by correlation)
Input: a real record $y[0], \dots, y[K-1]$ and a real shape $s[0], \dots, s[M]$ with $M < K$, where $y$ contains $A\,s$ at an unknown position, with a size $A > 0$.
1. for $k = 0, 1, \dots, K - 1 - M$: set $c[k] = \sum_{n=0}^{M} y[k+n]\, s[n]$
2. let $k_0$ be the first $k$ at which $c[k]$ is largest
3. return the position $k_0$ and the size $c[k_0] / \sum_n s[n]^2$
:::

```go file=examples/C6/lti/lti.go region=correlate
c := make([]float64, len(y)-len(s)+1)
for k := range c {
    for n := range s {
        c[k] += y[k+n] * s[n]
    }
}
return c
```

At the true position, the mean of $c[k] / \sum_n s[n]^2$ is $A$. The function `Find` in the same file does steps 2 and 3.

## The Barker code

A sender has a limited peak power, so the energy must come from a long signal. But a long pulse of constant height has a wide autocorrelation: for thirteen samples of the value $1$, $r[k] = 13 - \lvert k \rvert$. The neighbors of the true position then agree almost as well as the position itself. A good signal is long and has an autocorrelation that falls at once. The [Barker code]{.idx} of length 13 [@barker1953] has the signs
$$ s = (+, +, +, +, +, -, -, +, +, -, +, -, +) . $$ {#eq:ltis-barker}
Its autocorrelation is $13$ at $0$. For $1 \le \lvert k \rvert \le 12$ it is $0$ for odd $k$ and $1$ for even $k$. @fig:ltis-barker shows it. For example, at $k = 11$ only two products are left, $s[11]\,s[0] + s[12]\,s[1] = -1 + 1 = 0$.

::: figure fig:ltis-barker {fig=c6-ltis-barker width=1}
(a) The Barker code of length 13. (b) Its autocorrelation, with the peak $13$ and all other values $0$ or $1$. The dotted lines show $13 - \lvert k \rvert$, the autocorrelation of a pulse of 13 equal samples. (c) A record with white noise of standard deviation $1$ that contains the code at the time $90$. (d) The correlation of the record with the code. Its largest value is $16.2$ at the time $90$.
:::

One pulse of the same height has the energy $1$. By @thm:ltis-matched-filter the code raises the best ratio of signal power to noise by the factor $13$, or $10 \log_{10} 13 = 11.14$ [[decibel|decibels]].

::: example ex:ltis-barker (A Barker code in noise)
The record of @fig:ltis-barker has 200 samples of normal noise with $\sigma = 1$, and the code with the height $1$ begins at the time $90$. In panel (c) you cannot see it. The correlation has its largest value $16.23$ at $k = 90$, and the next largest is $9.42$. The size that the algorithm returns is $16.23/13 = 1.25$, and the true size is $1$.

One success proves little. Over 5000 records made in the same way, the algorithm finds the right place in $79.4$ percent of them. With one pulse of height $1$ in place of the code it does so in $5.1$ percent. The value at the true place has the mean $13$ and the standard deviation $\sqrt{13} \approx 3.6$. There are 187 other positions, and in about one record of five the largest of their values is higher.
:::

No longer code of this kind is known [@borwein2014], and @exr:ltis-barker-report and @exr:ltis-barker-search look at the others.

::: check chk:ltis-matched
1. Compute the autocorrelation of $(1, 1, -1)$.
2. White noise with the variance $4$ goes through the filter $(1, 1, 1, 1)$. What is the variance of the output?
3. Give the causal matched filter for $s = (1, 2, i)$ at the times $0, 1, 2$, and the value of its output for the input $s$ at the time $2$.
:::
