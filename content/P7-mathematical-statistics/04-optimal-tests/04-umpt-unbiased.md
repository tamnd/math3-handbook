---
title: Unbiased tests
---

A test with the level $\alpha$ may have a power below $\alpha$ at some points of the alternative. Then it rejects a false hypothesis less often than a true one. The one-sided tests in the proof of @prop:umpt-no-ump do this on the wrong side.

::: definition def:umpt-unbiased (Unbiased test)
Let $\Theta_0$ and $\Theta_1$ be disjoint sets of parameters. A test $\phi$ of $\Theta_0$ against $\Theta_1$ is an **unbiased test** with the level $\alpha$ if
$$ E_\theta \phi \le \alpha \ \text{ for all } \theta \in \Theta_0 \qquad \text{and} \qquad E_\theta \phi \ge \alpha \ \text{ for all } \theta \in \Theta_1 . $$
It is a **uniformly most powerful unbiased test**, in short a UMPU test, if for every $\theta \in \Theta_1$ it has the largest power at $\theta$ among all unbiased tests with the level $\alpha$.
:::

A UMP test is unbiased, since the constant test $\phi = \alpha$ is one of its competitors. So a UMP test is UMPU.

## Two sides, one parameter

The model is again @eq:umpt-one-parameter. Let $\theta_0$ be an inner point of $\Theta$. We need the slope of a power function there.

::: lemma lem:umpt-power-slope (The slope of the power) {lean="none: Mathlib has derivatives of the moment generating function, but no exponential families"}
For every test $\phi$ the power function $\beta(\theta) = E_\theta \phi$ is continuously differentiable at the inner points of $\Theta$, and
$$ \beta'(\theta) = E_\theta \, T \phi - E_\theta T \cdot E_\theta \phi . $$ {#eq:umpt-slope}
:::

::: proof
If $\phi = 0$ almost everywhere, both sides are $0$. Otherwise the functions $e^{\theta T(x) - B(\theta)} \phi(x) h(x)$ with $e^{B(\theta)} = \int e^{\theta T} \phi h \, d\mu$ are the densities of an exponential family for all $\theta \in \Theta$. By @thm:smod-cumulants $B$ is smooth at the inner points, and $B'(\theta)$ is the mean of $T$ under this density, which is $E_\theta T \phi / E_\theta \phi$. In the same way $A'(\theta) = E_\theta T$. Since $\beta = e^{B - A}$, we get $\beta' = \beta (B' - A')$. This is @eq:umpt-slope.
:::

::: theorem thm:umpt-two-sided (The best unbiased two-sided tests) {lean="none: Mathlib has no optimal tests"}
In the model @eq:umpt-one-parameter let $0 < \alpha < 1$.

