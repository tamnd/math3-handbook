---
title: Tests in the presence of other parameters
---

The two machines have two unknown means, and we ask only about their ratio. The other parameter is in the way. This section shows how a sufficient statistic removes it, and proves that nothing is lost.

## Similar tests

Let $\omega$ be a set of parameters. In the applications it is the common boundary of the hypothesis and the alternative.

::: definition def:umpt-similar (Similar tests and Neyman structure)
A test $\phi$ is a **similar test** on $\omega$ with the size $\alpha$ if $E_\theta \phi = \alpha$ for all $\theta \in \omega$. Let $T$ be sufficient for $\{P_\theta : \theta \in \omega\}$. The test has **Neyman structure** with respect to $T$ if $E(\phi \mid T) = \alpha$ almost surely under every $P_\theta$, $\theta \in \omega$.
:::

Because $T$ is sufficient, $E(\phi \mid T)$ is the same function of $T$ for all $\theta \in \omega$. A test with Neyman structure has the size $\alpha$ for each value of $T$, and by taking the mean it is similar. The converse needs completeness (@def:smod-complete).

::: theorem thm:umpt-neyman-structure (Neyman structure and completeness) {lean="none: Mathlib has no sufficient or complete statistics"}
Let $T$ be sufficient for $\{P_\theta : \theta \in \omega\}$, and let $0 < \alpha < 1$. Every similar test on $\omega$ with the size $\alpha$ has Neyman structure with respect to $T$ if and only if $T$ is boundedly complete for this family.
:::

::: proof
Let $T$ be boundedly complete, let $\phi$ be similar with the size $\alpha$, and let $\psi(T) = E(\phi \mid T)$ with $0 \le \psi \le 1$. The function $\psi - \alpha$ is bounded, and $E_\theta (\psi(T) - \alpha) = 0$ for all $\theta \in \omega$. So $\psi(T) = \alpha$ almost surely for all these $\theta$.

Let $T$ be not boundedly complete. Then there is a function $f$ with $\lvert f \rvert \le 1$ and $E_\theta f(T) = 0$ for all $\theta \in \omega$ such that $f(T) \ne 0$ has a positive chance for some $\theta \in \omega$. The test $\phi = \alpha + \min(\alpha, 1 - \alpha) f(T)$ has values in $[0, 1]$ and is similar with the size $\alpha$. But $E(\phi \mid T) = \phi$ is not $\alpha$.
:::

## The model

