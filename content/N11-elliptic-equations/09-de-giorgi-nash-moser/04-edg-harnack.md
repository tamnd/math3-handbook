---
title: "Harnack's inequality"
---

For harmonic functions $u \ge 0$ N9 proved that the largest and the smallest value in a compact set have a bounded quotient (@thm:plp-harnack). The proof used the mean value property. Moser found a proof that uses only test functions, and so it works for all coefficients. In this section the right side is $0$, and $\chi = \frac{n}{n - 2}$ for $n \ge 3$. For $n = 2$ let $\chi > 1$ be any number, on which the constants may depend.

## All powers at once

Let $u \ge \varepsilon > 0$. The means $m_p(u, B)$ make sense for all $p \ne 0$ if we read @eq:edg-mean with negative $p$ too. They increase from $\inf_B u$ at $p = -\infty$ to $\sup_B u$ at $p = \infty$. Harnack's inequality says that the two ends are comparable. We walk from one end to the other (@fig:edg-powers).

::: figure fig:edg-powers {fig=n11-edg-powers width=0.85}
The mean $m_p(u, B)$ against $p$, for the values $1$ to $16$ of a positive function. The scale of $p$ is compressed so that both ends are visible. The arrows show the walk of the proof: Moser's iteration from $-p_0$ to $-\infty$ and from $p_0$ to the right, and the bridge between $-p_0$ and $p_0$, which @lem:ecz-exponential builds.
:::

::: proposition prop:edg-moser (Powers of a positive function)
Let $u \in H^1(B_R)$ with $u \ge \varepsilon$ for some $\varepsilon > 0$. The constants $C$ depend only on $n$, $a_0$ and $a_1$, and on $p$ and $\bar p$ where this is said.

1. If $-\operatorname{div}(A \nabla u) \le 0$ and $p > 1$, then $\sup_{B_{R/2}} u \le C \, m_p(u, B_R)$, where $C$ depends also on $p$.
2. If $-\operatorname{div}(A \nabla u) \ge 0$ and $p > 0$, then $\sup_{B_{R/2}} u^{-p} \le \frac{C}{|B_R|} \int_{B_R} u^{-p} \, dx$.
3. If $-\operatorname{div}(A \nabla u) \ge 0$ and $0 < p < \bar p < \chi$, then $m_{\bar p}(u, B_{R/2}) \le C \, m_p(u, B_R)$, where $C$ depends also on $p$ and $\bar p$.
:::

::: proof
Let $R = 1$.

