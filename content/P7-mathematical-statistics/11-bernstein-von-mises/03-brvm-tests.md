---
title: Tests that separate
---

The theorem of Schwartz asks for tests with exponentially small errors. Now we get them from much weaker tests, and we find how the error depends on the distance from $\theta_0$.

The parameter $\theta_0$ is *separated* if for each $\varepsilon > 0$ there are test functions $\psi_n = \psi_n(X_1, \ldots, X_n)$ with
$$ E_{\theta_0} \psi_n \to 0 , \qquad \sup_{\lvert \theta - \theta_0 \rvert \ge \varepsilon} E_\theta (1 - \psi_n) \to 0 . $$ {#eq:brvm-separated}
Here $\theta$ runs through $\Theta$, and a supremum over the empty set is $0$.

::: lemma lem:brvm-tests (From weak tests to strong tests) {lean="none: rests on differentiability in quadratic mean, which is not in Mathlib"}
Let $\theta_0$ be separated.

1. For each $\varepsilon > 0$ there are tests with exponentially small errors against $\{ \lvert \theta - \theta_0 \rvert \ge \varepsilon \}$.
2. Let the model also be differentiable in quadratic mean at the inner point $\theta_0$ with an invertible information $I$. Then there is a constant $c > 0$ with this property. For each sequence $M_n \to \infty$ there are tests $\phi_n$ with values in $\{0, 1\}$ and $E_{\theta_0} \phi_n \to 0$ such that for all large $n$
$$ E_\theta (1 - \phi_n) \le \exp \big( {-c} \, n \min ( \lvert \theta - \theta_0 \rvert^2, 1 ) \big) \quad \text{if } \lvert \theta - \theta_0 \rvert \ge \frac{M_n}{\sqrt n} . $$ {#eq:brvm-tests}
:::

Far from $\theta_0$ we use one fixed test on many blocks of data. Near $\theta_0$ we use the mean of the score, since it moves with $\theta$ at a known speed (@fig:brvm-shells).

::: figure fig:brvm-shells {fig=p7-brvm-shells width=0.98 panels=2}
The mean $\theta$ of a normal law with the variance $1$, $\theta_0 = 0$ and $n = 100$. (a) A parameter set in the plane. The posterior mass will stay in the small ball with the radius $M_n/\sqrt n$ (shaded). In the ring the test uses the score, and outside the circle with the radius $\delta$ it uses blocks. (b) The logarithm of the error of the second kind for one coordinate: the exact value for the test that rejects for $\lvert \bar X \rvert \ge 0.25$ (solid) and the bound $-c \, n \min(\theta^2, 1)$ with $c = \frac18$ (dashed).
:::

::: proof
*Part 1.* By @eq:brvm-separated there is a number $k_0$ such that $\psi = \psi_{k_0}$ has $E_{\theta_0} \psi \le \frac14$, and $E_\theta (1 - \psi) \le \frac14$ if $\lvert \theta - \theta_0 \rvert \ge \varepsilon$. For $n \ge k_0$ cut the data into $m = \lfloor n/k_0 \rfloor$ blocks of the length $k_0$ and leave out the rest. The values of $\psi$ on the blocks are independent numbers in $[0, 1]$. Let $\phi_n = 1$ if their mean is at least $\frac12$, and $\phi_n = 0$ otherwise. For both errors the mean of the blocks is at least $\frac14$ away from its expectation. By Hoeffding's inequality (@thm:hoeffding) each error is at most $e^{-m/8} \le e^{-n/(16 k_0)}$, since $m \ge n/(2k_0)$. For $n < k_0$ let $\phi_n = 0$. Then @eq:brvm-exponential holds with $C = e$.

*Part 2, near $\theta_0$.* Let $s$ be the score at $\theta_0$, let $s^L = s \, \mathbf{1} \{ \lvert s \rvert \le L \}$, and let $T = s^L - E_{\theta_0} s^L$. The matrix $A = E_{\theta_0} s^L s^{\mathsf T}$ goes to $I$ as $L \to \infty$ by dominated convergence. So we can fix $L$ and a number $a > 0$ with $\lvert A v \rvert \ge 2a \lvert v \rvert$ for all vectors $v$. We claim that
$$ E_\theta T = A (\theta - \theta_0) + o( \lvert \theta - \theta_0 \rvert ) , \qquad \theta \to \theta_0 . $$ {#eq:brvm-cut-score}
Let $h = \theta - \theta_0$ and $r_\theta = \sqrt{p_\theta}$. By @eq:cgla-dqm $r_\theta - r_{\theta_0} = \frac12 h^{\mathsf T} s \, r_{\theta_0} + R$ in $L^2(\mu)$ with $\lVert R \rVert = o(\lvert h \rvert)$. Also $p_\theta - p_{\theta_0} = 2 r_{\theta_0} (r_\theta - r_{\theta_0}) + (r_\theta - r_{\theta_0})^2$, and the last term has an integral of the order $\lvert h \rvert^2$. Since $T$ is bounded and $E_{\theta_0} T = 0$,
$$ E_\theta T = \int T (p_\theta - p_{\theta_0}) \, d\mu = \int T \, h^{\mathsf T} s \, p_{\theta_0} \, d\mu + o(\lvert h \rvert) = A h + o(\lvert h \rvert) . $$
The last step uses $E_{\theta_0} s = 0$ from @prop:cgla-dqm-score.

So there is $\delta \in (0, 1]$ with $\lvert E_\theta T \rvert \ge a \lvert \theta - \theta_0 \rvert$ for $\lvert \theta - \theta_0 \rvert \le \delta$. Let $\phi_n' = 1$ if $\lvert P_n T \rvert \ge \sqrt{M_n/n}$, and $0$ otherwise. Since $E_{\theta_0} \lvert T \rvert^2 \le L^2$, Chebyshev's inequality gives $E_{\theta_0} \phi_n' \le L^2/M_n \to 0$.

Now let $\frac{M_n}{\sqrt n} \le \lvert \theta - \theta_0 \rvert \le \delta$ and $M_n \ge 4/a^2$. Then $\sqrt{M_n/n} \le \lvert \theta - \theta_0 \rvert / \sqrt{M_n} \le \frac a2 \lvert \theta - \theta_0 \rvert$. If $\phi_n' = 0$, then $\lvert P_n T - E_\theta T \rvert \ge \frac a2 \lvert \theta - \theta_0 \rvert$, and in some coordinate the difference is at least $\frac{a}{2 \sqrt k} \lvert \theta - \theta_0 \rvert$. Each coordinate of $T$ stays in an interval of the length $2L$. By Hoeffding's inequality
$$ E_\theta (1 - \phi_n') \le 2k \exp ( - 2 c_1 n \lvert \theta - \theta_0 \rvert^2 ) , \qquad c_1 = \frac{a^2}{16 k L^2} . $$
Here $n \lvert \theta - \theta_0 \rvert^2 \ge M_n^2 \to \infty$. So for all large $n$ the factor $2k$ is at most $\exp(c_1 n \lvert \theta - \theta_0 \rvert^2)$, and this $n$ does not depend on $\theta$. Hence the error is at most $\exp(-c_1 n \lvert \theta - \theta_0 \rvert^2)$.

*Part 2, far from $\theta_0$.* Part 1 with $\varepsilon = \delta$ gives tests $\phi_n''$ and a constant $c_2$ such that for all large $n$ both errors are at most $e^{-c_2 n}$. The test $\phi_n = \max(\phi_n', \phi_n'')$ and $c = \min(c_1, c_2)$ satisfy @eq:brvm-tests, and $E_{\theta_0} \phi_n \le E_{\theta_0} \phi_n' + E_{\theta_0} \phi_n'' \to 0$.
:::

::: example ex:brvm-exponents (Exponents for a normal mean)
Let $P_\theta = N(\theta, 1)$, $\theta_0 = 0$ and $\varepsilon = 1$. The test that rejects for $\lvert \bar X \rvert \ge \frac12$ has the errors $2 \Phi(-\frac{\sqrt n}{2})$ at $0$ and less than $\Phi(-\frac{\sqrt n}{2})$ at $\lvert \theta \rvert \ge 1$. For $n = 5$ the first one is $0.2636$, for $n = 6$ it is $0.2207$. So the blocks have the length $k_0 = 6$, and the proof gives the bound $e^{-m/8}$, which is $e^{-n/48}$ if $6$ divides $n$. The test itself is much better: $2 \Phi(-\frac{\sqrt n}{2}) \le 2 e^{-n/8}$. The blocks waste data, but they need no knowledge of the model.
:::

::: proposition prop:brvm-tests-exist (Two cases with tests) {lean="none: Mathlib has no theory of statistical tests"}
The parameter $\theta_0$ is separated in each of these cases:

1. $\Theta$ is compact, and the map $\theta \mapsto P_\theta$ is one-to-one and continuous for $d_{TV}$;
2. the model is an exponential family of full rank (@def:smod-exponential) with its natural parameter, and $\theta_0$ is an inner point of $\Theta$.
:::

::: proof
*Case 1.* The set $B = \{ \theta \in \Theta : \lvert \theta - \theta_0 \rvert \ge \varepsilon \}$ is compact. Let $\theta_1 \in B$. Since $P_{\theta_1} \ne P_{\theta_0}$, there are a set $A$ and $d > 0$ with $P_{\theta_1}(A) = P_{\theta_0}(A) + 3d$. Consider the test that rejects if the share of data in $A$ is at least $P_{\theta_0}(A) + d$. By Hoeffding's inequality its error under $\theta_0$ is at most $e^{-2nd^2}$. For all $\theta$ with $d_{TV}(P_\theta, P_{\theta_1}) < d$ we have $P_\theta(A) > P_{\theta_0}(A) + 2d$, so the error of the second kind is at most $e^{-2nd^2}$ too. These $\theta$ are a neighbourhood of $\theta_1$ in $\Theta$. Finitely many such neighbourhoods cover $B$, and we take the maximum of their tests. Its error under $\theta_0$ is at most the sum of the errors, and its error at a point of $B$ is at most that of one of the tests.

*Case 2.* The natural parameter space $\Xi$ is convex (@prop:smod-natural-space). We can take $\varepsilon$ so small that the closed ball with the radius $\varepsilon$ around $\theta_0$ lies in the interior of $\Theta$. Let $\tau(\theta) = E_\theta T = \nabla A(\theta)$ and $\bar T_n = P_n T$. For a unit vector $u$ let $\theta_u = \theta_0 + \varepsilon u$. By @thm:smod-cumulants
$$ u^{\mathsf T} \big( \tau(\theta_u) - \tau(\theta_0) \big) = \int_0^\varepsilon u^{\mathsf T} \nabla^2 A(\theta_0 + t u) \, u \, dt > 0 . $$
This is a continuous function of $u$ on the unit sphere. So its least value is a number $2d > 0$. Let $\phi_n = 1$ if $\lvert \bar T_n - \tau(\theta_0) \rvert \ge d$, and $0$ otherwise. By Chebyshev's inequality $E_{\theta_0} \phi_n \to 0$.

Let $\theta = \theta_0 + r u \in \Theta$ with $r \ge \varepsilon$. The likelihood ratio of $\theta$ against $\theta_u$ is an increasing function $g$ of $Z = u^{\mathsf T} \bar T_n$, with $E_{\theta_u} g(Z) = 1$. For every number $z$ we have
$$ P_\theta(Z \le z) - P_{\theta_u}(Z \le z) = E_{\theta_u} \big[ (g(Z) - 1) \mathbf{1} \{ Z \le z \} \big] \le 0 . $$ {#eq:brvm-order}
This is clear if $g(z) \le 1$. If $g(z) > 1$, the mean is $- E_{\theta_u} [(g(Z) - 1) \mathbf{1} \{ Z > z \}] \le 0$. If $\phi_n = 0$, then $Z \le u^{\mathsf T} \tau(\theta_0) + d \le u^{\mathsf T} \tau(\theta_u) - d$. By @eq:brvm-order and Chebyshev's inequality
$$ E_\theta (1 - \phi_n) \le P_{\theta_u} \big( Z \le E_{\theta_u} Z - d \big) \le \frac{u^{\mathsf T} \nabla^2 A(\theta_u) \, u}{n d^2} . $$
The right side is at most a constant divided by $n$, for all $u$ at once.
:::

For another parameter $g(\theta)$ of the same family, one needs that $\lvert g(\theta) - g(\theta_0) \rvert \ge \varepsilon$ keeps the natural parameter at a positive distance from its true value. For a coin the natural parameter is $\eta = \ln \frac{\theta}{1 - \theta}$, and $\lvert \eta - \eta_0 \rvert \ge 4 \lvert \theta - \theta_0 \rvert$, so all is well.

::: check chk:brvm-tests
1. Why does the test for the far parameters use blocks and not the score?
2. In @ex:brvm-exponents, what does Part 2 say about the error at $\theta = 0.5$, up to the constant $c$?
3. Let $\Theta = [0, 1)$, and let $P_\theta$ be the law of a point with the angle $2 \pi \theta$ on a circle plus a small random error. Why is $\theta_0 = 0$ not separated?
:::
