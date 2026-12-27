---
title: Tests that separate
---

The parameter $\theta_0$ is *separated* if for each $\varepsilon > 0$ there are test functions $\psi_n = \psi_n(X_1, \ldots, X_n)$ with
$$ E_{\theta_0} \psi_n \to 0 , \qquad \sup_{\lvert \theta - \theta_0 \rvert \ge \varepsilon} E_\theta (1 - \psi_n) \to 0 . $$ {#eq:brvm-separated}
Here $\theta$ runs through $\Theta$, and a supremum over the empty set is $0$. In this section $r = \lvert \theta - \theta_0 \rvert$, $P_0 = P_{\theta_0}$ and $E_0 = E_{\theta_0}$.

::: lemma lem:brvm-tests (From weak tests to strong tests) {lean="none: needs differentiability in quadratic mean"}
Let $\theta_0$ be separated.

1. For each $\varepsilon > 0$ there are tests with exponentially small errors against $\{ r \ge \varepsilon \}$.
2. Let the model also be differentiable in quadratic mean at the inner point $\theta_0$ with an invertible information $I$. Then there is a constant $c > 0$ with this property. For each sequence $M_n \to \infty$ there are tests $\phi_n$ with values in $\{0, 1\}$ and $E_0 \phi_n \to 0$ such that for all large $n$
$$ E_\theta (1 - \phi_n) \le \exp ( {-c} \, n \min ( r^2, 1 ) ) \quad \text{if } r \ge \frac{M_n}{\sqrt n} . $$ {#eq:brvm-tests}
:::

Far from $\theta_0$ we use one fixed test on many blocks of data, and near $\theta_0$ the mean of the score (@fig:brvm-shells).

::: figure fig:brvm-shells {fig=p7-brvm-shells width=0.98 panels=2}
The mean $\theta$ of a normal law with the variance $1$, $\theta_0 = 0$ and $n = 100$. (a) A parameter set in the plane. The ball with the radius $M_n/\sqrt n$ is shaded. In the ring the test uses the score, and outside the radius $\delta$ it uses blocks. (b) The logarithm of the error of the second kind in one dimension: exact for the test that rejects for $\lvert \bar X \rvert \ge 0.25$ (solid) and the bound $-c \, n \min(\theta^2, 1)$ with $c = \frac18$ (dashed). The bound holds from $0.29$ on.
:::

::: proof
*Part 1.* By @eq:brvm-separated some $\psi = \psi_{k_0}$ has $E_0 \psi \le \frac14$, and $E_\theta (1 - \psi) \le \frac14$ if $r \ge \varepsilon$. For $n \ge k_0$ cut the data into $m = \lfloor n/k_0 \rfloor$ blocks of the length $k_0$ and leave out the rest. Let $\phi_n = 1$ if the mean of the values of $\psi$ on the blocks is at least $\frac12$, and $\phi_n = 0$ otherwise. An error of either kind means that this mean is at least $\frac14$ away from its expectation. By Hoeffding's inequality (@thm:hoeffding) each error is at most $e^{-m/8} \le e^{-n/(16 k_0)}$, since $m \ge n/(2k_0)$. For $n < k_0$ let $\phi_n = 0$. Then @eq:brvm-exponential holds with $C = e$.

*Part 2, near $\theta_0$.* Let $s$ be the score at $\theta_0$, let $s^L = s \, \mathbf{1} \{ \lvert s \rvert \le L \}$, and let $Y = s^L - E_0 s^L$. The matrix $H = E_0 s^L s^{\mathsf T}$ goes to $I$ as $L \to \infty$ by dominated convergence. So we can fix $L$ and $a > 0$ with $\lvert H v \rvert \ge 2a \lvert v \rvert$ for all vectors $v$. We claim that for $h = \theta - \theta_0$
$$ E_\theta Y = H h + o( \lvert h \rvert ) , \qquad h \to 0 . $$ {#eq:brvm-cut-score}
By @eq:cgla-dqm $\sqrt{p_\theta} - \sqrt{p_{\theta_0}} = \frac12 h^{\mathsf T} s \sqrt{p_{\theta_0}} + R$ with $\lVert R \rVert = o(\lvert h \rvert)$ in $L^2(\mu)$. We multiply by $2 \sqrt{p_{\theta_0}}$ and add the square of the left side, whose integral has the order $\lvert h \rvert^2$. This gives $p_\theta - p_{\theta_0}$. Since $Y$ is bounded and $E_0 Y = 0$,
$$ E_\theta Y = \int Y (p_\theta - p_{\theta_0}) \, d\mu = E_0 [ Y s^{\mathsf T} ] h + o(\lvert h \rvert) = H h + o(\lvert h \rvert) . $$
The last step uses $E_0 s = 0$ (@prop:cgla-dqm-score).

So there is $\delta \in (0, 1]$ with $\lvert E_\theta Y \rvert \ge a r$ for $r \le \delta$. Let $\phi_n' = 1$ if $\lvert P_n Y \rvert \ge \sqrt{M_n/n}$, and $0$ otherwise. Since $E_0 \lvert Y \rvert^2 \le L^2$, Chebyshev's inequality gives $E_0 \phi_n' \le L^2/M_n \to 0$.

Now let $\frac{M_n}{\sqrt n} \le r \le \delta$ and $M_n \ge 4/a^2$. Then $\sqrt{M_n/n} \le r / \sqrt{M_n} \le \frac a2 r$. If $\phi_n' = 0$, then $\lvert P_n Y - E_\theta Y \rvert \ge \frac a2 r$, and in some coordinate the difference is at least $\frac{a r}{2 \sqrt k}$. Each coordinate of $Y$ stays in an interval of the length $2L$. By Hoeffding's inequality
$$ E_\theta (1 - \phi_n') \le 2k e^{-2 c_1 n r^2} , \qquad c_1 = \frac{a^2}{16 k L^2} . $$
Here $n r^2 \ge M_n^2 \to \infty$. So for all large $n$, uniformly in $\theta$, the factor $2k$ is at most $e^{c_1 n r^2}$, and the error is at most $e^{-c_1 n r^2}$.

*Part 2, far from $\theta_0$.* Part 1 with $\varepsilon = \delta$ gives tests $\phi_n''$ with errors of at most $e^{-c_2 n}$ for all large $n$. The test $\phi_n = \max(\phi_n', \phi_n'')$ and $c = \min(c_1, c_2)$ satisfy the claim.
:::

::: example ex:brvm-exponents (Exponents for a normal mean)
Let $P_\theta = N(\theta, 1)$, $\theta_0 = 0$ and $\varepsilon = 1$. The test that rejects for $\lvert \bar X \rvert \ge \frac12$ has the errors $2 \Phi(-\frac{\sqrt n}{2})$ at $0$ and less than $\Phi(-\frac{\sqrt n}{2})$ at $\lvert \theta \rvert \ge 1$. For $n = 5$ the first one is $0.2636$, for $n = 6$ it is $0.2207$. So the blocks have the length $k_0 = 6$, and the proof gives the bound $e^{-n/48}$ if $6$ divides $n$. The test itself has the better bound $2 e^{-n/8}$.
:::

::: proposition prop:brvm-tests-exist (Two cases with tests) {lean="none: not in Mathlib"}
The parameter $\theta_0$ is separated in each of these cases:

1. $\Theta$ is compact, and the map $\theta \mapsto P_\theta$ is one-to-one and continuous for $d_{TV}$;
2. the model is an exponential family of full rank (@def:smod-exponential) with its natural parameter, and $\theta_0$ is an inner point of $\Theta$.
:::

::: proof
*Case 1.* The set $B = \{ \theta \in \Theta : r \ge \varepsilon \}$ is compact. Let $\theta_1 \in B$. Since $P_{\theta_1} \ne P_0$, there are a set $F$ and $d > 0$ with $P_{\theta_1}(F) = P_0(F) + 3d$. Take the test that rejects if the share of data in $F$ is at least $P_0(F) + d$. If $d_{TV}(P_\theta, P_{\theta_1}) < d$, then $P_\theta(F) > P_0(F) + 2d$. By Hoeffding's inequality the errors at $\theta_0$ and at $\theta$ are at most $e^{-2nd^2}$. These $\theta$ are a neighbourhood of $\theta_1$. Finitely many such neighbourhoods cover $B$, and the maximum of their tests satisfies @eq:brvm-separated.

*Case 2.* Let $\varepsilon$ be so small that the closed ball with the radius $\varepsilon$ around $\theta_0$ lies in the interior of $\Theta$. Let $\tau(\theta) = E_\theta T = \nabla A(\theta)$. For a unit vector $u$ let $\theta_u = \theta_0 + \varepsilon u$. By @thm:smod-cumulants
$$ u^{\mathsf T} ( \tau(\theta_u) - \tau(\theta_0) ) = \int_0^\varepsilon u^{\mathsf T} \nabla^2 A(\theta_0 + t u) \, u \, dt > 0 . $$
This is continuous in $u$, so its least value on the unit sphere is a number $2d > 0$. Let $\phi_n = 1$ if $\lvert P_n T - \tau(\theta_0) \rvert \ge d$, and $0$ otherwise. By Chebyshev's inequality $E_0 \phi_n \to 0$.

Let $\theta = \theta_0 + r u \in \Theta$ with $r \ge \varepsilon$. The likelihood ratio of $\theta$ against $\theta_u$ is an increasing function $g$ of $Z = u^{\mathsf T} P_n T$ with $E_{\theta_u} g(Z) = 1$. So $g - 1$ is first at most $0$ and then at least $0$, and for every number $z$
$$ P_\theta(Z \le z) - P_{\theta_u}(Z \le z) = E_{\theta_u} [ (g(Z) - 1) \mathbf{1} \{ Z \le z \} ] \le 0 . $$ {#eq:brvm-order}
If $\phi_n = 0$, then $Z \le u^{\mathsf T} \tau(\theta_0) + d \le u^{\mathsf T} \tau(\theta_u) - d$. By @eq:brvm-order and Chebyshev's inequality
$$ E_\theta (1 - \phi_n) \le P_{\theta_u} ( Z \le E_{\theta_u} Z - d ) \le \frac{u^{\mathsf T} \nabla^2 A(\theta_u) \, u}{n d^2} . $$
The right side is at most a constant divided by $n$, for all $u$ at once.
:::

::: check chk:brvm-tests
1. Why does the test for the far parameters use blocks and not the score?
2. Let $\Theta = [0, 1)$, and let $P_\theta$ be the law of a point with the angle $2 \pi \theta$ on a circle plus a small random error. Why is $\theta_0 = 0$ not separated?
:::