*The energy of a power.* Let $s \ne 0, 1$. Let $s > 1$ in part 1 and $s < 1$ in parts 2 and 3. The test function is $\eta^2 u^{s-1}$ with $\eta \in C_c^\infty(B_1)$, $0 \le \eta \le 1$. It is allowed, because $u$ is bounded below, and in part 1 it is bounded on the support of $\eta$ by @thm:edg-bounded. We get
$$ (s - 1) \int \eta^2 u^{s-2} A \nabla u \cdot \nabla u + 2 \int \eta \, u^{s-1} A \nabla u \cdot \nabla \eta \ \le 0 \ \text{ or } \ge 0 . $$
In both cases the sign of $s - 1$ is the right one, and
$$ |s - 1| \, a_0 \int \eta^2 u^{s-2} |\nabla u|^2 \, dx \le 2 a_1 \int \eta \, u^{s-1} |\nabla u| |\nabla \eta| \, dx . $$
By the inequality of Cauchy and Schwarz
$$ \int \eta^2 u^{s-2} |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2 (s - 1)^2} \int u^s |\nabla \eta|^2 \, dx . $$ {#eq:edg-power}
Since $\nabla u^{s/2} = \frac s2 u^{s/2 - 1} \nabla u$, the function $\eta u^{s/2}$ has an energy of at most $C \big( 1 + \frac{s^2}{(s-1)^2} \big) \int u^s |\nabla \eta|^2$.

*One step.* Let $\frac12 \le \rho < r \le 1$, and let $\eta = 1$ on $B_\rho$ with the support in $B_r$ and $|\nabla \eta| \le \frac{C}{r - \rho}$. Then @lem:edg-volume with the exponent $2\chi$ gives
$$ \Big( \int_{B_\rho} u^{s\chi} \, dx \Big)^{1/\chi} \le \frac{C}{(r - \rho)^2} \Big( 1 + \frac{s^2}{(s - 1)^2} \Big) \int_{B_r} u^s \, dx . $$ {#eq:edg-moser-step}
The power $s$ has become the larger power $s \chi$, in a smaller ball.

*Parts 1 and 2.* Let $s_0 = p$ in part 1 and $s_0 = -p$ in part 2, and let $s_j = \chi^j s_0$. Then $\frac{s_j}{s_j - 1}$ is at most $\frac{p}{p-1}$ in part 1 and at most $1$ in part 2. With $r_j = \frac12 + 2^{-j-1}$ and
$$ Y_j = \Big( \int_{B_{r_j}} u^{s_j} \, dx \Big)^{\chi^{-j}} \qquad \text{we have} \qquad Y_{j+1} \le \big( C 4^j \big)^{\chi^{-j}} Y_j . $$
The sums of $\chi^{-j}$ and $j \chi^{-j}$ converge, so $Y_j \le C Y_0 = C \int_{B_1} u^{s_0} \, dx$ for all $j$. Let $g = u^{s_0}$ and $T < \sup_{B_{1/2}} g$. The set $\{ g > T \} \cap B_{1/2}$ has a positive measure $\mu$, and $Y_j \ge \mu^{\chi^{-j}} T \to T$. So $\sup_{B_{1/2}} g \le C Y_0$.

*Part 3.* Choose an integer $l \ge 1$ with $s_0 = \chi^{-l} \bar p \le p$. The powers $s_j = \chi^j s_0$ for $j < l$ are at most $\frac{\bar p}{\chi} < 1$. So $l$ steps with radii between $1$ and $\frac12$ lead from $s_0$ to $\bar p$, and $m_{s_0} \le m_p$.
:::

This is **Moser iteration**. Part 1 with $p = 2$ gives the bound of @thm:edg-bounded again, but our proof used that theorem to know that $u$ is bounded.

The iteration cannot pass from negative to positive powers: at $s = 0$ the power is constant and tells us nothing. But @eq:edg-power still holds for $s = 0$. It becomes an estimate for the logarithm: if $u \ge \varepsilon$ and $-\operatorname{div}(A \nabla u) \ge 0$, then
$$ \int \eta^2 \, |\nabla \log u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int |\nabla \eta|^2 \, dx . $$ {#eq:edg-log}
The right side does not contain $u$.

::: example ex:edg-log (A logarithm)
Let $n \ge 3$ and $u = |x|^{2-n}$, which is harmonic outside $0$. Here $w = \log u = -(n - 2) \log |x|$ and
$$ \int_{B_r} |\nabla w|^2 \, dx = (n - 2)^2 \int_{B_r} \frac{dx}{|x|^2} = (n - 2) \, n \omega_n \, r^{n-2} . $$
This is the size that @eq:edg-log allows for $\eta = 1$ on $B_r$. The function $w$ is unbounded, but its mean square distance to a constant is the same in all balls $B_r$, because $w(rx)$ and $w(x)$ differ by a constant. The bounded functions $u_\varepsilon = (|x|^2 + \varepsilon^2)^{(2-n)/2}$ satisfy $-\Delta u_\varepsilon = n (n - 2) \, \varepsilon^2 (|x|^2 + \varepsilon^2)^{-(n+2)/2} \ge 0$. For $\varepsilon \to 0$ their infimum over $B_{1/2}$ stays bounded, and $m_p(u_\varepsilon, B_{1/2})$ stays bounded only for $p < \frac{n}{n-2}$. So the range in the next theorem is the best one.
:::

## From the mean to the minimum

::: theorem thm:edg-weak-harnack (Weak Harnack inequality)
Let $u \in H^1(B_R)$ with $u \ge 0$ and $-\operatorname{div}(A \nabla u) \ge 0$ in $B_R$, and let $0 < p < \chi$ (for $n = 2$: $0 < p < \infty$). Then
$$ m_p(u, B_{R/2}) \le C \inf_{B_{R/2}} u , $$ {#eq:edg-weak-harnack}
where $C$ depends only on $n$, $a_0$, $a_1$ and $p$.
:::

::: proof
We can replace $u$ by $u + \varepsilon$ and let $\varepsilon \to 0$ at the end. So let $u \ge \varepsilon > 0$, and let $w = \log u$.

*The bridge.* Let $\rho = \frac{R}{3\sqrt n}$, and let $Q_0$ be the cube with the center $0$ and the side $2\rho$. Let $Q \subset Q_0$ be a cube with the center $z$ and the side $l \le 2\rho$. Then $Q \subset B_{\sqrt n \, l/2}(z)$ and $B_{\sqrt n \, l}(z) \subset B_{3 \sqrt n \rho} = B_R$. We use @eq:edg-log with $\eta = 1$ on $Q$, support in $B_{\sqrt n \, l}(z)$ and $|\nabla \eta| \le \frac Cl$. Together with @thm:esm-poincare-wirtinger, scaled to a cube of side $l$,
$$ \frac{1}{|Q|} \int_Q |w - w_Q| \, dx \le m_2(w - w_Q, Q) \le C l \, m_2(|\nabla w|, Q) \le M , $$
where $M$ depends only on $n$, $a_0$ and $a_1$. So $w$ satisfies the hypothesis of @lem:ecz-exponential. With $p_0 = c_n / (2M)$ the lemma gives
$$ \frac{1}{|Q_0|} \int_{Q_0} u^{p_0} \, dx \cdot \frac{1}{|Q_0|} \int_{Q_0} u^{-p_0} \, dx \le 9 . $$ {#eq:edg-bridge}

*The walk.* We have $B_\rho \subset Q_0$, so @eq:edg-bridge holds for $B_\rho$ with a larger constant. By part 2 of @prop:edg-moser in $B_\rho$
$$ m_{p_0}(u, B_\rho)^{p_0} \le C \Big( \frac{1}{|B_\rho|} \int_{B_\rho} u^{-p_0} \, dx \Big)^{-1} \le C \inf_{B_{\rho/2}} u^{p_0} . $$
Part 3 gives $m_p(u, B_{\rho/2}) \le C \, m_{p_0}(u, B_\rho)$ if $p > p_0$. (For $n = 2$ choose $\chi > p$.) For $p \le p_0$ this follows from Hölder's inequality. So @eq:edg-weak-harnack holds with $B_{\kappa R}$ in place of $B_{R/2}$ on both sides, where $\kappa = \frac{1}{6 \sqrt n}$.

*The larger ball.* For $x \in B_{R/2}$ let $D(x) = B_{\kappa R/2}(x)$. We apply the result to $B_{R/2}(x) \subset B_R$: the mean of $u^p$ over $D(x)$ is at most $C \inf_{D(x)} u^p$. If $|x - y| \le \frac{\kappa R}{2}$, then $D(x) \cap D(y)$ contains a ball of radius $\frac{\kappa R}{4}$. So the mean over $D(x) \cap D(y)$ is at most $C$ times the mean over $D(y)$, and
$$ \inf_{D(x)} u^p \le C \inf_{D(y)} u^p . $$
We join any two points of $B_{R/2}$ by a chain of at most $\frac2\kappa + 1$ steps. So this inequality holds for all $x, y \in B_{R/2}$ with a larger $C$. Cover $B_{R/2}$ by sets $D(x_i)$, whose number depends only on $n$. The integral of $u^p$ over $B_{R/2}$ is at most $C R^n \inf_{D(y)} u^p$ for each $y \in B_{R/2}$, and this is the claim.
:::

The **weak Harnack inequality** says that a supersolution that is large on a set of definite size is large everywhere. This is a strong maximum principle with numbers. Compare it with @lem:edg-oscillation: there $1 - w$ is a supersolution that is at least $1$ on a part of the ball.

::: theorem thm:edg-harnack (Harnack's inequality for weak solutions)
Let $U$ be open and connected, and let $K \subset U$ be compact and not empty. There is a constant $C$ that depends only on $n$, $a_0$, $a_1$, $U$ and $K$ with
$$ \max_K u \le C \min_K u $$ {#eq:edg-harnack}
for each weak solution $u \in H^1(U)$ of $\operatorname{div}(A \nabla u) = 0$ in $U$ with $u \ge 0$. For $U = B_R$ and $K = \bar B_{R/2}$ the constant depends only on $n$, $a_0$ and $a_1$.
:::

::: proof
By @thm:edg-holder $u$ is continuous. Let $p = \frac{1 + \chi}{2}$, so that $1 < p < \chi$, and let $B_{4r}(x) \subset U$. Part 1 of @prop:edg-moser for $u + \varepsilon$, and then @thm:edg-weak-harnack in $B_{4r}(x)$ give
$$ \sup_{B_r(x)} u \le C \, m_p(u, B_{2r}(x)) \le C \inf_{B_{2r}(x)} u . $$ {#eq:edg-harnack-local}
Let $|x - y| \le r$ and $B_{4r}(y) \subset U$. Then $B_r(y) \subset B_{2r}(x)$, and so $\inf_{B_{2r}(x)} u \le \sup_{B_r(y)} u \le C \inf_{B_{2r}(y)} u$. A connected compact set in $U$ that contains $K$ is covered by finitely many balls $B_r$ of one radius $r$ with $B_{4r} \subset U$. So any two points of $K$ are joined by a chain with a bounded number of steps $\le r$. For $U = B_R$ and $K = \bar B_{R/2}$ take $r = \frac R8$ and chains on segments, with at most $8$ steps.
:::

This is **Harnack's inequality for weak solutions**. It gives the decay in @thm:edg-holder again, without right side. Let $\omega(R)$ be the oscillation of $u$ in $B_R$. Both $\sup_{B_R} u - u$ and $u - \inf_{B_R} u$ are solutions $\ge 0$ in $B_R$. We apply @eq:edg-harnack with $K = \bar B_{R/2}$ to both and add the two inequalities. The result is
$$ \omega(R) + \omega(\tfrac R2) \le C \big( \omega(R) - \omega(\tfrac R2) \big) , \qquad \text{so} \quad \omega(\tfrac R2) \le \frac{C - 1}{C + 1} \, \omega(R) . $$ {#eq:edg-harnack-decay}

::: corollary cor:edg-liouville (Liouville's theorem)
Let $A$ satisfy @eq:ewk-elliptic on $\mathbb{R}^n$, and let $u$ be in $H^1(B)$ for each ball $B$, with $\operatorname{div}(A \nabla u) = 0$ in $\mathbb{R}^n$. If $u$ is bounded from below, then $u$ is constant.
:::

::: proof
Let $v = u - \inf u \ge 0$. By @thm:edg-harnack $\sup_{B_{R/2}} v \le C \inf_{B_{R/2}} v$, and $C$ does not depend on $R$. The right side goes to $0$ for $R \to \infty$.
:::

::: pitfall pit:edg-harnack (The gap between the balls)
@eq:edg-harnack compares values in $K$, and $K$ has a positive distance to $\partial U$. The constant must grow when $K$ comes close to $\partial U$: the function $u = x_1$ in $(0, 1)^2$ is a positive solution, and $\inf u = 0$. Also the sign matters. For $u = x_1$ in $B_1$ no constant works.
:::

::: check chk:edg-harnack
1. For which parts of @prop:edg-moser does the proof allow $p = 1$?
2. Let $u \ge 0$ be a supersolution in $B_R$ with $u \ge 1$ on half of $B_{R/2}$. Show that $u \ge c$ in $B_{R/2}$ with $c > 0$ that depends only on $n$, $a_0$ and $a_1$.
3. Let $u \ge 0$ be a solution in $B_R$ and $u(0) = 0$. What is $u$?
4. Find the best constant in $\max_K u \le C \min_K u$ for $u'' = 0$, $u \ge 0$ on $(-1, 1)$ and $K = [-\frac12, \frac12]$.
:::
