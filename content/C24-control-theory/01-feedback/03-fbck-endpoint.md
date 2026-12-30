---
title: How the end depends on the control
---

For $x' = u x$ with $x(0) = \xi$ the end is $x(T) = \xi e^{\int_0^T u}$. If two controls differ by $1$ on an interval of length $\varepsilon$ and agree elsewhere, their ends differ at most by the factor $e^{\varepsilon}$. So the end depends on the integral distance $\varepsilon$ of the controls, not on their largest distance $1$, at least under one common bound. @fig:fbck-needle shows this for another system. How does the end depend on the start and on the control, and when does it have a derivative?

::: figure fig:fbck-needle {fig=c24-fbck-needle width=0.9}
The system $x' = -x + u$ from $x(0) = 1$. Left: the control $\bar u = 0$ and a control $u_\varepsilon$ equal to $1$ on $(0.7, 1]$ and to $0$ elsewhere. Right: the two solutions. The controls are $1$ apart on the short interval, and the solutions end $0.035$ apart at $T = 3$.
:::

## Grönwall's inequality with an integrable factor

::: lemma lem:fbck-gronwall (Grönwall's inequality with an integrable factor) {lean="none: no Lean tie is planned"}
Let $T \ge 0$, let $z \ge 0$ be continuous on $[0, T]$, let $\beta \ge 0$ be integrable on $[0, T]$, and let $\alpha \ge 0$ be a number. If
$$ z(t) \le \alpha + \int_0^t \beta(s) z(s) \, ds \qquad \text{for all } t \in [0, T] , $$
then $z(t) \le \alpha \exp \int_0^t \beta$ for all $t \in [0, T]$.
:::

::: proof
For $T = 0$ the claim is the hypothesis. Let $T > 0$, $w(t) = \alpha + \int_0^t \beta z$ and $b(t) = \int_0^t \beta$. By @thm:ldiff-ftc, $w$ is absolutely continuous with $w' = \beta z \le \beta w$ almost everywhere, since $z \le w$. The function $e^{-b}$ is absolutely continuous, since $|e^{-b(t)} - e^{-b(t')}| \le |b(t) - b(t')|$, and its derivative is $-\beta e^{-b}$ almost everywhere. So $v = w e^{-b}$ is absolutely continuous with $v' = (w' - \beta w) e^{-b} \le 0$ almost everywhere. By part 2 of @thm:ldiff-ftc, $v(t) \le v(0) = \alpha$. Hence $z \le w \le \alpha e^{b}$.
:::

This extends the [[gronwall-inequality|Grönwall inequality]] of @thm:dep-gronwall, which has continuous functions.

## Continuity in the control

::: proposition prop:fbck-continuity (The end depends continuously on the control) {lean="none: no Lean tie is planned"}
Let $x' = f(x, u)$ be a control system with $U = \mathbb{R}^m$, and let $T > 0$ and $r > 0$. Let $u$ and $u_k$, for $k \ge 1$, be measurable maps $[0, T] \to \mathbb{R}^m$ with $|u| \le r$ and $|u_k| \le r$ almost everywhere, and with $\int_0^T |u_k - u| \to 0$. Let $x$ be a solution of $x' = f(x, u)$ on $[0, T]$ with $x(0) = x^0$. Let $x_k^0 \in X$ with $x_k^0 \to x^0$, and let $x_k$ be the maximal solution of $x' = f(x, u_k)$ on $[0, T]$ with $x_k(0) = x_k^0$. Then $x_k$ lives on all of $[0, T]$ for each large $k$, and $\max_{[0, T]} |x_k - x| \to 0$.
:::

::: proof
Let $K = x([0, T])$. Take $\rho$, $K_\rho$ and $L$ as in Step 1 of the proof of @thm:fbck-caratheodory, with this $K$ and this $r$, and let $M_0$ be the maximum of $|f|$ on $K \times \overline{B}(0, r)$.

First, $\delta_k = \int_0^T |f(x(s), u_k(s)) - f(x(s), u(s))| \, ds \to 0$. Indeed, let $\varepsilon > 0$. The function $f$ is uniformly continuous on the compact set $K \times \overline{B}(0, r)$, so there is an $\eta > 0$ with $|f(y, v) - f(y, w)| \le \varepsilon$ for $y \in K$, $|v|, |w| \le r$ and $|v - w| < \eta$. The set $E_k$ where $|u_k - u| \ge \eta$ has a measure of at most $\frac1\eta \int_0^T |u_k - u|$. Almost everywhere, the integrand of $\delta_k$ is at most $\varepsilon$ off $E_k$ and at most $2 M_0$ on $E_k$. So
$$ \delta_k \le \varepsilon T + \frac{2 M_0}{\eta} \int_0^T |u_k - u| , $$
and $\delta_k < \varepsilon (T + 1)$ for large $k$.

Let $J_k$ be the interval of $x_k$, let $z_k = |x_k - x|$ on $J_k$, and let $k$ be so large that $z_k(0) < \rho$. Let $\tau_k$ be the supremum of the $t \in J_k$ with $z_k \le \rho$ on $[0, t]$, the first exit time from the tube. For $t \in J_k$ with $t < \tau_k$, @eq:fbck-integral-form and @eq:fbck-lipschitz with $\xi = x(s)$ give
$$ z_k(t) \le |x_k^0 - x^0| + \delta_k + \int_0^t L z_k(s) \, ds . $$
By @lem:fbck-gronwall, $z_k(t) \le \varepsilon_k = (|x_k^0 - x^0| + \delta_k) e^{L T}$. Let $k$ be so large that $\varepsilon_k < \rho / 2$.

Suppose first that $\tau_k \in J_k$. Then $z_k(\tau_k) \le \varepsilon_k < \rho$ by continuity. If $\tau_k < T$, then $J_k$ contains times after $\tau_k$, since $J_k$ is relatively open in $[0, T]$, and $z_k < \rho$ at those near $\tau_k$. This is against the choice of $\tau_k$, so $\tau_k = T$. Suppose next that $\tau_k \notin J_k$. Then $\tau_k = \sup J_k$, and $x_k(t)$ stays in the compact set $K_\rho$ for all $t < \tau_k$, against part 3 of @thm:fbck-caratheodory. So $J_k = [0, T]$, and $z_k \le \varepsilon_k$ on $[0, T]$, with $\varepsilon_k \to 0$.
:::

In @fig:fbck-needle, $\bar u$ and $u_\varepsilon$ have the integral distance $\varepsilon = 0.3$. Variation of constants gives $x_\varepsilon(3) - \bar x(3) = \int_{0.7}^{1} e^{-(3 - s)} \, ds = e^{-3} (e - e^{0.7}) = 0.0351$. For a needle on $(1 - \varepsilon, 1]$ the difference is about $\varepsilon e^{-2}$ as $\varepsilon \to 0$.

The common bound $r$ is needed. Take $f(x, u) = u^2$, $x^0 = 0$, $u = 0$, and $u_k = k$ on $[0, k^{-2}]$ and $0$ after, with $k^{-2} \le T$. Then $\int_0^T |u_k| = 1/k \to 0$, but $x_k(T) = \int_0^T u_k^2 = 1$ for each $k$, while $x(T) = 0$.

## The derivative in the start

The next result fixes $u$ and needs no derivative of $f$ in $u$. Sections 9.3 and 10.6 use it for this reason.

::: proposition prop:fbck-start (The end as a function of the start) {lean="none: no Lean tie is planned"}
Let $x' = f(x, u)$ be a control system, let $t_0 < T$, and let $u$ be an admissible control on $[t_0, T]$. For $\xi \in X$ let $x(\cdot\,; \xi)$ be the maximal solution with $x(t_0; \xi) = \xi$, and let $O$ be the set of $\xi$ for which it lives on all of $[t_0, T]$. Then $O$ is open, and $F(\xi) = x(T; \xi)$ is a $C^1$ map on $O$ with
$$ DF(\xi) = \Phi_\xi(T, t_0) , $$
where $\Phi_\xi$ is the principal matrix of $A_\xi(t) = D_x f(x(t; \xi), u(t))$. The map $\xi \mapsto x(\cdot\,; \xi)$ from $O$ into $C([t_0, T]; \mathbb{R}^n)$ is $C^1$ too, with the derivative $\eta \mapsto \Phi_\xi(\cdot, t_0) \eta$.
:::

As for $f(x(t), u(t))$, the function $A_\xi$ is measurable and bounded almost everywhere, so $\Phi_\xi$ exists by @prop:fbck-linear. The equation $h' = A_\xi(t) h$ is the [[variational-equation|variational equation]] along $x(\cdot\,; \xi)$.

::: proof
Fix $\bar \xi \in O$ with the solution $\bar x$. Let $K = \bar x([t_0, T])$ and $r \ge \operatorname{ess\,sup} |u|$, and take $\rho$, $K_\rho$ and $L$ as in Step 1 of the proof of @thm:fbck-caratheodory on $[t_0, T]$. Let $Y = C([t_0, T]; \mathbb{R}^n)$ with the max norm. The set $W$ of the $(\xi, y) \in \mathbb{R}^n \times Y$ with $\lVert y - \bar x \rVert < \rho$ is open, and $y(t) \in K_\rho$ for $(\xi, y) \in W$. On $W$ put
$$ G(\xi, y)(t) = y(t) - \xi - \int_{t_0}^t f(y(s), u(s)) \, ds . $$

*Zeros.* For $(\xi, y) \in W$, $G(\xi, y) = 0$ if and only if $y$ solves @eq:fbck-integral-form on $[t_0, T]$ with $y(t_0) = \xi$. Then $\xi \in K_\rho \subseteq X$, and $y = x(\cdot\,; \xi)$ by part 1 of @thm:fbck-caratheodory.

*$G$ is $C^1$.* Let $N(y) = \int_{t_0}^{\cdot} f(y(s), u(s)) \, ds$ and $D N(y) h = \int_{t_0}^{\cdot} D_x f(y(s), u(s)) h(s) \, ds$. Let $\varepsilon > 0$. The function $D_x f$ is uniformly continuous on $K_\rho \times \overline{B}(0, r)$, so there is a $\delta > 0$ with $\lVert D_x f(y_1, v) - D_x f(y_2, v) \rVert \le \varepsilon$ for $y_1, y_2 \in K_\rho$, $|y_1 - y_2| \le \delta$ and $|v| \le r$. Let $(\xi, y)$ and $(\xi, y + h)$ lie in $W$, with $\lVert h \rVert \le \delta$. For each $s$ the segment from $y(s)$ to $y(s) + h(s)$ lies in the convex ball $B(\bar x(s), \rho)$. So @eq:bder-mean-value with the operator $D_x f(y(s), u(s))$ gives, for almost every $s$,
$$ |f(y + h, u) - f(y, u) - D_x f(y, u) h| (s) \le \varepsilon |h(s)| . $$
Integration gives $\lVert N(y + h) - N(y) - D N(y) h \rVert \le (T - t_0) \varepsilon \lVert h \rVert$, so the bounded linear map $D N(y)$ is the derivative of $N$. Also $\lVert D N(y + h) - D N(y) \rVert \le (T - t_0) \varepsilon$, so $N$ is $C^1$ (@def:bder-c1). With the constant function $\iota \xi$, $G(\xi, y) = y - \iota \xi - N(y)$ is $C^1$ on $W$.

*The partial derivative in $y$ is invertible.* Let $\bar A(s) = D_x f(\bar x(s), u(s))$ and $\bar \Phi = \Phi_{\bar \xi}$. Then $D_2 G(\bar \xi, \bar x) h = h - \int_{t_0}^{\cdot} \bar A h$. Let $g \in Y$. Then $h \in Y$ solves $h - \int_{t_0}^{\cdot} \bar A h = g$ if and only if $k = h - g$ solves $k = \int_{t_0}^{\cdot} (\bar A k + \bar A g)$, that is, $k' = \bar A k + \bar A g$ with $k(t_0) = 0$. By @prop:fbck-linear there is exactly one such $k$, namely $k(t) = \int_{t_0}^t \bar \Phi(t, s) \bar A(s) g(s) \, ds$. So $D_2 G(\bar \xi, \bar x)$ is a bijection of $Y$. Its inverse $g \mapsto g + k$ is bounded, since $\lVert k \rVert \le (T - t_0) C L \lVert g \rVert$ with $C = \max \lVert \bar \Phi \rVert$ on $[t_0, T]^2$.

*The implicit function.* @thm:bder-implicit-function at $(\bar \xi, \bar x)$ gives open sets $U_0 \ni \bar \xi$ and $W_0 \ni (\bar \xi, \bar x)$ and a $C^1$ map $g : U_0 \to Y$ with $g(\bar \xi) = \bar x$. Since $g$ is continuous, after shrinking $U_0$ we have $(\xi, g(\xi)) \in W_0$, and so $G(\xi, g(\xi)) = 0$, for $\xi \in U_0$. By the zeros, $g(\xi) = x(\cdot\,; \xi)$ and $U_0 \subseteq O$. So $O$ is open, and $\xi \mapsto x(\cdot\,; \xi)$ and its value $F$ at $T$ are $C^1$ near $\bar \xi$. By @eq:bder-implicit-derivative, $h = D g(\bar \xi) \eta$ solves $h - \int_{t_0}^{\cdot} \bar A h = \iota \eta$. So $h' = \bar A h$ and $h(t_0) = \eta$, and $h = \bar \Phi(\cdot, t_0) \eta$.
:::

## The endpoint map

Now the control varies too. We need a derivative of $f$ in $u$, and controls in $L^\infty(0, T; \mathbb{R}^m)$ with the norm $\lVert v \rVert_\infty = \operatorname{ess\,sup} |v|$. An element of this [[lp-space|space]] is a class of functions, and all functions of the class have the same solutions.

::: theorem thm:fbck-variational (The endpoint map) {lean="none: no Lean tie is planned"}
Let $x' = f(x, u)$ be a control system with $U = \mathbb{R}^m$ and with $f$ of class $C^1$ on $X \times \mathbb{R}^m$, and let $T > 0$. For $\xi \in X$ and $u \in L^\infty(0, T; \mathbb{R}^m)$ let $x(\cdot\,; \xi, u)$ be the maximal solution with $x(0) = \xi$. Let $\Omega$ be the set of the pairs $(\xi, u)$ for which it lives on all of $[0, T]$. Then $\Omega$ is open in $\mathbb{R}^n \times L^\infty(0, T; \mathbb{R}^m)$, and the **endpoint map** $E_T(\xi, u) = x(T; \xi, u)$ is $C^1$ on $\Omega$. Its derivative is
$$ D E_T(\xi, u)(\eta, v) = \Phi(T, 0) \eta + \int_0^T \Phi(T, s) B(s) v(s) \, ds , $$ {#eq:fbck-endpoint-derivative}
where $x = x(\cdot\,; \xi, u)$, $A(s) = D_x f(x(s), u(s))$, $B(s) = D_u f(x(s), u(s))$, and $\Phi$ is the principal matrix of $A$.
:::

The proof follows that of @prop:fbck-start, with the control as a second variable. Step 1 fixes a solution and a tube around it. Step 2 shows that the composition $(u, y) \mapsto f(y(\cdot), u(\cdot))$ is $C^1$ into $L^\infty$, by uniform continuity of $Df$ on a compact set. Step 3 inverts the partial derivative in $y$ as before. Step 4 applies the implicit function theorem and solves the linear equation for the derivative.

::: proof
*Step 1.* Fix $(\bar \xi, \bar u) \in \Omega$ with the solution $\bar x$. Let $K = \bar x([0, T])$ and $r = \lVert \bar u \rVert_\infty + 1$, take $\rho$ and $K_\rho$ as before, and let $Q = K_\rho \times \overline{B}(0, r)$, a compact set. Let $Y = C([0, T]; \mathbb{R}^n)$ and $L^\infty_k = L^\infty(0, T; \mathbb{R}^k)$. The set $W$ of the $(\xi, u, y) \in \mathbb{R}^n \times L^\infty_m \times Y$ with $\lVert u - \bar u \rVert_\infty < 1$ and $\lVert y - \bar x \rVert < \rho$ is open. For $(\xi, u, y) \in W$, $(y(s), u(s)) \in Q$ for almost every $s$.

*Step 2.* For $(\xi, u, y) \in W$ let $\mathcal{N}(u, y) = f(y(\cdot), u(\cdot))$. It is measurable, bounded almost everywhere by $\max_Q |f|$, and changes only on a null set when $u$ does, so $\mathcal{N}(u, y) \in L^\infty_n$. Put $D \mathcal{N}(u, y)(v, h) = D_x f(y, u) h + D_u f(y, u) v$, taken at each $s$. On $\mathbb{R}^{n + m}$ we use the norm $|y| + |v|$. Let $\varepsilon > 0$. By uniform continuity of $D f$ on $Q$ there is a $\delta > 0$ with $\lVert D f(p) - D f(p') \rVert \le \varepsilon$ for $p, p' \in Q$ with $|p - p'| \le \delta$. Let $(\xi, u + v, y + h)$ lie in $W$ too, with $\lVert v \rVert_\infty + \lVert h \rVert \le \delta$. For almost every $s$, the segment from $(y, u)(s)$ to $(y + h, u + v)(s)$ lies in the convex set $B(\bar x(s), \rho) \times \overline{B}(0, r) \subseteq Q$. So @eq:bder-mean-value gives
$$ \lVert \mathcal{N}(u + v, y + h) - \mathcal{N}(u, y) - D \mathcal{N}(u, y)(v, h) \rVert_\infty \le \varepsilon ( \lVert v \rVert_\infty + \lVert h \rVert ) . $$
The map $D \mathcal{N}(u, y)$ is linear and bounded from $L^\infty_m \times Y$ to $L^\infty_n$, and its distance to $D \mathcal{N}(u + v, y + h)$ is at most $\varepsilon$. So $\mathcal{N}$ is $C^1$. The map $(\mathcal{J} g)(t) = \int_0^t g$ is linear from $L^\infty_n$ to $Y$, with norm at most $T$. By @thm:bder-chain-rule,
$$ G(\xi, u, y) = y - \iota \xi - \mathcal{J} \mathcal{N}(u, y) $$
is $C^1$ on $W$, and $G(\bar \xi, \bar u, \bar x) = 0$.

*Step 3.* With $\bar A(s) = D_x f(\bar x(s), \bar u(s))$, the partial derivative of $G$ in $y$ is $h \mapsto h - \mathcal{J}(\bar A h)$. As in the proof of @prop:fbck-start, it is a bijection of $Y$ with a bounded inverse.

*Step 4.* @thm:bder-implicit-function, with the Banach space $\mathbb{R}^n \times L^\infty_m$ for the first variable, gives an open set $U_0 \ni (\bar \xi, \bar u)$ and a $C^1$ map $g : U_0 \to Y$. After shrinking $U_0$, $G(\xi, u, g(\xi, u)) = 0$ for $(\xi, u) \in U_0$. Then $y = g(\xi, u)$ solves @eq:fbck-integral-form with values in $K_\rho \subseteq X$. So $\xi = y(0) \in X$, $y = x(\cdot\,; \xi, u)$ by uniqueness, and $U_0 \subseteq \Omega$. So $\Omega$ is open, and $E_T$, the value of $g$ at $T$, is $C^1$ near $(\bar \xi, \bar u)$. By @eq:bder-implicit-derivative, $h = D g(\bar \xi, \bar u)(\eta, v)$ solves $h - \mathcal{J}(\bar A h) = \iota \eta + \mathcal{J}(\bar B v)$, with $\bar B(s) = D_u f(\bar x(s), \bar u(s))$. So $h' = \bar A h + \bar B v$ almost everywhere and $h(0) = \eta$, and @eq:fbck-variation at $t = T$ gives @eq:fbck-endpoint-derivative.
:::

We take $L^\infty$ and not $L^2$: for $u \in L^2$ the function $f(x, u(\cdot))$ need not be integrable, as for $f(x, u) = u^4$ and $u(t) = t^{-1/3}$ on $(0, T]$.

## Examples

For $x' = u x$ each solution $x(t) = \xi e^{\int_0^t u}$ lives on $[0, T]$, so $\Omega = \mathbb{R} \times L^\infty(0, T)$ and $E_T(\xi, u) = \xi e^{\int_0^T u}$. Here $A = u$, $B = x$ and $\Phi(T, s) = e^{\int_s^T u}$, so @eq:fbck-endpoint-derivative gives
$$ \begin{aligned} D E_T(\xi, u)(\eta, v) &= e^{\int_0^T u} \eta + \int_0^T e^{\int_s^T u} \, \xi e^{\int_0^s u} \, v(s) \, ds \\ &= e^{\int_0^T u} ( \eta + \xi \int_0^T v ) . \end{aligned} $$
The derivative of $\varepsilon \mapsto (\xi + \varepsilon \eta) e^{\int_0^T (u + \varepsilon v)}$ at $\varepsilon = 0$ gives the same.

Without a derivative in $u$ the endpoint map can fail to be differentiable. For $x' = |u|$ and $x(0) = 0$, $E_T(0, u) = \int_0^T |u|$. Let $v \ne 0$ in $L^\infty(0, T)$, so $c = \int_0^T |v| > 0$, and $E_T(0, \varepsilon v) = |\varepsilon| c$. A derivative $\ell$ at $u = 0$ would need $\ell(v) = c$ from $\varepsilon > 0$ and $\ell(v) = -c$ from $\varepsilon < 0$. @prop:fbck-start still applies, with $D_x f = 0$ and $DF = 1$.

::: check chk:fbck-endpoint
1. For $x' = -x + u$ and $x(0) = 0$, write $E_T(0, u)$ and $D E_T(0, u)(0, v)$.
2. In @lem:fbck-gronwall let $\alpha = 0$. What follows for $z$?
3. For $x' = u^2 x$ and $x(0) = 1$ let $u_k = 1$ on $[0, 1/k]$ and $u_k = 0$ after. Does $x_k(T)$ converge, and to what?
:::
