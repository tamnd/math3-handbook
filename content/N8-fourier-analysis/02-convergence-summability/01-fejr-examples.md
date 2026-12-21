---
title: Two waves and a warning
---

Recall from Chapter 1 that a function $f$ integrable on the circle has the Fourier coefficients and the partial sums
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-in\theta} \, d\theta , \qquad S_N f(\theta) = \sum_{n=-N}^{N} \hat f(n) e^{in\theta} . $$
The Fourier series of $f$ converges at $\theta$ when $S_N f(\theta)$ has a limit as $N \to \infty$. This chapter asks when the limit exists and when it equals $f(\theta)$. Two waves with jumps show what to expect.

The square wave $w$ is $\operatorname{sign}\theta$ on $(-\pi, \pi)$, so $w = 1$ on $(0, \pi)$ and $w = -1$ on $(-\pi, 0)$. Its value at $0$ and $\pi$ does not change the coefficients. For $n \ne 0$,
$$ \hat w(n) = \frac{1}{2\pi} \Big( \int_0^\pi e^{-in\theta} \, d\theta - \int_{-\pi}^0 e^{-in\theta} \, d\theta \Big) = \frac{1 - (-1)^n}{\pi i n} , $$
which is $\frac{2}{\pi i n}$ for odd $n$ and $0$ for even $n$, and $\hat w(0) = 0$. The terms for $n$ and $-n$ combine into a sine, since $e^{in\theta} - e^{-in\theta} = 2i \sin n\theta$. So
$$ S_N w(\theta) = \frac{4}{\pi} \sum_{\substack{k \le N \\ k \text{ odd}}} \frac{\sin k\theta}{k} . $$ {#eq:fejr-square-sum}
At $\theta = 0$ and $\theta = \pi$ all terms vanish, so $S_N w = 0$ there. The value $0$ is the mean of the limits $1$ and $-1$ of $w$ from the two sides.

The sawtooth $v$ is $v(\theta) = \theta$ on $(-\pi, \pi)$, extended with period $2\pi$. It jumps from $\pi$ to $-\pi$ at $\theta = \pi$. An integration by parts gives $\hat v(0) = 0$ and $\hat v(n) = (-1)^n i / n$ for $n \ne 0$, so
$$ S_N v(\theta) = 2 \sum_{k=1}^{N} (-1)^{k+1} \frac{\sin k\theta}{k} = 2 \Big( \sin\theta - \frac{\sin 2\theta}{2} + \frac{\sin 3\theta}{3} - \cdots \Big) . $$ {#eq:fejr-sawtooth-sum}
At the jump $\theta = \pi$ the sum is $0$ again, the mean of $\pi$ and $-\pi$.

Both waves suggest a rule: the series converges to $f(\theta)$ where $f$ is continuous, and to the mean of the two sides at a jump. Section 2.3 proves this rule for both waves, and for all functions of bounded variation. Near a jump the convergence is not uniform, as @fig:fejr-opening showed. The partial sums overshoot by about $9$ percent of the jump, however large $N$ is. This is the Gibbs phenomenon of Section 2.7.

## Continuity is not enough

One might hope that a continuous function always has a convergent Fourier series. Dirichlet proved convergence in 1829 for functions with finitely many jumps, maxima and minima [@dirichlet1829], and for decades the hope for all continuous functions stayed open. N3 showed that it fails. By @cor:baire-fourier-divergence, the continuous functions whose partial sums at $0$ are unbounded form a residual set of $C(\mathbb{T})$. The proof by Baire's theorem shows that such functions exist, and even that they are typical, but it names none of them. Du Bois-Reymond found the first example in 1876 [@duboisreymond1876]. Section 2.8 builds one by hand, following a simpler construction of Fejér.

So convergence must come from more than continuity. Two ways out are studied here.

1. Ask for more of $f$ near the point: a Hölder condition (Dini's test of Section 2.3), or bounded variation (the Dirichlet-Jordan test).
2. Ask less of the series: replace $S_N f$ by an average of $S_0 f, \dots, S_N f$ (Section 2.5), or by the sum $\sum_n r^{|n|} \hat f(n) e^{in\theta}$ with $r \to 1$ (Section 2.6). These averages converge for every continuous $f$.

Both ways rest on one formula, $S_N f = D_N * f$, and on the properties of the kernel $D_N$. Section 2.2 studies it. Section 2.4 states what makes a kernel good, and Sections 2.5 and 2.6 show that the Fejér kernel and the Poisson kernel are good.

::: check chk:fejr-examples
1. Put $\theta = \frac{\pi}{2}$ in @eq:fejr-square-sum. Which series do you get, and what should its sum be if the rule above holds?
2. Put $\theta = \frac{\pi}{2}$ in @eq:fejr-sawtooth-sum. Which series do you get?
3. Let $f = w + v$. To which value should $S_N f(\pi)$ tend, by the rule?
:::
