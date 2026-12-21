---
title: Waves
---

In 1807 Joseph Fourier presented a memoir on the flow of heat to the Paris Academy. Its main claim was that an arbitrary function on an interval is a sum of sines and cosines. His book of 1822 develops the claim [@fourier1822]. This section shows where the claim comes from, and what it says for three simple waves.

## Heat in a ring

Take a thin ring of metal, and let $u(\theta, t)$ be the temperature at the angle $\theta$ at the time $t$. With suitable units, the flow of heat along the ring gives the equation
$$ \frac{\partial u}{\partial t} = \frac{\partial^2 u}{\partial \theta^2} , $$ {#eq:fser-heat}
and $u$ has the period $2\pi$ in $\theta$. For each integer $n$, the function $e^{-n^2 t} e^{i n \theta}$ is a solution, and so is each finite sum
$$ u(\theta, t) = \sum_{|n| \le N} c_n e^{-n^2 t} e^{i n \theta} . $$
At the time $0$ this sum is the [[trigonometric-polynomial|trigonometric polynomial]] $\sum c_n e^{i n \theta}$. So if the temperature at the start is such a sum, we know it at all later times: each wave decays at its own rate $e^{-n^2 t}$. The waves of high frequency die first, and $u$ tends to the constant $c_0$.

Fourier's question is which temperatures at the start are sums of this kind, with infinitely many terms. The same question came up in the eighteenth century for the vibrating string, whose motions are sums of the waves $\sin(n x) \cos(n t)$.

## The coefficients of a trigonometric polynomial

Write $e_n(\theta) = e^{i n \theta}$ for $n \in \mathbb{Z}$. For integers $m$ and $n$,
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i m \theta} e^{-i n \theta} \, d\theta = \begin{cases} 1 & m = n, \\ 0 & m \ne n, \end{cases} $$ {#eq:fser-orthogonality}
since for $m \ne n$ the function $e^{i (m - n) \theta}$ has the antiderivative $e^{i (m - n) \theta} / (i (m - n))$ with the period $2\pi$. So if $P = \sum_{|m| \le N} c_m e_m$, we multiply by $e^{-i n \theta}$ and integrate:
$$ c_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} P(\theta) e^{-i n \theta} \, d\theta . $$
The integral on the right makes sense for every integrable function $f$, not only for a trigonometric polynomial. It defines the coefficients of $f$, and Fourier's claim becomes: $f$ is the sum of the series $\sum c_n e^{i n \theta}$ with these coefficients.

The terms for $n$ and $-n$ combine to a real wave. If $c_{-n} = \overline{c_n}$, then $c_n e^{i n \theta} + c_{-n} e^{-i n \theta} = 2 \operatorname{Re}(c_n e^{i n \theta})$, a combination of $\cos n\theta$ and $\sin n\theta$. Each series below is written in this real form.

## Three waves

The [square wave]{.idx}, the [triangle wave]{.idx} and the [sawtooth]{.idx} are the functions with the period $2\pi$ that equal $\operatorname{sign} \theta$, $|\theta|$ and $\theta$ on $(-\pi, \pi)$. Section 1.3 computes their coefficients, and the series come out as
$$ \operatorname{sign} \theta \sim \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\sin k \theta}{k} , \qquad |\theta| \sim \frac{\pi}{2} - \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\cos k \theta}{k^2} , \qquad \theta \sim 2 \sum_{n = 1}^{\infty} \frac{(-1)^{n+1} \sin n \theta}{n} . $$ {#eq:fser-three-waves}
The sign $\sim$ means only that the right side is the series of the function. Whether the series converges, and to what, is the question of the whole volume. The sums over $k$ run over the odd positive integers.

@fig:fser-opening shows the partial sums of the first and the third series, and @fig:fser-triangle in Section 1.7 those of the second. Three features are visible already. The sums of the square wave pass through $0$ at the jump, the mean of the two sides. The sawtooth with the period $2\pi$ jumps from $\pi$ to $-\pi$ at $\theta = \pi$, and there every sine is $0$. The triangle wave has no jump, its coefficients decay like $1/k^2$ instead of $1/k$, and its sums come close to it everywhere.

At $\theta = 0$ the series of the triangle wave reads $0 = \frac{\pi}{2} - \frac{4}{\pi} \sum_{k \text{ odd}} 1/k^2$, if it converges to the function there. This would give $\sum_{k \text{ odd}} 1/k^2 = \pi^2/8$. Section 1.7 proves that it does converge, and so proves the formula.

## The plan of the chapter

Section 1.2 makes functions with the period $2\pi$ into functions on the circle, with a measure of total mass $1$. Section 1.3 defines the Fourier coefficients and the series, and gives the rules for translation and modulation. Section 1.4 relates smoothness to decay, and Section 1.5 proves the Riemann-Lebesgue lemma: the coefficients of every integrable function tend to $0$. Section 1.6 brings in convolution, which the coefficients turn into a product. Section 1.7 proves that the coefficients determine the function, and that summable coefficients give a uniformly convergent series.

::: check chk:fser-examples
1. Find the coefficients $c_n$ of $P(\theta) = 3 + 2 \cos \theta - \sin 2\theta$.
2. What is the sum of the series of the sawtooth at $\theta = \pi$? Why is it not $\pi$?
3. Show that the mean $\frac{1}{2\pi} \int_{-\pi}^{\pi} u(\theta, t) \, d\theta$ of a finite sum solving @eq:fser-heat does not change with $t$.
:::
