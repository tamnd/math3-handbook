---
title: Three dual problems
---

Three problems of analysis have duals older than the general theory. For the signal of the opening on an interval, a dual solution exists and a primal one may not. Optimal transport has a dual in prices. For an elliptic equation the gap is exactly the error of an approximate solution. The work is to compute the conjugates in the right spaces.

## Total variation on an interval

Let $X$ be the space of absolutely continuous functions $u$ on $[0, 1]$ (@def:ldiff-absolutely-continuous), with the norm $\lvert u(0) \rvert + \lVert u' \rVert_1$. By @thm:ldiff-ftc the map $u \mapsto (u(0), u')$ is an isometry of $X$ onto $\mathbb{R} \times L^1(0, 1)$, so $X$ is a Banach space. Let $b \in L^2(0, 1)$ and $\lambda > 0$, and minimize
$$ P(u) = \frac12 \int_0^1 (u - b)^2 + \lambda \int_0^1 \lvert u' \rvert \qquad (u \in X) . $$ {#eq:frdl-tv-primal}
Take $Z = L^1(0, 1)$, $A u = u'$, $g = \lambda \lVert \cdot \rVert_1$ and $f(u) = \frac12 \lVert u - b \rVert_2^2$. The dual of $Z$ is $L^\infty(0, 1)$ (@thm:refl-l1-dual), and $g^*$ is the indicator of $\{ \lVert y \rVert_\infty \le \lambda \}$. Since $g$ is continuous, the theorem gives a dual solution and no gap.

