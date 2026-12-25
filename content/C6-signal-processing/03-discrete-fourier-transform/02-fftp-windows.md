---
title: Leakage and windows
---

A tone that lasts forever has one frequency. Our record holds $N$ samples of it, and the cut itself changes the spectrum. We describe the cut as a product with a second signal.

::: definition def:fftp-window (Window)
A **window function** of length $N$ is a real signal $w$ with $w[n] \ge 0$ for $0 \le n < N$ and $w[n] = 0$ for all other $n$, and with $\sum_n w[n] > 0$. For $n = 0, \dots, N-1$ we use

1. the rectangular window $r[n] = 1$;
2. the **Hann window** $w[n] = \frac12 - \frac12 \cos \frac{2\pi n}{N}$;
3. the **Hamming window** $w[n] = 0.54 - 0.46 \cos \frac{2\pi n}{N}$;
4. the [Blackman window]{.idx} $w[n] = 0.42 - 0.5 \cos \frac{2\pi n}{N} + 0.08 \cos \frac{4\pi n}{N}$;
5. the **Kaiser window** with the parameter $\beta \ge 0$, $w[n] = I_0\big( \beta \sqrt{1 - (\tfrac{2n}{N} - 1)^2} \big) / I_0(\beta)$, where $I_0(t) = \sum_{j \ge 0} \frac{(t/2)^{2j}}{(j!)^2}$.
:::

::: lean def:fftp-window
:::

All but the first window fade out the samples at the ends. Each satisfies $w[n] = w[N - n]$ for $1 \le n \le N - 1$. This is the periodic form of the windows, with $N$ and not $N - 1$ in the fractions.

::: proposition prop:fftp-leakage (Leakage) {lean="none: the leakage formulas are computations with the discrete time Fourier transform of a window and the Dirichlet kernel, which have no short proof from Mathlib"}
Let $w$ be a window function of length $N$.

(a) The transform of $w[n]\, A \cos(\omega_0 n + \varphi)$ is $\frac A2 e^{i\varphi}\, \hat w(\omega - \omega_0) + \frac A2 e^{-i\varphi}\, \hat w(\omega + \omega_0)$.

