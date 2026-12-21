---
title: Divergence
---

N3 proved by Baire's theorem that some continuous function has a Fourier series that diverges at $0$ (@cor:baire-fourier-divergence), and it promised that this volume would build one by hand. This section keeps the promise with Fejér's construction of 1910 [@fejer1910]. The first example, by du Bois-Reymond in 1876, was more complicated [@duboisreymond1876].

The plan is to add blocks that are small in the sup norm, but whose partial sums at $0$ are large. Each block is built from the sum
$$ Q_n(\theta) = \sum_{k=1}^{n} \frac{\sin k\theta}{k} , $$
the partial sum of the sawtooth of A2 Section 8.7. By @exr:fejr-gibbs-sawtooth its largest value tends to $\operatorname{Si}(\pi)$. A cruder bound is enough here.

::: lemma lem:fejr-sine-sums (The sine sums are bounded)
For every $n \ge 1$ and every real $\theta$, $|Q_n(\theta)| \le 1 + \pi$.
:::

::: proof
$Q_n$ is odd, has the period $2\pi$, and vanishes at $0$ and $\pi$, so let $0 < \theta < \pi$. Let $m$ be the least integer with $m \ge \frac{1}{\theta}$; then $m \ge 1$, and every $k < m$ has $k < \frac1\theta$.

The head. For $k < m$, $|\sin k\theta| \le k\theta$, so each term is at most $\theta$ in absolute value. There are $m - 1 < \frac{1}{\theta}$ such terms, so their sum is at most $1$.

The tail. For $k \ge m$ let $T_k = \sum_{j=m}^{k} \sin j\theta$. The product formula gives $2 \sin \frac{\theta}{2} \sin j\theta = \cos (j - \frac12)\theta - \cos (j + \frac12)\theta$, so the sum telescopes, and with $\sin \frac{\theta}{2} \ge \frac{\theta}{\pi}$,
$$ |T_k| = \Big| \frac{\cos (m - \frac12)\theta - \cos (k + \frac12)\theta}{2 \sin \frac{\theta}{2}} \Big| \le \frac{1}{\sin \frac{\theta}{2}} \le \frac{\pi}{\theta} . $$
Summation by parts, with $\sin k\theta = T_k - T_{k-1}$ and $T_{m-1} = 0$, gives for $n \ge m$
$$ \sum_{k=m}^{n} \frac{\sin k\theta}{k} = \sum_{k=m}^{n-1} T_k \Big( \frac1k - \frac{1}{k + 1} \Big) + \frac{T_n}{n} . $$
The weights $\frac1k - \frac{1}{k+1}$ are positive and sum with $\frac1n$ to $\frac1m$. So the tail is at most $\frac{\pi}{\theta m} \le \pi$.
:::

## The blocks