Let $f^*(A^* y) = m < \infty$ for some $y \in L^\infty$. For $u \in X$ and $t > 0$, $t \int u' y - \frac12 \lVert t u - b \rVert_2^2 \le m$; expand and divide by $t$. Fix $s > 0$ with $s^2 \ge 2m + \lVert b \rVert_2^2$, and for $u \ne 0$ choose $t = s / \lVert u \rVert_2$. This gives $\int u' y \le (s + \lVert b \rVert_2) \lVert u \rVert_2$, and so, with $-u$, $\lvert \int u' y \rvert \le (s + \lVert b \rVert_2) \lVert u \rVert_2$. So $u \mapsto \int u' y$ extends to a bounded functional on $L^2$, and the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet) gives $\varphi \in L^2$ with $\int u' y = \int u \varphi$ for all $u \in X$. The choice $u = 1$ gives $\int \varphi = 0$. Let $q(x) = -\int_0^x \varphi$, so that $q \in H^1_0$ (@prop:hilb-h01) and $q' = -\varphi$. Integration by parts gives $\int u' q = \int u \varphi$, so $\int u' (y - q) = 0$ for all $u \in X$. The derivatives $u'$ fill $L^1$, so $y = q$ almost everywhere. For $y = q \in H^1_0$,
$$ f^*(A^* q) = \sup_{u \in X} \Big( \int u (-q') - \frac12 \lVert u - b \rVert_2^2 \Big) = \frac12 \lVert b - q' \rVert_2^2 - \frac12 \lVert b \rVert_2^2 , $$
since $X$ is dense in $L^2$ and the supremum over $L^2$ is attained at $u = b - q'$. Write $p = -q$. The dual problem is to maximize
$$ D(p) = \frac12 \lVert b \rVert_2^2 - \frac12 \lVert b + p' \rVert_2^2 \qquad (p \in H^1_0 , \ \lvert p \rvert \le \lambda) . $$ {#eq:frdl-tv-dual}
This is the continuous form of @eq:frdl-opening-dual, with $-p'$ in place of $D^{\mathsf T} p$. A direct computation, with $\int u p' = -\int u' p$, gives the identity
$$ P(u) - D(p) = \frac12 \lVert u - b - p' \rVert_2^2 + \int_0^1 \big( \lambda \lvert u' \rvert - u' p \big) . $$ {#eq:frdl-tv-gap}
Both terms are $\ge 0$. So $u$ and $p$ are optimal with no gap exactly when $u = b + p'$ and $u' p = \lambda \lvert u' \rvert$ almost everywhere.

The minimum of @eq:frdl-tv-primal can fail to exist. Let $b = 1$ on $(\frac12, 1)$ and $b = 0$ on $(0, \frac12)$, and let $\lambda < \frac14$. Take $p(x) = 2 \lambda x$ on $[0, \frac12]$ and $p(x) = 2 \lambda (1 - x)$ on $[\frac12, 1]$. Then $p \in H^1_0$, $\lvert p \rvert \le \lambda$, and $b + p'$ is the step $\bar u$ with the values $2 \lambda$ and $1 - 2\lambda$. A computation gives $D(p) = \lambda - 2 \lambda^2$. Continuous ramps $u_n \in X$ that rise from $2 \lambda$ to $1 - 2 \lambda$ on shrinking intervals around $\frac12$ have $\int \lvert u_n' \rvert = 1 - 4 \lambda$ and $u_n \to \bar u$ in $L^2$. So $P(u_n) \to 2 \lambda^2 + \lambda (1 - 4 \lambda) = \lambda - 2\lambda^2$. By weak duality the common value is $\lambda - 2\lambda^2$, and $p$ is a dual solution. A minimizer $u \in X$ would be $b + p' = \bar u$ almost everywhere, by @eq:frdl-tv-gap, and no continuous function is. The natural space here is that of functions of bounded variation.

## Optimal transport

Let $S$ and $T$ be compact metric spaces, $\mu$ and $\nu$ Borel probability measures on $S$ and $T$, and $c \in C(S \times T)$ a cost. A transport plan is a Borel probability measure $\pi$ on $S \times T$ with the marginals $\mu$ and $\nu$: $\pi(E \times T) = \mu(E)$ and $\pi(S \times F) = \nu(F)$ for Borel sets $E$ and $F$. The set $\Pi(\mu, \nu)$ of transport plans contains $\mu \otimes \nu$.

::: theorem thm:frdl-kantorovich (Kantorovich duality) {lean="none: Mathlib has no optimal transport in the version that this library uses"}
In this setting
$$ \min_{\pi \in \Pi(\mu, \nu)} \int c \, d\pi = \sup \Big\{ \int \varphi \, d\mu + \int \psi \, d\nu : \varphi \in C(S) , \ \psi \in C(T) , \ \varphi(s) + \psi(t) \le c(s, t) \Big\} , $$ {#eq:frdl-kantorovich}
and the minimum is attained.
:::

::: proof
Take $X = C(S) \times C(T)$ and $Z = C(S \times T)$ with the maximum norms, and $A(\varphi, \psi)(s, t) = \varphi(s) + \psi(t)$. Let $f(\varphi, \psi) = -\int \varphi \, d\mu - \int \psi \, d\nu$ and $g = \iota_{\{ w \le c \}}$. Then the right side of @eq:frdl-kantorovich is $-p$, with $p$ as in @thm:frdl-fenchel-rockafellar. The pair $\varphi_0 = \min c - 1$ and $\psi_0 = 0$ has $g = 0$ on the ball of radius $1$ around $A(\varphi_0, \psi_0)$, so $g$ is continuous there. Each feasible pair has $\int \varphi \, d\mu + \int \psi \, d\nu = \int (\varphi(s) + \psi(t)) \, d(\mu \otimes \nu) \le \max c$, so $p$ is finite. The theorem gives $\pi \in Z^*$ with $-f^*(A^* \pi) - g^*(-\pi) = p$.

The conjugate of $g$. Let $\gamma = -\pi$. If $\langle h, \gamma \rangle < 0$ for some $h \ge 0$, then $w = c - t h$ with $t \to \infty$ gives $g^*(\gamma) = +\infty$. Otherwise $\gamma$ is positive, $g^*(\gamma) = \langle c, \gamma \rangle$, and by @thm:rmk-riesz $\gamma$ is a finite positive Borel measure.

The conjugate of $f$. For a positive $\gamma$,
$$ f^*(A^* \pi) = \sup_{\varphi, \psi} \Big( \int \varphi \, d\mu - \int \varphi(s) \, d\gamma + \int \psi \, d\nu - \int \psi(t) \, d\gamma \Big) . $$
This is $0$ if $\int \varphi(s) \, d\gamma = \int \varphi \, d\mu$ and $\int \psi(t) \, d\gamma = \int \psi \, d\nu$ for all $\varphi$ and $\psi$, and $+\infty$ otherwise. With $\varphi = 1$, $\gamma$ has the mass $1$. For a closed $E \subseteq S$ the functions $\varphi_k = \max(0, 1 - k \operatorname{dist}(\cdot, E))$ decrease to $1_E$, so monotone convergence gives $\gamma(E \times T) = \mu(E)$. Finite Borel measures on a metric space that agree on the closed sets are equal, so the marginals of $\gamma$ are $\mu$ and, in the same way, $\nu$.

So the dual value of $\pi = -\gamma$ is $-\int c \, d\gamma$ for $\gamma \in \Pi(\mu, \nu)$, and $-\infty$ otherwise. The theorem says $p = \max_{\gamma \in \Pi(\mu, \nu)} \big( -\int c \, d\gamma \big)$, which is @eq:frdl-kantorovich.
:::

An optimal plan exists by the dual attainment in @thm:frdl-fenchel-rockafellar. Compactness gives it too: $\Pi(\mu, \nu)$ is weak-star closed in the weak-star compact unit ball of $C(S \times T)^*$ (@thm:wtop-alaoglu), and $\pi \mapsto \int c \, d\pi$ is weak-star continuous. For finite $S$ and $T$ the theorem is the transportation duality of C4 (@prop:lpsx-transport-dual).

Here is a case by hand. Let $S = T = \{ 0, 1, 2 \} \subseteq \mathbb{R}$ with $c(s, t) = \lvert s - t \rvert$, $\mu = (\frac12, \frac13, \frac16)$ and $\nu = (\frac16, \frac13, \frac12)$. The plan that moves $\frac16$ from $0$ to $0$, $\frac13$ from $0$ to $1$, $\frac13$ from $1$ to $2$ and $\frac16$ from $2$ to $2$ costs $\frac13 + \frac13 = \frac23$. The prices $\varphi(s) = -s$ and $\psi(t) = t$ satisfy $\varphi(s) + \psi(t) = t - s \le \lvert s - t \rvert$, and $\int \varphi \, d\mu + \int \psi \, d\nu = \big( {-\frac13} - \frac26 \big) + \big( \frac13 + 1 \big) = \frac23$. So both are optimal. On the support of the plan $t \ge s$, so $\varphi(s) + \psi(t) = c(s, t)$ there: the complementary slackness of @cor:frdl-optimality.

## The energy of an elastic bar

Let $a \in L^\infty(0, 1)$ with $a_0 \le a \le a_1$ for constants $0 < a_0 \le a_1$, and let $h \in L^2(0, 1)$. The equation $-(a u')' = h$ with $u(0) = u(1) = 0$ describes a bar with the stiffness $a$ under the load $h$. On $H^1_0$ the primal energy and, for the stresses $\sigma$ in $\Sigma_h = \{ \sigma \in H^1(0, 1) : -\sigma' = h \}$, the dual energy are
$$ E(v) = \int_0^1 \Big( \frac12 a v'^2 - h v \Big) , \qquad D(\sigma) = -\frac12 \int_0^1 \frac{\sigma^2}{a} . $$
Here $H^1(0, 1)$ is the space of absolutely continuous functions with a derivative in $L^2$, and each $\sigma \in \Sigma_h$ is $c - H$, with $H(x) = \int_0^x h$ and $c$ constant.

::: proposition prop:frdl-dirichlet-thomson (Dirichlet and Thomson principles) {lean="none: Mathlib has no space H01 of an interval in the version that this library uses"}
For all $v \in H^1_0$ and $\sigma \in \Sigma_h$,
$$ E(v) - D(\sigma) = \frac12 \int_0^1 \frac{(a v' - \sigma)^2}{a} . $$ {#eq:frdl-energy-gap}
There is a $\bar u \in H^1_0$ that minimizes $E$, and $\bar \sigma = a \bar u'$ lies in $\Sigma_h$ and maximizes $D$. So $\min E = \max D$.
:::

::: proof
Expand the square: the right side of @eq:frdl-energy-gap is $\frac12 \int a v'^2 - \int v' \sigma + \frac12 \int \sigma^2 / a$. Since $v(0) = v(1) = 0$, integration by parts gives $\int v' \sigma = -\int v \sigma' = \int h v$. This is the identity, and it gives $E \ge D$.

The form $\langle v, w \rangle_a = \int a v' w'$ is an inner product on $H^1_0$, with a norm $\lVert \cdot \rVert_a$ between $\sqrt{a_0}$ and $\sqrt{a_1}$ times the norm $\lVert v' \rVert_2$ of @prop:hilb-h01. So $H^1_0$ is a Hilbert space for it. The functional $v \mapsto \int h v$ is bounded, since $\lvert \int h v \rvert \le \lVert h \rVert_2 \lVert v \rVert_2 \le \lVert h \rVert_2 \lVert v' \rVert_2 / \sqrt 6$ by @prop:hilb-h01. The Riesz-Fréchet theorem gives $\bar u$ with $\int a \bar u' v' = \int h v$ for all $v \in H^1_0$. Then $E(v) = \frac12 \lVert v - \bar u \rVert_a^2 - \frac12 \lVert \bar u \rVert_a^2$, so $\bar u$ minimizes $E$.

Integration by parts gives $\int h v = -\int H v'$, so $\int (a \bar u' + H) v' = 0$ for all $v \in H^1_0$. The $v'$ are exactly the $w \in L^2$ with $\int w = 0$, so $a \bar u' + H$ is a constant $c$. Then $\bar \sigma = a \bar u' = c - H \in \Sigma_h$, and @eq:frdl-energy-gap gives $E(\bar u) = D(\bar \sigma)$. By $E \ge D$, $\bar \sigma$ maximizes $D$.
:::

This is a Fenchel-Rockafellar pair: $f(v) = -\int h v$ on $H^1_0$, $A v = v'$ into $L^2$, $g(w) = \frac12 \int a w^2$, $g^*(z) = \frac12 \int z^2 / a$ and $y = -\sigma$. The direct proof gives more.

::: corollary cor:frdl-error-bound (The gap is the sum of the errors) {lean="none: Mathlib has no space H01 of an interval in the version that this library uses"}
For all $v \in H^1_0$ and $\sigma \in \Sigma_h$,
$$ \frac12 \int_0^1 a (v' - \bar u')^2 + \frac12 \int_0^1 \frac{(\sigma - \bar \sigma)^2}{a} = E(v) - D(\sigma) . $$
:::

::: proof
Write $a v' - \sigma = a (v' - \bar u') - (\sigma - \bar \sigma)$ in @eq:frdl-energy-gap and expand. The cross term is $-\int (v' - \bar u') (\sigma - \bar \sigma)$. Here $\sigma - \bar \sigma$ is a constant, since both are in $\Sigma_h$, and $\int (v' - \bar u') = 0$, since $v - \bar u \in H^1_0$. So the cross term vanishes.
:::

So the gap, which anyone with $v$ and $\sigma$ can compute, is the sum of the two errors in their energy norms.

Take $a = 1 + x$ and $h = 1$. Then $(1 + x) \bar u' = c - x$, and $\bar u(1) = 0$ forces $c = 1/\ln 2 - 1$. So
$$ \bar u(x) = \frac{\ln(1 + x)}{\ln 2} - x , \qquad \bar \sigma(x) = \frac{1}{\ln 2} - 1 - x , \qquad E(\bar u) = -\frac12 \int_0^1 h \bar u = \frac{1}{2 \ln 2} - \frac34 \approx -0.028652 . $$
Try the hat $v$ with slope $\frac16$ up to $v(\frac12) = \frac{1}{12}$, and the stress $\sigma = \frac12 - x$. Then $E(v) = \frac{1}{72} \cdot \frac32 - \frac{1}{24} = -\frac{1}{48}$. The substitution $w = 1 + x$ gives $\int_0^1 (\frac12 - x)^2 / (1 + x) = \frac94 \ln 2 - \frac32$, so $D(\sigma) \approx -0.029791$. The gap is $\frac98 \ln 2 - \frac{37}{48} \approx 0.008957$. The two errors are $E(v) - E(\bar u) \approx 0.007819$ and $E(\bar u) - D(\sigma) \approx 0.001138$, and they add up to the gap (@fig:frdl-energy).

::: figure fig:frdl-energy {fig=c17-frdl-energy width=0.95}
The bar with $a = 1 + x$ and $h = 1$. (a) The solution $\bar u(x) = \ln(1 + x)/\ln 2 - x$ and the hat $v$ with $v(\frac12) = \frac{1}{12}$, both drawn ten times higher. (b) Along the segment from $v$ to $\bar u$ the primal energy falls to $E(\bar u)$, and along the segment from $\sigma = \frac12 - x$ to $\bar \sigma$ the dual energy rises to it. Both are drawn as $1000$ times their difference from $E(\bar u)$.
:::

::: check chk:frdl-applications
(a) In the transport example, why can the plan not move mass from $1$ to $0$ at the optimum? (b) In the bar with $a = 1 + x$ and $h = 1$, which constant $c$ makes $\sigma = c - x$ the best stress, and what is the gap for the hat $v$ and this $\sigma$?
:::
