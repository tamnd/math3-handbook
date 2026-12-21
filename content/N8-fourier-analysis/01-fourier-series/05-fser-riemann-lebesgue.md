---
title: The Riemann-Lebesgue lemma
---

Smoothness gives decay at a definite rate. With no smoothness at all, the coefficients still tend to $0$, but at no definite rate. This is the **Riemann-Lebesgue lemma**. Riemann proved this for his integral in 1854 [@riemann1867], and Lebesgue for his [@lebesgue1906].

::: theorem thm:fser-riemann-lebesgue (Riemann-Lebesgue lemma)
For every $f \in L^1(\mathbb{T})$,
$$ \hat f(n) \to 0 \qquad \text{as } |n| \to \infty . $$
:::

::: proof
First let $f = \mathbf{1}_{[a, b]}$ on $[-\pi, \pi]$, with $-\pi \le a < b \le \pi$. For $n \ne 0$,
$$ \hat f(n) = \frac{1}{2\pi} \int_a^b e^{-i n \theta} \, d\theta = \frac{e^{-i n a} - e^{-i n b}}{2\pi i n} , \qquad |\hat f(n)| \le \frac{1}{\pi |n|} . $$
So $\hat s(n) \to 0$ for each step function $s = \sum_i c_i \mathbf{1}_{[a_i, b_i]}$ on $[-\pi, \pi]$, by linearity.

Now let $f \in L^1(\mathbb{T})$ and $\varepsilon > 0$. Extend $f|_{[-\pi, \pi]}$ by $0$ to a function of $L^1(\mathbb{R})$. By @thm:lsp-dense there is a step function $s$ on $\mathbb{R}$ with $\int_{\mathbb{R}} |f - s| < \varepsilon$. Its restriction to $[-\pi, \pi]$ is a step function there, and $\lVert f - s \rVert_1 < \varepsilon / 2\pi$ in $L^1(\mathbb{T})$. By @eq:fser-coefficient-bound,
$$ |\hat f(n)| \le |\widehat{(f - s)}(n)| + |\hat s(n)| \le \lVert f - s \rVert_1 + |\hat s(n)| < \varepsilon $$
for all large $|n|$.
:::

The proof is the pattern of approximation in this volume: prove a statement for a dense class, and carry it to all of $L^1$ with a bound in the norm. N1 proved the same statement for the integral $\int_a^b f(x) \sin \lambda x \, dx$ of a Riemann integrable $f$, with $\lambda \to \infty$ through the reals (@exr:ftc-riemann-lebesgue). @exr:fser-riemann-lebesgue-translation gives a second proof, from the continuity of translation.

@fig:fser-riemann-lebesgue shows the mechanism. The mean of $f(\theta) \cos n\theta$ is the real part of $\hat f(n)$ for a real $f$. As $n$ grows, $f$ changes little over one period of $\cos n\theta$, and the positive and the negative lobes cancel.

::: figure fig:fser-riemann-lebesgue {fig=n8-fser-riemann-lebesgue width=0.95}
The function $e^{\theta/2} \cos n\theta$ on $(-\pi, \pi)$ for $n = 1$, $5$ and $20$, between the dashed envelopes $\pm e^{\theta/2}$. The means are $-0.2930$, $-0.01451$ and $0.000915$, the values of $(-1)^n \sinh(\pi/2) / (2\pi (\frac14 + n^2))$.
:::

## The Fourier map

By @eq:fser-coefficient-bound and the lemma, the map $f \mapsto \hat f$ is a bounded linear map
$$ L^1(\mathbb{T}) \to c_0(\mathbb{Z}) , \qquad \sup_n |\hat f(n)| \le \lVert f \rVert_1 , $$
into the space of the sequences on $\mathbb{Z}$ that tend to $0$ at both ends, with the sup norm. N7 studied this map in the real form, with the coefficients $a_k$ and $b_k$ (@prop:omap-fourier-not-onto). It proved there that the map goes into $c_0$, by the argument above, that it is one to one, and, by the bounded inverse theorem, that it is not onto. Section 1.7 gives a second proof that it is one to one.

So not every null sequence is a sequence of coefficients. Some are: if $(a_n)$ is even, tends to $0$ and is convex on $n \ge 0$, that is $a_{n-1} + a_{n+1} \ge 2 a_n$ for $n \ge 1$, then $a_n = \hat f(n)$ for some $f \in L^1(\mathbb{T})$ with $f \ge 0$. This theorem is stated here without proof, from [@katznelson2004, Chapter I]. It gives, for instance, coefficients $1/\log(|n| + 2)$, which tend to $0$ more slowly than every power.

## No rate of decay

The lemma gives no rate, and none is possible, even for continuous functions.

::: example ex:fser-slow-decay (Coefficients that decay as slowly as we like)
Let $\varepsilon_n > 0$ with $\varepsilon_n \to 0$. Choose $n_1 < n_2 < \dots$ with $\varepsilon_{n_k} \le 2^{-k}$, and let
$$ f(\theta) = \sum_{k = 1}^{\infty} 2^{-k} e^{i n_k \theta} . $$
The M-test, with the bounds $2^{-k}$, shows that the series converges uniformly, so $f$ is continuous on $\mathbb{T}$. Integrating term by term, as in @prop:fser-poisson-coefficients, gives $\hat f(n_k) = 2^{-k} \ge \varepsilon_{n_k}$ for all $k$. So $|\hat f(n)| \ge \varepsilon_n$ for infinitely many $n$: no sequence tending to $0$ bounds the coefficients of every continuous function.
:::

::: check chk:fser-riemann-lebesgue
1. Find the coefficients of $\mathbf{1}_{[0, \pi/2]}$, and check that they tend to $0$.
2. Is $|\theta|^{-1/2}$ in $L^1(\mathbb{T})$? What does the lemma say about its coefficients?
3. Is there an $f \in L^1(\mathbb{T})$ with $\hat f(n) = 1$ for all $n$?
:::
