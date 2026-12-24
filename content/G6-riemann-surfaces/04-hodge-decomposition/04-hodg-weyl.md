---
title: Weyl's lemma
---

An element $\xi$ of $L^2(X)$ has no values, but it has a pairing $\langle \xi, \varphi \rangle$ with each $\varphi \in A^1_c(X)$. If $\varphi$ is a bump form near a point, the pairing is a weighted average of $\xi$ near this point. We show that for $\xi \in \mathcal{H}(X)$ these averages form a harmonic differential, and that this differential is $\xi$.

::: theorem thm:hodg-weyl (Weyl's lemma) {lean="none: Mathlib has no lemma of Weyl that a weakly harmonic function is smooth"}
Let $X$ be a Riemann surface, $U \subseteq X$ open, and $\xi \in L^2(X)$ with

$$ \langle \xi, df \rangle = 0 \quad \text{and} \quad \langle \xi, \star df \rangle = 0 \qquad \text{for all } f \in C^\infty_c(U) . $$ {#eq:hodg-weak}

Then $\xi$ is a harmonic differential $\omega$ on $U$. If $U = X$, then $\| \omega \| < \infty$ and $\omega = \xi$ in $L^2(X)$.
:::

This is **Weyl's lemma** for differentials. The equations @eq:hodg-weak make sense without derivatives of $\xi$. By @prop:hodg-orthogonal they are the weak form of $d \star \xi = 0$ and $d \xi = 0$. The conclusion is that $\xi$ is smooth.

## Averages in a chart

Let $z = x + iy$ be a chart at a point of $U$ that maps an open set $D \subseteq U$ onto the disc $|z| < R$. We write points of $D$ as complex numbers, $w = u + iv$ for the centre of an average, and $dA$ for the area $dx \, dy$. Let $\rho \colon \mathbb{C} \to [0, \infty)$ be smooth and radial, that is, a function of $|z|$, with $\rho(z) = 0$ for $|z| \ge 1$ and $\int \rho \, dA = 1$. A multiple of a smooth step in $|z|^2$ is such a function (@lem:pou-step). For $\varepsilon > 0$ let $\rho_\varepsilon(z) = \varepsilon^{-2} \rho(z / \varepsilon)$. It is $0$ for $|z| \ge \varepsilon$, and its integral is $1$.

For $|w| < R - \varepsilon$ the function $z \mapsto \rho_\varepsilon(z - w)$ has compact support in $D$. Put

$$ P_\varepsilon(w) = \langle \xi, \, \rho_\varepsilon(z - w) \, dx \rangle , \qquad Q_\varepsilon(w) = \langle \xi, \, \rho_\varepsilon(z - w) \, dy \rangle . $$ {#eq:hodg-averages}

If $\xi$ is a smooth form $P \, dx + Q \, dy$ on $D$, then $P_\varepsilon(w) = \int \rho_\varepsilon(z - w) P(z) \, dA(z)$, the average of $P$ over a disc of radius $\varepsilon$ with the weight $\rho_\varepsilon$. @fig:hodg-mollify shows such averages.

::: figure fig:hodg-mollify {fig=g6-hodg-mollify width=0.95}
Averages with a radial weight, drawn along a line. (a) The weights $\rho_\varepsilon$ for $\varepsilon = 0.5$, $0.7$ and $1$. (b) The averages of a rough function (dashed) for $\varepsilon = 0.25$ (blue) and $0.6$ (orange). They are smooth, and they change with $\varepsilon$. (c) The averages of the harmonic function $\operatorname{Re}(z^3 - z)$ for the same two radii lie on the function itself, by the mean value theorem.
:::

We use one fact about norms. Let $\varphi_n$ and $\varphi$ be smooth forms with supports in one compact set $K \subseteq D$, and let the coefficients of $\varphi_n$ converge uniformly to those of $\varphi$. Then $\| \varphi_n - \varphi \|^2$ is at most the area of $K$ in the chart times $\sup (|a_n - a|^2 + |b_n - b|^2)$, where $a_n, b_n$ and $a, b$ are the coefficients. So $\varphi_n \to \varphi$ in norm, and $\langle \xi, \varphi_n \rangle \to \langle \xi, \varphi \rangle$ by Cauchy-Schwarz. Two uses of it are:

- *Derivatives.* The difference quotients in $u$ and $v$ of $\rho_\varepsilon(z - w)$ converge to its partial derivatives uniformly in $z$, by Taylor's formula with bounded second derivatives. For $w$ near $w_0$ all supports lie in one compact subset of $D$. So $P_\varepsilon$ and $Q_\varepsilon$ can be differentiated under the pairing. This can be repeated, so they are smooth. Since $\partial_u \rho_\varepsilon(z - w) = - (\partial_x \rho_\varepsilon)(z - w)$, for example $\partial_u P_\varepsilon(w) = - \langle \xi, (\partial_x \rho_\varepsilon)(z - w) \, dx \rangle$.
- *Integrals.* Let $c(w)$ be continuous with compact support in $|w| < R - \varepsilon$. The Riemann sums over $w$ of $\int c(w) \rho_\varepsilon(z - w) \, dA(w)$ converge uniformly in $z$. So a real function $c$ can be taken under the pairing: $\int c(w) P_\varepsilon(w) \, dA(w) = \langle \xi, \int c(w) \rho_\varepsilon(z - w) \, dA(w) \, dx \rangle$. A complex $c$ comes out of the second slot as $\bar c$.

## The proof

::: proof
*Step 1: $P_\varepsilon$ and $Q_\varepsilon$ are harmonic.* Fix $w$ and take $f(z) = \rho_\varepsilon(z - w)$, a function in $C^\infty_c(D)$. Then $df = f_x \, dx + f_y \, dy$ and $\star df = - f_y \, dx + f_x \, dy$. By the rule for derivatives, @eq:hodg-weak becomes
$$ 0 = \langle \xi, df \rangle = - (\partial_u P_\varepsilon + \partial_v Q_\varepsilon)(w) , \qquad 0 = \langle \xi, \star df \rangle = (\partial_v P_\varepsilon - \partial_u Q_\varepsilon)(w) . $$ {#eq:hodg-averaged-equations}
By @eq:hodg-harmonic-chart the form $P_\varepsilon \, du + Q_\varepsilon \, dv$ is a harmonic differential on $|w| < R - \varepsilon$. In particular $P_\varepsilon$ and $Q_\varepsilon$ are harmonic functions.

*Step 2: they do not depend on $\varepsilon$.* Let $h$ be harmonic on $|z| < r$ and $|w| < r - \delta$. In polar coordinates about $w$, the weight $\rho_\delta$ is constant on circles, and the mean of $h$ over each circle is $h(w)$ by @thm:harm-mean-value. So
$$ \int \rho_\delta(z - w) \, h(z) \, dA(z) = h(w) . $$ {#eq:hodg-reproduce}
Let $\varepsilon, \delta > 0$ and $|w| < R - \varepsilon - \delta$. Apply this to $h = P_\varepsilon$ and use the rule for integrals:
$$ P_\varepsilon(w) = \int \rho_\delta(z' - w) \, P_\varepsilon(z') \, dA(z') = \Big\langle \xi, \int \rho_\delta(z' - w) \, \rho_\varepsilon(z - z') \, dA(z') \; dx \Big\rangle . $$
The substitution $z' \mapsto z + w - z'$ shows that the inner integral does not change when $\varepsilon$ and $\delta$ are exchanged. So $P_\varepsilon(w) = P_\delta(w)$, and in the same way $Q_\varepsilon(w) = Q_\delta(w)$.

For $|w| < R$ let $P(w)$ and $Q(w)$ be the common values for all $\varepsilon < (R - |w|)/2$. For $r < R$, $P = P_\varepsilon$ and $Q = Q_\varepsilon$ on $|w| < r$ for each $\varepsilon < (R - r)/2$. So $\omega = P \, dx + Q \, dy$ is a harmonic differential on $D$, by Step 1.

*Step 3: $\xi$ is $\omega$ on $D$.* Let $\varphi = a \, dx + b \, dy$ be smooth with support in $|z| \le r < R$, and let $\varepsilon < (R - r)/2$. By the rule for integrals,
$$ \int_D \omega \wedge \star \bar\varphi = \int (P_\varepsilon \bar a + Q_\varepsilon \bar b) \, dA = \langle \xi, \varphi_\varepsilon \rangle , \quad \varphi_\varepsilon(z) = \int \rho_\varepsilon(z - w) \big( a(w) \, dx + b(w) \, dy \big) \, dA(w) . $$
The coefficients of $\varphi_\varepsilon$ are averages of $a$ and $b$ over discs of radius $\varepsilon$. As $\varepsilon \to 0$ they converge uniformly to $a$ and $b$, which are uniformly continuous, and all supports lie in $|z| \le (R + r)/2$. So $\langle \xi, \varphi_\varepsilon \rangle \to \langle \xi, \varphi \rangle$. The left side does not depend on $\varepsilon$, so $\langle \xi, \varphi \rangle = \int_D \omega \wedge \star \bar\varphi$.

*Step 4: from discs to $U$.* The discs $D$ cover $U$. By Step 3, $\xi$ is smooth on each of them, so by the remark after @lem:hodg-embed it is a smooth form $\omega$ on $U$, and $\omega$ is harmonic on each disc.

*Step 5: the norm.* Let $U = X$, and let $\chi \colon X \to [0, 1]$ be smooth with compact support. Then $\chi^2 \omega \in A^1_c(X)$ and
$$ \| \chi \omega \|^2 = \int_X \omega \wedge \star \overline{\chi^2 \omega} = \langle \xi, \chi^2 \omega \rangle \le \| \xi \| \, \| \chi^2 \omega \| \le \| \xi \| \, \| \chi \omega \| . $$
So $\| \chi \omega \| \le \| \xi \|$ for all $\chi$. For each $\chi'$ in @eq:hodg-norm there is a $\chi$ with $\chi = 1$ on the support of $\chi'$, so $\int \chi' \, \omega \wedge \star \bar\omega \le \| \chi \omega \|^2 \le \| \xi \|^2$, and $\| \omega \| < \infty$. By @lem:hodg-embed $\omega$ is an element of $L^2(X)$ with the same pairings as $\xi$, so it is $\xi$. This step uses only that $\xi$ is smooth on $X$, so it holds for each such $\xi$.
:::

So $\mathcal{H}(X)$ is the space of the harmonic differentials of finite norm. On a compact surface it is the space of all harmonic differentials.

## The other two parts

The projections of a smooth form to $E$ and $E^\star$ are also smooth. For this we solve the equation $\Delta u = \kappa$ in a chart, where $\Delta u = u_{xx} + u_{yy}$.

::: lemma lem:hodg-poisson (The logarithmic potential) {lean="none: Mathlib has no theorem on the Laplacian of the logarithmic potential and no identity of Green in the plane"}
Let $\kappa \colon \mathbb{C} \to \mathbb{C}$ be smooth with compact support. Then

$$ u(z) = \frac{1}{2 \pi} \int_{\mathbb{C}} \log |w| \; \kappa(z + w) \, dA(w) $$ {#eq:hodg-log-potential}

is a smooth function on $\mathbb{C}$ with $\Delta u = \kappa$.
:::

::: proof
In polar coordinates $w = s e^{i \theta}$ and $dA = s \, ds \, d\theta$, so
$$ u(z) = \frac{1}{2 \pi} \int_0^{2 \pi} \int_0^{\infty} (s \log s) \, \kappa(z + s e^{i \theta}) \, ds \, d\theta . $$
The function $s \log s$ is continuous on $[0, \infty)$ with the value $0$ at $0$, and for $z$ in a bounded set the integrand is $0$ for all large $s$. So we may differentiate under the integral as often as we like (@lem:li-differentiate-under), and $\Delta u$ is the same integral with $\Delta \kappa$ in place of $\kappa$. Fix $z$, and let $m(s) = \frac{1}{2 \pi} \int_0^{2 \pi} \kappa(z + s e^{i \theta}) \, d\theta$. In polar coordinates $\Delta = \partial_s^2 + \frac{1}{s} \partial_s + \frac{1}{s^2} \partial_\theta^2$, and the last term has the mean $0$ over $\theta$. So the mean of $\Delta \kappa$ over the circle is $m'' + m'/s = (s m')'/s$, and
$$ \Delta u(z) = \int_0^\infty \log s \; (s m'(s))' \, ds = \Big[ s \log s \; m'(s) \Big]_0^\infty - \int_0^\infty m'(s) \, ds = 0 + m(0) = \kappa(z) . $$
Here $m$ is $0$ for large $s$, and $m'$ is bounded near $0$.
:::

::: proposition prop:hodg-smooth-parts (The parts of a smooth form) {lean="none: the proof needs the lemma of Weyl and the square integrable forms on a surface, which Mathlib does not have"}
Let $\xi \in L^2(X)$ have the parts $e \in E$, $e^\star \in E^\star$ and $h \in \mathcal{H}(X)$. If $\xi$ is a smooth form $\omega$ on an open set $U$, then $e$ and $e^\star$ are smooth on $U$. There $de = 0$, $d \star e^\star = 0$, $d \star e = d \star \omega$ and $d e^\star = d\omega$.
:::

::: proof
Let $D \subseteq U$ be a chart disc and $D' \subseteq D$ a smaller concentric disc with $\overline{D'} \subseteq D$. Take $\psi \in C^\infty_c(D)$ with $\psi = 1$ on $D'$, and write $d \star \omega = \kappa \, dx \wedge dy$ on $D$. By @lem:hodg-poisson there is a smooth $u$ on $D$ with $\Delta u = \psi \kappa$, so $d \star du = d \star \omega$ on $D'$. The form $\psi \, du$ is in $A^1_c(X)$. We apply @thm:hodg-weyl to $e - \psi \, du$ on $D'$. Let $f \in C^\infty_c(D')$. Since $e^\star$ and $h$ are orthogonal to $df$, @eq:hodg-by-parts gives
$$ \langle e, df \rangle = \langle \xi, df \rangle = - \int \bar f \, d \star \omega = - \int \bar f \, d \star du = \langle \psi \, du, df \rangle . $$
Also $\langle e, \star df \rangle = 0$, and $\langle \psi \, du, \star df \rangle = - \int \bar f \, d(du) = 0$. So $e - \psi \, du$ is a harmonic differential on $D'$, and $e$ is smooth on $D'$ with $de = 0$ and $d \star e = d \star du = d \star \omega$.

The star maps $\xi$ to $\star \xi$, whose part in $E$ is $\star e^\star$. So $\star e^\star$ is smooth on $U$ with $d \star e^\star = 0$ and $d \star \star e^\star = d \star \star \omega$, that is, $d e^\star = d\omega$.
:::

::: check chk:hodg-weyl
1. In Step 1, what happens to $P_\varepsilon$ and $Q_\varepsilon$ if only the first equation of @eq:hodg-weak holds?
2. Where does Step 2 use that $\rho$ is radial?
3. Check @lem:hodg-poisson at a point: let $\kappa$ depend only on $|z|$. Express $u(0)$ by an integral over $s$. What is the sign of $u(0)$ if $\kappa \ge 0$ has its support in $|z| < 1$ and is not identically $0$?
:::
