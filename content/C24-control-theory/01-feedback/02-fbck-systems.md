---
title: Control systems and their solutions
---

A cart on a rail obeys $p'' = u$, where $u(t)$ is the force per unit mass that we choose. With the state $x = (p, p')$ this reads $x_1' = x_2$, $x_2' = u$. Let the force be $1$ on $[0, 1)$ and $-1$ on $[1, 2]$. Then the velocity $x_2$ has a corner at $t = 1$, and the equation fails there. Which controls do we allow, and in which sense does $x$ solve the equation?

## Systems, controls and solutions

We write $|\cdot|$ for the Euclidean norm on $\mathbb{R}^n$, $\lVert M \rVert$ for the [[operator-norm|operator norm]] of a matrix, and $\overline{B}(\xi, \rho)$ for the closed ball. The time is continuous, and all numbers are real until Section 1.6.

::: definition def:fbck-control-system (Control system) {lean="none: no Lean tie is planned"}
Let $n, m \ge 1$, let $X \subseteq \mathbb{R}^n$ be open and nonempty, and let $U \subseteq \mathbb{R}^m$ be nonempty. Let $f : X \times \mathbb{R}^m \to \mathbb{R}^n$ be continuous, with a derivative $D_x f$ in $x$ that is continuous on $X \times \mathbb{R}^m$. The **control system** $x' = f(x, u)$ has the states $x(t) \in X$ and the control values $u(t) \in U$.
:::

The set $U$ restricts only the controls, so the theorems below hold for each $U$, also for a $U$ with one point.

::: definition def:fbck-admissible (Admissible control) {lean="none: no Lean tie is planned"}
Let $J \subseteq \mathbb{R}$ be an interval with more than one point. An **admissible control** on $J$ is a Lebesgue [[measurable-function|measurable function]] $u : J \to \mathbb{R}^m$ with $u(t) \in U$ for each $t \in J$, whose [[essential-supremum|essential supremum]] $\operatorname{ess\,sup}_I |u|$ is finite on each bounded interval $I \subseteq J$.
:::

Let $x : I \to X$ be continuous on an interval $I \subseteq J$. Then $t \mapsto f(x(t), u(t))$ is measurable. Indeed, the preimage of an open box under $t \mapsto (x(t), u(t))$ is an intersection of preimages under the coordinates, and the open boxes generate the Borel sets. So this map is measurable by @prop:mfn-test-sets, and @prop:mfn-composition gives the claim. If $I = [a, b]$ and $|u| \le r$ almost everywhere on $I$, then $|f(x(t), u(t))|$ is at most the maximum of $|f|$ on the compact set $x(I) \times \overline{B}(0, r)$ for almost every $t$. So this function is integrable on $I$.

::: definition def:fbck-solution (Carathéodory solution) {lean="none: no Lean tie is planned"}
Let $u$ be an admissible control on $J$, let $t_0 \in J$ and $x^0 \in X$, and let $I \subseteq J$ be an interval with $t_0 \in I$. A **Carathéodory solution** on $I$ with $x(t_0) = x^0$ is a function $x : I \to X$ with $x(t_0) = x^0$ that is [[absolutely-continuous-function|absolutely continuous]] on each compact interval in $I$ and satisfies $x'(t) = f(x(t), u(t))$ for almost every $t \in I$.
:::

We say "solution" for short. By @thm:ldiff-ftc, applied to each coordinate on each compact interval, a continuous $x : I \to X$ is a solution with $x(t_0) = x^0$ if and only if
$$ x(t) = x^0 + \int_{t_0}^t f(x(s), u(s)) \, ds \qquad \text{for all } t \in I . $$ {#eq:fbck-integral-form}
Part 2 of @thm:ldiff-ftc gives one direction. For the other, the integrand is integrable, part 1 gives the derivative almost everywhere, and part 2 gives absolute continuity. A change of $u$ on a null set changes no solution.

## Existence and uniqueness

::: theorem thm:fbck-caratheodory (Existence and uniqueness for measurable controls) {lean="none: no Lean tie is planned"}
Let $x' = f(x, u)$ be a control system, let $u$ be an admissible control on an interval $J$, and let $t_0 \in J$ and $x^0 \in X$.

1. Two solutions with $x(t_0) = x^0$ agree on the intersection of their intervals.
2. There is a solution with $x(t_0) = x^0$ on an interval $J_{\max} \subseteq J$ that contains the interval of each such solution. It is the maximal solution. The interval $J_{\max}$ is relatively open in $J$.
3. Let $t^+ = \sup J_{\max}$ lie in $J$ but not in $J_{\max}$. Then the solution leaves each compact set $K \subseteq X$ for good: there is an $s < t^+$ with $x(t) \notin K$ for all $t \in (s, t^+)$. The same holds at the left end of $J_{\max}$.
:::

So a life can end only before the control ends, and then by an escape. The theorems of N4, Chapter 3, have continuous data, so we prove all three parts again.

The proof has four steps. Step 1 bounds $f$ and its Lipschitz constant in $x$ near a compact set, for $|u| \le r$. Step 2 finds a solution near each start by Banach's fixed point theorem, on an interval whose length depends only on these bounds. Step 3 proves uniqueness. Step 4 joins the solutions, and uses the length of Step 2 at the end of the life.

::: proof
*Step 1.* Let $[a, b] \subseteq J$ be compact, let $r \ge \operatorname{ess\,sup}_{[a, b]} |u|$, and let $K \subseteq X$ be compact. If $X = \mathbb{R}^n$, take $\rho = 1$. Otherwise the distance to $\mathbb{R}^n \setminus X$ is continuous and positive on $K$. So there is a $\rho > 0$ with $K_\rho = \{ y : \operatorname{dist}(y, K) \le \rho \} \subseteq X$. The set $K_\rho$ is closed and bounded, so it is compact. Put
$$ \begin{aligned} M &= 1 + \max \{ |f(y, v)| : y \in K_\rho , \ |v| \le r \} , \\ L &= 1 + \max \{ \lVert D_x f(y, v) \rVert : y \in K_\rho , \ |v| \le r \} . \end{aligned} $$
Let $\xi \in K$, $y, z \in \overline{B}(\xi, \rho)$ and $|v| \le r$. The convex ball $\overline{B}(\xi, \rho)$ lies in $K_\rho$, so @thm:bder-mean-value for $y \mapsto f(y, v)$ gives
$$ |f(y, v) - f(z, v)| \le L |y - z| . $$ {#eq:fbck-lipschitz}

*Step 2.* Let $h = \min(\rho / M, 1 / (2L))$, let $\xi \in K$ and $s \in [a, b]$, and put $I = [s - h, s + h] \cap [a, b]$. The set $\mathcal{Y}$ of continuous $y : I \to \overline{B}(\xi, \rho)$ is closed in the Banach space $C(I; \mathbb{R}^n)$ with the max norm, so it is complete. For $y \in \mathcal{Y}$ put
$$ (\Gamma y)(t) = \xi + \int_s^t f(y(\sigma), u(\sigma)) \, d\sigma \qquad (t \in I) . $$
The integrand is measurable and bounded by $M$ almost everywhere. So $\Gamma y$ is continuous with $|\Gamma y(t) - \xi| \le M h \le \rho$, and $\Gamma$ maps $\mathcal{Y}$ into itself. By @eq:fbck-lipschitz with $v = u(\sigma)$, $\lVert \Gamma y - \Gamma z \rVert \le L h \lVert y - z \rVert \le \frac12 \lVert y - z \rVert$. By @thm:cmap-banach, $\Gamma$ has a fixed point, and by @eq:fbck-integral-form it is a solution on $I$ with $y(s) = \xi$.

*Step 3.* Let $x$ and $y$ be solutions with $x(t_0) = y(t_0) = x^0$ on intervals $I_1$ and $I_2$, and let $I = I_1 \cap I_2$. Let $t^*$ be the supremum of the $t \in I$ with $t \ge t_0$ and $x = y$ on $[t_0, t]$. Suppose that $t^* < \sup I$. Then $t^* \in I$, and $x(t^*) = y(t^*)$ by continuity. Take $b \in I$ with $b > t^*$, and apply Step 1 on $[t^*, b]$ with $K = \{ x(t^*) \}$. By continuity there is an $\eta \in (0, b - t^*]$ with $L \eta < 1$ such that $x(t), y(t) \in \overline{B}(x(t^*), \rho)$ for $t \in [t^*, t^* + \eta]$. Let $w$ be the maximum of $|x - y|$ on this interval. By @eq:fbck-integral-form from $t^*$ and by @eq:fbck-lipschitz, $|x(t) - y(t)| \le \int_{t^*}^t L |x - y| \le L \eta w$. So $w \le L \eta w$ and $w = 0$, against the choice of $t^*$. Hence $x = y$ on $I \cap [t_0, \infty)$, and the same argument works to the left of $t_0$.

*Step 4.* Let $J_{\max}$ be the union of the intervals of all solutions with $x(t_0) = x^0$. By Step 3 they define one function $x$ on $J_{\max}$. Each $[c, d] \subseteq J_{\max}$ lies in the union of two such intervals, and both contain $t_0$. So $x$ is absolutely continuous on $[c, d]$, and $x$ is a solution. Step 2 with $K = \{ x^0 \}$ and $s = t_0$ gives a solution on a neighbourhood of $t_0$ in $J$. Let $t^+ = \sup J_{\max}$ lie in $J_{\max}$ with $t^+ < \sup J$. Step 2 with $s = t^+$ and $\xi = x(t^+)$ gives a solution $y$ on some $[t^+, t^+ + h']$. Then $x$ followed by $y$ satisfies @eq:fbck-integral-form on a larger interval, which is impossible. The left end is the same. This proves parts 1 and 2.

For part 3, let $K \subseteq X$ be compact, and suppose that there are $t_k \in J_{\max}$ with $t_k \to t^+$ and $x(t_k) \in K$. Apply Step 1 on $[t_0, t^+]$ with this $K$, and take $k$ with $t_k > t^+ - h$. Step 2 with $s = t_k$ and $\xi = x(t_k)$ gives a solution $y$ on an interval that contains $[t_k, t^+]$. By Step 3 from the start time $t_k$, $y = x$ on $[t_k, t^+)$. So $x$ extends to $J_{\max} \cup \{ t^+ \}$, against $t^+ \notin J_{\max}$.
:::

::: corollary cor:fbck-linear-growth (Linear growth) {lean="none: no Lean tie is planned"}
Let $X = \mathbb{R}^n$, and for each $r > 0$ let there be a $c_r$ with $|f(x, v)| \le c_r (1 + |x|)$ for all $x$ and all $|v| \le r$. Then for each admissible control on $J$ and each start, the maximal solution lives on all of $J$.
:::

::: proof
Let $t^+ = \sup J_{\max}$ lie in $J$ but not in $J_{\max}$, and let $|u| \le r$ almost everywhere on $[t_0, t^+]$. For $t \in [t_0, t^+)$, @eq:fbck-integral-form gives $1 + |x(t)| \le 1 + |x^0| + \int_{t_0}^t c_r (1 + |x|)$. The bound of @thm:dep-gronwall with the constants $\alpha = 1 + |x^0|$ and $\beta = c_r$ gives $1 + |x(t)| \le \alpha e^{c_r (t - t_0)}$. So $x$ stays in a compact ball near $t^+$, against part 3 of @thm:fbck-caratheodory. The left end is the same.
:::

## Linear equations with integrable coefficients

Linear equations come back in each chapter, with coefficients that are only integrable. The theorem above does not cover them, since $A(t)$ need not be bounded.

::: proposition prop:fbck-linear (Linear equations with integrable data) {lean="none: no Lean tie is planned"}
Let $J$ be an interval, and let $A : J \to \mathbb{R}^{n \times n}$ and $b : J \to \mathbb{R}^n$ be integrable on each compact interval in $J$.

1. For each $t_0 \in J$ and $x^0 \in \mathbb{R}^n$ the equation $x' = A(t) x + b(t)$ has exactly one solution on $J$ with $x(t_0) = x^0$, in the sense of @def:fbck-solution.
2. For $s \in J$ let $\Phi(\cdot, s)$ be the solution of $\partial_t \Phi(t, s) = A(t) \Phi(t, s)$ with $\Phi(s, s) = I$, column by column. This [[principal-matrix-solution|principal matrix]] is continuous on $J \times J$, and for all $t, s, r \in J$
$$ \Phi(t, s) \Phi(s, r) = \Phi(t, r) , \qquad \Phi(t, s)^{-1} = \Phi(s, t) . $$
For each $t \in J$, $\partial_s \Phi(t, s) = -\Phi(t, s) A(s)$ for almost every $s \in J$.
3. The solution of part 1 is given by the [[variation-of-constants|variation of constants]]
$$ x(t) = \Phi(t, t_0) x^0 + \int_{t_0}^t \Phi(t, s) b(s) \, ds . $$ {#eq:fbck-variation}
:::

::: proof
*Part 1.* Let $[c, d] \subseteq J$ contain $t_0$. The function $\alpha = \lVert A \rVert$ is integrable on $[c, d]$, and $t \mapsto \int_c^t \alpha$ is uniformly continuous. So there are points $c = \tau_0 < \tau_1 < \dots < \tau_N = d$ with $\int_{\tau_{i-1}}^{\tau_i} \alpha \le \frac12$. On a piece $P = [\tau_{i-1}, \tau_i]$, with $\sigma \in P$ and $\xi \in \mathbb{R}^n$, the map $(\Gamma y)(t) = \xi + \int_\sigma^t (A y + b)$ on $C(P; \mathbb{R}^n)$ satisfies $\lVert \Gamma y - \Gamma z \rVert \le \frac12 \lVert y - z \rVert$. As for @eq:fbck-integral-form, its fixed points are the solutions on $P$ with $y(\sigma) = \xi$, and by @thm:cmap-banach there is exactly one. Start on the piece that contains $t_0$, with $\sigma = t_0$, and go from piece to piece in both directions, with $\sigma$ the common end. This gives exactly one solution on $[c, d]$, and these solutions agree on overlaps.

*Part 2.* Fix $s, r \in J$. Both $t \mapsto \Phi(t, s) \Phi(s, r)$ and $t \mapsto \Phi(t, r)$ solve $Y' = A(t) Y$ and equal $\Phi(s, r)$ at $t = s$. By part 1 they are equal, and $r = t$ gives $\Phi(t, s) \Phi(s, t) = I$. Fix $t_0$ and put $\Psi(t) = \Phi(t, t_0)$, so $\Phi(t, s) = \Psi(t) \Psi(s)^{-1}$. By Cramer's rule $\Psi^{-1}$ is continuous, so $\Phi$ is continuous. On a compact interval let $C$ be the maximum of $\lVert \Psi^{-1} \rVert$. The identity
$$ \Psi(s')^{-1} - \Psi(s)^{-1} = -\Psi(s')^{-1} ( \Psi(s') - \Psi(s) ) \Psi(s)^{-1} $$ {#eq:fbck-inverse-difference}
gives $\lVert \Psi(s')^{-1} - \Psi(s)^{-1} \rVert \le C^2 \lVert \Psi(s') - \Psi(s) \rVert$, so $\Psi^{-1}$ is absolutely continuous. At each $s$ with $\Psi'(s) = A(s) \Psi(s)$, @eq:fbck-inverse-difference divided by $s' - s$ gives $(\Psi^{-1})'(s) = -\Psi(s)^{-1} A(s)$. Multiply by $\Psi(t)$ on the left.

*Part 3.* Put $c(t) = x^0 + \int_{t_0}^t \Psi(s)^{-1} b(s) \, ds$. It is absolutely continuous with $c' = \Psi^{-1} b$ almost everywhere. A product of absolutely continuous functions on a compact interval is absolutely continuous, so $x = \Psi c$ is, and $x' = \Psi' c + \Psi c' = A x + b$ almost everywhere, with $x(t_0) = x^0$. So $x$ is the solution of part 1, and $\Psi(t) \Psi(s)^{-1} = \Phi(t, s)$ turns $x = \Psi c$ into @eq:fbck-variation.
:::

A time that enters $f$ becomes a coordinate. For $x' = f(t, x, u)$ add the state $x_{n+1}$ with $x_{n+1}' = 1$ and $x_{n+1}(t_0) = t_0$. The new right side $(f(x_{n+1}, x, u), 1)$ fits @def:fbck-control-system when $f$ and its derivatives in $t$ and $x$ are continuous.

## Examples

Let $f(x, u) = u x$ on $X = \mathbb{R}$, with $u = 1$ on $[0, 1)$, $u = -1$ on $[1, 2]$ and $x(0) = 1$. By @prop:fbck-linear with $\Phi(t, s) = e^{\int_s^t u}$, the solution is $x(t) = e^t$ on $[0, 1]$ and $x(t) = e^{2 - t}$ on $[1, 2]$. It has no derivative at $t = 1$. Since $|u x| \le r (1 + |x|)$ for $|u| \le r$, each solution lives as long as its control, by @cor:fbck-linear-growth.

The equation $x' = x^2 + u$ with $u = 0$ on $J = [0, 2]$ and $x(0) = 1$ has the solution $x(t) = 1/(1 - t)$. Here $J_{\max} = [0, 1)$ and $t^+ = 1 \in J$, and the solution leaves each compact set for good.

Without a continuous derivative in $x$, uniqueness fails. The field $f(x, u) = 2 \sqrt{|x|}$ is continuous, and $x(0) = 0$ has the solutions $x = 0$ and $x(t) = t^2$ on $[0, \infty)$. In Step 1 no Lipschitz constant $L$ exists near $0$.

::: check chk:fbck-systems
1. Solve $x' = -x + u$ with $x(0) = 0$, $u = 1$ on $[0, 1)$ and $u = 0$ on $[1, \infty)$. At which time has $x$ no derivative?
2. Does $f(x, u) = x u^2$ satisfy the hypothesis of @cor:fbck-linear-growth?
3. The solution of $x' = 1 + x^2 + u$ with $u = 0$ and $x(0) = 0$ is $\tan t$. Find $J_{\max}$ for $J = [0, 2]$.
:::
