---
title: The ideal low-pass filter
---

## The taps of a box

::: definition def:fltr-ideal (Ideal low-pass filter) {lean="none: this library has only the function by which the filter multiplies, not the filter as a system"}
Let $0 < \omega_c < \pi$. The **ideal low-pass filter** with the cutoff $\omega_c$ is the bounded system on $\ell^2$ that multiplies $\hat x$ by the function $m$ of period $2\pi$ with $m(\omega) = 1$ for $\lvert \omega \rvert \le \omega_c$ and $m(\omega) = 0$ for $\omega_c < \lvert \omega \rvert \le \pi$.
:::

This is one of the systems of @thm:ltis-multiplier. Its impulse response has the Fourier coefficients of $m$ as samples:
$$ h[n] = \frac{1}{2\pi} \int_{-\omega_c}^{\omega_c} e^{in\omega}\, d\omega = \frac{\sin \omega_c n}{\pi n} \quad (n \ne 0), \qquad h[0] = \frac{\omega_c}{\pi} . $$ {#eq:fltr-ideal-taps}
For $\omega_c = \frac{\pi}{2}$ the taps are $\frac12$ at $0$, then $\frac1\pi, 0, -\frac{1}{3\pi}, 0, \frac{1}{5\pi}, \dots$ on both sides.

::: proposition prop:fltr-ideal (What the ideal filter can and cannot do) {lean="none: Mathlib has the Fourier basis of L^2 of the circle, but the Lean files do not identify l^2 signals with L^2 of the circle, which the ideal filter as an orthogonal projection needs"}
The ideal low-pass filter with the cutoff $\omega_c$ is the orthogonal projection of $\ell^2$ on the signals $x$ with $\hat x(\omega) = 0$ for almost all $\omega$ with $\omega_c < \lvert \omega \rvert \le \pi$. It is neither causal nor stable.
:::

::: proof
The multiplication by $m$ keeps exactly the signals of this set. For a general $x$, the transforms of $Tx$ and $x - Tx$ are $m \hat x$ and $(1 - m) \hat x$. For $y$ in the set $\hat y = m \hat y$, so the product of $(1 - m) \hat x$ and $\overline{\hat y}$ is $0$. By Parseval's identity $x - Tx$ is orthogonal to $y$, so $T$ is the projection.

The filter is not causal, since $h[-1] = \frac{\sin \omega_c}{\pi} > 0$. Suppose that it is stable. Then $h \in \ell^1$ by @thm:ltis-stability, and $\hat h$ is a uniform limit of continuous functions, so it is continuous. But $\hat h = m$ almost everywhere, and no continuous function agrees almost everywhere with $m$ near its jump.
:::

The ideal filter needs the whole record, also the future. A delay does not help, because the taps go on to $-\infty$.

## A causal filter cannot remove a band

Can another causal filter be exactly $0$ on a band? At single frequencies this is easy: the average of three neighbors removes $\frac{2\pi}{3}$. On an interval it is impossible.

::: theorem thm:fltr-causal-gap (No gap for a causal stable filter) {lean="none: Mathlib has no theorem that a causal l^1 filter whose response vanishes on an interval is 0, which needs the boundary uniqueness of functions in the Hardy space"}
Let $h \in \ell^1$ with $h[n] = 0$ for $n < 0$. If $\hat h(\omega) = 0$ for all $\omega$ in an interval of positive length, then $h = 0$.
:::

::: proof
Put $F(z) = \sum_{n \ge 0} h[n]\, z^n$. The series converges uniformly for $\lvert z \rvert \le 1$. So $F$ is continuous on the closed disc and holomorphic in the open disc $\mathbb{D}$, and $F(e^{-i\omega}) = \hat h(\omega)$. By hypothesis $F = 0$ on an open arc of the circle.

Finitely many turned copies of this arc cover the circle, as in @fig:fltr-rotations. So there are angles $\theta_1, \dots, \theta_m$ such that for every $z$ with $\lvert z \rvert = 1$ one of the numbers $e^{i\theta_j} z$ lies on the arc. The product
$$ G(z) = F(e^{i\theta_1} z)\, F(e^{i\theta_2} z) \cdots F(e^{i\theta_m} z) $$
is then $0$ on the whole circle. It is also continuous on the closed disc and holomorphic in $\mathbb{D}$. Let $G(z) = \sum_{n \ge 0} g_n z^n$ in $\mathbb{D}$. For $0 < r < 1$ we integrate term by term and get
$$ g_n r^n = \frac{1}{2\pi} \int_0^{2\pi} G(re^{it})\, e^{-int}\, dt . $$
For $r \to 1$ the functions $G(re^{it})$ tend uniformly to $G(e^{it}) = 0$. So $g_n = 0$ for all $n$, and $G = 0$ in $\mathbb{D}$.

Now each $z \in \mathbb{D}$ is a zero of one of the $m$ factors. The disc is uncountable, so one factor has uncountably many zeros in $\mathbb{D}$. The discs $\lvert z \rvert \le 1 - \frac1k$, $k = 2, 3, \dots$, cover $\mathbb{D}$. One of them contains infinitely many of these zeros, and they have a limit point in it. By @thm:cif-identity this factor is $0$ in $\mathbb{D}$. Then $F = 0$, and all its coefficients $h[n]$ are $0$.
:::

::: figure fig:fltr-rotations {fig=c6-fltr-rotations width=0.8}
The proof of @thm:fltr-causal-gap. (a) An arc of the unit circle on which $F$ vanishes. (b) Four turned copies cover the circle.
:::

So the stopband error $\delta_s$ in @def:fltr-specification must be positive.

## Cutting the taps

We can still start from the ideal taps, keep those with $\lvert n \rvert \le K$, and delay them by $K$ steps. The result is a causal filter with $2K + 1$ taps. Before the delay its response is the real function
$$ A_K(\omega) = \frac{\omega_c}{\pi} + \frac{2}{\pi} \sum_{n=1}^{K} \frac{\sin \omega_c n}{n} \cos n\omega , $$ {#eq:fltr-cut}
a partial Fourier sum of the box $m$. A partial sum near a jump shows the [[gibbs-phenomenon|Gibbs phenomenon]].

::: example ex:fltr-gibbs (The overshoot does not go away)
Let $\omega_c = \frac{\pi}{2}$. The box is $m(\omega) = \frac12 + \frac12 w\big(\omega + \frac{\pi}{2}\big)$, where $w$ is the square wave with the value $1$ on $(0, \pi)$ and $-1$ on $(-\pi, 0)$. So @thm:fejr-gibbs gives the largest value of $A_K$ exactly. For even $K$ it is taken at $\omega = \frac{\pi}{2} - \frac{\pi}{K}$. The peaks are $1.0912$, $1.0896$ and $1.0895$ for 21, 101 and 401 taps (@fig:fltr-gibbs). Their limit is
$$ \frac12 + \frac1\pi \int_0^\pi \frac{\sin t}{t}\, dt = 1.08949 . $$

More taps move the overshoot closer to the jump and do not make it smaller. By symmetry the same holds in the stopband. So the attenuation near the cutoff stays at 21 dB for every number of taps.
:::

::: figure fig:fltr-gibbs {fig=c6-fltr-gibbs width=1}
The response $A_K$ of the ideal low-pass filter with the cutoff $\frac{\pi}{2}$, cut to (a) 21, (b) 101 and (c) 401 taps. The dot marks the largest value.
:::

Other cutoffs give the same limit. Sections 4.4 to 4.6 give up the sharp edge in three ways, all with symmetric taps, so we look at the symmetry first.

::: check chk:fltr-ideal
1. Compute the taps $h[0], h[1], h[2], h[3]$ of the ideal low-pass filter with the cutoff $\frac{\pi}{3}$.
2. Which signal does the ideal filter with the cutoff $\frac{\pi}{2}$ return for $x[n] = \delta[n]$? How much of the energy does it keep?
3. Why does @thm:fltr-causal-gap not contradict the existence of the ideal low-pass filter? Which filter that is stable but not causal has a gap?
:::