For integers $m > n \ge 1$ let
$$ B_{m,n}(\theta) = 2 \sin (m\theta) \, Q_n(\theta) = \sum_{k=1}^{n} \frac{\cos (m - k)\theta - \cos (m + k)\theta}{k} , $$ {#eq:fejr-block}
where the second form comes from $2 \sin m\theta \sin k\theta = \cos (m - k)\theta - \cos (m + k)\theta$. Three facts follow.

1. $|B_{m,n}| \le 2(1 + \pi)$ everywhere, by @lem:fejr-sine-sums, and $B_{m,n}(0) = 0$.
2. The frequencies of $B_{m,n}$ lie in $m - n \le |j| \le m + n$. So $S_N B_{m,n} = 0$ for $N < m - n$, and $S_N B_{m,n} = B_{m,n}$ for $N \ge m + n$.
3. $S_m B_{m,n}$ keeps the terms $\cos (m - k)\theta$, of frequency less than $m$, and drops the terms $\cos (m + k)\theta$. So
$$ S_m B_{m,n}(0) = \sum_{k=1}^{n} \frac1k \ge \log (n + 1) , $$
by the comparison of the sum with $\int_1^{n+1} \frac{dx}{x}$.

A block is bounded by $2(1 + \pi)$ and vanishes at $0$, yet one of its partial sums at $0$ is about $\log n$. The construction places blocks with fast growing $n$ at disjoint frequencies.

::: theorem thm:fejr-divergent (Fejér's continuous function with a divergent series)
Let $n_q = 2^{q^3}$ and $m_q = 2 n_q$ for $q \ge 1$, and
$$ f(\theta) = \sum_{q=1}^{\infty} \frac{1}{q^2} B_{m_q, n_q}(\theta) . $$
Then $f$ is continuous on the circle, $f(0) = 0$, and $S_{m_q} f(0) \ge q \log 2$ for every $q$. So the Fourier series of $f$ diverges at $0$.
:::

::: proof
By fact 1 the $q$th term is at most $\frac{2(1 + \pi)}{q^2}$ in absolute value, and $\sum \frac{1}{q^2} < \infty$. By the Weierstrass test the series converges uniformly, so $f$ is continuous, and $f(0) = 0$ since every block vanishes at $0$.

The uniform convergence allows the coefficients to be taken term by term: $\hat f(j) = \sum_q \frac{1}{q^2} \hat B_q(j)$, where $B_q = B_{m_q, n_q}$. By fact 2 the frequencies of $B_q$ lie in $n_q \le |j| \le 3 n_q$. These bands are disjoint, since $3 n_q < n_{q+1}$ means $3 < 2^{3q^2 + 3q + 1}$, which holds for $q \ge 1$. So at most one block contributes to each $\hat f(j)$, and $S_N f = \sum_q \frac{1}{q^2} S_N B_q$, a sum with finitely many nonzero terms.

Fix $q$ and take $N = m_q = 2 n_q$. For $p < q$ the band of $B_p$ ends at $3 n_p < n_q \le N$, so $S_N B_p = B_p$, which vanishes at $0$. For $p > q$ the band of $B_p$ starts at $n_p > 3 n_q > N$, so $S_N B_p = 0$. Only $p = q$ remains, and by fact 3
$$ S_{m_q} f(0) = \frac{1}{q^2} \sum_{k=1}^{n_q} \frac1k \ge \frac{\log (n_q + 1)}{q^2} \ge \frac{q^3 \log 2}{q^2} = q \log 2 . $$
:::

@fig:fejr-divergence shows the partial sums of $f$ at $0$. Each block raises them from $0$ to the peak $\frac{1}{q^2} \sum_{k \le n_q} \frac1k$ and lowers them back to $0$, between $N = n_q$ and $N = 3 n_q$. The peaks are $1.5$, $1.53$, $2.14$ and $2.81$ for $q = 1, 2, 3, 4$. They grow without bound, but slowly; the fourth needs $N = 2^{65}$. By Fejér's theorem the Fejér means of the same $f$ converge to $f$ uniformly, and so $\sigma_N f(0) \to 0$.

::: figure fig:fejr-divergence {fig=n8-fejr-divergence width=0.95}
(a) The partial sums $S_N f(0)$ of Fejér's function against $\log_2 N$, for $N$ up to $2^{66}$. Each block gives a spike over $[q^3, q^3 + \log_2 3]$. (b) The peaks $S_{m_q} f(0)$ for $q = 1, \dots, 8$, which are $1.5$, $1.53$, $2.14$ and $2.81$ for $q \le 4$, against the lower bound $q \log 2$.
:::

## The partial sums as operators

N7 Chapter 5 put these facts in the language of operators. On $C(\mathbb{T})$ with the sup norm, the map $S_N$ has the norm $L_N$, by @prop:baire-lebesgue-constants and a translation. On $L^1(\mathbb{T})$ it has the same norm. Indeed $\lVert D_N * f \rVert_1 \le L_N \lVert f \rVert_1$, as in the proof of @thm:fejr-good-kernel. For the other direction, apply $S_N$ to $F_M$, which has the norm $1$. Then $S_N F_M = F_M * D_N = \sigma_M D_N$, which tends to $D_N$ uniformly as $M \to \infty$ by Fejér's theorem. So $\lVert S_N \rVert \ge \lVert D_N \rVert_1 = L_N$.

Since $L_N \to \infty$, the Banach-Steinhaus theorem (@thm:omap-banach-steinhaus) gives a continuous $f$ with $\sup_N \lVert S_N f \rVert_\infty = \infty$, and an $f \in L^1(\mathbb{T})$ with $\sup_N \lVert S_N f \rVert_1 = \infty$. For the latter the partial sums do not converge in $L^1$. In $L^2$ they always converge: $S_N f$ is the orthogonal projection of $f$ on the span of $e^{in\theta}$ with $|n| \le N$, and the system is complete (@thm:hilb-trig-complete). For $1 < p < \infty$ they converge in $L^p$ too, a consequence of M. Riesz's theorem, which Chapter 6 states.

## Almost everywhere

Pointwise behaviour is harder. Two results bound what can be proved, and they are stated here without proof.

::: remark rem:fejr-kolmogorov (Kolmogorov's example, stated)
There is an $f \in L^1(\mathbb{T})$ whose Fourier series diverges at almost every point. Andrey Kolmogorov found it in 1923, while still a student [@kolmogorov1923], and in 1926 he improved it to a series that diverges at every point. Katznelson's book gives a proof [@katznelson2004].
:::

::: remark rem:fejr-carleson (Carleson's theorem, stated)
If $f \in L^2(\mathbb{T})$, then $S_N f \to f$ almost everywhere. This was Luzin's problem, and Lennart Carleson solved it in 1966 [@carleson1966]. In particular the Fourier series of every continuous function converges almost everywhere. So the set where the series of the function of @thm:fejr-divergent diverges has measure $0$.
:::

So for continuous functions the series converges almost everywhere but possibly not everywhere, and the Fejér means converge everywhere. This is the reason the later chapters prefer means to partial sums.

::: check chk:fejr-divergence
1. Write out $B_{3,1}$ and $B_{4,2}$ as sums of cosines, and compute $S_3 B_{3,1}(0)$ and $S_4 B_{4,2}(0)$.
2. Why must the bands of the blocks be disjoint in the proof of @thm:fejr-divergent?
3. Kolmogorov's function is integrable. Why does Carleson's theorem not apply to it?
:::
