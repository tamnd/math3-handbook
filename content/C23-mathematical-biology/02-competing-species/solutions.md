---
title: Solutions
---

## Check yourself

::: answer chk:lvco-opening
1. $a = 1 \cdot 100/200 = 0.5$, $b = 3 \cdot 200/100 = 6$ and $\rho = 1/2$. Since $a < 1 < b$, the first species wins.
2. $du/ds = x'/(K_1 r_1) = u(1 - u - \alpha_{12} K_2 v/K_1) = u(1 - u - av)$, and $dv/ds = y'/(K_2 r_1) = (r_2/r_1) v (1 - v - \alpha_{21} K_1 u/K_2) = \rho v(1 - v - bu)$.
3. $(0, 0)$, $(K_1, 0)$, $(0, K_2)$ and $\big( K_1 (1 - a)/(1 - ab), K_2 (1 - b)/(1 - ab) \big)$.
:::

::: answer chk:lvco-two-competitors
1. $1 - ab = 0.875$, so $E = (0.75, 0.5)/0.875 = (6/7, 4/7)$. Then $\operatorname{tr} J = -2$ and $\det J = \rho x^* y^* (1 - ab) = 6/7$, so the eigenvalues are $-1 \pm \sqrt{1/7}$, that is $-0.622$ and $-1.378$. This is case 3.
2. At $E$ the diagonal entries of $J$ are $1 - 2x^* - a y^* = -x^*$ and $\rho(1 - 2y^* - b x^*) = -\rho y^*$. For $a, b < 1$ the trace is negative and $\det J = \rho x^* y^* (1 - ab) > 0$, so both eigenvalues have negative real parts.
3. By the symmetry $(x, y) \mapsto (y, x)$ the solution stays on the diagonal, where $x' = x(1 - 3x)$. It tends to the saddle $E = (1/3, 1/3)$.
:::

::: answer chk:lvco-planar-monotone
1. $\partial x'/\partial y = x > 0$ and $\partial y'/\partial x = y/2 > 0$, so the system is cooperative.
2. No. By Step 2 of the proof of @thm:lvco-planar-monotone the velocity stays in $Q_1$, so $x' \ge 0$ for all $t \ge 0$.
3. A periodic solution exists for all $t$ and is bounded, so by part 1 it has a limit. A periodic function with a limit is constant.
:::

::: answer chk:lvco-exclusion
1. No. The column space has dimension at most $2$ in $\mathbb{R}^4$, so almost every $\mathbf{m}$ lies outside it, and @thm:lvco-exclusion gives $\min_i x_i \to 0$.
2. The break-even levels are $0.2$ and $0.3$, so species 1 wins. The bound of @thm:lvco-one-resource decays at the rate $1 \cdot (0.3 - 0.2) = 0.1$.
3. $x_3 = x_1 x_2 e^{t/2} x_3(0)/(x_1(0) x_2(0))$ grows without bound, so the three sizes do not stay bounded.
:::

::: answer chk:lvco-averages
1. By @prop:lvco-averages the averages tend to $-A^{-1} \mathbf{r}$, whose third coordinate is $-1$. But each average of $x_3$ is $\ge 0.1$.
2. Now $\mathbf{r} = (1, 1)$ lies in the image of $A$. Every point of the segment $x + y = 1$, $x, y > 0$, is an inner equilibrium, and $A$ is still singular.
3. The proof compares $V$ at $\varphi_\eta$ of points near $\mathbf{p}$ with $V(\varphi_\eta(\mathbf{p}))$. This needs $\varphi_\eta(\mathbf{q}) \to \varphi_\eta(\mathbf{p})$ as $\mathbf{q} \to \mathbf{p}$.
:::

::: answer chk:lvco-lyapunov
1. Each term is $1/3 - (2/3) \ln 1.5 = 0.063023$, so $V(1, 1) = 0.1260$.
2. $D = \operatorname{diag}(1.6, 0.5)$ and $DA + A^{\mathsf T}D = \begin{pmatrix} -3.2 & -1.6 \\ -1.6 & -2 \end{pmatrix}$. The diagonal is negative and the determinant is $6.4 - 2.56 = 3.84 > 0$.
3. For $K > d/\sigma = 0.5$.
:::

::: answer chk:lvco-rosenzweig-macarthur
1. $\hat x = 1/2$. Case 1 for $K \le 0.5$, case 2 for $0.5 < K \le 2$, and case 3 for $K > 2$.
2. $\psi F_1 = \frac{(1 + x) y^\gamma}{x} \cdot \frac{x}{1 + x} (g(x) - my) = y^\gamma (g(x) - my)$.
3. Step (v) needs a box around $(K, 0)$ in which $y' > 0$, so $K - \varepsilon > \hat x$. For $\hat x > K$ the predator falls near $(K, 0)$, and by part 1 of @thm:lvco-rosenzweig the point $(K, 0)$ is the limit.
:::

