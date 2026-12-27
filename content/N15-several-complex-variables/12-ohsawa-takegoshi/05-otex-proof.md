---
title: Proof of the extension theorem
---

We cut off the function $f(z')$ near the slice and correct the error with a function $u$ that is 0 on the slice. The weight is singular on the slice, so we first remove the slice from the domain. The next lemma puts it back.

::: lemma lem:otex-removable (The slice can be added again) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $S = \{ z \in \Omega : z_n = 0 \}$. Let $u \in L^2_{\mathrm{loc}}(\Omega)$, and let $\alpha$ be a $(0, 1)$-form with coefficients in $L^2_{\mathrm{loc}}(\Omega)$. If $\bar\partial u = \alpha$ on $\Omega \setminus S$ in the sense of distributions, then $\bar\partial u = \alpha$ on $\Omega$.
:::

::: proof
Let $\beta \in C^\infty_c(\Omega)$ with support $Q$. Let $\theta \in C^\infty(\mathbb{R})$ with $\theta = 0$ on $(-\infty, 1]$ and $\theta = 1$ on $[2, \infty)$, and let $\eta_\varepsilon(z) = \theta(\lvert z_n \rvert / \varepsilon)$. The function $\eta_\varepsilon \beta$ is a test function on $\Omega \setminus S$. So
$$ - \int_\Omega \alpha_j \, \eta_\varepsilon \, \beta \, d\lambda = \int_\Omega u \, \eta_\varepsilon \, \bar\partial_j \beta \, d\lambda + \int_\Omega u \, \beta \, \bar\partial_j \eta_\varepsilon \, d\lambda . $$
The last integrand is not 0 only on the set $Q_\varepsilon = \{ z \in Q : \varepsilon \le \lvert z_n \rvert \le 2 \varepsilon \}$, where $\lvert \bar\partial_j \eta_\varepsilon \rvert \le C / \varepsilon$. The measure of $Q_\varepsilon$ is at most $C' \varepsilon^2$. By the Cauchy-Schwarz inequality the last integral is at most
$$ \sup \lvert \beta \rvert \; \frac{C}{\varepsilon} \, \bigl( C' \varepsilon^2 \bigr)^{1/2} \Bigl( \int_{Q_\varepsilon} \lvert u \rvert^2 \, d\lambda \Bigr)^{1/2} \to 0 . $$
In the other two integrals $\eta_\varepsilon \to 1$ off $S$, and we use dominated convergence.
:::

The hypothesis $u \in L^2_{\mathrm{loc}}$ is needed. For $n = 1$ the function $1/z$ satisfies $\bar\partial u = 0$ off 0, but not on $\mathbb{C}$.

## The plan

The proof of @thm:otex-extension has five steps.

1. Pass to a smaller set $\Omega_0$ with a compact closure in $\Omega$ and to a smooth weight.
2. Put $t = - 2 G_D(z_n, 0)$, and use the weights $\varphi + 2 G_D + h_T(t)$ and $g_T(t)$ on $\Omega_0 \setminus S$. The form is $\alpha = \bar\partial \bigl( f(z') \chi_T(t) \bigr)$.
3. Solve $\bar\partial u = \alpha$ with @thm:otex-two-weight. The identity of Section 12.3 removes the factors on the left side.
4. Show that $u = 0$ on the slice. Then $F = f(z') \chi_T(t) - u$ is an extension.
5. Let $\Omega_0$ grow to $\Omega$ and the smooth weights decrease to $\varphi$.

In @fig:otex-cutoff the set where $\alpha$ is not 0 is a thin shell around the slice. It moves to the slice for $T \to \infty$.

::: figure fig:otex-cutoff {fig=n15-otex-cutoff width=0.95 panels=2}
Left: the function $\chi_T(t)$ for $T = 3$, which goes from 0 to 1 on a short interval. Right: the plane of $z_n$ for $D = \Delta$, where $t = - 2 \log \lvert z_n \rvert$. The form $\alpha$ is not 0 only on the shaded ring, and $f(z') \chi_T(t) = f(z')$ inside it.
:::

## The five steps

::: proof thm:otex-extension
Write $G(z_n) = G_D(z_n, 0)$, $c = c_D(0)$ and $R = \sup_{D} \lvert z_n \rvert$.

**Step 1: smaller sets.** Let $\varphi = -\infty$ on some components of $\Omega$. There $f = 0$ on the slice, because $I < \infty$ and $f$ is continuous, and we take $F = 0$. The union of the other components is pseudoconvex by part 1 of @prop:plsh-operations. So we may assume that $\varphi \ne -\infty$ on each component. Let $p$ be the function of @thm:plsh-exhaustion and $\Omega_m = \{ p < m \}$. This set is pseudoconvex, and its closure lies in the compact set $\{ p \le m \} \subset \Omega$. As in the proof of @thm:dbar-singular there are $\varepsilon_1 > \varepsilon_2 > \cdots \to 0$ such that the mollified function $\varphi_{\varepsilon_m}$ is smooth and plurisubharmonic near $\{ p \le m \}$. We put
$$ \varphi_m = \varphi_{\varepsilon_m} + \frac{\lvert z \rvert^2}{m} . $$
These functions are smooth with a positive definite Levi form near $\{ p \le m \}$, and they decrease to $\varphi$. We claim: *for each $m$ there is $F_m \in \mathcal{O}(\Omega_m)$ with $F_m(z', 0) = f(z')$ on the slice of $\Omega_m$ and*
$$ \int_{\Omega_m} \lvert F_m \rvert^2 e^{-\varphi_m} \, d\lambda \le \frac{\pi}{c^2} \, I + \frac1m . $$ {#eq:otex-claim}
Steps 2 to 4 prove the claim for a fixed $m$. We write $\Omega_0$ for $\Omega_m$, $\varphi_0$ for $\varphi_m$ and $Q = \{ p \le m \}$.

**Step 2: weights and form.** Let $S = \{ z_n = 0 \}$. The set $\Omega_0 \setminus S$ is the preimage of $D \setminus \{0\}$ under $z \mapsto z_n$, so it is pseudoconvex by part 4 of @prop:plsh-operations. On it $t = -2 G(z_n)$ is smooth. The values $z_n$ of $z \in Q$ form a compact subset of $D$. There $G$ has a negative maximum, so $t \ge t_0$ for some $t_0 > 0$. The sets $\{ t = T \}$ are disjoint for different $T$, so only countably many of them have positive measure. We avoid these numbers $T$. Let
$$ \Phi = \varphi_0 + 2 G(z_n) + h_T(t) , \qquad \psi = g_T(t) . $$ {#eq:otex-weights}
Then $\psi$ is bounded, since $g_T$ is bounded on $[t_0, \infty)$, and $\bar\partial \psi = g_T'(t) \, \bar\partial t$ almost everywhere.

*The Levi form.* The functions $G(z_n)$ and $t$ are harmonic in $z_n$, so their Levi forms are 0. By @eq:plsh-levi-chi
$$ L_\Phi(z; w) = L_{\varphi_0}(z; w) + h_T''(t) \, \Bigl\lvert \sum_{j=1}^n \partial_j t \; w_j \Bigr\rvert^2 . $$
It is positive definite because $h_T'' \ge 0$. By @lem:dbar-levi-norm this gives
$$ \lvert \bar\partial t \rvert_\Phi^2 \le \frac{1}{h_T''(t)} \qquad \text{where } h_T''(t) > 0 . $$ {#eq:otex-dt}
So for $t < T$ we have $\lvert \bar\partial \psi \rvert_\Phi^2 \le (g')^2 / h'' < 1$ by @lem:otex-ode. For $t > T$ we have $\bar\partial \psi = 0$.

*The form.* By part 1 of @prop:otex-green $\lvert z_n \rvert \le R e^{G} = R e^{-t/2}$. So the points of $Q$ with $t \ge T$ satisfy $\lvert z_n \rvert \le \varrho_T = R e^{-T/2}$. Let $\delta > 0$ be less than the distance from $Q$ to the complement of $\Omega$. If $\varrho_T < \delta$, then $(z', 0) \in \Omega$ for these points. Let $Q'$ be the set of all $z'$ that belong to points of $Q$ with $\lvert z_n \rvert \le \delta$. It is a compact subset of $\Omega'$. So the function
$$ f_T(z) = f(z') \, \chi_T(t) \ \text{ for } t > T , \qquad f_T(z) = 0 \ \text{ for } t \le T , $$
is smooth on $\Omega_0$. On $S$ we put $t = \infty$ and $\chi_T = 1$. Let $\alpha = \bar\partial f_T$. On $\Omega_0 \setminus S$ we have $\alpha = f(z') \, \chi_T'(t) \, \bar\partial t$. So $\alpha = 0$ near $S$, and $\alpha \ne 0$ only for $T < t < T + 1$, where $\bar\partial \psi = 0$.

**Step 3: the estimate.** *The right side.* On $\Omega_0 \setminus S$ we have
$$ e^{2\psi - \Phi} = e^{2 g_T(t) - h_T(t) + t} \, e^{-\varphi_0} . $$ {#eq:otex-factor}
By @eq:otex-dt the right side of @eq:otex-two-weight is at most
$$ E_T = \int_{\{ T < t < T + 1 \} \cap \Omega_0} \lvert f(z') \rvert^2 e^{-\varphi_0(z)} \, B(t) \, e^t \, d\lambda(z) , \qquad B = \frac{(\chi_T')^2}{h_T''} \, e^{2 g(T) - h_T} . $$
Let $J(\zeta)$ be the integral of $\lvert f(z') \rvert^2 e^{-\varphi_0(z', \zeta)}$ over the set of all $z'$ with $(z', \zeta) \in \Omega_0$. By Tonelli's theorem
$$ E_T \le \sup_{\lvert \zeta \rvert \le \varrho_T} J(\zeta) \cdot \int_{\{ T < t < T + 1 \} \cap D} B(t) \, e^{t} \, d\lambda(z_n) . $$ {#eq:otex-split}

*The first factor.* For $\lvert \zeta \rvert \le \delta$ the integrand of $J(\zeta)$ is 0 outside $Q'$ and bounded by one number. For $\zeta \to 0$ its upper limit at $z'$ is at most $\lvert f(z') \rvert^2 e^{-\varphi_0(z', 0)}$, and it is 0 if $(z', 0) \notin Q$, because $Q$ is closed. By Fatou's lemma for upper limits (with the constant bound on $Q'$)
$$ \limsup_{\zeta \to 0} J(\zeta) \le \int_{\Omega'} \lvert f(z') \rvert^2 e^{-\varphi(z', 0)} \, d\lambda(z') = I , $$
since $\varphi_0 \ge \varphi$.

*The second factor.* By part 3 of @prop:otex-green $G(\zeta) = \log \lvert \zeta \rvert + H(\zeta)$ near 0 with $H$ harmonic and $e^{H(0)} = c$. Let $\ell$ be holomorphic near 0 with $\operatorname{Re} \ell = H$. The function $\omega = \zeta e^{\ell(\zeta)}$ has $\lvert \omega'(0) \rvert = c$, so it has a holomorphic inverse $\zeta(\omega)$ near 0, and $\lvert \omega \rvert = e^{G} = e^{-t/2}$. In the coordinate $\omega$ the second factor is, for large $T$,
$$ \int B(t) \, \lvert \omega \rvert^{-2} \, \lvert \zeta'(\omega) \rvert^2 \, d\lambda(\omega) \le \sup_{\lvert \omega \rvert \le e^{-T/2}} \lvert \zeta'(\omega) \rvert^2 \cdot \pi \int_T^{T + 1} B(t) \, dt . $$ {#eq:otex-polar}
Here we used polar coordinates with $\lvert \omega \rvert = \varrho = e^{-t/2}$, so $2 \pi \varrho^{-2} \varrho \, d\varrho$ becomes $\pi \, dt$. By @eq:otex-tail the last integral is at most 1. The supremum tends to $\lvert \zeta'(0) \rvert^2 = c^{-2}$. Together
$$ \limsup_{T \to \infty} E_T \le \frac{\pi}{c^2} \, I . $$ {#eq:otex-limit}

*The left side.* By @thm:otex-two-weight there is $u$ on $\Omega_0 \setminus S$ with $\bar\partial u = \alpha$ and
$$ \int_{\Omega_0 \setminus S} \lvert u \rvert^2 \bigl( 1 - \lvert \bar\partial \psi \rvert_\Phi^2 \bigr) \, e^{2 g_T(t) - h_T(t) + t} \, e^{-\varphi_0} \, d\lambda \le E_T . $$ {#eq:otex-left}
For $t < T$ the factor of $\lvert u \rvert^2 e^{-\varphi_0}$ is at least 1 by @eq:otex-ode. For $t > T$ it is $e^{2 g(T) - h_T(t) + t}$, and this is at least 1 by part 2 of @lem:otex-tail. So
$$ \int_{\Omega_0} \lvert u \rvert^2 e^{-\varphi_0} \, d\lambda \le E_T . $$ {#eq:otex-u-bound}

**Step 4: the extension.** The weight $\varphi_0$ is bounded on $\Omega_0$, so $u \in L^2(\Omega_0)$. By @lem:otex-removable $\bar\partial u = \alpha$ on all of $\Omega_0$. The form $\alpha$ is smooth. By part 1 of @thm:dbar-smooth we may take $u \in C^\infty(\Omega_0)$.

*The value on the slice.* For $t > T + 1$ the function $h_T$ is constant. So @eq:otex-left says that $\int \lvert u \rvert^2 e^{t} \, d\lambda < \infty$ over this set. Near $S$ the number $e^t = e^{-2 G(z_n)}$ is at least $C \lvert z_n \rvert^{-2}$ with $C > 0$. The integral of $\lvert z_n \rvert^{-2}$ over each neighborhood of a point of $S$ is infinite, as polar coordinates in $z_n$ show. By @lem:dbar-vanish $u = 0$ on $S \cap \Omega_0$.

Let $F = f_T - u$. Then $\bar\partial F = 0$, so $F$ is holomorphic on $\Omega_0$, and $F(z', 0) = f(z')$ on the slice. The function $f_T$ is bounded by one number for all $T$, and it is 0 for $\lvert z_n \rvert > \varrho_T$. So $\int_{\Omega_0} \lvert f_T \rvert^2 e^{-\varphi_0} \, d\lambda \to 0$ for $T \to \infty$. With @eq:otex-u-bound and @eq:otex-limit we see that $F$ satisfies @eq:otex-claim for large $T$.

**Step 5: the limit.** Fix $b$ and $l \ge b$. For $m \ge l$ we have $\varphi_m \le \varphi_l$ on $\Omega_b$. So @eq:otex-claim gives
$$ \int_{\Omega_b} \lvert F_m \rvert^2 e^{-\varphi_l} \, d\lambda \le \frac{\pi}{c^2} \, I + \frac1m \qquad \text{for } m \ge l . $$
The weight $\varphi_l$ is bounded on $\Omega_b$. By @eq:hsev-l2-bound the functions $F_m$ are bounded on each compact subset of $\Omega_b$. By @thm:hsev-montel and a diagonal choice, a subsequence converges locally uniformly on $\Omega$ to some $F \in \mathcal{O}(\Omega)$, and $F(z', 0) = f(z')$ on $\Omega'$. By @thm:mct-fatou the integral of $\lvert F \rvert^2 e^{-\varphi_l}$ over $\Omega_b$ is at most $\frac{\pi}{c^2} I$. Now let $l \to \infty$ with @thm:mct-monotone, and then $b \to \infty$.
:::

## From a point

::: corollary cor:otex-point (Extension from a point) {lean="none: not in Mathlib"}
Let $\Omega \subset \mathbb{C}^n$ be bounded and pseudoconvex, and let $R > 0$ with $\lvert z - w \rvert \le R$ for all $z, w \in \Omega$. Let $\varphi \in \operatorname{PSH}(\Omega)$ and $a \in \Omega$ with $\varphi(a) > -\infty$. Then there is $F \in \mathcal{O}(\Omega)$ with
$$ F(a) = 1 \qquad \text{and} \qquad \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le (\pi R^2)^n \, e^{-\varphi(a)} . $$ {#eq:otex-point}
:::

::: proof
We may take $a = 0$. For $0 \le k \le n$ let $\Omega^{(k)}$ be the set of all $x \in \mathbb{C}^k$ with $(x, 0) \in \Omega$, and $\varphi^{(k)}(x) = \varphi(x, 0)$. By part 4 of @prop:plsh-operations $\Omega^{(k)}$ is pseudoconvex, and $\varphi^{(k)}$ is plurisubharmonic. Since $0 \in \Omega$ and $\Omega$ is open, each coordinate of a point of $\Omega$ is less than $R$ in absolute value. So $\Omega^{(k)} \subseteq \mathbb{C}^{k-1} \times D(0, R)$ for $k \ge 1$. We start with the value 1 on the point $\Omega^{(0)}$, where the integral is $e^{-\varphi(0)}$. We extend $n$ times with @thm:otex-extension, from $\Omega^{(k-1)}$ to $\Omega^{(k)}$. By @ex:otex-disc each step costs the factor $\pi R^2$.
:::

The slices $\Omega^{(k)}$ need not be connected, and $\varphi^{(k)}$ can be $-\infty$ on some of their components. The theorem allows both.

::: example ex:otex-centers (The constants at the center)
For $\varphi = 0$ and a Reinhardt set $\Omega$ that contains $0$ and is star-shaped about 0, the best $F$ with $F(0) = 1$ is the constant 1, by a mean over rotations as in @ex:otex-ball. So the least square norm is the volume.

Three examples have $\lvert z_j \rvert < 1$ for all coordinates, so the proof above gives the bound $\pi^n$ with $D = \Delta$ in each step. For $\Delta$ the volume is $\pi$, and the bound is sharp. For $B_2$ it is $\frac{\pi^2}{2} = 4.935$, and the bound is $\pi^2 = 9.870$. For the ellipsoid $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$ of @ex:berg-ellipsoid it is $\frac23 \pi^2 = 6.580$.
:::

::: check chk:otex-proof
1. Why can we not apply @thm:otex-two-weight on $\Omega_0$ itself with the weight $\Phi$?
2. Which property of $h_T$ gives $u = 0$ on the slice?
3. Where in the proof does the number $c_D(0)$ enter?
4. Let $\Omega = \Delta^n$, $\varphi = 0$ and $a = 0$. Compare the bound of @cor:otex-point with the least possible number.
:::
