---
title: Bands and uneven times
---

A radio station uses the frequencies from $910$ to $930$ kHz. The Nyquist rate of its signal is $1860$ kHz, although the band is only $20$ kHz wide. Must we take $1860000$ samples per second? And what if the times of the samples are uneven?

## Sampling a band

A real signal also has its band at the negative frequencies. So we look at a function whose transform is $0$ outside $[-b, -a] \cup [a, b]$. To sample it at a rate below $2b$ is **bandpass sampling**.

::: proposition prop:smpl-bandpass (Bandpass sampling) {lean="none: the bandpass sampling formula needs the sampling theorem for functions with a spectrum in two bands, which Mathlib does not have"}
Let $0 \le a < b$, let $B = b - a$, and let $\frac aB$ be an integer. Let $f \in L^2(\mathbb{R})$ be continuous with $\hat f(\xi) = 0$ for almost every $\xi$ outside $[-b, -a] \cup [a, b]$. Then for $F = 2B$ and every real $t$
$$ f(t) = \sum_n f(n/F)\, k(t - n/F) \quad \text{with } k(t) = \frac1B \big( b \operatorname{sinc}(2bt) - a \operatorname{sinc}(2at) \big) , $$ {#eq:smpl-bandpass}
and the sums over $|n| \le N$ converge uniformly in $t$.
:::

::: proof
Let $m = \frac aB$ and $T = [-b, -a] \cup [a, b]$. Cut the line into the cells $I_j = [jB, (j + 1)B]$ with $j \in \mathbb{Z}$. Then $[a, b] = I_m$ and $[-b, -a] = I_{-m-1}$. A move by a multiple of $F = 2B$ changes the index of a cell by an even number. One of $m$ and $-m - 1$ is even, and the other is odd. So the moved copies of $T$ cover each cell one time and overlap only at end points, which form a null set.

So a function on $T$ is the same as a function of period $F$ on the line, up to null sets, with the same integrals over $T$ as over one period. The functions $F^{-1/2} e^{-2\pi i n\xi/F}$ are a complete orthonormal system for one period, and therefore of $L^2(T)$. The coefficients of $\hat f$ are $F^{-1/2} \int_T \hat f(\xi)\, e^{2\pi i n\xi/F} \, d\xi = F^{-1/2} f(\frac nF)$, by the inversion formula for the continuous $f$. So $\hat f = \frac1F \sum_n f(\frac nF)\, e^{-2\pi i n\xi/F}$ in $L^2(T)$, and then in $L^1(T)$, because $T$ is bounded. The inverse transform of a term is $f(\frac nF) k(t - \frac nF)$ with $k(t) = \frac1F \int_T e^{2\pi i t\xi} \, d\xi$. This is the $k$ of @eq:smpl-bandpass. Convergence in $L^1(T)$ gives uniform convergence in $t$.
:::

The samples fold the band down to $[0, B]$. If $\frac aB$ is not an integer, the band crosses the border of a cell and folds onto itself. Then make it wider: let $m = \lfloor \frac aB \rfloor$ and $a' = \frac{m}{m + 1} b$. Then $a' \le a$, and $\frac{a'}{b - a'} = m$ is an integer. The rate becomes $2(b - a') = \frac{2b}{m + 1}$.

::: example ex:smpl-radio (The radio station)
For $a = 910$ and $b = 930$ kHz, $B = 20$ and $\frac aB = 45.5$. So $m = 45$, and the rate is $\frac{1860}{46} = 40.43$ kHz. This is $46$ times less than the Nyquist rate.
:::

::: pitfall pit:smpl-band-edges
A tone at the edge of the band can be lost. For $a = mB$ the samples of $\sin(2\pi a t)$ at the times $\frac{n}{2B}$ are $\sin(\pi m n) = 0$. A tone is not in $L^2(\mathbb{R})$, so this does not contradict @prop:smpl-bandpass. So leave a free strip at each side of the band.
:::

## Uneven times

Now the band is $[-\frac W2, \frac W2]$ again, and the samples are at times $t_j$, $j \in \mathbb{Z}$, that increase from $-\infty$ to $\infty$. To find $f$ from the numbers $f(t_j)$ is the problem of **irregular sampling**. A first guess: hold each sample from the midpoint before it to the midpoint after it, and remove the frequencies outside the band. Then subtract the values of the guess from the samples, and do the same with the differences.

For a continuous function $h$ let $m_j = \frac{t_j + t_{j+1}}{2}$, and let $Vh$ be the function with $Vh(t) = h(t_j)$ for $m_{j-1} \le t < m_j$. Let $P_W$ be the ideal filter for the band $[-\frac W2, \frac W2]$ (@def:smpl-prefilter).

::: theorem thm:smpl-irregular (Iteration for uneven samples) {lean="none: the iteration needs the Paley-Wiener space, the projection P_W and the Wirtinger inequality for uneven samples, none of which Mathlib has in this form"}
Let $f$ be continuous and band-limited to $[-\frac W2, \frac W2]$. Let $t_{j+1} - t_j \le \delta$ for all $j$, with $\delta W < 1$. Put $f_0 = 0$ and
$$ f_{k+1} = f_k + P_W V(f - f_k) \qquad (k \ge 0) . $$ {#eq:smpl-iteration}
Then $\lVert f - f_k \rVert \le (\delta W)^k\, \lVert f \rVert$, and $|f(t) - f_k(t)| \le \sqrt W\, (\delta W)^k\, \lVert f \rVert$ for every $t$. The norm is that of $L^2(\mathbb{R})$.
:::

::: proof
Let $h$ be continuous and band-limited to $[-\frac W2, \frac W2]$. We show that $\lVert h - P_W V h \rVert \le \delta W \lVert h \rVert$.

Take the interval from a sample $t_j$ to the next midpoint $m_j$. Its length is $\ell = \frac{t_{j+1} - t_j}{2} \le \frac\delta2$. On it $Vh = h(t_j)$, so the difference $d = h - Vh$ is $0$ at $t_j$. It need not be $0$ at $m_j$. Reflect it: put $d(m_j + s) = d(m_j - s)$ for $0 \le s \le \ell$. Now $d$ is continuous and piecewise $C^1$ on an interval of length $2\ell \le \delta$, and it is $0$ at both ends. By [[wirtinger-inequality|Wirtinger's inequality]] (@prop:fwrk-wirtinger-interval), $\int |d|^2 \le \big( \frac{2\ell}{\pi} \big)^2 \int |d'|^2$ over the long interval. Each half gives the same amount to both integrals, so the inequality also holds on the short interval, with $d' = h'$. The same is true from $m_{j-1}$ to $t_j$. Add all the intervals: $\lVert h - Vh \rVert \le \frac\delta\pi \lVert h' \rVert$.

The transform of $h'$ is $2\pi i \xi\, \hat h(\xi)$ with $|\xi| \le \frac W2$, so $\lVert h' \rVert \le \pi W \lVert h \rVert$ by the Plancherel theorem. Together $\lVert h - Vh \rVert \le \delta W \lVert h \rVert$. Finally $h = P_W h$, and $P_W$ does not increase a norm, so $\lVert h - P_W V h \rVert = \lVert P_W(h - Vh) \rVert \le \delta W \lVert h \rVert$.

Apply this to $h = f - f_k$, which is band-limited by induction. By @eq:smpl-iteration, $f - f_{k+1} = h - P_W V h$. So each step multiplies the norm of the error by at most $\delta W$. The bound at a point is @eq:psum-band-sup.
:::

So every gap must be shorter than $\frac1W$, the step of the Nyquist rate. The program `Irregular` in `examples/C6/sampling/` uses functions of period $1$ with the frequencies $|k| \le K$. The proof is the same with Fourier series in place of the transform, and with $W = 2K$.

::: algorithm alg:smpl-irregular (Reconstruction from uneven samples)
1. input: times $t_j$ in one period, the values $y_j = f(t_j)$, a number $K$ such that $f$ has only the frequencies $|k| \le K$, and how many steps to take. The largest gap, also across the end of the period, is less than $\frac{1}{2K}$.
2. Start with the guess $0$.
3. In each step subtract the guess at $t_j$ from $y_j$. Hold these rests from midpoint to midpoint, and add the Fourier coefficients for $|k| \le K$ of this step function to the guess.
4. output: the guess, with an error that each step multiplies by at most $2K\delta$.
:::

::: example ex:smpl-irregular (Nine uneven samples)
A function of period $1$ has the frequencies $|k| \le 3$, so $W = 6$. It is given at nine times with the largest gap $\delta = 0.14$, so $\delta W = 0.84$. @fig:smpl-irregular shows the first two guesses and the errors. After $8$ steps the bound is $0.84^8 = 0.25$ of $\lVert f \rVert$, and the error is $0.0006$ of it.
:::

::: figure fig:smpl-irregular {fig=c6-smpl-irregular width=0.95}
(a) The function (solid), its nine samples, the first guess (dotted) and the second guess (dashed). (b) The norm of the error after $k$ steps divided by $\lVert f \rVert$ (dots), and the bound $(\delta W)^k$ (gray line).
:::

## How many samples are needed

Let $T$ be a finite union of bounded intervals with the total length $|T|$. Let any two of the times $t_j$ be at least some $d > 0$ apart. Suppose that the sampling is stable: the energy of every function with the spectrum in $T$ is at most a constant times the sum of the squares of its samples. Take the smallest number of sample times in any interval of length $R$, and divide it by $R$. Landau proved that the lower limit of this quotient for $R \to \infty$ is at least $|T|$ [@landau1967]. We state this theorem without a proof (@exr:smpl-landau).

So the length of the spectrum counts, and not its highest frequency. The rate $2B$ in @prop:smpl-bandpass is the length of the two bands, so no stable method works with fewer samples.

::: check chk:smpl-irregular
1. A signal lives in the band from $30$ to $40$ kHz. Which rate does @prop:smpl-bandpass give? To which frequency does a tone of $33$ kHz fold?
2. How does the factor $\delta W$ change if we hold each sample until the next one, and not from midpoint to midpoint?
:::
