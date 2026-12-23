---
title: Relative entropy
---

Let $\mu$ be a probability measure on a measurable space and let $Y \ge 0$ be a function with $\int Y \, d\mu = 1$. Then $Y$ is the density of another probability measure $\nu$. So $\operatorname{Ent}(Y)$ compares two laws.

::: definition def:lsi-relative-entropy (Relative entropy as an entropy)
Let $\nu$ and $\mu$ be probability measures on one measurable space. If $\nu$ has the [[radon-nikodym-derivative|density]] $h = d\nu / d\mu$, then
$$ D(\nu \Vert \mu) = \operatorname{Ent}_\mu(h) = \int h \log h \, d\mu = \int \log h \, d\nu , $$ {#eq:lsi-relative}
where $\operatorname{Ent}_\mu$ is the entropy for the probability $\mu$. If $\nu$ has no density, $D(\nu \Vert \mu) = \infty$.
:::

This is the [[relative-entropy|relative entropy]] of P3, which writes $H(\nu \mid \mu)$ (@def:ldev-relative-entropy). It is not negative, and it is $0$ only for $\nu = \mu$. It is not symmetric. If $\nu$ and $\mu$ are products, then the logarithm of the density is a sum, so $D(\nu_1 \otimes \nu_2 \Vert \mu_1 \otimes \mu_2) = D(\nu_1 \Vert \mu_1) + D(\nu_2 \Vert \mu_2)$.

The dual formula for the entropy now links relative entropy with exponential means.

::: theorem thm:lsi-variational (Variational formula) {lean="none: planned with InformationTheory.klDiv"}
Let $\mu$ be a probability measure and let $f$ be bounded and measurable. Then
$$ \log \int e^f \, d\mu = \sup_\nu \Big( \int f \, d\nu - D(\nu \Vert \mu) \Big) , $$ {#eq:lsi-variational}
where $\nu$ runs through all probability measures. The supremum is attained for the law $\nu$ with the density $e^f / \int e^f \, d\mu$.
:::

@exr:lsi-variational proves this from @thm:lsi-entropy-dual. @fig:lsi-dual shows the expression under the supremum for the laws on two points.

::: figure fig:lsi-dual {fig=p8-lsi-dual width=0.75 panels=1}
Laws $\nu$ on two points, with $\mu = (\frac12, \frac12)$ and $f = (2, 0)$. The horizontal axis is the mass $p$ of the first point. Dashed: $\int f \, d\nu = 2p$. Solid: $2p - D(\nu \Vert \mu)$. The dot is the maximum $\log \frac{e^2 + 1}{2} = 1.434$, at $p = \frac{e^2}{e^2 + 1} = 0.881$ (thin line).
:::

The [[total-variation-distance|total variation distance]] of two laws on any measurable space is
$$ d_{TV}(\nu, \mu) = \sup_A \lvert \nu(A) - \mu(A) \rvert , $$ {#eq:lsi-tv}
where $A$ runs through the measurable sets. Relative entropy controls it.

::: theorem thm:lsi-pinsker (Pinsker's inequality) {lean="none: not found in Mathlib"}
For probability measures $\nu$ and $\mu$ on one measurable space,
$$ d_{TV}(\nu, \mu)^2 \le \tfrac12 D(\nu \Vert \mu) . $$ {#eq:lsi-pinsker}
:::

**Pinsker's inequality** follows from the variational formula, if we put a multiple of the indicator of a set in the place of $f$.

::: proof
Let $A$ be a measurable set, $p = \mu(A)$ and $s = \nu(A) - p$. If $s < 0$, take the complement of $A$. So let $s \ge 0$. For $\lambda \ge 0$ use @eq:lsi-variational with $f = \lambda \mathbf{1}_A$. By @lem:lln-hoeffding-lemma for the variable $\mathbf{1}_A - p$, whose values lie in an interval of length $1$,
$$ \lambda \nu(A) - D(\nu \Vert \mu) \le \log \int e^{\lambda \mathbf{1}_A} \, d\mu \le \lambda p + \frac{\lambda^2}{8} . $$
So $D(\nu \Vert \mu) \ge \lambda s - \lambda^2/8$. For $\lambda = 4s$ the right side is $2s^2$. Take the supremum over $A$.
:::

::: example ex:lsi-coins (Two coins)
A fair coin and a coin that shows heads with probability $0.6$ are given. The relative entropy of the second law with respect to the first one is $D = \log 2 + 0.6 \log 0.6 + 0.4 \log 0.4 = 0.0201$. For one toss the bound $\sqrt{D/2}$ of Pinsker's inequality is $0.1003$, and the true distance is $0.1$. For $10$ tosses the relative entropy is $10D$. The bound is $0.317$, and the true distance is $0.256$. So for each test that sees $10$ tosses, the probabilities of the answer "biased" for the two coins differ by at most this distance.
:::

::: check chk:lsi-relative
1. Find two laws $\nu$ and $\mu$ on $\{0, 1\}$ with $D(\nu \Vert \mu) < \infty$ and $D(\mu \Vert \nu) = \infty$.
2. What does @eq:lsi-variational say for a constant function $f$?
:::
