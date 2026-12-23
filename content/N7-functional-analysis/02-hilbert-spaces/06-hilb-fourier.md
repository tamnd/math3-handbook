---
title: Fourier series and the Haar system
---

A2 found from Bessel's inequality that $\sum_k 1/k^2 \le \pi^2/6$, and assumed equality (@ex:cip-sawtooth). This section proves it by Parseval's identity, and then builds the Haar system of step functions.

Take $f(x) = x$ on $[-\pi, \pi]$ and the inner product $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f} g$. With $e_n(x) = e^{i n x}$, an integration by parts gives $\langle e_0, f \rangle = 0$ and
$$ c_n = \langle e_n, f \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} x e^{-i n x} \, dx = \frac{(-1)^n i}{n} \qquad (n \ne 0) . $$
The terms for $n$ and $-n$ combine to a sine, and the Fourier sum of degree $N$ is
$$ S_N(x) = \sum_{0 < |n| \le N} c_n e^{i n x} = 2 \sum_{n = 1}^{N} \frac{(-1)^{n+1}}{n} \sin n x . $$
The left panel of @fig:hilb-fourier shows $S_1$, $S_3$ and $S_{10}$. By @thm:hilb-decomposition, the squared error is $\lVert x - S_N \rVert^2 = \lVert x \rVert^2 - \sum_{0 < |n| \le N} |c_n|^2 = \frac{\pi^2}{3} - 2 \sum_{n \le N} \frac{1}{n^2}$. It is $1.290$ for $N = 1$, $0.568$ for $N = 3$ and $0.190$ for $N = 10$.

::: figure fig:hilb-fourier {fig=n7-hilb-fourier width=0.95}
Left: the function $x$ on $[-\pi, \pi]$ (black) and its Fourier sums $S_1$, $S_3$ and $S_{10}$. Each sum is $0$ at $\pm \pi$, and near $\pm \pi$ the sums overshoot. Right: the function $x^2$ and its Fourier sums of degree $1$ and $3$, which are close to it on the whole interval.
:::

## The trigonometric system is complete

::: theorem thm:hilb-trig-complete (The trigonometric system)
The functions $e_n(x) = e^{i n x}$, $n \in \mathbb{Z}$, form a complete orthonormal system of $L^2[-\pi, \pi]$ with the inner product $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f} g$.
:::

::: proof
The orthonormality is a direct integral. For the completeness, approximate $f$ in $L^2$ by a continuous function with compact support, cut it down so that it vanishes at $\pm \pi$, and approximate the result uniformly by a trigonometric polynomial (@cor:sw-trigonometric). @exr:hilb-trig-complete gives the details.
:::

::: lean thm:hilb-trig-complete
:::

By @thm:hilb-parseval, each $f \in L^2[-\pi, \pi]$ is the sum of its Fourier series in the norm of $L^2$, and $\lVert f \rVert^2 = \sum_{n \in \mathbb{Z}} |\langle e_n, f \rangle|^2$.