::: answer chk:lvco-may-leonard
1. $\alpha + \beta = 1.5 < 2$, so part 1 applies. The limit is $\mathbf{x}^* = (0.4, 0.4, 0.4)$.
2. $\alpha + \beta = 2$ and $\alpha \ne \beta$, and the start is off the diagonal, so part 2 applies. The start has $S = 1$ and $P/S^3 = 1/32$, so the limit set is the curve $S = 1$, $P = 1/32$.
3. $\alpha + \beta = 2.3 > 2$ and $\beta < 1 < \alpha$. The factor is $0.9/0.6 = 1.5$.
:::

## Exercises

::: solution exr:lvco-nullcline-case
1. Case 1: positive starts tend to $(1, 0)$.
2. Case 2: they tend to $(0, 1)$.
3. Case 3: they tend to $E = (2/3, 2/3)$.
4. Case 4: $E = (0.5, 0.25)$ is a saddle, and a start off its stable curve tends to $(1, 0)$ or to $(0, 1)$.
:::

::: solution exr:lvco-inner-node
1. $E = (2/3, 2/3)$, $\operatorname{tr} J = -(x^* + \rho y^*) = -8/3$ and $\det J = \rho x^* y^* (1 - ab) = 1$. The eigenvalues are $(-8/3 \pm \sqrt{28/9})/2$, that is $-0.4514$ and $-2.2153$.
2. $(x^* + \rho y^*)^2 - 4 \rho x^* y^* (1 - ab) = (x^* - \rho y^*)^2 + 4 \rho ab x^* y^*$. This is positive, so the eigenvalues are real, distinct and negative.
:::

::: solution exr:lvco-break-even
1. The levels are $0.5/3 = 1/6$ and $0.5/2 = 1/4$. Species 1 wins, and the bound for species 2 decays at the rate $2(1/4 - 1/6) = 1/6$.
2. Now $\Sigma' = q(1 - \Sigma) - \mu x_1 \le q(1 - \Sigma)$, so $x_1$ stays bounded. Species 1 wins when $(0.5 + \mu)/3 < 1/4$, that is $0 < \mu < 0.25$. For $\mu > 0.25$ species 2 wins.
:::

::: solution exr:lvco-hump
1. $g'(x) = (K - 1 - 2x)/K$. For $K > 1$ the zero $(K - 1)/2$ lies in $(0, K)$, and $g((K - 1)/2) = \frac{K + 1}{2K} \cdot \frac{K + 1}{2}$. For $K \le 1$, $g' < 0$ on $(0, K]$.
2. The height is $36/40 = 0.9$. Here $\hat x = 1$ and $\hat y = g(1)/2 = 0.8$.
3. $(K - 1)/2 = 1$ gives $K = 3$.
:::

::: solution exr:lvco-a-equals-one
1. $x'/x - y'/(\rho y) = (1 - x - y) - (1 - y - bx) = (b - 1)x$.
2. By Step 2 of the proof of @thm:lvco-two-competitors the solution tends to an equilibrium $\mathbf{p}$, and by Step 3 it is not $(0, 0)$. Here $E = (0, 1)$. If $\mathbf{p} = (0, 1)$, then $\ln x - \frac{1}{\rho} \ln y \to -\infty$, but it increases by part 1. So $\mathbf{p} = (1, 0)$.
3. Step 3 excludes $(0, 0)$ and, since $b < 1$, also $(1, 0)$. So $\mathbf{p} = (0, 1)$.
:::

::: solution exr:lvco-diagonal-separatrix
1. With $a = b$ and $\rho = 1$, the map $(x, y) \mapsto (y, x)$ maps solutions to solutions. A start on the line and its image are the same point, so by uniqueness the solution stays on the line. There $x' = x(1 - (1 + a)x)$, and $x \to 1/(1 + a)$.
2. $x'/x - y'/y = (1 - x - ay) - (1 - y - ax) = (a - 1)(x - y)$. If $x > y$, then $x/y$ increases, so the limit is not $E$ and not $(0, 1)$. By Steps 2 and 3 of the proof of @thm:lvco-two-competitors it is $(1, 0)$.
3. By part 2 and its mirror image, only the starts on the line tend to $E$.
:::

::: solution exr:lvco-cooperative-bounded
1. $\partial x'/\partial y = 0.5 x > 0$ and $\partial y'/\partial x = 0.5 y > 0$. The equilibria are $(0, 0)$, $(1, 0)$, $(0, 1)$ and $(2, 2)$.
2. At $x = M$ and $0 \le y \le M$, $x' \le M(1 - M/2) \le 0$, and the same holds for $y$. The argument of Step 1 of the proof of @thm:lvco-two-competitors keeps the solution in the square.
3. Take $M \ge \max(2, x(0), y(0))$. The solution is bounded, so it tends to an equilibrium. Near $(0, 0)$, $(1, 0)$ and $(0, 1)$ the absent species grows at a rate $\ge 1/2$, so these are not limits.
:::