1. Let $\theta_0$ be an inner point of $\Theta$. There is a test $\phi^* = 1 - \psi(T)$, with $\psi = 1$ on $(C_1, C_2)$ and $\psi = 0$ outside $[C_1, C_2]$, such that
$$ E_{\theta_0} \phi^* = \alpha , \qquad E_{\theta_0} \, T \phi^* = \alpha \, E_{\theta_0} T . $$ {#eq:umpt-two-sided}
Each such test is UMPU with the level $\alpha$ for $\theta = \theta_0$ against $\theta \ne \theta_0$.
2. Let $\theta_1 < \theta_2$ be inner points of $\Theta$. There is a test of the same form with $E_{\theta_1} \phi^* = E_{\theta_2} \phi^* = \alpha$. Each such test is UMPU with the level $\alpha$ for $\theta_1 \le \theta \le \theta_2$ against the rest of $\Theta$.
:::

::: proof
*Part 1.* For the existence use @lem:umpt-constants under $\theta_0$ with $w = 1 - \alpha$ and $g(t) = t$. The mean of $T$ exists by @thm:smod-cumulants. The lemma gives $\psi$ with $E_{\theta_0} \psi = 1 - \alpha$ and $E_{\theta_0} T \psi = (1 - \alpha) E_{\theta_0} T$, and $\phi^* = 1 - \psi(T)$ satisfies @eq:umpt-two-sided.

Let $\phi$ be an unbiased test. Its power function $\beta$ is continuous, at most $\alpha$ at $\theta_0$ and at least $\alpha$ at all other points. So $\beta(\theta_0) = \alpha$, and $\beta$ has a minimum at the inner point $\theta_0$. Hence $\beta'(\theta_0) = 0$, and by @lem:umpt-power-slope $\phi$ satisfies the two equations @eq:umpt-two-sided.

Let $\theta \ne \theta_0$ and $b = \theta - \theta_0$. The cuts are finite: if $C_1 = -\infty$, then $1 - \psi$ is nondecreasing and not constant, and by @eq:umpt-two-copies the covariance of $T$ and $\phi^*$ is positive, against @eq:umpt-two-sided. The case $C_2 = \infty$ is the same. The function $t \mapsto e^{b t}$ is strictly convex. Let $l_1 + l_2 t$ be the line through its points above $C_1$ and $C_2$, or the tangent at $C$ if $C_1 = C_2 = C$. Then $e^{b t}$ is above the line outside $[C_1, C_2]$ and below it on $(C_1, C_2)$. After multiplication by $e^{\theta_0 t}$ and the other factors, $\phi^*$ has the form @eq:umpt-form with
$$ f_0 = p_\theta , \qquad f_1 = p_{\theta_0} , \qquad f_2 = T p_{\theta_0} . $$
By part 1 of @thm:umpt-generalized it has the largest power at $\theta$ among all tests with @eq:umpt-two-sided. All unbiased tests are among these. The constant test $\alpha$ is one of them too, so the power of $\phi^*$ at $\theta$ is at least $\alpha$, and $\phi^*$ is unbiased. Since $\theta$ was any point on either side, $\phi^*$ is UMPU.

*Part 2.* Let $\psi(T)$ be a test as in @thm:umpt-equivalence with $E_{\theta_1} \psi = E_{\theta_2} \psi = 1 - \alpha$, and let $\phi^* = 1 - \psi(T)$. An unbiased test $\phi$ has $E_{\theta_1} \phi = E_{\theta_2} \phi = \alpha$ by continuity. So $1 - \phi$ has the chance $1 - \alpha$ at both points. By part 3 of that theorem $\psi$ has the smallest mean outside $[\theta_1, \theta_2]$ among such tests, so $\phi^*$ has the largest power there. A comparison with the constant test $\alpha$ gives a power of at least $\alpha$. On $[\theta_1, \theta_2]$ the test $\psi$ has at least the mean $1 - \alpha$ by part 2 of that theorem. So $\phi^*$ has the level $\alpha$.
:::

If the law of $T$ under $\theta_0$ is symmetric about a point $m$, then a symmetric test with the size $\alpha$ satisfies the second equation without further work: $T - m$ and $-(T - m)$ have the same law, so $E_{\theta_0} (T - m) \phi^* = 0$. This settles the question that P2 left open. For $n$ normal values with a known variance $\sigma^2$, the test that rejects for $\sqrt n \, \lvert \bar X - \theta_0 \rvert > z_{\alpha/2} \, \sigma$ is not UMP. It is UMPU: one test is best among all unbiased tests against all alternatives on both sides.

## Equal tails are not always right

If the law of $T$ is not symmetric, the usual rule to put $\frac{\alpha}{2}$ into each tail gives a biased test.

::: example ex:umpt-variance (A normal variance)
Let $S/\sigma^2$ have the law $\chi^2_r$, and test $\sigma = \sigma_0$ against $\sigma \ne \sigma_0$. This is an exponential family with $T = S$ and the parameter $-\frac{1}{2 \sigma^2}$. Take $\sigma_0 = 1$, and let $f_r$ be the density of $\chi^2_r$. We have $s f_r(s) = r f_{r + 2}(s)$. So the equations @eq:umpt-two-sided for the cuts $C_1 < C_2$ say
$$ P(C_1 < \chi^2_r < C_2) = P(C_1 < \chi^2_{r + 2} < C_2) = 1 - \alpha . $$ {#eq:umpt-variance-cuts}
Since $f_{r + 2}$ has the antiderivative $F_r - 2 f_{r+2}$ with the distribution function $F_r$ of $\chi^2_r$, the first equality is the same as $C_1^{r/2} e^{-C_1/2} = C_2^{r/2} e^{-C_2/2}$. For $r = 9$ and $\alpha = 0.05$ the two methods give:

| Test | $C_1$ | $C_2$ | left tail | right tail |
| --- | --- | --- | --- | --- |
| equal tails | $2.700$ | $19.023$ | $0.0250$ | $0.0250$ |
| unbiased | $2.953$ | $20.305$ | $0.0339$ | $0.0161$ |

The power depends on $\sigma^2/\sigma_0^2$:

| $\sigma^2/\sigma_0^2$ | $0.5$ | $0.9$ | $1$ | $1.1$ | $2$ |
| --- | --- | --- | --- | --- | --- |
| equal tails | $0.202$ | $0.048$ | $0.050$ | $0.062$ | $0.393$ |
| unbiased | $0.251$ | $0.055$ | $0.050$ | $0.055$ | $0.341$ |

The test with equal tails is biased. Its power falls to $0.0473$ at $\sigma^2 = 0.929 \, \sigma_0^2$ (@fig:umpt-biased-power). It is not worse everywhere: for larger variances it has more power, because it spends more of its size there.
:::

::: figure fig:umpt-biased-power {fig=p7-umpt-biased-power width=0.8}
The power of two tests of $\sigma^2 = \sigma_0^2$ with $9$ degrees of freedom, near the hypothesis. The test with equal tails (dashed) has its lowest power $0.0473$ at $0.929$ (dot). The unbiased test (solid) has its lowest power $0.05$ at $1$.
:::

Unbiasedness is a condition that we choose, not a law. If one direction of the error matters more, a biased test or a one-sided test can be the better choice. The condition has two merits. It excludes tests that ignore one side, and it gives one best test instead of none.

::: check chk:umpt-unbiased
1. Why does the constant test $\phi = \alpha$ show that a UMP test is unbiased?
2. Check from $s f_r(s) = r f_{r + 2}(s)$ that the second condition of @eq:umpt-two-sided gives the equation for $\chi^2_{r + 2}$.
3. For $32$ tosses of a coin and the hypothesis $p = \frac12$, what are the cuts of the UMPU test with the size $0.05$? Use the symmetry, $P(X \le 9) = 0.0100$ and $P(X = 10) = 0.0150$.
:::