::: proposition prop:hilb-basel (The sum of the inverse squares)
$$ \sum_{n = 1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
Apply Parseval's identity to $f(x) = x$. The coefficients are $c_0 = 0$ and $|c_n|^2 = \frac{1}{n^2}$ for $n \ne 0$, and $\lVert f \rVert^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} x^2 \, dx = \frac{\pi^2}{3}$. So $\frac{\pi^2}{3} = \sum_{n \ne 0} \frac{1}{n^2} = 2 \sum_{n \ge 1} \frac{1}{n^2}$.
:::

::: lean prop:hilb-basel
:::

The same steps with $x^2$, whose coefficients are $c_0 = \frac{\pi^2}{3}$ and $c_n = \frac{2 (-1)^n}{n^2}$, give $\sum 1/n^4 = \pi^4/90$ in @exr:hilb-basel-four.

## Convergence in $L^2$ and at points

Convergence in $L^2$ says little about single points. At $x = \pi$ each $S_N$ is $0$, while $f(\pi) = \pi$. At $x = \frac{\pi}{2}$ the sums give $2 (1 - \frac13 + \frac15 - \dots) = \frac{\pi}{2}$, the series of Leibniz, so there the series converges to $f$. N3 showed by the Baire category theorem that the Fourier series of some continuous function diverges at $0$ (@cor:baire-fourier-divergence). A later volume on Fourier analysis studies convergence at points.

## The Haar system

Fourier series use smooth waves, and a jump of $f$ spreads over all the coefficients. The Haar system uses steps instead. Let $\psi = \mathbf{1}_{[0, 1/2)} - \mathbf{1}_{[1/2, 1)}$ on $[0, 1]$. For $j \ge 0$ and $0 \le k < 2^j$, let
$$ \psi_{j,k}(x) = 2^{j/2} \, \psi(2^j x - k) . $$
So $\psi_{j,k}$ is $2^{j/2}$ on the left half and $-2^{j/2}$ on the right half of the interval $[k 2^{-j}, (k + 1) 2^{-j})$, and $0$ elsewhere. The Haar system is the constant $1$ together with all the $\psi_{j,k}$. @fig:hilb-haar shows its first eight functions.

::: figure fig:hilb-haar {fig=n7-hilb-haar width=0.95}
The first eight functions of the Haar system on $[0, 1]$: the constant $1$ and the functions $\psi_{j,k}$ of the levels $j = 0, 1, 2$, with the heights $\pm 1$, $\pm \sqrt 2$ and $\pm 2$. They span the step functions with $8$ equal steps.
:::

Two Haar functions of the same level have disjoint supports. For two levels $j < j'$, the function $\psi_{j,k}$ is constant on the support of $\psi_{j',k'}$, and $\psi_{j',k'}$ has the integral $0$. So the Haar system is orthogonal, and $\int \psi_{j,k}^2 = 2^j \cdot 2^{-j} = 1$ makes it orthonormal.

::: proposition prop:hilb-haar-complete (The Haar system is complete)
The Haar system is a complete orthonormal system of $L^2[0, 1]$. For each $n$, let $V_n$ be the space of the step functions that are constant on each interval $[m 2^{-n}, (m + 1) 2^{-n})$. It is the span of $1$ and the $\psi_{j,k}$ with $j < n$, and the projection $P_{V_n} f$ takes the mean value of $f$ on each of these intervals.
:::

::: lean prop:hilb-haar-complete
:::

@exr:hilb-haar-complete gives the proof. The functions $1$ and $\psi_{j,k}$ with $j < n$ are $2^n$ orthonormal vectors of $V_n$, and the union of the $V_n$ is dense.

::: example ex:hilb-haar-x (The Haar series of $x$)
Let $f(x) = x$. Then $\langle 1, f \rangle = \frac12$ and $\langle \psi_{0,0}, f \rangle = \int_0^{1/2} x \, dx - \int_{1/2}^1 x \, dx = \frac18 - \frac38 = -\frac14$. So $P_{V_1} f = \frac12 - \frac14 \psi_{0,0}$, which is $\frac14$ on $[0, \frac12)$ and $\frac34$ on $[\frac12, 1)$, the two mean values. In the same way, $\langle \psi_{j,k}, f \rangle = -\frac14 \, 2^{-3j/2}$, and Parseval's identity checks this:
$$ \frac14 + \sum_{j \ge 0} 2^j \cdot \frac{1}{16} \, 2^{-3j} = \frac14 + \frac{1}{16} \cdot \frac43 = \frac13 = \int_0^1 x^2 \, dx . $$
On a step of length $h$ the mean square of $x$ minus its mean value is $\frac{h^2}{12}$, so $\lVert f - P_{V_n} f \rVert^2 = \frac{4^{-n}}{12}$.
:::

::: check chk:hilb-fourier
1. Find the Fourier coefficients of $f = \mathbf{1}_{[0, \pi]}$ on $[-\pi, \pi]$, and use Parseval's identity to find $\sum_{n \text{ odd}, \, n > 0} \frac{1}{n^2}$.
2. Find the Haar coefficients of $f = \mathbf{1}_{[0, 1/4)}$, and check Parseval's identity.
3. The Fourier sums of $x$ are all $0$ at $x = \pi$. Why does this not contradict $S_N \to f$ in $L^2$?
:::
