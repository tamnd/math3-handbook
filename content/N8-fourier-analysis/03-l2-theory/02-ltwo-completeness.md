---
title: A second proof of completeness
---

Let $\mathcal{T}_N$ be the space of the trigonometric polynomials of degree at most $N$, spanned by the orthonormal vectors $e_{-N}, \dots, e_N$. For $f \in L^2(\mathbb{T})$, the partial sum $S_N f = \sum_{|n| \le N} \langle e_n, f \rangle e_n$ is the orthogonal projection of $f$ on $\mathcal{T}_N$. So $f - S_N f$ is orthogonal to $\mathcal{T}_N$, and for every $P \in \mathcal{T}_N$, Pythagoras gives
$$ \lVert f - P \rVert_2^2 = \lVert f - S_N f \rVert_2^2 + \lVert S_N f - P \rVert_2^2 , \qquad \lVert f \rVert_2^2 = \sum_{|n| \le N} |\hat f(n)|^2 + \lVert f - S_N f \rVert_2^2 . $$ {#eq:ltwo-projection}
The first identity says that $S_N f$ is the best approximation of $f$ in $\mathcal{T}_N$. The second gives Bessel's inequality $\sum_n |\hat f(n)|^2 \le \lVert f \rVert_2^2$ (@prop:hilb-bessel, and @prop:cip-bessel in A2). Equality holds exactly when $\lVert f - S_N f \rVert_2 \to 0$.

N7 obtained this limit from the density of the trigonometric polynomials, which came from the Stone-Weierstrass theorem. Chapter 2 gives a trigonometric polynomial close to $f$ directly: the Fejér mean $\sigma_N f$ of @def:fejr-cesaro-mean lies in $\mathcal{T}_N$, by @eq:fejr-fejer-mean.

::: theorem thm:ltwo-parseval-fejer (Parseval's identity from the Fejér means)
Let $f \in L^2(\mathbb{T})$.

1. $\lVert f - S_N f \rVert_2 \le \lVert f - \sigma_N f \rVert_2$, and both tend to $0$.
2. $\lVert f \rVert_2^2 = \sum_{n \in \mathbb{Z}} |\hat f(n)|^2$.
3. If $\hat f(n) = 0$ for every $n$, then $f = 0$ almost everywhere. So the system $(e_n)_{n \in \mathbb{Z}}$ is complete in $L^2(\mathbb{T})$.
:::

::: proof
Part 1: the inequality is the first identity of @eq:ltwo-projection with $P = \sigma_N f$. Part 2 of Fejér's theorem (@thm:fejr-fejer), with $p = 2$, gives $\lVert f - \sigma_N f \rVert_2 \to 0$. Part 2 follows from part 1 and the second identity of @eq:ltwo-projection. Part 3 follows from part 2.
:::

::: lean thm:ltwo-parseval-fejer
:::

The proof needs only that the Fejér kernels are good kernels (@def:fejr-good-kernel), which @prop:fejr-fejer-formula shows. A2 Section 8.7 drew the sums of $|c_k|^2$ for the sawtooth, which stay below $\frac{\pi^2}{12}$ (@fig:cip-bessel-bars), and left to analysis the proof that they reach it. Part 2 is that proof.

@fig:ltwo-fejer compares the two errors for the square wave $f$. The square of the error of $S_N f$ is the energy of the coefficients with $|n| > N$. The coefficients of $f - \sigma_N f$ are $\frac{|n|}{N + 1} \hat f(n)$ for $|n| \le N$ and $\hat f(n)$ for $|n| > N$, so its error is larger.

::: figure fig:ltwo-fejer {fig=n8-ltwo-fejer width=0.95}
(a) The errors $\lVert f - S_N f \rVert_2$ (dots) and $\lVert f - \sigma_N f \rVert_2$ (circles) for the square wave $f$ and $N = 1, \dots, 40$. At $N = 1$ they are $0.4352$ and $0.6262$. (b) The same errors times $\sqrt N$, up to $N = 400$, which tend to $\frac{2}{\pi} \approx 0.6366$ and $\frac{2\sqrt2}{\pi} \approx 0.9003$.
:::

So for the square wave both errors decay like $N^{-1/2}$, and the Fejér mean loses a factor close to $\sqrt2$. In return it converges uniformly for continuous $f$, which $S_N f$ does not (@thm:fejr-divergent).

The inner product has a series too. Parseval's identity for $f$ is the case $g = f$.

::: proposition prop:ltwo-polarized (Parseval's identity for inner products)
Let $f, g \in L^2(\mathbb{T})$. Then $\sum_n |\hat f(n)| \, |\hat g(n)| \le \lVert f \rVert_2 \lVert g \rVert_2$, and
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f(\theta)} \, g(\theta) \, d\theta = \sum_{n \in \mathbb{Z}} \overline{\hat f(n)} \, \hat g(n) . $$ {#eq:ltwo-polarized}
:::

::: proof
The bound is the Cauchy-Schwarz inequality for sequences, with Bessel's inequality. By orthonormality, $\langle S_N f, S_N g \rangle = \sum_{|n| \le N} \overline{\hat f(n)} \hat g(n)$. By part 1 of @thm:ltwo-parseval-fejer, $S_N f \to f$ and $S_N g \to g$ in $L^2(\mathbb{T})$. The inner product is continuous, by the Cauchy-Schwarz inequality, so the left side tends to $\langle f, g \rangle$.
:::

::: lean prop:ltwo-polarized
:::

@exr:ltwo-polarized derives @eq:ltwo-polarized from @eq:ltwo-parseval by polarization instead, as part 4 of @thm:hilb-parseval does.

::: check chk:ltwo-completeness
1. Why is $\lVert f - S_N f \rVert_2$ a decreasing function of $N$?
2. Use @eq:ltwo-polarized to compute $\frac{1}{2\pi} \int_{-\pi}^{\pi} |\theta| \operatorname{sign} \theta \, d\theta$ from the coefficients. Why is the answer clear without them?
3. Which property of the Fejér kernel does the proof of @thm:ltwo-parseval-fejer use that the Dirichlet kernel lacks?
:::
