---
title: Solving one cubic equation
---

In T2 the equation $y^2 + 26 = x^3$ led to the Thue equation
$$ s^3 - 9st^2 - 2t^3 = 1 $$ {#eq:dsun-index-eq}
(@eq:idfn-thue). T2 stopped there. We now solve @eq:dsun-index-eq completely, with the stated theorem of Matveev (@thm:dbak-matveev) as the only fact without proof.

## The field

Let $\theta$ be a root of $f = t^3 - 9t - 2$ and $K = \mathbb{Q}(\theta)$ (@eq:idfn-theta). The roots $\theta_1 = -2.88202\ldots$, $\theta_2 = -0.22346\ldots$ and $\theta_3 = 3.10548\ldots$ are real. So $K$ is totally real, with $r = 2$ fundamental units. The discriminant of $f$ is $-4(-9)^3 - 27 \cdot 2^2 = 2808 = 2^3 \cdot 3^3 \cdot 13$. It is not a square, so the splitting field $K'$ of $f$ has degree $6$, and it is real.

*The ring of integers is $\mathbb{Z}[\theta]$.* By @thm:nrmd-index the square of the index $[\mathcal{O}_K : \mathbb{Z}[\theta]]$ divides $2808$, so the index divides $6$. It is not divisible by $3$, as $f(t - 1) = t^3 - 3t^2 - 6t + 6$ is an Eisenstein polynomial at $3$ (@lem:nrmd-eisenstein). If it were divisible by $2$, one of the seven numbers $(a + b\theta + c\theta^2)/2$ with $a, b, c \in \{0, 1\}$, not all $0$, would be an algebraic integer. Their characteristic polynomials show that none is. So $\mathcal{O}_K = \mathbb{Z}[\theta]$ and $d_K = 2808$.

## Two fundamental units

A search finds the units $\varepsilon_1 = 1 + 9\theta - 3\theta^2$ and $\varepsilon_2 = 1 + 4\theta - 2\theta^2$ of norm $1$. Their logarithmic vectors (@def:unth-log) are $v_1 = (3.90915, 0.14925, -4.05840)$ and $v_2 = (3.30101, -5.07021, 1.76919)$, with $\lvert v_1\rvert^2 = 31.774$ and $\lvert v_2\rvert^2 = 39.734$.

::: example ex:dsun-units (The units are fundamental)
Every unit of $K$ is $\pm\varepsilon_1^a\varepsilon_2^b$ with $a, b \in \mathbb{Z}$, and the regulator is $R_K = 20.3128560863137\ldots$.

First, a complete search lists all units $\varepsilon$ with $\lvert\operatorname{Log}_K(\varepsilon)\rvert^2 \leq 45$. As the coordinates add up to $0$, each satisfies $l_i^2 \leq \frac23 \cdot 45 = 30$, so $\lvert\sigma_i(\varepsilon)\rvert \leq e^{\sqrt{30}} < 240$. This bounds the integers $x_i$ in $\varepsilon = x_0 + x_1\theta + x_2\theta^2$, and a search of the box finds exactly ten units: $\pm1$, $\pm\varepsilon_1^{\pm1}$ and $\pm\varepsilon_2^{\pm1}$.

Second, let $\Lambda'$ be the lattice of $v_1$ and $v_2$. Every point $w = sv_1 + tv_2$ of the plane $H$ has a point of $\Lambda'$ at a distance of at most $\frac12(\lvert v_1\rvert + \lvert v_2\rvert) = 5.97$, by rounding $s$ and $t$. If $w \notin \Lambda'$ is the vector of a unit, the difference belongs to a unit with square length at most $5.97^2 < 35.7$ that is not on the list, a contradiction. The roots of unity are $\pm1$ since $K$ is real, and $R_K$ is a $2 \times 2$ minor of the matrix with the rows $v_1$, $v_2$ (@def:unth-regulator).
:::

@fig:dsun-units shows the lattice.

::: figure fig:dsun-units {fig=t8-dsun-units width=0.8}
The logarithmic vectors of the units $\varepsilon_1^a\varepsilon_2^b$ for $\lvert a\rvert, \lvert b\rvert \leq 3$, in the plane $H$ drawn with the first two coordinates. A solution of @eq:dsun-index-eq with $t \neq 0$ has one conjugate $\beta_{i_0}$ near $0$ and two of size at least $1.658$. So its vector lies in one of the three shaded sectors. The point $0$ is the solution $(1, 0)$.
:::

## The linear form

Let $(s, t)$ be a solution with $t \neq 0$. Put $\beta_i = s - t\theta_i$, so that $\beta_1\beta_2\beta_3 = 1$, and $\beta = s - t\theta = \pm\varepsilon_1^a\varepsilon_2^b$ by @ex:dsun-units. Let $\lvert\beta_{i_0}\rvert$ be the smallest, and $\{i_0, j, k\} = \{1, 2, 3\}$. We follow @prop:dsun-to-logarithms with absolute values and explicit constants.

*Sizes.* The smallest gap between two roots is $g = \lvert\theta_1 - \theta_2\rvert = 2.65856$. As $\lvert\beta_{i_0}\rvert \leq 1$, we get $\lvert\beta_l\rvert \geq g\lvert t\rvert - 1 \geq 1.658$ for $l \neq i_0$. So $\lvert\beta_{i_0}\rvert \leq 1/1.658^2 < 0.364$. Put $L = -\log\lvert\beta_{i_0}\rvert > 0$. The other two logarithms are positive with the sum $L$. So all three are at most $L$ in absolute value.

*Exponents.* The vector $(\log\lvert\beta_1\rvert, \log\lvert\beta_2\rvert, \log\lvert\beta_3\rvert)$ equals $av_1 + bv_2$. Two coordinates and an inverse matrix give $\lvert a\rvert \leq \mu_aL$ and $\lvert b\rvert \leq \mu_bL$, where $\mu_a = 0.249606$ and $\mu_b = 0.199794$ are the smallest row sums of the absolute values in the three inverse matrices.

*The small number.* By @eq:dsun-gamma with $i = i_0$, the number
$$ \Gamma = \delta\frac{\beta_j}{\beta_k} - 1 = \frac{(\theta_j - \theta_k)\beta_{i_0}}{(\theta_{i_0} - \theta_j)\beta_k}, \qquad \delta = \frac{\theta_{i_0} - \theta_k}{\theta_{i_0} - \theta_j}, $$
is not $0$, and $\lvert\Gamma\rvert \leq K_0e^{-L}$, where $K_0 = 1.35790$ is the maximum of $\lvert\theta_j - \theta_k\rvert/(\lvert\theta_{i_0} - \theta_j\rvert(g - 1))$ over the six orders of the indices. So $\lvert\Gamma\rvert < \frac12$. Then $\delta\beta_j/\beta_k > 0$, the signs of $\beta$ cancel in the quotient, and
$$ \Lambda = a\log\alpha_1 + b\log\alpha_2 + \log\alpha_3, \qquad \alpha_1 = \Bigl\lvert\frac{\sigma_j(\varepsilon_1)}{\sigma_k(\varepsilon_1)}\Bigr\rvert,\ \alpha_2 = \Bigl\lvert\frac{\sigma_j(\varepsilon_2)}{\sigma_k(\varepsilon_2)}\Bigr\rvert,\ \alpha_3 = \lvert\delta\rvert , $$ {#eq:dsun-cubic-form}
satisfies $\lvert\Lambda\rvert \leq 2\lvert\Gamma\rvert < 2K_0e^{-L}$.

## The first bound

All $\alpha_l$ are positive numbers of the real field $K'$ of degree $d = 6$. For a unit $\varepsilon$ of degree $3$ the height is $h(\varepsilon) = \frac16\lVert\operatorname{Log}_K(\varepsilon)\rVert_1$, and $h(\alpha_1) \leq 2h(\varepsilon_1)$ (@prop:dbak-height-rules). So we may take $A_1 = 2\lVert v_1\rVert_1 = 16.2336$, $A_2 = 2\lVert v_2\rVert_1 = 20.2808$ and $A_3 = 6 \cdot 2(2h(\theta) + \log2) = 25.8511$, with $h(\theta) = \frac13\log\lvert\theta_1\theta_3\rvert = 0.730554$. They are also at least $\lvert\log\alpha_l\rvert$. Let $B = \max(\lvert a\rvert, \lvert b\rvert, 1)$. @thm:dbak-matveev with $n = 3$ gives
$$ \log\lvert\Gamma\rvert > -1.4 \cdot 30^6 \cdot 3^{4.5} \cdot 6^2(1 + \log6)(1 + \log B)A_1A_2A_3 = -1.22479 \cdot 10^{17}(1 + \log B) . $$
But $\log\lvert\Gamma\rvert \leq \log K_0 - L \leq \log K_0 - B/\mu$ with $\mu = \max(\mu_a, \mu_b)$. This is a contradiction for $B \geq 2 \cdot 10^{18}$. Hence $\lvert a\rvert, \lvert b\rvert < 2 \cdot 10^{18}$.

## Two reductions

Divide @eq:dsun-cubic-form by $\log\alpha_2$. With $\tau = \log\alpha_1/\log\alpha_2$ and $\nu = \log\alpha_3/\log\alpha_2$, $\lvert a\tau + b + \nu\rvert$ is less than $2K_0e^{-\lvert a\rvert/\mu_a}/\lvert\log\alpha_2\rvert$, since $L \geq \lvert a\rvert/\mu_a$. This is @eq:dbak-reduction with $n = \lvert a\rvert$ and the number $\pm\tau$. In the same way, division by $\log\alpha_1$ bounds $\lvert b\rvert$.

For each of the three choices of $i_0$ and for $a$ and $b$, the program takes the first convergent denominator $q > 6M$ of $\tau$ with $\varepsilon = \lVert\nu q\rVert - M\lVert\tau q\rVert > 0$ (@lem:dbak-reduction). With $M = 2 \cdot 10^{18}$ these $q$ lie between $1.4 \cdot 10^{19}$ and $2.6 \cdot 10^{20}$, with $\varepsilon$ between $0.083$ and $0.363$. The new bounds are $\lvert a\rvert \leq 12$ and $\lvert b\rvert \leq 9$. A second round with $M = 12$ uses the denominators $434$, $267$, $144$, $749$, $118$ and $499$, and gives $\lvert a\rvert \leq 2$ and $\lvert b\rvert \leq 1$.

::: algorithm alg:dsun-solve (A cubic Thue equation with three real roots) {lean="none: an algorithm with interval arithmetic, not a theorem"}
Input: a monic irreducible cubic $f$ with integer coefficients and three real roots, and two units that generate the units of $\mathbb{Z}[\theta]$ up to sign. Output: all integer solutions of $\operatorname{N}(s - t\theta) = 1$.

1. Compute the roots and the numbers $\mu_a$, $\mu_b$, $A_1$, $A_2$, $A_3$ in interval arithmetic. Choose $T_0 \geq 0$ and $K_0$ such that $\lvert\Gamma\rvert \leq K_0e^{-L} < \frac12$ and $L > 0$ for all solutions with $\lvert t\rvert > T_0$. Above, $T_0 = 0$.
2. Solve $B/\mu < \log K_0 + C(1 + \log B)$ for the first bound $M$.
3. For each $i_0$ and for $a$ and $b$, reduce the bound with @lem:dbak-reduction. Do this twice.
4. For all $(a, b)$ in the final box, compute $\pm\varepsilon_1^a\varepsilon_2^b$ exactly, and keep those of norm $1$ with no term $\theta^2$.
5. Add the solutions with $\lvert t\rvert \leq T_0$, from a cubic equation for $s$ for each $t$.
:::

The program of this chapter works with intervals whose end points are exact fractions with denominator $2^{320}$, about $96$ decimal digits. It checks every inequality above on intervals, so the computation is a proof. @fig:dsun-pipeline shows the steps.

::: figure fig:dsun-pipeline {fig=t8-dsun-pipeline width=0.9}
The steps of the solution of @eq:dsun-index-eq, with the bound for $\max(\lvert a\rvert, \lvert b\rvert)$ after each step.
:::

## The answer

::: proposition prop:dsun-index-equation (The only solution) {lean="none: rests on the stated theorem of Matveev and on a computation with intervals"}
Assume @thm:dbak-matveev. The only integer solution of $s^3 - 9st^2 - 2t^3 = 1$ is $(s, t) = (1, 0)$.
:::

::: proof
For $t = 0$ we need $s^3 = 1$, so $s = 1$. For $t \neq 0$ the bound and the two reductions give $\lvert a\rvert \leq 2$ and $\lvert b\rvert \leq 1$. Among the $30$ numbers $\pm\varepsilon_1^a\varepsilon_2^b$ in this box, only $\pm1$ have no term $\theta^2$, and they give $t = 0$. So there is no solution with $t \neq 0$.
:::

*Back to T2.* With the computation of T2 this proves @rem:idfn-all-solutions: the only integer solutions of $y^2 + 26 = x^3$ are $(3, \pm1)$ and $(35, \pm207)$. The proof that T2 cites uses elliptic curves [@gebelpethozimmer1998].

*Generators of the ring of integers.* An element $\alpha = c + x\theta + y\theta^2$ of $\mathcal{O}_K$ generates the ring, $\mathbb{Z}[\alpha] = \mathcal{O}_K$, when its index is $1$ (@def:nrmd-index). As $\theta_1 + \theta_2 + \theta_3 = 0$, $\sigma_i(\alpha) - \sigma_j(\alpha) = (\theta_i - \theta_j)(x - y\theta_k)$ for $\{i, j, k\} = \{1, 2, 3\}$. By @thm:nrmd-index the index of $\alpha$ is therefore $\lvert x^3 - 9xy^2 - 2y^3\rvert$. So, by @prop:dsun-index-equation, the generators of $\mathcal{O}_K$ are exactly the numbers $c \pm \theta$ with $c \in \mathbb{Z}$: up to sign and translation, $\theta$ is the only one.

::: check chk:dsun-solving
1. Check that $\operatorname{N}(\varepsilon_2) = 1$ from the three conjugates $\sigma_i(\varepsilon_2) = 1 + 4\theta_i - 2\theta_i^2$.
2. Why does $\lvert\Gamma\rvert < \frac12$ imply that $\delta\beta_j/\beta_k$ is positive?
3. How many exponent pairs $(a, b)$ does the final search test, and how many numbers $\pm\varepsilon_1^a\varepsilon_2^b$?
:::