::: solution exr:lvco-saturating-uptake
1. The uptake terms cancel in the sum, so $\Sigma' = q(1 - \Sigma)$ and $\Sigma \to 1$.
2. The limit $\mathbf{p} = (\bar R, \bar x_1, \bar x_2)$ is an equilibrium with $\bar R + \bar x_1 + \bar x_2 = 1$. If $\bar x_1 = \bar x_2 = 0$, then $\bar R = 1$ and $x_1'/x_1 \to b_1 h(1) - q > 0$, since $h$ increases and $\lambda_1 < 1$. Then $x_1$ cannot tend to $0$. If $\bar x_2 > 0$, then $b_2 h(\bar R) = q$, so $\bar R = \lambda_2$, and $x_1'/x_1 \to b_1 h(\lambda_2) - q > 0$, so $\bar x_1 > 0$ and also $\bar R = \lambda_1$, which is false. So $\bar x_2 = 0$, $\bar x_1 > 0$, $\bar R = \lambda_1$ and $\bar x_1 = 1 - \lambda_1$.
3. $\lambda_1 = 1/4$ and $\lambda_2 = 1/2$, so the limit is $(0.25, 0.75, 0)$.
:::

::: solution exr:lvco-fishing
1. $x' = x(1 - E - y)$ and $y' = y(x - 1 - E)$, so $H' = (x - 1 - E)(1 - E - y) + (y - 1 + E)(x - 1 - E) = 0$. The level sets of $H$ in the open quadrant are compact, so each solution stays in a compact subset of it.
2. Here $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ is invertible, and the averages tend to $-A^{-1}\mathbf{r} = (1 + E, 1 - E)$.
3. Without fishing both averages are $1$. The fishing raises the average prey by $E$ and lowers the average predator by $E$.
:::

::: solution exr:lvco-period-five
1. The function `Cycle` gives the period $15.409107$, and the prey size runs from $0.0465416$ to $4.46662$.
2. For $K = 4$ the period is $13.078099$, and the prey size runs from $0.152942$ to $3.13969$. The smallest prey size is about $3.3$ times smaller for $K = 5$.
:::

::: solution exr:lvco-food-chain
1. From $x_3' = 0$, $x_2^* = d_3$. Then $x_1^* = 1 - d_3$ and $x_3^* = 1 - d_2 - d_3 > 0$.
2. $A + A^{\mathsf T} = \operatorname{diag}(-2, 0, 0)$, so @eq:lvco-vdot gives $\dot V = -(x_1 - x_1^*)^2$.
3. On $Z = \{x_1 = x_1^*\}$ an invariant solution has $x_1' = 0$, so $x_2 = d_3$. Then $x_2' = 0$, so $x_3 = x_3^*$. The largest invariant subset of $Z$ is $\{\mathbf{x}^*\}$. For the numbers, $\mathbf{x}^* = (0.7, 0.3, 0.5)$.
:::

::: solution exr:lvco-best-weights
1. Divide the condition $4 \rho w_1 w_2 > (a w_1 + \rho b w_2)^2$ by $w_2^2$: $a^2 r^2 - 2\rho(2 - ab) r + \rho^2 b^2 < 0$. The roots are $\rho (2 - ab \mp 2s)/a^2 = \rho (1 \mp s)^2/a^2$, since $s^2 = 1 - ab$.
2. The product of the ends is $\rho^2 (1 - s^2)^2/a^4 = \rho^2 b^2/a^2$.
3. $s = \sqrt{0.75}$, and the interval is $0.0717968 < r < 13.9282$.
:::

::: solution exr:lvco-refuge
1. At $x = c$, $x' = c > 0$, and $y = 0$ is invariant. $E = (c + d, (c + d)/d)$.
2. $u' = u + c - uy$. So $\dot V = \frac{u - d}{u}(u + c - uy) + (y - \hat y)(u - d) = (u - d) \big( 1 + c/u - \hat y \big)$. With $1 - \hat y = -c/d$ this is $(u - d)(c/u - c/d) = -c(u - d)^2/(ud)$.
3. $V$ tends to $\infty$ at the edges of the set, so the sets $V \le k$ are compact. On $Z = \{u = d\}$ an invariant solution has $u' = 0$, that is $y = \hat y$. So @thm:lyap-lasalle gives the limit $E$. For $c = 0$, $\dot V = 0$, so the orbits lie on the level curves of $V$, which are closed.
:::

