---
title: VC classes without the logarithm
---

@thm:vcu-uniform bounds the largest error over a class of sets by the order $\sqrt{(d \log N)/N}$. The logarithm comes from a single union bound over all sets that differ on the sample. But most of these sets are close to each other, so chaining is better.

::: theorem thm:chn-vc (Uniform law for a VC class) {lean="none: it rests on thm:chn-dudley and thm:vcu-covering"}
Let $\mathcal{A}$ be a class of sets with the [[vc-dimension|VC dimension]] $d \ge 1$, $d < \infty$, that follows the rule for suprema of Chapter 9. Then for every law $P$ and every $N \ge 1$
$$ \mathbb{E} \sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \le 48 \sqrt{\frac dN} . $$ {#eq:chn-vc}
:::

Which distance should the chain use? In the sup norm two different sets have the distance $1$, so there are no nets. We first pass to random signs. For a fixed sample the signed sums have sub-Gaussian increments for the distance in $L^2(P_N)$, and @thm:vcu-covering bounds the covering numbers for every law, so also for $P_N$.

::: proof
By @thm:vcu-symmetrization the left side of @eq:chn-vc is at most
$$ \frac{2}{\sqrt N} \, \mathbb{E} \sup_{A \in \mathcal{A}} \lvert Y_A \rvert , \qquad Y_A = \frac{1}{\sqrt N} \sum_{i=1}^N \varepsilon_i \mathbf{1}_A(X_i) , $$
with random signs $\varepsilon_i$ that are independent of the sample. Fix the sample, and take the mean over the signs only. Then
$$ \mathbb{E} e^{\lambda(Y_A - Y_{A'})} = \prod_{i=1}^N \cosh\Big( \frac{\lambda}{\sqrt N} ( \mathbf{1}_A - \mathbf{1}_{A'} )(X_i) \Big) \le \exp\Big( \frac{\lambda^2}{2N} \sum_{i=1}^N \mathbf{1}_{A \mathbin{\triangle} A'}(X_i) \Big) = e^{\lambda^2 d_{P_N}(A, A')^2/2} $$
with the distance @eq:vcu-distance for the law $P_N$. So $(Y_A)$ is a centred process that satisfies @eq:chn-exponential, on a set with a diameter of at most $1$. It has at most $2^N$ different members. By @thm:chn-dudley and @thm:vcu-covering
$$ \mathbb{E} \sup_{A \in \mathcal{A}} Y_A \le 4 \sqrt 2 \int_0^{1/2} \sqrt{7 d \log(2/\varepsilon)} \, d\varepsilon = 4 \sqrt{14 d} \int_0^{1/2} \sqrt{\log(2/\varepsilon)} \, d\varepsilon \le 11.4 \sqrt d , $$
because the last integral is $0.7587$. Fix a set $B \in \mathcal{A}$. Then
$$ \sup_A \lvert Y_A \rvert \le \lvert Y_B \rvert + \sup_A ( Y_A - Y_B ) + \sup_A ( Y_B - Y_A ) . $$
The processes $(Y_A)$ and $(-Y_A)$ have the same law, $\mathbb{E} Y_B = 0$ and $\mathbb{E} \lvert Y_B \rvert \le ( \mathbb{E} Y_B^2 )^{1/2} \le 1$. So the mean of the left side is at most $1 + 22.8 \sqrt d \le 23.8 \sqrt d$, for every sample. The mean over the sample and the factor $2/\sqrt N$ prove @eq:chn-vc.
:::

The hypothesis $d \ge 1$ is needed. A class with one set $A$ has the dimension $0$, but its mean error is not $0$ for $0 < P(A) < 1$. By @exr:vcu-lower no better order than $\sqrt{d/N}$ is possible for $d \ge 2$ and $N \ge d$.

::: example ex:chn-vc-half-lines (Half-lines and half-planes)
For the half-lines $(-\infty, t]$ we have $d = 1$, and the theorem gives the order $1/\sqrt N$. This is the rate of the theorem of Dvoretzky, Kiefer and Wolfowitz, whose sharp form gives the bound $\sqrt{\pi/(2N)} = 1.25/\sqrt N$ (@eq:vcu-dkw-mean). For half-planes $d = 3$ and the bound is $83.1/\sqrt N$. The bound of @ex:vcu-ten-thousand with a logarithm is $12.4/\sqrt N$ for $N = 10{,}000$, so it is better there. The gain of chaining is in the order: the factor of $1/\sqrt N$ no longer grows with $N$.
:::

::: check chk:chn-vc
1. By which factor must $N$ grow so that the bound @eq:chn-vc is halved?
2. Why can we not use Hoeffding's lemma as in @ex:chn-processes, without the signs?
3. Join @eq:chn-vc and @eq:vcu-tail. Which $N$ is large enough that the largest error is at most $\eta$ with a probability of at least $1 - \rho$?
:::