(b) For the rectangular window
$$ \hat r(\omega) = \sum_{n=0}^{N-1} e^{-in\omega} = e^{-i\omega (N-1)/2}\, \frac{\sin(N\omega/2)}{\sin(\omega/2)} , $$ {#eq:fftp-kernel}
with the value $N$ at the multiples of $2\pi$.

(c) Let $x[n] = A e^{2\pi i pn/N}$ for $0 \le n < N$, with $A \ne 0$ and a position $p \in [0, N)$. If $p$ is an integer, then $X[p] = AN$ and all other $X[k]$ are $0$. If $p$ is not an integer, then for every $k$
$$ \lvert X[k] \rvert = \lvert A \rvert\, \frac{\lvert \sin \pi p \rvert}{\lvert \sin(\pi (k - p)/N) \rvert} > 0 . $$ {#eq:fftp-leak}
:::

::: proof
(a) Write the cosine as $\frac12 e^{i(\omega_0 n + \varphi)} + \frac12 e^{-i(\omega_0 n + \varphi)}$. A factor $e^{i\omega_0 n}$ in the signal replaces $\omega$ by $\omega - \omega_0$ in the sum $\sum_n w[n]\, e^{-in\omega}$.

(b) The geometric sum is $\frac{1 - e^{-iN\omega}}{1 - e^{-i\omega}}$. Take $e^{-iN\omega/2}$ out of the numerator and $e^{-i\omega/2}$ out of the denominator.

(c) By @prop:fftp-bins, $X[k] = A\, \hat r(\omega)$ at $\omega = \frac{2\pi(k-p)}{N}$. There $\lvert \sin(N\omega/2) \rvert = \lvert \sin \pi(k-p) \rvert = \lvert \sin \pi p \rvert$. For an integer $p$ this is $0$, and $\hat r(\omega) = 0$ unless $k = p$. Otherwise the numerator is positive, and so is the denominator, since $0 < \lvert k - p \rvert < N$.
:::

For odd $N = 2m + 1$ the quotient in @eq:fftp-kernel is the [[dirichlet-kernel|Dirichlet kernel]] of N8 of order $m$. A tone that lies on a bin gives one entry, and a tone between two bins gives a value in every bin. This effect is the **spectral leakage**. By @eq:fftp-leak the leaked values fall only like $\frac{1}{\lvert k - p \rvert}$. In our record of 440 Hz, bin 100 still shows the amplitude $0.0066$, and it is more than 340 Hz away.

By part (a) the spread is the transform $\hat w$ of the window, moved to the frequency of the tone. So a window with a better transform leaks less. The middle hump of $\lvert \hat w \rvert$ is its [main lobe]{.idx}, and the smaller humps are the [side lobes]{.idx}. For the cosine windows we need no new sums.

::: proposition prop:fftp-cosine-windows (Cosine windows) {lean="none: the transform of a cosine window as a sum of moved Dirichlet kernels and the decay of its side lobes need computations that Mathlib does not give as a short proof"}
Let $w[n] = a_0 - a_1 \cos \frac{2\pi n}{N} + a_2 \cos \frac{4\pi n}{N} - \dots + (-1)^J a_J \cos \frac{2\pi J n}{N}$ for $0 \le n < N$, with $2J < N$.

(a) The transform is a sum of moved copies of @eq:fftp-kernel:
$$ \hat w(\omega) = a_0\, \hat r(\omega) + \sum_{j=1}^{J} \frac{(-1)^j a_j}{2} \Big( \hat r\big(\omega - \tfrac{2\pi j}{N}\big) + \hat r\big(\omega + \tfrac{2\pi j}{N}\big) \Big) . $$ {#eq:fftp-cosine}

(b) $\hat w\big(\frac{2\pi k}{N}\big) = 0$ for the integers $k$ with $J < k < N - J$.

(c) If $x$ is a record of length $N$, then the transform of $x[n]\, w[n]$ at the bin $k$ is $a_0 X[k] + \sum_{j=1}^{J} \frac{(-1)^j a_j}{2} (X[k - j] + X[k + j])$, with the indices taken modulo $N$.
:::

You prove this in @exr:fftp-hann, first for the Hann window. There (c) says that the windowed transform is $\frac12 X[k] - \frac14 X[k-1] - \frac14 X[k+1]$. The three copies in $\hat w$ have side lobes with alternating signs. Far from the center they nearly cancel, and the side lobes of the Hann window fall like $\frac{1}{\lvert k \rvert^3}$. The price is a main lobe of twice the width. @fig:fftp-windows shows four of the windows and their transforms.

::: figure fig:fftp-windows {fig=c6-fftp-windows width=1}
The rectangular, Hann, Blackman and Kaiser ($\beta = 8.6$) windows of length 64 (insets) and the size of their transforms in decibels relative to the peak $\hat w(0)$. The horizontal axis is the distance from the peak in bins. The dashed lines mark the highest side lobes.
:::

The table has four measures for all five windows at $N = 64$. The width is the distance of the two zeros, or lowest points, beside the peak. The side lobe is the largest value outside of the main lobe. A tone halfway between two bins appears too low, and the column "loss" says by how much. The last column is $N \sum_n w[n]^2 / \big(\sum_n w[n]\big)^2$, the [noise bandwidth]{.idx}: the factor by which the window weakens a tone on a bin against white noise (@exr:fftp-noise-bandwidth).

| Window | Width in bins | Side lobe | Loss | Noise bandwidth |
| --- | --- | --- | --- | --- |
| rectangular | 2 | $-13.25$ dB | $-3.92$ dB | 1.00 |
| Hann | 4 | $-31.47$ dB | $-1.42$ dB | 1.50 |
| Hamming | 4 | $-42.45$ dB | $-1.75$ dB | 1.36 |
| Blackman | 6 | $-58.11$ dB | $-1.10$ dB | 1.73 |
| Kaiser, $\beta = 8.6$ | 5.83 | $-63.37$ dB | $-1.11$ dB | 1.72 |

The decibels are relative to $\hat w(0)$. Every row after the first pays for low side lobes with a wide main lobe. The Kaiser window has a parameter for this exchange: a larger $\beta$ lowers the side lobes and widens the main lobe.

::: example ex:fftp-weak-tone (A weak tone beside a strong one)
Add to the tone of 440 Hz a tone of 550 Hz with the amplitude $0.01$, which is $-40$ dB relative to the first. It has the position $70.4$. Without a window, the strong tone by itself gives $0.0200$ at bin 70, twice the weak tone. In @fig:fftp-weak-tone the sum shows $0.0125$ at bin 70 and $0.0237$ at bin 71. There is a dip at bin 70 and a bump at bin 71, but the bump is lower than the leakage at bin 67.

With the Hann window the strong tone leaks only $0.00011$ into bin 70. The sum shows $0.0091$ there, which is $-40.8$ dB, and at the bins 65 and 75 the values are $0.0004$ and $0.0001$. The weak tone stands free. Its amplitude reads a little low because $70.4$ is not a bin.
:::

::: figure fig:fftp-weak-tone {fig=c6-fftp-weak-tone width=1}
The tones of @ex:fftp-weak-tone in 1024 samples: the amplitudes at the bins 40 to 90 in decibels relative to the amplitude 1. Hollow dots and dashed line: rectangular window. Filled dots and solid line: Hann window. The weak tone at the position $70.4$ (dotted line) stands out only with the Hann window.
:::

::: pitfall pit:fftp-periodic-window (Two forms of each window)
Many programs return $\frac12 - \frac12 \cos \frac{2\pi n}{N-1}$ when you ask for a Hann window of length $N$. That form is symmetric in the record and is made for filters. In a spectrum it breaks @prop:fftp-cosine-windows: the constant 1 with $N = 64$ gives $-45.2$ dB at bin 2 relative to bin 0, where the periodic form gives the value $0$ itself. Look for an option with a name like `periodic`.
:::

::: check chk:fftp-windows
1. A tone lies exactly on bin 10 of a record with $N = 64$. Which bins are not zero with the rectangular window, and which with the Hann window? The tone is $e^{2\pi i \cdot 10 n/64}$.
2. Two tones have equal amplitudes and are $1.5$ bins apart. Which window of the table would you try first, and why?
3. Compute $\hat w(0)$ and $\sum_n w[n]^2$ for the Hann window. Which noise bandwidth do they give?
:::
