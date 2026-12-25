---
title: Stability of one atom
---

A classical electron in the field $-Z/|x|$ can fall into the nucleus, with no lower bound on its energy. The quantum energy has one. By @prop:schr-ground-state and the scaling at the end of @sec:schr-hydrogen,
$$ -\Delta - \frac{Z}{|x|} \ge -\frac{Z^2}{4} \qquad \text{for } Z > 0 , $$ {#eq:schr-stability}
with equality in the ground state $e^{-Z|x|/2}$. Squeezed into a ball of radius $R$, $f$ has kinetic energy of size $1/R^2$, which beats the potential energy $Z/R$ for small $R$: this is the stability of one atom.

Kato's method gives a bound for every $V = V_1 + V_2$ with $V_1 \in L^2(\mathbb{R}^3)$ and $V_2 \in L^\infty(\mathbb{R}^3)$ real, but not a sharp one. Let $N = \lVert V_1 \rVert_2$ and $0 < \alpha < 1$. With $a = \alpha/N$ in @eq:krel-kato-bound, $V$ is $(-\Delta)$-bounded with the relative bound $\alpha$ and the constant $b = N^4/(64\pi^2 \alpha^3) + \lVert V_2 \rVert_\infty$. Part 3 of @thm:krel-kato-rellich, with $-\Delta \ge 0$, gives
$$ -\Delta + V \ge -\frac{1}{1 - \alpha} \Big( \frac{N^4}{64 \pi^2 \alpha^3} + \lVert V_2 \rVert_\infty \Big) . $$ {#eq:schr-explicit-bound}

::: example ex:schr-growing-charge (The ground state as $Z$ grows)
For $V = -Z/|x|$ split at the radius $R$, $N^2 = 4\pi Z^2 R$ and $\lVert V_2 \rVert_\infty = Z/R$, so $N^4/(64\pi^2) = Z^4 R^2/4$. With $R = 1$ and $\alpha = \frac12$, @eq:schr-explicit-bound gives $-4Z^4 - 2Z$, which for $Z = 1$ is the bound $-6$ of @ex:krel-hydrogen. The true bottom $-Z^2/4$ of the spectrum is $-0.25, -1, -2.25, -25$ for $Z = 1, 2, 3, 10$, while $-4Z^4 - 2Z$ is $-6, -68, -330, -40020$. The bound has the wrong order in $Z$, because the split at a fixed radius ignores the scale $1/Z$ of the ground state. With $R = 1/Z$ and $\alpha = \frac12$ the bound is $-2(2Z^2 + Z^2) = -6Z^2$, of the right order. No split can beat the order $Z^2$ of the true bottom.
:::

The bound @eq:schr-explicit-bound controls the lowest eigenvalue. The inequality of Lieb and Thirring [@liebthirring1975] controls all of them at once. There is a constant $L$ such that for every real $V$ with $V \in L^2 + L^\infty$ and negative part $V_- = \max(-V, 0) \in L^{5/2}(\mathbb{R}^3)$, the negative eigenvalues $E_1 \le E_2 \le \cdots$ of $-\Delta + V$, repeated according to multiplicity, satisfy
$$ \sum_j |E_j| \le L \int_{\mathbb{R}^3} V_-(x)^{5/2} \, dx . $$ {#eq:schr-lieb-thirring}
For hydrogen both sides are infinite: $\sum_n n^2 \cdot \frac{1}{4n^2} = \infty$, and $|x|^{-5/2}$ is not integrable at infinity. The exponent $\frac52$ is forced by the scaling of @prop:ston-dilation. Dyson and Lenard proved the stability of matter first. With a dual form of the inequality, a kinetic energy bound for fermions, Lieb and Thirring gave a short proof. It shows that the energy of $N$ electrons and $K$ nuclei of bounded charge is at least $-C(N + K)$. The planned volume C39 Quantum Many-Body Systems takes this up; [@liebseiringer2010, Chapter 4] proves the inequality.

::: check chk:schr-stability
1. Use @eq:schr-stability to find a lower bound for $-\Delta - 1/|x| - 1/|x - y|$ for a fixed $y \in \mathbb{R}^3$.
2. For which $\beta > 0$ is $\int_{|x| > 1} |x|^{-5\beta/2} \, dx$ finite, so that the potential $-|x|^{-\beta}$ cut off near $0$ satisfies the condition of @eq:schr-lieb-thirring at infinity?
:::
