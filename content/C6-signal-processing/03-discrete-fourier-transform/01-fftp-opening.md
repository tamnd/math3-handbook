---
title: Reading a spectrum
---

The record of the opening has $N = 1024$ values $x[0], \dots, x[N-1]$, taken at the sampling rate $F = 8000$ per second. The [[discrete-fourier-transform|discrete Fourier transform]] turns them into
$$ X[k] = \sum_{n=0}^{N-1} x[n]\, e^{-2\pi i kn/N} , \qquad k = 0, \dots, N - 1 . $$ {#eq:fftp-dft}
In this volume the transform has no factor in front. The unitary form of @def:cip-dft is $\frac{1}{\sqrt N} X$. The inverse is $x[n] = \frac1N \sum_k X[k]\, e^{2\pi i kn/N}$.

Which frequency does the entry $X[k]$ stand for? The wave $e^{2\pi i kn/N}$ makes $k$ turns in the $N$ samples, that is, in $\frac NF$ seconds. So it has $\frac{kF}{N}$ turns per second.

::: definition def:fftp-bin (Frequency bin)
Let $N$ samples be taken at the rate $F$. The **frequency bin** $k$ is the index $k$ of @eq:fftp-dft together with the frequency $\frac{kF}{N}$. The distance between neighboring bins is $\frac FN$. The [position]{.idx} of a frequency $\nu$ in bins is the number $p = \frac{\nu N}{F}$, which need not be an integer.
:::

::: lean def:fftp-bin
:::

Frequencies that differ by $F$ have the same samples (@prop:smpl-folding). So the bin $k > \frac N2$ stands also for the negative frequency $\frac{(k - N)F}{N}$. The next proposition says where the numbers $X[k]$ come from. Extend the record by $x[n] = 0$ for all other $n \in \mathbb{Z}$. This is the [cut signal]{.idx}, and by @eq:ltis-transform it has the transform $\hat x(\omega) = \sum_{n=0}^{N-1} x[n]\, e^{-in\omega}$.

::: proposition prop:fftp-bins (Bins are samples of one curve) {lean="none: this library has only part (c) on real records, not that the bins are samples of one curve"}
Let $x[0], \dots, x[N-1]$ be a record with the transform $X$ of @eq:fftp-dft, and let $\hat x$ be the transform of the cut signal.

(a) $X[k] = \hat x\big( \frac{2\pi k}{N} \big)$ for $k = 0, \dots, N - 1$.

(b) Let $L \ge N$. The transform $Y$ of $x$ continued by $L - N$ zeros has $Y[k] = \hat x\big( \frac{2\pi k}{L} \big)$.

(c) If $x$ is real, then $X[N - k] = \overline{X[k]}$ for $1 \le k \le N - 1$. So the entries $X[0], \dots, X[\lfloor N/2 \rfloor]$ determine all others.
:::

The proof is @exr:fftp-bins. Part (c) is why a program for real signals prints only the bins from $0$ to $\frac N2$, which are the frequencies from $0$ to the folding frequency $\frac F2$.

In @fig:fftp-bins the bins are $7.8125$ Hz apart, and 440 Hz has the position $\frac{440 \cdot 1024}{8000} = 56.32$. The largest entry is at bin 56, which stands for $437.5$ Hz. Read from this entry, the amplitude would be $\frac2N \lvert X[56] \rvert = 0.840$ and not 1. The top of the curve lies between two bins, and we see only the dots.

## More points or a longer record

By part (b) [[zero-padding|zero padding]] computes more points of the same curve. With 3072 zeros the length is 4096, and the bins are four times closer. Now the largest entry is at bin 225, which stands for $439.45$ Hz. The old values are still there, at every fourth bin.

New points do not separate tones that the curve has already merged. Take two tones of 440 and 442 Hz, both $\cos(2\pi \nu n/F)$ with the amplitude 1. In 1024 samples they are $0.26$ bins apart. The curve $\lvert \hat x \rvert$ has one high maximum, at $441.0$ Hz, and no number of zeros gives a second one. A record of 4096 samples lasts half a second, and there the two tones are $1.02$ bins apart. Its curve has two high maxima, at $439.7$ and $442.3$ Hz.

So the length of the record in seconds decides which tones we can separate. As a rule, two tones need a distance of at least one or two bins, that is, of one or two turns more in the time of the record.

::: check chk:fftp-opening
1. A record has 2000 samples at 48000 samples per second. How far apart are the bins? Which bin is nearest to 440 Hz?
2. A real record of length 8 has $X[1] = 2 - i$ and $X[3] = 4i$. Which other entries do you know?
3. You need to separate two tones that are 1 Hz apart. How long must you record, at least by the rule above? Does a higher sampling rate help?
:::
