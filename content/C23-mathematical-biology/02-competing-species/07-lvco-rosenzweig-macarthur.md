---
title: A predator that can be full
---

In @cor:lvco-predator-capacity a predator eats prey at a rate proportional to the prey, without limit. A real predator needs time to catch and eat each prey, so its rate levels off when prey is plenty. What does this change? For one model the answer is complete, and more food for the prey can destroy the balance.

## The model

The rate at which one predator eats prey, as a function of the prey density, is the **functional response** of the predator [@holling1959]. We take the response that rises like $x$ for small $x$ and levels off at $1$:
$$ h(x) = \frac{x}{1 + x} . $$
It is increasing, with $h(0) = 0$, $h'(x) = 1/(1 + x)^2$ and $h(x) < 1$.

::: definition def:lvco-rosenzweig-macarthur (Rosenzweig-MacArthur model) {lean="none: a definition of a model, with no statement to check"}
Let $K > 0$ and $m > d > 0$. The **Rosenzweig-MacArthur model** is
$$ x' = x \Big( 1 - \frac{x}{K} \Big) - \frac{m x y}{1 + x} , \qquad y' = y \Big( \frac{m x}{1 + x} - d \Big) $$ {#eq:lvco-rm}
on the closed quadrant $x, y \ge 0$. Here $x$ is the prey, with the carrying capacity $K$, and $y$ is the predator, with the largest rate of eating $m$ and the death rate $d$.
:::

The model is written in scaled units: the prey grows at the rate $1$ when it is rare, and the prey density at which a predator eats at half its largest rate is $1$. With $g(x) = (1 - x/K)(1 + x)$ the equations read
$$ x' = h(x) \big( g(x) - m y \big) , \qquad y' = y \big( m h(x) - d \big) . $$ {#eq:lvco-rm-factored}
So the prey nullcline in the open quadrant is the parabola $y = g(x)/m$, with its hump at $x = (K - 1)/2$ and its zero at $x = K$. The predator nullcline is the vertical line $x = \hat x$, where $m h(\hat x) = d$:
$$ \hat x = \frac{d}{m - d} , \qquad \hat y = \frac{g(\hat x)}{m} . $$
The condition $m > d$ makes $\hat x$ positive. If $\hat x < K$, then $E = (\hat x, \hat y)$ is the only equilibrium in the open quadrant. The others are $(0, 0)$ and $(K, 0)$.

## The Jacobian matrix at E

Let $\hat x < K$. At $E$ we have $g(\hat x) = m \hat y$ and $m h(\hat x) = d$, so the derivatives of @eq:lvco-rm-factored give
$$ J = \begin{pmatrix} h(\hat x) g'(\hat x) & -d \\ \nu & 0 \end{pmatrix} , \qquad \nu = m h'(\hat x) \hat y > 0 . $$ {#eq:lvco-rm-jacobian}
Since $g'(x) = (K - 1 - 2x)/K$, the trace and the determinant are
$$ \operatorname{tr} J = \frac{\hat x (K - 1 - 2\hat x)}{K (1 + \hat x)} , \qquad \det J = d \nu > 0 . $$
So the sign of the trace decides. $E$ attracts nearby solutions if $\hat x > (K - 1)/2$, to the right of the hump, and it repels them if $\hat x < (K - 1)/2$, to the left of the hump. At the hump the eigenvalues are $\pm i \sqrt{d\nu}$, and the linear part decides nothing.

## The theorem

::: theorem thm:lvco-rosenzweig (The three regimes of the Rosenzweig-MacArthur model) {lean="none: Mathlib has no Poincaré-Bendixson theorem and no Dulac criterion"}
Let $K > 0$, $m > d > 0$ and $\hat x = d/(m - d)$ in @eq:lvco-rm. Every solution with $x(0), y(0) \ge 0$ exists for all $t \ge 0$ and is bounded.

1. If $\hat x \ge K$, every solution with $x(0) > 0$ and $y(0) \ge 0$ tends to $(K, 0)$: the predator dies out.
2. If $(K - 1)/2 \le \hat x < K$, then $E$ is stable, and every solution from the open quadrant tends to $E$.
3. If $\hat x < (K - 1)/2$, then $E$ repels, the open quadrant contains a periodic orbit, and the $\omega$-limit set of every point of the open quadrant other than $E$ is a periodic orbit.
:::

The plan of the proof has four steps.

1. The solutions are bounded, and the axes are invariant.
2. For $\hat x \ge K$, a Lyapunov function and LaSalle's principle give the limit $(K, 0)$.
3. For $\hat x < K$, no limit set of a positive solution meets the axes (@lem:lvco-rm-boundary).
4. For $\hat x$ right of the hump or at it, a Dulac function rules out cycles, and the stability of $E$ (@lem:lvco-weak-focus at the hump) rules out orbits that leave $E$ and return to it. For $\hat x$ left of the hump, $E$ repels, and the Poincaré-Bendixson theorem leaves only cycles.

::: lemma lem:lvco-rm-boundary (Limit sets miss the axes) {lean="none: Mathlib has limit sets, but no statement about this system"}
Let $\hat x < K$, and let $\mathbf{p}$ lie in the open quadrant. Then $\omega(\mathbf{p})$ contains no point of the axes.
:::

::: proof
The solution of $\mathbf{p}$ is bounded by Step 1 of the theorem, proved below. So by @lem:lyap-limit-set the set $\omega(\mathbf{p})$ is compact and invariant, and the solution of each of its points exists for all $t \in \mathbb{R}$ and stays in $\omega(\mathbf{p})$. The axes are invariant. On the $y$-axis $y' = -dy$, and on the $x$-axis $x' = x(1 - x/K)$.

(i) A point $(0, y_0)$ with $y_0 > 0$ is not in $\omega(\mathbf{p})$: its solution $y_0 e^{-dt}$ is unbounded as $t \to -\infty$.

(ii) A point $(x_0, 0)$ with $x_0 > K$ is not in $\omega(\mathbf{p})$: its logistic solution grows without bound as $t$ decreases, and it does not exist for all $t \le 0$.

(iii) Suppose that $(0, 0) \in \omega(\mathbf{p})$. Choose $\varepsilon > 0$ with $\varepsilon < \hat x$ and $\varepsilon (1/K + m) < 1$. In the box $B = [0, \varepsilon]^2$, minus the axes, $x' > 0$ and $y' < 0$, since $m h(x) < d$ for $x < \hat x$. The solution of $\mathbf{p}$ does not stay in $B$ from some time on, since there $x' \ge c x$ with $c = 1 - \varepsilon(1/K + m) > 0$, so $x$ would grow without bound. So it is outside $B$ at arbitrarily late times, and it comes near $(0, 0)$ at times $t_k \to \infty$. Let $s_k$ be the last time before $t_k$ at which the solution is not in the interior of $B$. Then $s_k \to \infty$, the solution is on the border of $B$ at the time $s_k$, and it stays in $B$ from $s_k$ to $t_k$. In $B$ the size $x$ increases, so $x(s_k) \le x(t_k) \to 0$. The solution can enter $B$ only through the top side $y = \varepsilon$, since on the side $x = \varepsilon$ the field points out of $B$ and the axes are invariant. So the points $(x(s_k), \varepsilon)$ tend to $(0, \varepsilon)$, which lies in $\omega(\mathbf{p})$, against (i).

(iv) A point $(x_0, 0)$ with $0 < x_0 < K$ is not in $\omega(\mathbf{p})$: its logistic solution tends to $(0, 0)$ as $t \to -\infty$, and $\omega(\mathbf{p})$ is closed and invariant, so it would contain $(0, 0)$, against (iii).

(v) Suppose that $(K, 0) \in \omega(\mathbf{p})$. Choose $\varepsilon > 0$ with $K - \varepsilon > \hat x$, and $\eta > 0$. In the box $B = [K - \varepsilon, K + \varepsilon] \times [0, \eta]$, minus the axis, $y' > 0$, since $m h(x) > d$ for $x > \hat x$. If the solution stayed in $B$ from some time on, $y$ would increase to a positive limit, and no point with $y = 0$ could lie in $\omega(\mathbf{p})$. So, as in (iii), there are times $t_k \to \infty$ with $\varphi_{t_k}(\mathbf{p}) \to (K, 0)$ and entry times $s_k < t_k$ with $s_k \to \infty$, such that the solution stays in $B$ from $s_k$ to $t_k$. Since $y$ increases in $B$, $y(s_k) \le y(t_k) \to 0$. The solution cannot enter through the top, where $y' > 0$, so it enters through a side, at $(K \pm \varepsilon, y(s_k))$. A subsequence of these points tends to $(K + \varepsilon, 0)$ or to $(K - \varepsilon, 0)$, which then lies in $\omega(\mathbf{p})$, against (ii) or (iv).

These five kinds of points cover the two axes.
:::

At the hump the linear part is a rotation, and we need one more lemma. It uses the Dulac function
$$ \psi(x, y) = \frac{(1 + x) \, y^{\gamma}}{x} , \qquad \gamma = \frac{4\hat x - K + 1}{K (m - d)} - 1 , $$ {#eq:lvco-dulac}
on the open quadrant. Write $\mathbf{F}$ for the field of @eq:lvco-rm. Then $\psi F_1 = y^\gamma (g(x) - my)$ and $\psi F_2 = y^{\gamma + 1} (m - d)(1 - \hat x / x)$, and a short computation gives
$$ \operatorname{div}(\psi \mathbf{F}) = \frac{y^{\gamma}}{K x} \Big( -2 (x - \hat x)^2 - \hat x (2 \hat x + 1 - K) \Big) . $$ {#eq:lvco-dulac-div}
If $\hat x \ge (K - 1)/2$, the bracket is $\le 0$, and it vanishes at most on the line $x = \hat x$. So $\psi$ is a Dulac function on the open quadrant in the sense of @def:phpl-dulac.

::: lemma lem:lvco-weak-focus (The equilibrium at the hump is stable) {lean="none: Mathlib has no Green's theorem in this form and no return maps"}
Let $\hat x = (K - 1)/2$ with $K > 1$. Then $E$ is a stable equilibrium of @eq:lvco-rm.
:::

::: proof
Put $u = x - \hat x$ and $v = y - \hat y$. At the hump $\operatorname{tr} J = 0$, so by @eq:lvco-rm-jacobian and Taylor's theorem
$$ u' = -d v + q_1(u, v) , \qquad v' = \nu u + q_2(u, v) , $$
with $\lvert q_1 \rvert, \lvert q_2 \rvert \le L (u^2 + v^2)$ near $(0, 0)$. Define $\varrho \ge 0$ and an angle $\theta$ by $\sqrt{\nu} \, u = \varrho \cos \theta$ and $\sqrt{d} \, v = \varrho \sin \theta$. A computation gives
$$ \varrho \varrho' = \nu u q_1 + d v q_2 , \qquad \varrho^2 \theta' = \sqrt{\nu d} \big( \varrho^2 + u q_2 - v q_1 \big) . $$
So there are $\kappa > 0$ and $\varrho_1 > 0$ with $\lvert \varrho' \rvert \le \kappa \varrho^2$ and $\theta' \ge \sqrt{\nu d}/2$ while $\varrho \le \varrho_1$.

Step 1. Orbits near $E$ return. Let $T = 4\pi / \sqrt{\nu d}$, and let $\varrho(0) = \varrho_0$ with $2 \varrho_0 \le \varrho_1$ and $\kappa \varrho_0 T \le 1/3$. From $\lvert (1/\varrho)' \rvert \le \kappa$ we get $\frac34 \varrho_0 \le \varrho(t) \le \frac32 \varrho_0$ for $0 \le t \le T$. In that time $\theta$ grows by at least $2\pi$. So the solution from a point $\mathbf{p}$ of the half-line $\Sigma = \{ x = \hat x, \ y > \hat y \}$, where $\theta = \pi/2$, meets $\Sigma$ again. Let $\mathbf{p}_1$ be its first return point, and $C$ the closed curve made of the arc from $\mathbf{p}$ to $\mathbf{p}_1$ and the segment of $\Sigma$ between them. The arc turns once around $E$ counterclockwise, since $\theta' > 0$, and $C$ is a simple closed curve in the annulus $\frac34 \varrho_0 \le \varrho \le \frac32 \varrho_0$. Let $R$ be its inside. The set $\varrho < \frac34 \varrho_0$ is connected and does not meet $C$, and $C$ winds once around its centre $E$, so this set lies in $R$. The set $\varrho > \frac32 \varrho_0$ is connected, unbounded and does not meet $C$, so it lies outside, and $R$ lies in the set $\varrho \le \frac32 \varrho_0$.

Step 2. The return is closer to $E$. On $\Sigma$, $x' = h(\hat x)(g(\hat x) - my) < 0$, so the flow crosses $\Sigma$ from right to left. Suppose that $\mathbf{p}_1$ lies above $\mathbf{p}$. Then $R$ lies to the right of the segment, so the outer normal on the segment is $(-1, 0)$. On the arc $\mathbf{F}$ is tangent to $C$. By @prop:green-flux-form for the field $\psi \mathbf{F}$, which is of class $C^1$ on the open quadrant,
$$ \iint_R \operatorname{div}(\psi \mathbf{F}) \, dA = \int_{\text{segment}} \psi \cdot (-x') \, dy > 0 . $$
But the left side is negative by @eq:lvco-dulac-div, since the integrand is $\le 0$ and vanishes only on a line. This is false. If $\mathbf{p}_1 = \mathbf{p}$, the orbit is periodic and lies in the open quadrant, which @thm:phpl-dulac excludes. So $\mathbf{p}_1$ lies below $\mathbf{p}$.

Step 3. Stability. Now $R$ lies to the left of the segment, where the flow enters $R$. No orbit crosses the arc, since it is part of an orbit. So $\overline{R}$ is positively invariant. Let $\varepsilon > 0$, and choose $\varrho_0$ as above with $\frac32 \varrho_0 < \varepsilon$ in the variable $\varrho$. Every solution that starts in the set $\varrho < \frac34 \varrho_0$ stays in $\overline{R}$, so it keeps $\varrho \le \frac32 \varrho_0 < \varepsilon$. Since $\varrho$ and the Euclidean distance to $E$ are within constant factors of each other, $E$ is stable.
:::

::: proof {of=thm:lvco-rosenzweig}
Step 1. Bounds. The axes are invariant, so the closed quadrant is invariant. Since $x' \le x(1 - x/K)$, we get $x(t) \le \max(x(0), K)$. The sum $z = x + y$ satisfies
$$ z' = x \Big( 1 - \frac{x}{K} \Big) - d y = x \Big( 1 + d - \frac{x}{K} \Big) - d z \le \frac{K (1 + d)^2}{4} - d z , $$
so $z(t) \le \max \big( z(0), K(1 + d)^2/(4d) \big)$. A solution that stays in a compact set exists for all $t \ge 0$ by @thm:exu-blowup.

Step 2. Case 1, $\hat x \ge K$. On $(0, \infty) \times \mathbb{R}$ put
$$ V(x, y) = \int_K^x \frac{h(s) - h(K)}{h(s)} \, ds + y . $$
By @eq:lvco-rm-factored,
$$ \dot V = \big( h(x) - h(K) \big) \big( g(x) - my \big) + y \big( m h(x) - d \big) = \big( h(x) - h(K) \big) g(x) + y \big( m h(K) - d \big) . $$
The function $h$ is increasing and $g$ has the sign of $K - x$, so the first term is $\le 0$ and vanishes only at $x = K$. Also $m h(K) \le m h(\hat x) = d$. So $\dot V \le 0$ for $y \ge 0$. The integral tends to $\infty$ as $x \to 0$, since $h(s) \le s$, and as $x \to \infty$, since the integrand tends to $1 - h(K) > 0$. So for $x(0) > 0$ and $y(0) \ge 0$ the set of points with $y \ge 0$ and $V \le V(x(0), y(0))$ is compact and positively invariant. Where $\dot V = 0$ we have $x = K$. On a solution that stays on the line $x = K$ we have $0 = x' = -m h(K) y$, so $y = 0$. By @thm:lyap-lasalle the solution tends to $(K, 0)$.

Step 3. Let $\hat x < K$, and let $\mathbf{p}$ lie in the open quadrant. By @lem:lvco-rm-boundary, $\omega(\mathbf{p})$ lies in the open quadrant, where $E$ is the only equilibrium.

Step 4. Case 2, $(K - 1)/2 \le \hat x < K$. First, $E$ is stable: if $\hat x > (K - 1)/2$, both eigenvalues of $J$ have negative real part, and @thm:lzn-attracting applies; if $\hat x = (K - 1)/2$, @lem:lvco-weak-focus applies. The solution of $\mathbf{p}$ lies in a compact set with three equilibria, so @cor:pbt-general leaves three possibilities. A periodic orbit in the open quadrant is excluded by @thm:phpl-dulac with the Dulac function @eq:lvco-dulac; the open quadrant is convex, so it contains the inside of each simple closed curve in it. In the third possibility, $\omega(\mathbf{p})$ would contain an orbit $\Gamma$ other than $E$ whose $\alpha$-limit set is $E$. Take $\mathbf{q} \in \Gamma$, and $\delta > 0$ such that solutions starting within $\delta$ of $E$ stay within $\lvert \mathbf{q} - E \rvert / 2$ of $E$. Some point $\varphi_{-s}(\mathbf{q})$ with $s > 0$ is within $\delta$ of $E$, and its solution reaches $\mathbf{q}$ at time $s$, which is false. So $\omega(\mathbf{p}) = \{ E \}$.

Step 5. Case 3, $\hat x < (K - 1)/2$. Now $\operatorname{tr} J > 0$ and $\det J > 0$, so both eigenvalues of $J$ have positive real part. Let $\mathbf{p} \ne E$ lie in the open quadrant, and suppose that $E \in \omega(\mathbf{p})$. With $\delta$, $C$ and $\mu$ from @prop:lzn-repelling, as in the proof of @thm:pbt-trapping, we get $\lvert \mathbf{p} - E \rvert \le C e^{-\mu t_k} \delta \to 0$ for times $t_k \to \infty$, so $\mathbf{p} = E$, which is false. With Step 3, $\omega(\mathbf{p})$ contains no equilibrium. The solution lies in a compact set, so $\omega(\mathbf{p})$ is a periodic orbit by @thm:pbt-poincare-bendixson. It lies in the open quadrant.
:::

The hypothesis $m > d$ is not a restriction: if $m \le d$, then $m h(x) < d$ for all $x$. Since $x(t) \le X = \max(x(0), K)$, we get $y'/y \le m h(X) - d < 0$, and the predator dies out for every start.

::: example ex:lvco-enrichment (Three carrying capacities)
Take $m = 2$ and $d = 1$, so that $\hat x = 1$ for every $K$. These numbers are invented. The program follows the solution from $(0.5, 0.5)$ with the Runge-Kutta method of order four and the step $0.01$.

| $K$ | case | $\hat y$ | eigenvalues of $J$ | distance to the limit at $t = 100$, $1000$, $10000$ |
| --- | --- | --- | --- | --- |
| $1$ | 1, border | $0$ | $-1$, $0$ | $0.02427$, $0.002764$, $0.000282$ |
| $2$ | 2 | $0.5$ | $-0.125 \pm 0.484123 i$ | $1.594 \cdot 10^{-6}$, $6.3 \cdot 10^{-15}$, $6.3 \cdot 10^{-15}$ |
| $3$ | 2, hump | $0.666667$ | $\pm 0.57735 i$ | $0.2747$, $0.08478$, $0.0342$ |
| $5$ | 3 | $0.8$ | $0.1 \pm 0.6245 i$ | none: a cycle |

For $K = 1$ the limit is $(1, 0)$, and the table gives the Jacobian matrix there. For $K = 2$ and $K = 3$ the limit is $E$. At the two border values the approach is slow: from $t = 1000$ to $t = 10000$ the distance falls by the factor $9.8$ for $K = 1$ and $2.5$ for $K = 3$, while for $K = 2$ it reaches the rounding level. For $K = 5$ the solution tends to a cycle, which @exr:lvco-period-five computes. @fig:lvco-enrichment shows the cases $K = 2$ and $K = 5$.

```go file=examples/C23/competition/predator.go region=breakeven
// BreakEven returns the prey level xh = d/(m - d) at which the predator neither grows nor
// declines, the predator level yh = (1 - xh/K)(1 + xh)/m of the inner equilibrium, and
// the trace of the Jacobian matrix there.
func BreakEven(k, m, d float64) (xh, yh, trace float64) {
    xh = d / (m - d)
    yh = (1 - xh/k) * (1 + xh) / m
    trace = xh * (k - 1 - 2*xh) / (k * (1 + xh))
    return xh, yh, trace
}
```
:::

::: figure fig:lvco-enrichment {fig=c23-lvco-enrichment width=0.9 panels=2}
The nullclines of @eq:lvco-rm for $m = 2$ and $d = 1$. The parabola is the prey nullcline $y = g(x)/m$ and the vertical line is the predator nullcline $x = \hat x = 1$. (a) $K = 2$: the line is right of the hump at $0.5$, and the solution from $(0.5, 0.5)$ spirals into $E$. (b) $K = 5$: the line is left of the hump at $2$, and the solutions from $(0.5, 0.5)$ and from a point near $E$ tend to the same cycle.
:::

## The paradox of enrichment

Suppose that we feed the prey better, so that its carrying capacity $K$ grows, and nothing else changes. Then $\hat x$ stays fixed and the hump $(K - 1)/2$ moves to the right. For $K \le \hat x$ the predator cannot live. For $\hat x < K \le 2\hat x + 1$ predator and prey settle at $E$. For $K > 2\hat x + 1$ they cycle, and the cycle comes closer to the axes as $K$ grows: the least prey size on the cycle is $0.152942$ for $K = 4$ and $0.0465416$ for $K = 5$ (@exr:lvco-period-five). In a real population a size this small may well end in extinction by chance (@sec:popu-birth-death). This effect is the **paradox of enrichment**. Rosenzweig's abstract puts it so: "increasing the supply of limiting nutrients or energy tends to destroy the steady state" [@rosenzweig1971].

At $K = 2\hat x + 1$ the eigenvalues of $J$ cross the imaginary axis. This is the setting of the Hopf bifurcation of N10 (@thm:bif-hopf), but we do not check its hypotheses here, and @thm:lvco-rosenzweig does not need them.

::: remark rem:lvco-cheng (One cycle, stated)
In case 3 of @thm:lvco-rosenzweig the periodic orbit is unique. We state this result of Cheng and do not prove it here [@cheng1981]. The abstract of the paper says: "The uniqueness of a limit cycle for a predator-prey system is proved". In the abstract the system has a prey with logistic growth and a predator with a response of Michaelis-Menten type, which is the form of $h$. We have seen only the abstract, so we do not give the exact hypotheses of the paper.
:::

::: pitfall pit:lvco-dulac-left (The Dulac function left of the hump)
The Dulac function needs $\hat x \ge (K - 1)/2$. For $K = 5$, $m = 2$ and $d = 1$, the bracket in @eq:lvco-dulac-div at $x = \hat x = 1$ is $-\hat x(2\hat x + 1 - K) = 2 > 0$, while far from the line $x = 1$ it is negative. So $\operatorname{div}(\psi \mathbf{F})$ takes both signs, and the cycle of @ex:lvco-enrichment shows that no Dulac function exists there. The other hypotheses hold: the model is the same, and only the position of $\hat x$ relative to the hump changed.
:::

::: check chk:lvco-rosenzweig-macarthur
1. For $m = 3$ and $d = 1$, compute $\hat x$, and find the values of $K$ for each of the three cases of @thm:lvco-rosenzweig.
2. Check that $\psi F_1 = y^\gamma (g(x) - my)$ for the function $\psi$ of @eq:lvco-dulac.
3. Why does @lem:lvco-rm-boundary need $\hat x < K$? Which step fails for $\hat x > K$?
:::
