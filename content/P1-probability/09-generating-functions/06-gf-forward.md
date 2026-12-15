---
title: Looking forward
---

The mgf also bounds the tails of a law. Let $t > 0$. The event $\{X \ge a\}$ is the event $\{e^{tX} \ge e^{ta}\}$, and @thm:markov-inequality applied to the positive variable $e^{tX}$ gives
$$ \mathbb{P}(X \ge a) \le e^{-ta} M_X(t) , \qquad t > 0 . $$
The bound holds for each $t > 0$, so we can choose the $t$ that makes it smallest. This is the Chernoff bound, and Chapter 10 studies it.

::: example ex:gf-chernoff (Example: a tail of a binomial law)
Let $X \sim \operatorname{Bin}(100, \frac12)$, the number of heads in 100 tosses of a fair coin, and take $a = 75$. Here $M_X(t) = \big( \frac{1 + e^t}{2} \big)^{100}$. The derivative of $\log\big( e^{-75 t} M_X(t) \big)$ is zero where $e^t = 3$, and this $t$ gives the bound $2^{100} / 3^{75} \approx 2.08 \times 10^{-6}$. For comparison, @thm:chebyshev-inequality gives $\mathbb{P}(|X - 50| \ge 25) \le 25 / 25^2 = 0.04$, and the exact value of $\mathbb{P}(X \ge 75)$ is about $2.82 \times 10^{-7}$.
:::

The Chebyshev bound uses only the variance, and it falls like $1/a^2$. The Chernoff bound uses all moments through the mgf, and for the binomial law it falls exponentially in $a$.

The mgf has one defect: it can be infinite, as for the Cauchy law. P3 Chapter 6 replaces the real number $t$ by the imaginary number $it$ and studies $\mathbb{E}[e^{itX}]$, the characteristic function. Since $|e^{itx}| = 1$, it is finite for every law, it fixes the law, and it turns sums of independent variables into products. Chapter 11 uses mgfs to prove the central limit theorem for laws with an mgf near 0, and P3 uses characteristic functions to prove it for all laws with a finite variance.

::: check chk:gf-forward
1. Let $X \sim \operatorname{Poisson}(1)$. Use the bound with $t = \log 4$ to show that $\mathbb{P}(X \ge 4) \le e^3 / 256 \approx 0.078$.
2. Why can the Chernoff bound not be used for the Cauchy law?
:::