::: solution exr:lvco-equal-competitors
1. Let $I$ be the set of species present, with $k$ elements. Then $x_i = 1/(1 + a(k - 1))$ for $i \in I$ and $x_j = 0$ otherwise.
2. $A = -(1 - a)I - a \mathbf{1}\mathbf{1}^{\mathsf T}$ has the eigenvalues $-(1 - a)$ and $-(1 - a + an)$, both negative. With $D = I$ part 2 of @thm:lvco-global-stability applies.
3. $1 - ak/(1 + a(k - 1)) = (1 - a)/(1 + a(k - 1)) > 0$, so the absent species can invade.
:::

::: solution exr:lvco-cooperation-bound
1. $E = \big( (1 + a)/(1 - ab), (1 + b)/(1 - ab) \big)$, and $x^* - a y^* = 1$. At $x = \sigma x^*$ and $y \le \sigma y^*$, $1 - x + ay \le 1 - \sigma \le 0$, and in the same way for $y$. Each start lies in such a box.
2. The equations $x = 1 + ay$, $y = 1 + bx$ give $x(1 - ab) = 1 + a$, which has no positive solution. A solution that exists only up to a finite time is unbounded. If a positive solution existed for all $t \ge 0$ and were bounded, @cor:lvco-planar-convergence would give an equilibrium as its limit. At $(0, 0)$, $(1, 0)$ and $(0, 1)$ the absent species grows, so none is the limit.
:::

::: solution exr:lvco-waiting-times
1. The arriving species needs the time $L_k/(1 - \beta)$. In that time the leaving species falls to $\ln x = -c - (\alpha - 1) T_k = -(c + \lambda L_k)$, and it is the arriving species of the next visit.
2. $L_k \to \infty$ for $\lambda > 1$, so $T_{k + 1}/T_k = \lambda + c/L_k \to \lambda$. Also $\alpha - 1 > 1 - \beta$ exactly when $\alpha + \beta > 2$.
3. $\lambda = 2$, and the ratios in the table rise to $1.96$.
:::

::: solution exr:lvco-cyclic-averages
1. $\tau_k = T_1 (\lambda^k - 1)/(\lambda - 1)$. Up to $\tau_{3j}$ the solution spends $T_1(\lambda^2 + \lambda^5 + \dots + \lambda^{3j - 1})$ at $\mathbf{e}_3$, and a share of $\tau_{3j}$ that tends to $\lambda^2(\lambda - 1)/(\lambda^3 - 1) = \lambda^2/(1 + \lambda + \lambda^2)$. In the same way $\mathbf{e}_2$ and $\mathbf{e}_1$ get the shares $\lambda/(1 + \lambda + \lambda^2)$ and $1/(1 + \lambda + \lambda^2)$. So $\mathbf{z}(\tau_{3j}) \to (1, \lambda, \lambda^2)/(1 + \lambda + \lambda^2)$.
2. The shift gives $(\lambda^2, 1, \lambda)/(1 + \lambda + \lambda^2)$ and $(\lambda, \lambda^2, 1)/(1 + \lambda + \lambda^2)$. For $\lambda > 1$ these three points differ.
3. $(1, 2, 4)/7$, $(4, 1, 2)/7$ and $(2, 4, 1)/7$.
:::

::: solution exr:lvco-lean-identity
By the proof of @lem:lvco-cyclic-identity, $P' = P(3 - (1 + \alpha + \beta)S)$ and $S' = S - S^2 + (2 - \alpha - \beta)Q$ along solutions. Since $(P/S^3)' = (P'S - 3PS')/S^4$, the identity gives @eq:lvco-cyclic-identity. Both sides are polynomials, so the tactic `ring` proves it.

The file was checked against Mathlib; it uses only the axioms `propext`, `Classical.choice` and `Quot.sound`.

```lean
import Mathlib

/-- The polynomial identity behind the ratio `P / S ^ 3` of the May-Leonard system.
Here `f₁, f₂, f₃` are the right sides of the three equations, the left side is
`P' S - 3 P S'`, and the right side is `P (1 - (α + β) / 2)` times the sum of squares. -/
theorem may_leonard_identity (a b c α β : ℝ) :
    ((a * (1 - a - α * b - β * c)) * b * c + a * (b * (1 - b - α * c - β * a)) * c
        + a * b * (c * (1 - c - α * a - β * b))) * (a + b + c)
      - 3 * (a * b * c) * (a * (1 - a - α * b - β * c) + b * (1 - b - α * c - β * a)
        + c * (1 - c - α * a - β * b))
      = a * b * c * (1 - (α + β) / 2) * ((a - b) ^ 2 + (b - c) ^ 2 + (c - a) ^ 2) := by
  ring
```
:::
