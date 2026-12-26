---
title: "Flows"
---

@thm:ssde-existence gives, for each start $x$, a solution $X^x$ that is unique up to a null set. The null set depends on $x$, and there are uncountably many starts. So the map $(t, x) \mapsto X^x_t$ is so far defined only up to a null set for each $x$, and nothing is known about its continuity in $x$. This section finds a version that is continuous in both variables, by the theorem of Kolmogorov and Chentsov. That theorem needs moments of high order, and these come from the inequality of Burkholder, Davis and Gundy.

Let $p \ge 2$, let $0 \le s < t$, and let $H$ be a progressive process in $\mathbb{R}^{d \times m}$ with $\mathbb{E} \int_s^t \lvert H_r \rvert^p \, dr < \infty$. The process $M_u = \int_0^u \mathbf{1}_{(s, t]}(r) H_r \, dB_r$ has the components $M^i$ with $\langle M^i \rangle_t \le \int_s^t \lvert H_r \rvert^2 \, dr$. By @thm:bdg-bdg for each $M^i$, by $\lvert M \rvert^p \le d^{p/2 - 1} \sum_i \lvert M^i \rvert^p$, and by Hölder's inequality $(\int_s^t \lvert H \rvert^2 \, dr)^{p/2} \le (t - s)^{p/2 - 1} \int_s^t \lvert H \rvert^p \, dr$,
$$ \mathbb{E} \sup_{s \le u \le t} \Big\lvert \int_s^u H_r \, dB_r \Big\rvert^p \le C_p d^{p/2} (t - s)^{p/2 - 1} \, \mathbb{E} \int_s^t \lvert H_r \rvert^p \, dr , $$ {#eq:ssde-bdg-holder}
with the constant $C_p$ of @thm:bdg-bdg. Hölder's inequality alone gives $\lvert \int_s^u b_r \, dr \rvert^p \le (t - s)^{p - 1} \int_s^t \lvert b_r \rvert^p \, dr$ for the drift.

::: proposition prop:ssde-moments (Moments of the solutions)
Let $b$ and $\sigma$ satisfy @eq:ssde-lipschitz, and let $p \ge 2$ and $T > 0$. There is a constant $C$, depending on $p$, $T$, $K$, $d$ and $m$, such that for all $x, y \in \mathbb{R}^d$ and $0 \le s \le t \le T$:
1. $\mathbb{E} \sup_{t \le T} \lvert X^x_t \rvert^p \le C (1 + \lvert x \rvert^p)$;
2. $\mathbb{E} \sup_{t \le T} \lvert X^x_t - X^y_t \rvert^p \le C \lvert x - y \rvert^p$;
3. $\mathbb{E} \lvert X^x_t - X^x_s \rvert^p \le C (1 + \lvert x \rvert^p) (t - s)^{p/2}$.

So for $\lvert x \rvert, \lvert y \rvert \le R$ there is a constant $C_R$ with
$$ \mathbb{E} \lvert X^x_t - X^y_s \rvert^p \le C_R \big( \lvert x - y \rvert^p + \lvert t - s \rvert^{p/2} \big) . $$ {#eq:ssde-moments}
:::

::: proof
Below $A$ is a constant that depends on $p$, $T$, $K$, $d$ and $m$ only, and it may change from line to line. Recall $(a + b + c)^p \le 3^{p - 1} (a^p + b^p + c^p)$ and $(1 + \lvert y \rvert)^p \le 2^{p - 1} (1 + \lvert y \rvert^p)$.

1. Let $N > \lvert x \rvert$, let $\tau = \inf \{ t : \lvert X^x_t \rvert \ge N \}$, and let $f(t) = \mathbb{E} \sup_{u \le t} \lvert X^x_{u \wedge \tau} \rvert^p$, a function bounded by $N^p$. Split $X^x_{u \wedge \tau}$ into $x$, the drift integral and the stochastic integral of $\mathbf{1}_{r \le \tau} \sigma(r, X^x_r)$. The bounds above with the growth bound in @eq:ssde-lipschitz give
$$ f(t) \le 3^{p - 1} \lvert x \rvert^p + A \int_0^t \big( 1 + f(r) \big) \, dr \le 3^{p - 1} \lvert x \rvert^p + A T + A \int_0^t f(r) \, dr . $$
By @lem:ssde-gronwall, $f(T) \le (3^{p - 1} \lvert x \rvert^p + A T) e^{A T}$. As $N \to \infty$, $\tau \to \infty$, and monotone convergence gives part 1.
2. The difference $X^x - X^y$ is $x - y$ plus the integrals of $b(r, X^x_r) - b(r, X^y_r)$ and of $\sigma(r, X^x_r) - \sigma(r, X^y_r)$, which are bounded by $K \lvert X^x_r - X^y_r \rvert$. The function $g(t) = \mathbb{E} \sup_{u \le t} \lvert X^x_u - X^y_u \rvert^p$ is bounded by part 1, and $g(t) \le 3^{p - 1} \lvert x - y \rvert^p + A \int_0^t g(r) \, dr$. @lem:ssde-gronwall gives part 2.
3. Now $X^x_t - X^x_s = \int_s^t b(r, X^x_r) \, dr + \int_s^t \sigma(r, X^x_r) \, dB_r$. With $(t - s)^{p - 1} \le T^{p/2} (t - s)^{p/2 - 1}$, the two bounds give
$$ \mathbb{E} \lvert X^x_t - X^x_s \rvert^p \le A (t - s)^{p/2 - 1} \int_s^t \big( 1 + \mathbb{E} \lvert X^x_r \rvert^p \big) \, dr \le A (1 + \lvert x \rvert^p) (t - s)^{p/2} , $$
by part 1.

For @eq:ssde-moments, split $X^x_t - X^y_s = (X^x_t - X^y_t) + (X^y_t - X^y_s)$ and use parts 2 and 3 with $\lvert y \rvert \le R$.
:::

The constant in part 3 grows with $\lvert x \rvert$, and @eq:ssde-moments needs the bound $R$ on the starts. This is harmless, since the theorem of Kolmogorov and Chentsov is applied on bounded cubes.

::: theorem thm:ssde-flow (A continuous flow)
Let $b$ and $\sigma$ satisfy @eq:ssde-lipschitz. There is a map $(t, x, \omega) \mapsto Y_t(x, \omega)$ such that $(t, x) \mapsto Y_t(x, \omega)$ is continuous on $[0, \infty) \times \mathbb{R}^d$ for every $\omega$, and $Y(x)$ is indistinguishable from $X^x$ for every $x$. It is locally Hölder continuous of each order less than $\frac12$.
:::

::: proof
Fix $n$, and let $Q_n = [0, n] \times [-n, n]^d$, a box in $\mathbb{R}^{1 + d}$. For points $z = (t, x)$ and $z' = (s, y)$ of $Q_n$ write $\lvert z - z' \rvert$ for their distance. Since $\lvert x - y \rvert \le 2 n \sqrt d$ and $\lvert t - s \rvert \le n$, @eq:ssde-moments with $R = n \sqrt d$ gives
$$ \mathbb{E} \lvert X^x_t - X^y_s \rvert^p \le C' \lvert z - z' \rvert^{p/2} $$
for a constant $C'$. Choose $p > 2(d + 1)$, so that $p/2 = (d + 1) + \beta$ with $\beta > 0$. An affine map takes $[0, 1]^{d + 1}$ onto $Q_n$ and changes distances by a bounded factor. Apply @thm:bmc-chentsov-fields with $\alpha = p$ to each component of the family $(X^x_t)_{(t, x) \in Q_n}$. It gives a modification $Y^{(n)}$ on $Q_n$, Hölder continuous of each order less than $\beta/p$.

The fields $Y^{(n)}$ and $Y^{(n + 1)}$ agree almost surely at each point of $Q_n$, hence at all points of $Q_n$ with rational coordinates at once, and by continuity on all of $Q_n$. Outside the union of these countably many null sets, put $Y = Y^{(n)}$ on $Q_n$, and put $Y = 0$ on the union. This $Y$ is continuous on $[0, \infty) \times \mathbb{R}^d$ for every $\omega$. For fixed $x$, the processes $Y(x)$ and $X^x$ are continuous in $t$ and agree almost surely at each rational $t$, so they are indistinguishable. As $p \to \infty$ the orders $\beta/p = \frac12 - (d + 1)/p$ tend to $\frac12$.
:::

The map $Y$ is the **stochastic flow** of the equation: for each $\omega$ it moves every start $x$ along its own path. From now on $X^x_t$ denotes $Y_t(x)$, so that $X^x_t(\omega)$ is defined for all $x$ at once and is continuous. In the variable $x$ alone, part 2 of @prop:ssde-moments and the same theorem give Hölder continuity of each order less than $1$. For coefficients that do not depend on $t$, Kunita proved more: for each $t$, almost surely, the map $x \mapsto X^x_t$ is a homeomorphism of $\mathbb{R}^d$, and it is a diffeomorphism if $b$ and $\sigma$ are smooth with bounded derivatives [@kunita1990]. This is stated without proof. In dimension one a part of it is elementary: two solutions that meet stay together, by pathwise uniqueness after the time of the meeting, so the order of the starts is kept (@fig:ssde-flow).

::: figure fig:ssde-flow {fig=p6-ssde-flow width=0.95}
The flow of $dX = \sin X \, dt + (0.5 + 0.25 \cos X) \, dB$ for the $13$ starts $-3, -2.5, \dots, 3$, driven by one Brownian path on $[0, 5]$. The drift pushes the starts in $(0, 3]$ towards $\pi$ and those in $[-3, 0)$ towards $-\pi$. The curves come close but keep their order.
:::

::: check chk:ssde-flows
1. Why does part 3 of @prop:ssde-moments have the power $(t - s)^{p/2}$, and not $(t - s)^p$ as for a function with a bounded derivative?
2. For $d = 1$, which moments $p$ make the proof of @thm:ssde-flow work?
:::
