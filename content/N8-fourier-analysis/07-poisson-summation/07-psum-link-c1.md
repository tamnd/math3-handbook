---
title: Interpolation and the discrete transform
---

This section compares the chapter with the trigonometric interpolation of the volume C1. Nothing later depends on it.

## The same formula on finite groups {#sec:psum-c1-link link=C1}

Sampling a function of period $2\pi$ at $N$ equally spaced points gives $N$ numbers, and the discrete Fourier transform turns them into $N$ coefficients $\tilde c_k$. C1 builds from them the trigonometric interpolant $p$, a sum of waves with frequencies up to about $\frac N2$ (@def:tgi-interpolant). It passes through all the samples (@thm:tgi-interpolant). So $p$ is for a periodic function what the series $Sf$ of Section 7.6 is for a function on the line.

If $f(x) = \sum_k c_k e^{ikx}$ with $\sum_k |c_k| < \infty$, then @thm:tgi-aliasing says
$$ \tilde c_k = \sum_{m \in \mathbb{Z}} c_{k + mN}, \qquad \lVert f - p \rVert_\infty \le 2 \sum_{|k| \ge N/2} |c_k| . $$
These are @eq:psum-folding and @eq:psum-aliasing-bound with sums in place of integrals: the samples fold the frequencies modulo $N$, and the error is at most twice the part outside the band.

Both are cases of one formula, in which a sum over a subgroup equals a sum over the waves that are constant on it. On $\mathbb{R}$ the subgroup is $\mathbb{Z}$, and the waves $e^{2\pi i \xi x}$ that are $1$ on $\mathbb{Z}$ are those with $\xi \in \mathbb{Z}$. For C1 the group is the circle, the subgroup is the set of the $N$ sample points, and the waves are $e^{imNx}$. The case $k = 0$ above reads
$$ \frac1N \sum_{j=0}^{N-1} f\Big( \frac{2\pi j}{N} \Big) = \sum_{m \in \mathbb{Z}} c_{mN} . $$
On a finite group the formula needs no analysis. Let $M = ND$, let $a$ be a function on $\mathbb{Z}/M$, and let $\hat a(k) = \sum_{x} a(x) e^{-2\pi i k x/M}$. The multiples of $D$ form a subgroup with $N$ elements, and
$$ \sum_{j=0}^{N-1} a(jD) = \frac1D \sum_{l=0}^{D-1} \hat a(lN) . $$ {#eq:psum-finite}
Indeed, on the right the coefficient of $a(x)$ is $\frac1D \sum_l e^{-2\pi i l x/D}$, which is $1$ when $D$ divides $x$ and $0$ otherwise. Chapter 9 treats the Fourier transform on finite abelian groups in general.

The discrete transform is also how a computer finds the coefficients. Taken from the definition, $N$ samples cost $N^2$ multiplications, which is $1048576$ for $N = 1024$. The fast Fourier transform needs $\frac N2 \log_2 N = 5120$ (@thm:tgi-fft-count). It splits the sum over the even and the odd points, a subgroup and its shift. Section 9.6 counts the operations again from the side of groups.

::: check chk:psum-link-c1
1. Take $N = 4$ in the aliasing formula and $f(x) = \cos 5x$. Which $\tilde c_k$ are not $0$, and which wave is $p$?
2. Check @eq:psum-finite for $M = 4$, $N = D = 2$ and $a = (1, 2, 3, 4)$.
:::
