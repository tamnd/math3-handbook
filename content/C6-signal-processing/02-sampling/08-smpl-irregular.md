---
title: Bands and uneven times
---

A radio station uses the frequencies from $910$ to $930$ kHz. The Nyquist rate of its signal is $1860$ kHz, although the band is only $20$ kHz wide. Must we take $1860000$ samples per second for a signal that carries so little? And what can we do when the times of the samples are uneven, because a satellite sees a place only when it passes over it?

## Sampling a band

Real signals have copies of their band at negative frequencies. So we look at a function whose transform is $0$ outside $[-b, -a] \cup [a, b]$. To sample such a function at a rate below $2b$ is **bandpass sampling**.

::: proposition prop:smpl-bandpass (Bandpass sampling)
Let $0 \le a < b$, let $B = b - a$, and let $\frac aB$ be an integer. Let $f \in L^2(\mathbb{R})$ be continuous with $\hat f(\xi) = 0$ for almost every $\xi$ outside $[-b, -a] \cup [a, b]$. Then for $F = 2B$ and every real $t$
$$ f(t) = \sum_{n \in \mathbb{Z}} f\Big( \frac nF \Big)\, k\Big( t - \frac nF \Big) \quad \text{with } k(t) = \frac1B \big( b \operatorname{sinc}(2bt) - a \operatorname{sinc}(2at) \big) , $$ {#eq:smpl-bandpass}
and the sums over $|n| \le N$ converge uniformly in $t$.
:::

::: proof
Let $m = \frac aB$ and $T = [-b, -a] \cup [a, b]$. Cut the line into the cells $I_j = [jB, (j + 1)B]$ with $j \in \mathbb{Z}$. Then $[a, b] = I_m$ and $[-b, -a] = I_{-m-1}$. A move by a multiple of $F = 2B$ changes the index of a cell by an even number. One of $m$ and $-m - 1$ is even, and the other is odd. So the moved copies of $T$ cover each cell one time and overlap only at end points, which form a null set.

So a function on $T$ is the same as a function of period $F$ on the line, up to null sets, with the same integral of $|\cdot|^2$ over $T$ as over one period. The functions $F^{-1/2} e^{-2\pi i n\xi/F}$ are a complete orthonormal system for one period, and therefore of $L^2(T)$. The coefficients of $\hat f$ are $F^{-1/2} \int_T \hat f(\xi)\, e^{2\pi i n\xi/F} \, d\xi = F^{-1/2} f(\frac nF)$, by the inversion formula for the continuous $f$. So $\hat f = \frac1F \sum_n f(\frac nF)\, e^{-2\pi i n\xi/F}$ in $L^2(T)$, and then in $L^1(T)$, because $T$ is bounded. The inverse transform of a term is $f(\frac nF) k(t - \frac nF)$ with $k(t) = \frac1F \int_T e^{2\pi i t\xi} \, d\xi$. This integral is $2b \operatorname{sinc}(2bt) - 2a \operatorname{sinc}(2at)$. Convergence in $L^1(T)$ gives uniform convergence in $t$.
:::

The samples fold the band down to $[0, B]$, and because the band fits exactly into one cell, no two of its frequencies meet. If $\frac aB$ is not an integer, the band crosses the border of a cell, and it folds onto itself. Then make it wider: let $m = \lfloor \frac aB \rfloor$ and $a' = \frac{m}{m + 1} b$. Then $a' \le a$, and $\frac{a'}{b - a'} = m$ is an integer. The rate becomes $2(b - a') = \frac{2b}{m + 1}$.

::: example ex:smpl-radio (The radio station)
For $a = 910$ and $b = 930$ kHz, $B = 20$ and $\frac aB = 45.5$. So $m = 45$, and the rate is $\frac{1860}{46} = 40.43$ kHz. This is $46$ times less than the Nyquist rate and only a little more than $2B = 40$.
:::

::: pitfall pit:smpl-band-edges
The edges of the band need care for pure tones. Let $\frac aB = m$ be an integer. The tone $\sin(2\pi a t)$ at the times $\frac{n}{2B}$ has the samples $\sin(\pi m n) = 0$. This does not contradict @prop:smpl-bandpass, because a tone is not in $L^2(\mathbb{R})$. But a tone near the edge folds to a frequency near $0$ or near $\frac F2$, and no real filter separates it from its neighbors. In practice leave a free strip at each side of the band.
:::

## Uneven times

Now the band is $[-\frac W2, \frac W2]$ again, and the samples are at times $t_j$, $j \in \mathbb{Z}$, that increase from $-\infty$ to $\infty$. To find $f$ from the numbers $f(t_j)$ is the problem of **irregular sampling**. There is no single kernel now. But there is a first guess. Hold each sample from the midpoint before it to the midpoint after it, and remove the frequencies outside the band. The guess is not right. We can compute its values at the times $t_j$, subtract them from the samples, and do the same with the differences.

For a continuous function $h$ let $m_j = \frac{t_j + t_{j+1}}{2}$, and let $Vh$ be the function with $Vh(t) = h(t_j)$ for $m_{j-1} \le t < m_j$. It uses only the samples of $h$. Let $P_W$ be the ideal filter of @def:smpl-prefilter for the band $[-\frac W2, \frac W2]$.

::: theorem thm:smpl-irregular (Iteration for uneven samples)
Let $f$ be continuous and band-limited to $[-\frac W2, \frac W2]$. Let $t_{j+1} - t_j \le \delta$ for all $j$, with $\delta W < 1$. Put $f_0 = 0$ and
$$ f_{k+1} = f_k + P_W V(f - f_k) \qquad (k \ge 0) . $$ {#eq:smpl-iteration}
Then $\lVert f - f_k \rVert \le (\delta W)^k\, \lVert f \rVert$, and $|f(t) - f_k(t)| \le \sqrt W\, (\delta W)^k\, \lVert f \rVert$ for every $t$. The norm is that of $L^2(\mathbb{R})$.
:::

::: proof
Let $h$ be continuous and band-limited to $[-\frac W2, \frac W2]$. We show that $\lVert h - P_W V h \rVert \le \delta W \lVert h \rVert$.

Take the interval from a sample $t_j$ to the next midpoint $m_j$. Its length is $\ell = \frac{t_{j+1} - t_j}{2} \le \frac\delta2$. On it $Vh = h(t_j)$, so the difference $d = h - Vh$ is $0$ at $t_j$. It need not be $0$ at $m_j$. Reflect it: put $d(m_j + s) = d(m_j - s)$ for $0 \le s \le \ell$. Now $d$ is continuous and piecewise $C^1$ on an interval of length $2\ell \le \delta$, and it is $0$ at both ends. By [[wirtinger-inequality|Wirtinger's inequality]] (@prop:fwrk-wirtinger-interval), $\int |d|^2 \le \big( \frac{2\ell}{\pi} \big)^2 \int |d'|^2$ over the long interval. Each half gives the same amount to both integrals, so
$$ \int_{t_j}^{m_j} |h - Vh|^2 \, dt \le \Big( \frac\delta\pi \Big)^2 \int_{t_j}^{m_j} |h'|^2 \, dt . $$
The same holds from $m_{j-1}$ to $t_j$. Add all the intervals: $\lVert h - Vh \rVert \le \frac\delta\pi \lVert h' \rVert$.

Since $\hat h$ is $0$ outside a bounded interval, we may differentiate the integral for $h$, and the transform of $h'$ is $2\pi i \xi\, \hat h(\xi)$. There $|\xi| \le \frac W2$, so $\lVert h' \rVert \le \pi W \lVert h \rVert$ by the Plancherel theorem. Together $\lVert h - Vh \rVert \le \delta W \lVert h \rVert$. In particular $Vh$ is in $L^2(\mathbb{R})$. Finally $h = P_W h$, and $P_W$ does not increase a norm, so $\lVert h - P_W V h \rVert = \lVert P_W(h - Vh) \rVert \le \delta W \lVert h \rVert$.

Apply this to $h = f - f_k$, which is band-limited by induction. By @eq:smpl-iteration, $f - f_{k+1} = h - P_W V h$. So each step multiplies the norm of the error by at most $\delta W$. The bound at a point is @eq:psum-band-sup.
:::

The condition $\delta W < 1$ says that every gap is shorter than $\frac1W$, the step of the Nyquist rate. A program cannot store a function on the whole line. Ours uses functions of period $1$ with the frequencies $|k| \le K$. The proof is the same with Fourier series in place of the transform, and with $W = 2K$.

::: algorithm alg:smpl-irregular (Reconstruction from uneven samples)
1. input: times $t_j$ in one period, the values $y_j = f(t_j)$, a number $K$ such that $f$ has only the frequencies $|k| \le K$, and a number of steps. The largest gap is less than $\frac{1}{2K}$.
2. Start with the guess $0$.
3. In each step compute the rests $y_j$ minus the guess at $t_j$. Find the Fourier coefficients for $|k| \le K$ of the step function that holds each rest from midpoint to midpoint. Add them to the coefficients of the guess.
4. output: the guess, with an error that falls by at least the factor $2K\delta$ in each step.
:::

```go file=examples/C6/sampling/irregular.go region=irregular
guess := make(Trig, 2*K+1)
all := []Trig{guess}
rest := make([]complex128, len(t))
for range steps {
    for j := range t {
        rest[j] = y[j] - guess.At(t[j])
    }
    next := StepTransform(t, rest, K)
    for i := range next {
        next[i] += guess[i]
    }
    guess = next
    all = append(all, guess)
}
return all
```

::: example ex:smpl-irregular (Nine uneven samples)
A function of period $1$ has the frequencies $|k| \le 3$, so $W = 6$. It is given at nine times with the largest gap $\delta = 0.14$, so $\delta W = 0.84$. @fig:smpl-irregular shows the first two guesses and the errors. The theorem promises that $8$ steps bring the error down to $0.84^8 = 0.25$ of $\lVert f \rVert$. The program finds much less, $0.0006$, because the error falls by a factor near $0.44$ in each step. The bound looks at the longest gap only, and most gaps here are shorter.
:::

::: figure fig:smpl-irregular {fig=c6-smpl-irregular width=0.95}
(a) A function with the frequencies $|k| \le 3$ (solid), nine samples at uneven times, the first guess (orange dashes, farther away) and the second guess (blue dashes, closer). (b) The norm of the error after $k$ steps divided by $\lVert f \rVert$ (dots), and the bound $(\delta W)^k$ (gray line), on a logarithmic scale.
:::

## How many samples are needed

Both results of this section save samples or let them move. How far can this go? Landau answered the question in general. Let $T$ be a finite union of bounded intervals with the total length $|T|$. Suppose that the samples at the times $t_j$ determine every function with the spectrum in $T$ in a stable way. That means that the energy of the function is at most a constant times the sum of the squares of the samples. Then every long time interval of length $R$ contains at least about $|T| R$ sample times. More precisely, the smallest count over all intervals of length $R$, divided by $R$, has a lower limit of at least $|T|$ when $R \to \infty$ [@landau1967]. We state this theorem without a proof.

So the length of the spectrum is what counts, and not its highest frequency. The rate $2B$ in @prop:smpl-bandpass is the total length of its two bands, so no other stable method needs fewer samples. For one band $[-\frac W2, \frac W2]$ the limit is $W$, the Nyquist rate, and uneven times cannot beat it. @exr:smpl-landau asks for a report on the proof.

::: check chk:smpl-irregular
1. A signal lives in the band from $30$ to $40$ kHz. Which rate does @prop:smpl-bandpass give? To which frequency does a tone of $33$ kHz fold?
2. A function is band-limited to $[-5, 5]$ Hz, and no gap between samples is longer than $0.05$ s. How many steps of the iteration bring the error below $0.001\, \lVert f \rVert$ for sure?
3. In the proof of @thm:smpl-irregular we reflect the function $d$. What would happen with the constant if we held each sample until the next sample instead of from midpoint to midpoint?
:::
