---
title: Random signs
---

We need a sequence of independent signs on a concrete measure space. Let $d_j(t) \in \{0, 1\}$ be the binary digits of $t \in [0, 1)$, so $t = \sum_{j \ge 1} d_j(t) 2^{-j}$ with infinitely many digits $0$.

::: definition def:hlp-rademacher (Rademacher functions) {lean="none: Mathlib has independent signs in probability but not these functions"}
The **Rademacher functions** are $r_j(t) = (-1)^{d_j(t)}$ for $0 \le t < 1$ and $j \ge 1$.
:::

So $r_j$ is $1$ on the first half of each dyadic interval of length $2^{1-j}$ and $-1$ on the second half. @fig:hlp-rademacher shows the first four. By @thm:fub-binary-digits they are independent, and each of them has the values $1$ and $-1$ with the measure $\frac12$. Hence for $j_1 < \dots < j_m$, $m \ge 1$, the integral of $r_{j_1} \cdots r_{j_m}$ is the product of the integrals, which is $0$. In particular the $r_j$ are orthonormal in $L^2(0, 1)$.

::: figure fig:hlp-rademacher {fig=n13-hlp-rademacher width=0.95}
The Rademacher functions $r_1, r_2, r_3, r_4$ on $[0, 1)$. The function $r_{j+1}$ changes its sign in the middle of each interval on which $r_j$ is constant.
:::

