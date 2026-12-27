---
title: Lower bounds from two points
---

Every method has a worst case. How small can the error in the worst case be? A bound from below must hold for all methods, also for those that nobody has found yet.

Let $P_\theta$, $\theta \in \Theta$, be the possible laws of the whole sample. We estimate $q(\theta)$, a point of a metric space with the distance $d$. An estimator $T$ is a function of the sample with values in this space, such that all $d(T, q(\theta))$ are measurable. The **minimax risk** for the squared distance is
$$ \inf_T \, \sup_{\theta \in \Theta} \, E_\theta \, d \big( T, q(\theta) \big)^2 . $$ {#eq:mnlb-minimax-risk}
A [[minimax-rule|minimax rule]] reaches the infimum. In this chapter we ask only for the order in $n$. A sequence $r_n$ is the **minimax rate** if the minimax risk for $n$ observations lies between $c \, r_n$ and $C r_n$ with constants $0 < c \le C$ that do not depend on $n$. An upper bound comes from one method. The lower bound is the subject of the next three sections.

## From estimates to tests

::: lemma lem:mnlb-reduction (An estimate gives a test) {lean="none: Mathlib has the minimax risk, but not this reduction"}
Let $P_1, \ldots, P_M$ be laws of the sample, and let $q_1, \ldots, q_M$ be points with $d(q_i, q_j) \ge 2s > 0$ for all $i \ne j$. For an estimator $T$ let $\psi$ be the smallest index $i$ for which $d(T, q_i)$ is least. Then for all $i$
$$ E_i \, d(T, q_i)^2 \ge s^2 P_i \big( d(T, q_i) \ge s \big) \ge s^2 P_i(\psi \ne i) . $$ {#eq:mnlb-reduction}
:::

::: proof
The first inequality is Markov's. For the second one let $d(T, q_i) < s$. Then for each $j \ne i$ the triangle inequality gives $d(T, q_j) \ge 2s - d(T, q_i) > s > d(T, q_i)$, so $\psi = i$.
:::

For $M = 2$ this is **Le Cam's two-point method**.

::: theorem thm:mnlb-le-cam (Bound from two points) {lean="none: planned, see the exercise in Lean of this chapter"}
Let $\theta_0, \theta_1 \in \Theta$ with $d \big( q(\theta_0), q(\theta_1) \big) \ge 2s > 0$. Then for each estimator $T$
$$ \max_{i = 0, 1} E_{\theta_i} \, d \big( T, q(\theta_i) \big)^2 \ge \frac{s^2}{2} \Big( 1 - d_{TV} \big( P_{\theta_0}, P_{\theta_1} \big) \Big) . $$ {#eq:mnlb-le-cam}
:::

::: proof
The maximum is at least the mean of the two risks. By @lem:mnlb-reduction this mean is at least $\frac{s^2}{2}$ times the sum of the two errors of the test $\psi$. By @prop:umpt-error-sum the sum is at least $1 - d_{TV}(P_{\theta_0}, P_{\theta_1})$.
:::

The bound covers randomized estimators. Such a rule is a function of the sample and of a random number whose law does not depend on $\theta$, and this number does not change $d_{TV}$.

Two things must hold at the same time. The points must be far apart, and the laws of the *whole* sample must be near. For $n$ independent observations we can use the affinity, which is a product (@eq:umpt-affinity-bounds), or [[pinsker-inequality|Pinsker's inequality]] (@eq:lsi-pinsker). In the second case the relative entropy of the sample is the sum of those of the observations.

::: example ex:mnlb-normal-mean (The mean of a normal law)
The sample has $n$ independent values from $N(\theta, 1)$. Take the two points $\theta = \pm \frac{s}{\sqrt n}$. The sample mean is sufficient, with the law $N \big( \theta, \frac1n \big)$. So $1 - d_{TV} = 2 \Phi(-s)$, and the bound is $\frac{s^2 \Phi(-s)}{n}$. Its largest value is $\frac{0.1657}{n}$, for $s = 1.19$.

Pinsker's inequality is enough for the order. The relative entropy of the samples is $\frac n2 \big( \frac{2s}{\sqrt n} \big)^2 = 2s^2$, so $d_{TV} \le s$. The bound $\frac{s^2 (1 - s)}{2n}$ has the largest value $\frac{2}{27n} = \frac{0.0741}{n}$, for $s = \frac23$.

The true minimax risk is $\frac1n$ (@prop:dcsn-mean-minimax). So two points find the rate, but not the constant. For the constant one needs a prior on the whole line, as in Section 2.4.
:::

For the squared distance one factor $2$ is lost in the test. Indeed $d(T, q_0)^2 + d(T, q_1)^2 \ge \frac12 (2s)^2$ at each sample. If $p_0$ and $p_1$ are densities of the two laws, then the sum of the risks is at least $\int 2s^2 \min(p_0, p_1) \, d\mu$. So
$$ \max_{i = 0, 1} E_{\theta_i} \, d \big( T, q(\theta_i) \big)^2 \ge s^2 \Big( 1 - d_{TV} \big( P_{\theta_0}, P_{\theta_1} \big) \Big) . $$ {#eq:mnlb-direct}
For the normal mean this gives $\frac{0.331}{n}$. The way through tests is the one that we can extend to many hypotheses.

## A density at a point

Now the two points are a smooth density and the same density with a small bump (@fig:mnlb-two-points).

::: theorem thm:mnlb-point-lower (Lower bound at a point) {lean="none: Mathlib has no kernel estimates of densities"}
Let $\beta > 0$ and $L > 0$. There is a number $c > 0$ that depends only on $\beta$ and $L$, such that for all $n \ge 1$ and all $x_0 \in \mathbb{R}$
$$ \inf_T \, \sup_{f \in \mathcal{P}(\beta, L)} E_f \big( T - f(x_0) \big)^2 \ge c \, n^{-2\beta/(2\beta + 1)} . $$ {#eq:mnlb-point-lower}
Here $T$ runs through all estimators from $n$ independent observations with the density $f$. So with @thm:mnlb-kernel-upper the minimax rate is $n^{-2\beta/(2\beta + 1)}$.
:::

::: proof
*A smooth function is in the class.* Let $K$ be infinitely differentiable, and let $\lvert K^{(l)} \rvert \le A$ and $\lvert K^{(l+1)} \rvert \le B$. Then
$$ \lvert K^{(l)}(u) - K^{(l)}(v) \rvert \le \min \big( 2A, B \lvert u - v \rvert \big) \le (2A + B) \lvert u - v \rvert^{\beta - l} , $$
since $0 < \beta - l \le 1$. So $K \in \Sigma(\beta, 2A + B)$. The function $a K \big( \frac{x - x_0}{h} \big)$ then lies in $\Sigma(\beta, a (2A + B) h^{-\beta})$, by the chain rule.

*The first density.* Let $f_0(x) = \frac1\tau \varphi \big( \frac{x - x_0}{\tau} \big)$ with the density $\varphi$ of $N(0, 1)$. It lies in $\Sigma(\beta, C_\varphi \tau^{-1 - \beta})$ with a number $C_\varphi$ that depends on $\beta$. Take $\tau$ so large that $f_0 \in \mathcal{P}(\beta, \frac L2)$. Let $b > 0$ be the least value of $f_0$ on $[x_0 - 3, x_0 + 3]$.

*The bump.* Let $\eta(u) = \exp \big( 1 - \frac{1}{1 - u^2} \big)$ for $\lvert u \rvert < 1$ and $\eta(u) = 0$ otherwise. This function is infinitely differentiable, with the maximum $\eta(0) = 1$. Put $K(u) = \eta(u) - \eta(u - 2)$. Then $K(0) = 1$, $\lvert K \rvert \le 1$ and $\int K = 0$, and $K$ vanishes outside $[-1, 3]$. Let $K \in \Sigma(\beta, H)$. For $0 < h \le 1$ let
$$ f_1(x) = f_0(x) + L_1 h^\beta K \Big( \frac{x - x_0}{h} \Big) , \qquad L_1 = \min \Big( \frac{L}{2H} , \frac b2 \Big) . $$ {#eq:mnlb-bump}
The integral of $f_1$ is $1$. On the support of the bump $f_1 \ge b - \frac b2 > 0$. The bump lies in $\Sigma(\beta, \frac L2)$, so $f_1 \in \mathcal{P}(\beta, L)$.

*The laws are near.* By Jensen's inequality for the logarithm
$$ \int f_1 \ln \frac{f_1}{f_0} \le \ln \int \frac{f_1^2}{f_0} = \ln \Big( 1 + \int \frac{(f_1 - f_0)^2}{f_0} \Big) \le \frac{L_1^2 h^{2\beta}}{b} \cdot h \int K^2 . $$ {#eq:mnlb-chi-bound}
Let $C = \max \big( \frac12, \frac{L_1^2}{b} \int K^2 \big)$. The relative entropy of the samples is at most $n C h^{2\beta + 1}$. Choose $h = (2Cn)^{-1/(2\beta + 1)} \le 1$. Then it is at most $\frac12$, and $d_{TV} \le \frac12$ by Pinsker's inequality.

*The bound.* Let $2s = f_1(x_0) - f_0(x_0) = L_1 h^\beta$. By @thm:mnlb-le-cam the larger risk is at least $\frac{s^2}{4} = \frac{L_1^2}{16} h^{2\beta} = \frac{L_1^2}{16} (2C)^{-2\beta/(2\beta + 1)} \, n^{-2\beta/(2\beta + 1)}$. The numbers $\tau$, $b$, $H$, $L_1$ and $C$ depend only on $\beta$ and $L$.
:::

::: figure fig:mnlb-two-points {fig=p7-mnlb-two-points width=0.8}
Two densities that are hard to tell apart. The solid curve is $f_0$, a normal density. The dashed curve is $f_1$, with a small bump at $x_0$ and an equal hollow beside it. The values at $x_0$ differ by $2s$. The total variation distance for one observation is half the area between the curves.
:::

The height of the bump is $h^\beta$ and its area has the order $h^{\beta + 1}$. But the relative entropy has the order $h^{2\beta + 1}$. So a bump with $n h^{2\beta + 1} \approx 1$ stays hidden, and this is the same equation as for the best bandwidth.

## Which numbers have the rate of a mean?

The value $f(x_0)$ is a linear functional of the density $f$. So is $\int a f \, dx$ with a known function $a$. If $\lvert a \rvert \le 1$, then the mean of the $a(X_i)$ has a squared error of at most $\frac1n$ for every density. An example is the distribution function at a point, with $a = \mathbf{1}_{(-\infty, x_0]}$. No smoothness is needed.

At a point the rate is slower, because $f(x_0)$ is no mean of a bounded function of $X_i$. A bump of the height $h^\beta$ changes $f(x_0)$ by $h^\beta$, but it changes $\int a f \, dx$ by at most $h^{\beta + 1} \int \lvert K \rvert$ times a constant. For the derivative $f'(x_0)$ with $\beta > 1$ the change is $h^{\beta - 1}$, and the rate is slower again (@exr:mnlb-derivative).

::: check chk:mnlb-two-points
1. What does @thm:mnlb-le-cam give if the two laws are equal and $q(\theta_0) \ne q(\theta_1)$?
2. In the proof of @thm:mnlb-point-lower, why must the bump have the integral $0$?
3. Let $n = 100$ and $\theta = \pm 0.1$ in @ex:mnlb-normal-mean. Which number is $1 - d_{TV}$, and which bound do you get?
:::
