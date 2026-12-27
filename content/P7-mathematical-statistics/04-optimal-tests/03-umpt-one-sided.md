---
title: Tests that reject inside an interval
---

A new tablet must act like the old one. Its effect $\theta$ is measured as a difference, and the authority accepts a difference between $-0.2$ and $0.2$. The burden of proof is on the producer. So the hypothesis is $\lvert \theta \rvert \ge 0.2$, and a rejection says that the two tablets are nearly equal. For this test of *equivalence* a UMP test exists.

## One real parameter

In this section and the next one the model is an exponential family with one parameter,
$$ p_\theta(x) = e^{\theta T(x) - A(\theta)} \, h(x) , \qquad \theta \in \Theta , $$ {#eq:umpt-one-parameter}
with densities for a σ-finite measure $\mu$. The set $\Theta$ is an interval inside the natural parameter space, and $T$ is not almost surely constant. All $P_\theta$ have the same null sets.

For two integrable functions $a(T)$ and $b(T)$ with an integrable product, and for an independent copy $T'$ of $T$, we have
$$ \operatorname{Cov}\big( a(T), b(T) \big) = \tfrac12 \, E \big[ \big( a(T) - a(T') \big) \big( b(T) - b(T') \big) \big] . $$ {#eq:umpt-two-copies}
To see it, multiply out the right side. If $a$ and $b$ are nondecreasing, the product on the right is nowhere negative, so the covariance is at least $0$. If $a$ is strictly increasing and $b(T)$ is not almost surely constant, it is positive.

::: lemma lem:umpt-monotone (A monotone function has a monotone mean) {lean="none: Mathlib has no exponential families of this kind"}
Let $\psi$ be bounded and nondecreasing, and let $\psi(T)$ be not almost surely constant. Then $\theta \mapsto E_\theta \psi(T)$ is strictly increasing on $\Theta$.
:::

::: proof
For $\theta < \theta'$ let $g(t) = e^{(\theta' - \theta) t - A(\theta') + A(\theta)}$. Then $E_{\theta'} \psi(T) = E_\theta \, g(T) \psi(T)$ and $E_\theta \, g(T) = 1$. So the difference $E_{\theta'} \psi(T) - E_\theta \psi(T)$ is the covariance of $g(T)$ and $\psi(T)$ under $P_\theta$. Since $g$ is strictly increasing, the covariance is positive by @eq:umpt-two-copies.
:::

## The two cuts

A test that rejects inside an interval has two cuts and perhaps two chances at the cuts. The next lemma finds cuts for two equations and every law of $T$, with or without atoms. It moves a window of a fixed width on the scale of probabilities.

Let $T$ have the distribution function $F$, let $F(t-) = P(T < t)$, and let $Q(v) = \inf \{t : F(t) \ge v\}$ be its quantile function. If $V$ is uniform on $(0, 1)$, then $Q(V)$ has the law of $T$. For $0 < w < 1$ and $0 \le a \le 1 - w$ let $\psi_a(t)$ be the share of the interval $(F(t-), F(t))$ that lies in the window $(a, a + w)$. If $F(t-) = F(t)$, let $\psi_a(t) = 1$ for $F(t) \in (a, a + w)$ and $\psi_a(t) = 0$ otherwise.

::: lemma lem:umpt-constants (Two cuts for two conditions) {lean="none: Mathlib has quantile functions, but no tests with two conditions"}
Let $0 < w < 1$.

1. For each $a \in [0, 1 - w]$ there are cuts $-\infty \le C_1 \le C_2 \le \infty$ with $\psi_a = 1$ on $(C_1, C_2)$ and $\psi_a = 0$ outside $[C_1, C_2]$. Moreover $E \, \psi_a(T) = w$.
2. Let $g$ be nondecreasing with $E \lvert g(T) \rvert < \infty$. Then $a \mapsto E \, g(T) \psi_a(T)$ is continuous and nondecreasing on $[0, 1 - w]$, and for some $a$ it is equal to $w \, E \, g(T)$.
:::

::: proof
*Part 1.* Let $C_1 = \inf \{t : F(t) > a\}$ and $C_2 = \sup \{t : F(t-) < a + w\}$. For $t < C_1$ we have $F(t) \le a$, and for $t > C_2$ we have $F(t-) \ge a + w$. In both cases $\psi_a(t) = 0$. Let $C_1 < t < C_2$. Some $s < t$ has $F(s) > a$, so $F(t-) > a$. Some $s > t$ has $F(s-) < a + w$, so $F(t) < a + w$. Hence the whole interval $[F(t-), F(t)]$ is in the window, and $\psi_a(t) = 1$.

Now let $V$ be uniform. Given $Q(V) = t$ for an atom $t$, $V$ is uniform on $(F(t-), F(t))$. If $Q(V)$ is no atom, then $V = F(Q(V))$. So $\psi_a(Q(V))$ is the conditional chance of $a < V < a + w$ given $Q(V)$. For each $g$ with $E \lvert g(T) \rvert < \infty$ it follows that
$$ E \, g(T) \psi_a(T) = E \big[ g(Q(V)) \, ; \, a < V < a + w \big] = \int_a^{a + w} g(Q(v)) \, dv . $$ {#eq:umpt-window}
For $g = 1$ this is $w$. In particular $C_1 \le C_2$, because $\psi_a$ is not $0$.

*Part 2.* The integral in @eq:umpt-window is continuous in $a$. The function $g \circ Q$ is nondecreasing, so the integral over a window grows if the window moves to the right. Its mean over the first window $(0, w)$ is at most the mean over $(0, 1)$, and its mean over the last window is at least that. So the integral is at most $w \, E \, g(T)$ for $a = 0$ and at least this number for $a = 1 - w$. The intermediate value theorem (@thm:intermediate-value) gives $a$.
:::

## The best test of equivalence

::: theorem thm:umpt-equivalence (The best test of equivalence) {lean="none: Mathlib has no optimal tests"}
In the model @eq:umpt-one-parameter let $\theta_1 < \theta_2$ be in $\Theta$, let $0 < \alpha < 1$, and test
$$ H_0 : \theta \le \theta_1 \text{ or } \theta \ge \theta_2 \qquad \text{against} \qquad H_1 : \theta_1 < \theta < \theta_2 . $$

1. There is a test $\phi^* = \psi(T)$ with $\psi = 1$ on an open interval $(C_1, C_2)$ and $\psi = 0$ outside $[C_1, C_2]$ such that $E_{\theta_1} \phi^* = E_{\theta_2} \phi^* = \alpha$. The cuts are finite.
2. Each such test is UMP with the level $\alpha$.
3. For $\theta < \theta_1$ and for $\theta > \theta_2$ it has the smallest chance of a rejection among all tests $\phi$ with $E_{\theta_1} \phi = E_{\theta_2} \phi = \alpha$.
:::

::: proof
*Part 1.* Use @lem:umpt-constants for the law of $T$ under $\theta_1$, with $w = \alpha$ and $g(t) = e^{(\theta_2 - \theta_1) t - A(\theta_2) + A(\theta_1)}$. Then $E_{\theta_1} g(T) = 1$, and the condition $E_{\theta_1} g(T) \psi_a(T) = \alpha$ says $E_{\theta_2} \psi_a(T) = \alpha$. Let $\psi$ be any function as in part 1. If $C_1 = -\infty$, then $\psi$ is nonincreasing. It is not almost surely constant, since its mean is $\alpha \in (0, 1)$, $T$ is not constant, and $\psi$ is $0$ or $1$ except at one point. By @lem:umpt-monotone for $-\psi$ we get $E_{\theta_2} \psi(T) < E_{\theta_1} \psi(T)$, a contradiction. In the same way $C_2 < \infty$.

*Part 2.* Let $\theta_1 < \theta < \theta_2$, $s_1 = \theta - \theta_1$ and $s_2 = \theta_2 - \theta$. The function $r(t) = k_1 e^{-s_1 t} + k_2 e^{s_2 t}$ with $k_1, k_2 > 0$ is strictly convex. If $C_1 < C_2$, the equations $r(C_1) = r(C_2) = 1$ have the solution
$$ k_1 = \frac{e^{s_2 C_2} - e^{s_2 C_1}}{D} , \qquad k_2 = \frac{e^{-s_1 C_1} - e^{-s_1 C_2}}{D} , \qquad D = e^{s_2 C_2 - s_1 C_1} - e^{s_2 C_1 - s_1 C_2} , $$
where all differences are positive. If $C_1 = C_2 = C$, take $k_1 = \frac{s_2}{s_1 + s_2} e^{s_1 C}$ and $k_2 = \frac{s_1}{s_1 + s_2} e^{-s_2 C}$, so that $r(C) = 1$ and $r'(C) = 0$. In both cases $r < 1$ on $(C_1, C_2)$ and $r > 1$ outside $[C_1, C_2]$. Multiply by $e^{\theta t}$: $\phi^*$ rejects where $e^{\theta T} > k_1 e^{\theta_1 T} + k_2 e^{\theta_2 T}$ and accepts where the opposite strict inequality holds. With the factors $e^{-A(\cdot)}$ put into the constants, this is the form @eq:umpt-form with $f_0 = p_\theta$, $f_1 = p_{\theta_1}$, $f_2 = p_{\theta_2}$ and positive constants. By part 2 of @thm:umpt-generalized $\phi^*$ has the largest power at $\theta$ among all tests with $E_{\theta_1} \phi \le \alpha$ and $E_{\theta_2} \phi \le \alpha$, so among all tests with the level $\alpha$. It has the level $\alpha$ itself by part 3, if we compare with the constant test $\phi = \alpha$.

*Part 3.* Let $\theta < \theta_1$, $s = \theta_1 - \theta$ and $d = \theta_2 - \theta_1$. The function
$$ r(t) = e^{-s t} + l \, e^{d t} - k , \qquad l > 0 , $$
is strictly convex. If $C_1 < C_2$, take $l = \frac{e^{-s C_1} - e^{-s C_2}}{e^{d C_2} - e^{d C_1}}$, which makes $e^{-st} + l e^{dt}$ equal at the two cuts, and let $k$ be this value. If $C_1 = C_2 = C$, take $l = \frac{s}{d} e^{-(s + d) C}$ and $k$ such that $r(C) = r'(C) = 0$. Then $r < 0$ on $(C_1, C_2)$ and $r > 0$ outside $[C_1, C_2]$. After multiplication by $e^{\theta_1 t}$ this says that $\phi^*$ rejects where $-e^{\theta T} > -k e^{\theta_1 T} + l e^{\theta_2 T}$ and accepts where the opposite holds. By part 1 of @thm:umpt-generalized with $f_0 = -p_\theta$ the test $\phi^*$ has the largest value of $-E_\theta \phi$ among the tests with $E_{\theta_1} \phi = E_{\theta_2} \phi = \alpha$. The case $\theta > \theta_2$ is the same with $T$ and $\theta$ replaced by $-T$ and $-\theta$.
:::

::: example ex:umpt-bioequivalence (Two nearly equal tablets)
Let $\bar X$ be the mean of $n$ independent values with the law $N(\theta, 1)$, and let $H_0$ be $\lvert \theta \rvert \ge 0.2$. By symmetry the test with the level $0.05$ rejects for $\lvert \bar X \rvert < c$, where $c$ solves
$$ \Phi \big( \sqrt n \, (c - 0.2) \big) - \Phi \big( \sqrt n \, (-c - 0.2) \big) = 0.05 . $$
For $n = 100$ we get $c = 0.0425$. The power at $\theta = 0$ is $0.329$. So this experiment succeeds for two equal tablets only one time in three. For $n = 200$ the power is $0.764$, and for $n = 400$ it is $0.981$ (@fig:umpt-bioequivalence).
:::

::: figure fig:umpt-bioequivalence {fig=p7-umpt-bioequivalence width=0.8}
The power of the best test of $\lvert \theta \rvert \ge 0.2$ for $n = 100$ (dotted), $n = 200$ (dashed) and $n = 400$ (solid) normal values with the variance $1$. The tinted strip is the alternative. All three curves pass through the points $(\pm 0.2, 0.05)$ and stay below $0.05$ outside the strip.
:::

Let $0 < \alpha < 1$. For the opposite problem, the hypothesis $\theta_1 \le \theta \le \theta_2$ (also with $\theta_1 = \theta_2$) against the rest of $\Theta$, no UMP test exists if $\Theta$ has points on both sides of $[\theta_1, \theta_2]$. The reason is that of @prop:hyt-no-two-sided-ump. At a point $\theta' > \theta_2$ a UMP test must be as good as the test that rejects for large $T$ with the size $\alpha$ at $\theta_2$. Then equality in @eq:umpt-gnp-identity forces it to reject above the cut $C$ and to accept below it. On $T = C$ only its mean chance of a rejection is fixed, so its power is that of the one-sided test for each $\theta$. By @lem:umpt-monotone its power at a point $\theta'' < \theta_1$ is below $\alpha$, and the constant test $\alpha$ is better there.

::: check chk:umpt-one-sided
1. Let $T$ take the values $0, 1, 2$ with the chances $0.2, 0.5, 0.3$, and let $w = 0.4$. Write down $\psi_a$ for $a = 0$ and for $a = 0.3$.
2. In @ex:umpt-bioequivalence, why is the condition at $-0.2$ satisfied if the one at $0.2$ is?
3. A study with $n = 100$ does not reject $\lvert \theta \rvert \ge 0.2$. Does it show that the tablets differ?
:::