::: example ex:hlp-fourth-moment (The fourth moment)
For real $a_1, \dots, a_N$ let $F = \sum_j a_j r_j$ and $\sigma^2 = \sum_j a_j^2$. By @exr:hlp-fourth-moment
$$ \int_0^1 F^4 \, dt = 3 \sigma^4 - 2 \sum_{j=1}^N a_j^4 . $$ {#eq:hlp-fourth-moment}
For one term this is $a_1^4$. For $N$ equal terms with $\sigma = 1$ it is $3 - \frac2N$, which tends to the fourth moment $3$ of the normal distribution. For $N = 12$ it is $2.8333$. For $a_j = \frac cj$ with $j \le 12$ and $\sigma = 1$ it is $2.1163$. For the integers $a_j = 1, 2, \dots, 12$ the formula gives $1146\,080$, and the program of this chapter finds the same number as a mean over all $2^{12}$ signs.
:::

By @eq:hlp-fourth-moment, $\sigma \le \lVert F \rVert_4 \le 3^{1/4} \sigma$, whatever $N$ is. The next theorem says this for every exponent.

::: theorem thm:hlp-khinchin (Khinchin's inequality) {lean="none: new; Mathlib has sub-Gaussian variables but not this inequality"}
Let $0 < p < \infty$. There are constants $A_p, B_p > 0$ such that for all $N$ and all complex $a_1, \dots, a_N$
$$ A_p \Big( \sum_{j=1}^N |a_j|^2 \Big)^{1/2} \le \Big( \int_0^1 \Big| \sum_{j=1}^N a_j r_j(t) \Big|^p dt \Big)^{1/p} \le B_p \Big( \sum_{j=1}^N |a_j|^2 \Big)^{1/2} . $$ {#eq:hlp-khinchin}
We can take $B_p = 1$ for $p \le 2$ and $B_p = \big( p \, 2^{p/2} \, \Gamma(\tfrac p2) \big)^{1/p}$ for $p > 2$, and $A_p = 1$ for $p \ge 2$ and $A_p = B_{4-p}^{-(4-p)/p}$ for $p < 2$.
:::

This is **Khinchin's inequality**. The upper bound follows from the exponential of $F$: the integral of $e^{\lambda F}$ is a product because of the independence, and it shows that $|F|$ is large only on a small set. The lower bound follows from the upper bound for a larger exponent, because $\lVert F \rVert_2$ is known.

::: proof
We may assume $\sigma^2 = \sum |a_j|^2 = 1$. Let $F = \sum a_j r_j$. For $p = 2$ orthonormality gives $\lVert F \rVert_2 = 1$. As $\lVert F \rVert_p$ increases with $p$ on a space of measure $1$, we get $\lVert F \rVert_p \le 1$ for $p \le 2$ and $\lVert F \rVert_p \ge 1$ for $p \ge 2$.

*Upper bound for real $a_j$ and $p > 2$.* Let $\lambda > 0$. The functions $e^{\lambda a_j r_j}$ are independent, and $\cosh s \le e^{s^2/2}$, as a comparison of the power series shows. So
$$ \int_0^1 e^{\lambda F} \, dt = \prod_{j=1}^N \cosh(\lambda a_j) \le e^{\lambda^2 / 2} . $$
By Markov's inequality $|\{F > \alpha\}| \le e^{-\lambda \alpha + \lambda^2/2}$, and for $\lambda = \alpha$ this is $e^{-\alpha^2/2}$. The same holds for $-F$. Hence
$$ |\{t : |F(t)| > \alpha\}| \le 2 e^{-\alpha^2/2} \qquad (\alpha > 0) . $$ {#eq:hlp-gauss-tail}
By @eq:hmx-power, with the substitution $u = \frac{\alpha^2}{2}$,
$$ \int_0^1 |F|^p \, dt \le 2p \int_0^\infty \alpha^{p-1} e^{-\alpha^2/2} \, d\alpha = p \, 2^{p/2} \, \Gamma(\tfrac p2) = B_p^p . $$

*Complex $a_j$.* Let $F = F_1 + i F_2$ with the sums for the real and the imaginary parts, and let $p > 2$. By Minkowski's inequality in $L^{p/2}$, $\lVert F \rVert_p^2 = \lVert F_1^2 + F_2^2 \rVert_{p/2} \le \lVert F_1 \rVert_p^2 + \lVert F_2 \rVert_p^2 \le B_p^2 \sum |a_j|^2$.

*Lower bound for $p < 2$.* Then $4 - p > 2$, and by the Cauchy-Schwarz inequality and the upper bound
$$ 1 = \int_0^1 |F|^{p/2} \, |F|^{(4 - p)/2} \, dt \le \lVert F \rVert_p^{p/2} \, \lVert F \rVert_{4-p}^{(4-p)/2} \le \lVert F \rVert_p^{p/2} \, B_{4-p}^{(4-p)/2} . $$
So $\lVert F \rVert_p \ge B_{4-p}^{-(4-p)/p}$.
:::

If $\sum |a_j|^2 < \infty$, then @eq:hlp-khinchin shows that the partial sums of $\sum a_j r_j$ are a Cauchy sequence in every $L^p(0, 1)$ with $1 \le p < \infty$. So the inequality holds for the sum of the series too. The bound @eq:hlp-gauss-tail does not see $N$ or the single $a_j$, only $\sigma$. @fig:hlp-khinchin compares it with two exact distributions.

::: figure fig:hlp-khinchin {fig=n13-hlp-khinchin width=0.95}
The measure of the set where $|\sum a_j r_j| > \alpha$, for $12$ terms with $\sigma = 1$, and the bound $2 e^{-\alpha^2/2}$ (dashed). Left: equal coefficients, with the fourth moment $2.8333$. Right: $a_j$ proportional to $\frac1j$, with the fourth moment $2.1163$.
:::

The constants of the theorem are not the best ones. For $p = 1$ the best constant is $A_1 = \frac{1}{\sqrt2}$, and @exr:hlp-best-constant proves this for real and complex coefficients.

## From one function to many

A bounded operator $T$ on $L^p$ acts on each function of a list $(f_j)$. Is there a bound for the size $\big( \sum_j |Tf_j|^2 \big)^{1/2}$ of the whole list, with no loss for long lists? For singular integrals @ex:hcz-many-functions gives one. For every linear operator random signs give it: @eq:hlp-khinchin turns the sum of squares into a mean of norms of single functions $\sum_j r_j(t) f_j$, and $T$ is bounded for each of them.

::: proposition prop:hlp-marcinkiewicz-zygmund (Lists of functions) {lean="none: new; Mathlib has no Khinchin inequality"}
Let $\mu$ and $\nu$ be $\sigma$-finite, let $1 \le p < \infty$, and let $T$ be linear from $L^p(\mu)$ to $L^p(\nu)$ with $\lVert Tf \rVert_p \le M \lVert f \rVert_p$. Then for all sequences $(f_j)$ in $L^p(\mu)$
$$ \Big\lVert \Big( \sum_j |T f_j|^2 \Big)^{1/2} \Big\rVert_{L^p(\nu)} \le \frac{B_p}{A_p} \, M \, \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_{L^p(\mu)} . $$ {#eq:hlp-marcinkiewicz-zygmund}
:::

@exr:hlp-marcinkiewicz-zygmund gives the proof. The constant does not depend on $T$ except by $M$, and the number of the functions does not enter.

::: pitfall
The operator must be linear. For the maximal function, $M \big( \sum_j r_j(t) f_j \big)$ is not $\sum_j r_j(t) M f_j$, and the proof breaks down. There is a bound for lists of maximal functions, but it needs other tools (@sec:hlp-vector-maximal).
:::

::: check chk:hlp-khinchin
1. Compute $\int_0^1 |3 r_1 + 4 r_2| \, dt$, and compare it with $\frac{5}{\sqrt2}$.
2. For which real $a_1, \dots, a_N$ is $\lVert \sum a_j r_j \rVert_4 = \big( \sum a_j^2 \big)^{1/2}$?
3. Is there a constant $B_\infty$ in @eq:hlp-khinchin?
:::