For the rest of the section $\{P_{\theta, \zeta} : (\theta, \zeta) \in \Omega\}$ is an exponential family as in @thm:smod-conditional-family, with the densities
$$ \exp \big( \theta \, U(x) + \langle \zeta, T(x) \rangle - A(\theta, \zeta) \big) \, h(x) , \qquad U \in \mathbb{R}, \ T \in \mathbb{R}^k , $$ {#eq:umpt-nuisance-model}
and we suppose that $\Omega \subseteq \mathbb{R} \times \mathbb{R}^k$ is *open*. We ask about $\theta$. The vector $\zeta$ is the disturbing parameter. Let $\Theta_1$ be the set of all $\theta$ that occur in $\Omega$. It is an open subset of $\mathbb{R}$. By @thm:smod-conditional-family there are laws $\kappa_\theta(t, \cdot)$, $\theta \in \Theta_1$, such that $\kappa_\theta(t, \cdot)$ is the conditional law of $U$ given $T = t$ under $P_{\theta, \zeta}$, for every $\zeta$. For all $t$ outside one null set of the model the laws $\kappa_\theta(t, \cdot)$ form an exponential family with the statistic $u$ and the parameter $\theta$.

We call $\phi(U, T)$ a **conditional test** if, for each $t$, the function $u \mapsto \phi(u, t)$ is chosen as a test for the family $\kappa_\theta(t, \cdot)$, with the same level $\alpha$ for each $t$. Let $\theta_0$, or $\theta_1 < \theta_2$, be in $\Theta_1$. The four problems of the last sections have these conditional tests:

| Hypothesis | Rejects for | Conditions for almost every $t$ |
| --- | --- | --- |
| (a) $\theta \le \theta_0$ | $u > c(t)$ | $E_{\theta_0}(\phi \mid t) = \alpha$ |
| (b) $\theta \le \theta_1$ or $\theta \ge \theta_2$ | $c_1(t) < u < c_2(t)$ | $E_{\theta_1}(\phi \mid t) = E_{\theta_2}(\phi \mid t) = \alpha$ |
| (c) $\theta_1 \le \theta \le \theta_2$ | $u < c_1(t)$ or $u > c_2(t)$ | $E_{\theta_1}(\phi \mid t) = E_{\theta_2}(\phi \mid t) = \alpha$ |
| (d) $\theta = \theta_0$ | $u < c_1(t)$ or $u > c_2(t)$ | $E_{\theta_0}(\phi \mid t) = \alpha$, $E_{\theta_0}(U \phi \mid t) = \alpha E_{\theta_0}(U \mid t)$ |

Here $E_\theta(\cdot \mid t)$ is the mean under $\kappa_\theta(t, \cdot)$. At a cut the test may reject with a chance that depends on $t$. The alternative is the rest of $\Omega$ in each case.

::: theorem thm:umpt-umpu-nuisance (The best unbiased tests with other parameters) {lean="none: Mathlib has no exponential families with several parameters"}
Let $\Omega$ be open and $0 < \alpha < 1$. For each of the four hypotheses there is a conditional test $\phi^*(U, T)$ of the form in the table that is measurable in $(u, t)$ and satisfies the conditions. Each such test is UMPU with the level $\alpha$.
:::

The proof has four steps.

1. An unbiased test has the chance $\alpha$ on the boundary, and in problem (d) also the slope $0$ there.
2. The statistic $T$ is complete on the boundary. So the same equations hold given $T = t$.
3. Given $T = t$ there is one parameter, and the theorems of the last two sections give the best test.
4. The power is a mean over $t$, so the best test for each $t$ is best.

::: proof
*Step 1.* The proof of @lem:umpt-power-slope works in $\Omega$ too: by @thm:smod-cumulants the power function $\beta(\theta, \zeta)$ of every test is continuously differentiable in the open set $\Omega$, with
$$ \partial_\theta \beta(\theta, \zeta) = E_{\theta, \zeta} \, U \phi - E_{\theta, \zeta} U \cdot E_{\theta, \zeta} \phi . $$
Let $\theta_i$ be one of the points $\theta_0, \theta_1, \theta_2$, and let $(\theta_i, \zeta) \in \Omega$. Since $\Omega$ is open, there are points $(\theta, \zeta) \in \Omega$ of the hypothesis and of the alternative with $\theta$ as close to $\theta_i$ as we like, or $\theta_i$ itself is in the hypothesis. So an unbiased $\phi$ has $\beta(\theta_i, \zeta) = \alpha$. In problem (d) $\beta(\cdot, \zeta)$ has a minimum at $\theta_0$, so its slope is $0$.

*Step 2.* The set of $\zeta$ with $(\theta_i, \zeta) \in \Omega$ is open and not empty. By part 2 of @thm:smod-conditional-family the laws of $T$ for the fixed $\theta_i$ are an exponential family with the parameter $\zeta$. So $T$ is complete for them by @thm:smod-full-rank-complete. Hence Step 1 gives $E_{\theta_i}(\phi \mid T) = \alpha$ almost surely. This is Neyman structure. In problem (d) let
$$ f(t) = E_{\theta_0}(U \phi \mid t) - \alpha \, E_{\theta_0}(U \mid t) . $$ {#eq:umpt-second-condition}
This function need not be bounded. But $U$ is integrable for each $P_{\theta_0, \zeta}$ by @thm:smod-cumulants, so $f(T)$ is integrable, and $E_{\theta_0, \zeta} f(T) = E_{\theta_0, \zeta} U \phi - \alpha E_{\theta_0, \zeta} U = 0$ for all $\zeta$. Completeness gives $f(T) = 0$ almost surely. Bounded completeness would not be enough here. All laws of $T$ in the model have the same null sets, so both equations hold outside one null set.

*Step 3.* The pair $(U, T)$ is sufficient. So $E(\phi \mid U, T)$ is a test with the same power function as $\phi$, and we may suppose that $\phi$ is a function of $(U, T)$. Fix $t$ outside the null set. The laws $\kappa_\theta(t, \cdot)$ form a family @eq:umpt-one-parameter on $\mathbb{R}$ with the statistic $u$. Its natural parameter set contains the smallest interval around $\Theta_1$, and $\theta_0, \theta_1, \theta_2$ are inner points of it. If $U$ is not constant given $T = t$, then $\phi^*(\cdot, t)$ is a best test among all tests that satisfy the equations of the table. In (a) this is @thm:umpt-generalized for $\kappa_{\theta_0}(t, \cdot)$ against $\kappa_\theta(t, \cdot)$, in (b) @thm:umpt-equivalence, and in (c) and (d) the proof of @thm:umpt-two-sided. Hence for each $\theta \in \Theta_1$ in the alternative
$$ E_\theta(\phi \mid t) \le E_\theta(\phi^* \mid t) . $$ {#eq:umpt-slice}
If $U$ is constant given $T = t$, both sides are $\alpha$.

*Step 4.* Let $(\theta, \zeta) \in \Omega$ be in the alternative. The point $(\theta_0, \zeta)$ need not be in $\Omega$, and we do not use it. The mean of @eq:umpt-slice under the law of $T$ for $(\theta, \zeta)$ gives $E_{\theta, \zeta} \phi \le E_{\theta, \zeta} \phi^*$. For $\phi = \alpha$ this shows that the power of $\phi^*$ is at least $\alpha$. For $\theta$ in the hypothesis the same theorems give $E_\theta(\phi^* \mid t) \le \alpha$, so $\phi^*$ has the level $\alpha$. Hence $\phi^*$ is unbiased, and it is UMPU.

*Existence.* For each $t$ use the window of @lem:umpt-constants for the law $\kappa_{\theta_i}(t, \cdot)$, with $i = 1$ in (b) and (c). In (a) it is the last window with the width $\alpha$. In the other problems let $a(t)$ be the least $a$ for which the second equation holds. We show that $a(t)$ is measurable. The distribution function $F(u, t)$ of the law is measurable in $t$ and continuous from the right in $u$, so it is measurable in $(u, t)$. The same holds for $F(u-, t)$, and so $\psi_a(u, t)$ is measurable in $(a, u, t)$. By the lemma the number $G(a, t) = E \, g(U) \psi_a(U, t)$, with the mean for $\kappa_{\theta_i}(t, \cdot)$, is continuous and nondecreasing in $a$. So $a(t) \le s$ holds exactly if $G(s, t)$ is at least the value that we want. This is a measurable set of $t$.
:::

::: figure fig:umpt-slices {fig=p7-umpt-slices width=0.8}
The plane of $(U, T)$ for the two machines, where $U$ is the number of failures of the first machine and $T$ is the sum. On each line $T = t$ the best one-sided test with the size $0.05$ rejects at the filled points, and with a draw at the ringed point. The cut depends on $t$. The open square is the observation $(10, 32)$.
:::

::: example ex:umpt-machines (The answer for the two machines)
For independent Poisson counts, $\theta = \ln (\lambda_1/\lambda_2)$, $\zeta = \ln \lambda_2$, $U = X$, $T = X + Y$ and $\Omega = \mathbb{R}^2$ (@ex:smod-two-poisson). The conditional law is binomial with the chance $\frac{e^\theta}{1 + e^\theta}$. So the test of @ex:umpt-draw, made for each sum $t$, is UMPU for $\lambda_1 \ge \lambda_2$ against $\lambda_1 < \lambda_2$. An unbiased test that uses $X - Y$, or anything else, has at most its power at every pair $(\lambda_1, \lambda_2)$ in the alternative, although we never fixed the sum in advance (@fig:umpt-slices). With $(10, 22)$ it rejects at the level $0.05$. The two-sided test rejects for $X \le 9$ and $X \ge 23$, and for $10$ and $22$ with the chance $0.997$. This is the reason for the p-value $0.0501$: a test without a draw cannot reject at the level $0.05$.
:::

The theorem compares unbiased tests only. A biased test may have more power at some alternatives. But near the boundary it then loses the level or has a power below $\alpha$ somewhere.

::: check chk:umpt-nuisance
1. For which $t$ does the best one-sided test for the two machines never reject without a draw? Use $2^{-t}$.
2. Where does the proof use that $\Omega$ is open? Name two places.
3. Let $X$ have the law $N(m, \sigma^2)$ with both parameters unknown. Is the test that rejects for $X > 1.645$ similar on $\{(0, \sigma) : \sigma > 0\}$?
:::
