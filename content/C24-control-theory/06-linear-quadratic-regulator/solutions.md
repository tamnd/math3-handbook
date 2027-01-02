---
title: Solutions
---

## Check yourself

::: answer chk:lqrg-opening
1. Here $A + BK$ has the rows $(0, 1)$ and $(-2, -2)$, and $M = Q + K^{\mathsf T} K$ has the rows $(5, 4)$ and $(4, 4)$. The equation $(A + BK)^{\mathsf T} X + X (A + BK) = -M$ gives $x_{12} = 5/4$, $x_{22} = 13/8$ and $x_{11} = 7/4$. The price from $(1, 0)$ is $x_{11} = 1.75$.
2. $-6X = -6$ gives $X = 1$, and $\int_0^\infty 6 e^{-6t} \, dt = 1$.
3. The solution is $x(t) = e^{(A + BK) t} x(0)$, linear in $x(0)$. So the integrand is a quadratic form in $x(0)$, and so is its integral.
:::

::: answer chk:lqrg-finite
1. $\frac{d}{dt} \tanh(T - t) = -(1 - \tanh^2(T - t)) = p^2 - 1$, and $\tanh 0 = 0$.
2. $P^{\mathsf T}$ solves the same equation with the same value $S^{\mathsf T} = S$ at $T$. The solution is unique, so $P^{\mathsf T} = P$. The argument does not need constant data.
3. Yes. For $T < \pi/2$, $p(t) = -\tan(T - t)$ exists on $[0, T]$, and $u^2 - x^2 = (u + px)^2 - \frac{d}{dt}(p x^2)$. With $p(T) = 0$ the price is $p(0) x(0)^2 + \int_0^T (u + px)^2 \, dt \ge 0$ when $x(0) = 0$.
:::

::: answer chk:lqrg-hamiltonian
1. $H = \begin{bmatrix} a & -b^2/r \\ -q & -a \end{bmatrix}$, with the eigenvalues $\pm \sqrt{a^2 + q b^2 / r}$.
2. Yes. Here $J H = \begin{bmatrix} 3 & -1 \\ -1 & -2 \end{bmatrix}$ is symmetric. A $2 \times 2$ matrix is a Hamiltonian matrix if and only if its trace is $0$.
3. The system is linear with continuous coefficients, so its solution with given values at $T$ is unique by @prop:fbck-linear.
:::

::: answer chk:lqrg-infinite
1. $-2p - p^2 + 3 = 0$ gives $p = 1$ or $p = -3$. So $p = 1$, the gain is $-1$, and the closed loop is $x' = -2x$.
2. $(x^0)^{\mathsf T} \Pi(T) x^0$ is the least price on $[0, T]$ over all controls. The law $u = K_0 x$ is one of them, so any stabilizing $K_0$ gives a bound.
3. The control $u = 0$ costs $0$, so $P = 0$. Each control with price $0$ has $u = 0$ almost everywhere, so $u = 0$ is the only optimal control. The closed loop $x' = Ax$ is stable.
:::

::: answer chk:lqrg-subspace
1. The stable eigenvalue is $-\sqrt{a^2 + q b^2 / r}$. By @ex:lqrg-scalar-infinite the closed loop is $a - b^2 p / r = a - (a + \sqrt{a^2 + q b^2 / r})$, the same number.
2. With $C = 0$ the rank condition @eq:lqrg-axis-rank fails at $\omega = 0$. The equation is $-p^2 = 0$, so $p = 0$ is the only solution, and $A - Gp = 0$ is not Hurwitz.
3. In the step from $(Z_2 w)^* N (Z_2 w) = 0$ to $N Z_2 w = 0$. For an indefinite $N$ this step fails.
:::

::: answer chk:lqrg-kleinman
1. $2(-2) p_0 = -(1 + 4)$ gives $p_0 = 1.25$. Then $k_1 = -1.25$ and $2(-1.25) p_1 = -(1 + 1.5625)$ gives $p_1 = 1.025$. The limit is the solution $p = 1$ of $1 - p^2 = 0$.
2. The law $u = K_i x$ is one control, and $(x^0)^{\mathsf T} P x^0$ is the least price over all controls by @thm:lqrg-infinite.
3. $p_i - 3 = (p_{i-1}^2 - 6 p_{i-1} + 9) / (2 (p_{i-1} - 1)) = (p_{i-1} - 3)^2 / (2 (p_{i-1} - 1))$. If $p_{i-1} > 3$, this is positive. Induction gives the claim.
:::

::: answer chk:lqrg-margin
1. $2p - p^2 + 8 = 0$ gives $p = 4$ and $K = -4$. Then $1 - 4\mu < 0$ exactly for $\mu > \frac14$, so the gain margin is $(\frac14, \infty)$.
2. Only in the last step, where $A v = \lambda v$, $Q v = 0$ and $\operatorname{Re} \lambda \ge 0$ contradict @thm:obsv-detectable (b).
3. $A + \mu B K$ has the polynomial $s^2 + \sqrt2 \mu s + \mu$. It is Hurwitz exactly for $\mu > 0$, so the gain margin is $(0, \infty)$.
:::

::: answer chk:lqrg-discrete
1. $A^{\mathsf T} X A = 0$ and $A^{\mathsf T} X B = 0$, so $\mathcal{F}(X) = Q$ and $K_X = 0$. The term $x_0^{\mathsf T} Q x_0$ is paid by each control, and $u = 0$ makes all later terms $0$.
2. $Q v = 0$ forces $v = 0$, so no eigenvector satisfies it.
3. The fixed point $3$, since $p_0 > 0$.
:::

::: answer chk:lqrg-policy
1. $C = 2 (1.25)(1.64) / (1 - 0.16) = 4.1 / 0.84 = 205/42 \approx 4.881$.
2. The lower bound of each term uses $\sigma_{\min}(Q) > 0$. For $K = 0$ the price is $\sum_k 0 = 0$, but $A_K = 2$ has its eigenvalue outside the unit disc.
3. The field $-\nabla C$ is defined on $\mathcal{S}$, and the maximal solution stays in the compact set $\mathcal{L}_{C(K_0)} \subseteq \mathcal{S}$, at a positive distance from the boundary of $\mathcal{S}$.
:::

## Exercises

::: solution exr:lqrg-scalar-horizon
In $\tau = T - t$ the equation reads $dp/d\tau = 3 + 2p - p^2 = (3 - p)(1 + p)$ with $p = 0$ at $\tau = 0$. Separate the variables: $\frac14 \bigl( \frac{1}{3 - p} + \frac{1}{1 + p} \bigr) dp = d\tau$, so $\frac14 \ln \frac{1 + p}{3 - p} = \tau - \frac14 \ln 3$. This gives $3(1 + p) = e^{4\tau} (3 - p)$ and the formula. The optimal law is $u = -p(T - t) \, x$. As $T \to \infty$, $p \to 3$, the law tends to $u = -3x$, and the closed loop to $x' = -2x$.
:::

::: solution exr:lqrg-price-of-law
Here $A + BK$ has the rows $(0, 1)$ and $(-1, -2)$, and $Q + K^{\mathsf T} K$ has the rows $(2, 2)$ and $(2, 4)$. The Lyapunov equation gives $x_{12} = 1$, $x_{22} = 3/2$ and $x_{11} = 3/2$, so the price from $x^0$ is $(x^0)^{\mathsf T} X x^0$ with $X = \begin{bmatrix} 3/2 & 1 \\ 1 & 3/2 \end{bmatrix}$. From $(1, 0)$ it is $1.5$, above $\sqrt2 \approx 1.4142$.
:::

::: solution exr:lqrg-integrator
@eq:lqrg-are reads $4 - p^2 = 0$, so $p = 2$, the gain is $-2$, and the closed loop is $x' = -2x$. Since $q > 0$, @thm:lqrg-detectable shows that $p = 2$ is the only solution $p \ge 0$.
:::

::: solution exr:lqrg-fibonacci
$\mathcal{F}(p) = 1 + p - p^2/(1 + p) = (1 + 2p)/(1 + p)$. The iterates from $0$ are $1$, $3/2$, $8/5$ and $21/13$, quotients of Fibonacci numbers. Since $Q = 1 > 0$ and $K_0 = -1$ gives the loop $0$, @thm:lqrg-discrete applies. The fixed point solves $p^2 - p - 1 = 0$, so $p = \varphi = (1 + \sqrt5)/2$. The gain is $-\varphi/(1 + \varphi) = -1/\varphi$, since $1 + \varphi = \varphi^2$. The closed loop is $x_{k+1} = (1 - 1/\varphi) x_k = \varphi^{-2} x_k \approx 0.382 \, x_k$.
:::

::: solution exr:lqrg-monotone
The right side of @eq:lqrg-riccati is a polynomial in $P$, so $P$ is infinitely differentiable. Differentiate $-P' = A^{\mathsf T} P + P A - P G P + Q$: we get $-W' = A^{\mathsf T} W + W A - W G P - P G W = F^{\mathsf T} W + W F$. Since $P(T) = 0$, the equation at $t = T$ gives $W(T) = -Q$.

Now let $V = -\Psi^{\mathsf T} Q \Psi$. Then

$$ V' = -(\Psi')^{\mathsf T} Q \Psi - \Psi^{\mathsf T} Q \Psi' = F^{\mathsf T} \Psi^{\mathsf T} Q \Psi + \Psi^{\mathsf T} Q \Psi F = -F^{\mathsf T} V - V F , $$

and $V(T) = -Q$. So $V$ and $W$ solve the same linear equation with the same value at $T$, and $V = W$ because a linear equation has only one solution with a given value. Hence $P'(t) = -\Psi(t)^{\mathsf T} Q \Psi(t) \preceq 0$. For each $v$, the function $t \mapsto v^{\mathsf T} P(t) v$ has the derivative $-(\Psi(t) v)^{\mathsf T} Q \, \Psi(t) v \le 0$, so it does not increase. So $P(t) \succeq P(t')$ for $t \le t'$.

If $x' = F x$, then $(\Psi x)' = -\Psi F x + \Psi F x = 0$, so $\Psi(t) x(t) = \Psi(T) x(T) = x(T)$. The optimal motion solves $x' = F x$, so along it $x(t)^{\mathsf T} P'(t) x(t) = -x(T)^{\mathsf T} Q x(T)$. This gives more than the monotonicity in the proof of @thm:lqrg-infinite: it gives $P'$ itself. A program confirms the formula to $10^{-13}$ for the double integrator and for a random plant with three states. With the factors in the other order, $-\Psi Q \Psi^{\mathsf T}$, it fails.
:::

::: solution exr:lqrg-jordan
By @prop:lqrg-pairs, $H$ is similar to $-H^{\mathsf T}$. Each Jordan block is similar to its transpose by the permutation that reverses the order of the basis. So each matrix is similar to its transpose, and $-H^{\mathsf T}$ is similar to $-H$. Write a Jordan block as $\lambda I + U$, where $U$ has ones directly above the diagonal and zeros elsewhere. The matrix $-(\lambda I + U)$ is similar to $-\lambda I + U$, by the diagonal matrix with the entries $1, -1, 1, \dots$. So the Jordan form of $-H$ has, for $-\lambda$, the blocks that $H$ has for $\lambda$. Since $H$ is similar to $-H$, the claim follows.
:::

::: solution exr:lqrg-cross-term
With $u = v - R^{-1} N^{\mathsf T} x$, expand: $x^{\mathsf T} Q x + 2 x^{\mathsf T} N u + u^{\mathsf T} R u = x^{\mathsf T} (Q - N R^{-1} N^{\mathsf T}) x + v^{\mathsf T} R v$, and $x' = (A - B R^{-1} N^{\mathsf T}) x + B v$. The matrix $\hat Q = Q - N R^{-1} N^{\mathsf T}$ is positive semidefinite: it is the value of the block form at $(x, -R^{-1} N^{\mathsf T} x)$. The pair $(\hat A, B)$ with $\hat A = A - B R^{-1} N^{\mathsf T}$ is stabilizable when $(A, B)$ is, since $A + BK = \hat A + B (K + R^{-1} N^{\mathsf T})$. The map $u \mapsto v$ is a bijection of the controls. So the Riccati equation is $\hat A^{\mathsf T} P + P \hat A - P G P + \hat Q = 0$, the optimal $v$ is $-R^{-1} B^{\mathsf T} P x$, and the optimal law is $u = -R^{-1} (B^{\mathsf T} P + N^{\mathsf T}) x$.
:::

::: solution exr:lqrg-tracking
$0 = 2 + u_r$ gives $u_r = -2$. Let $x(t) \to 2$, and choose $t_0$ with $x(t) \in [1.5, 2.5]$ for $t \ge t_0$. For each $s \ge t_0$, $x(s + 1) - x(s) = \int_s^{s + 1} (x + u) \, dt \ge 1.5 + \int_s^{s + 1} u \, dt$. So $\int_s^{s + 1} u \, dt \le -0.5$, and by the inequality of Cauchy and Schwarz $\int_s^{s + 1} u^2 \, dt \ge 0.25$. The price is infinite. With $e = x - 2$ and $w = u + 2$ we get $e' = e + w$ and the price $\int (e^2 + w^2) \, dt$. Then $p = 1 + \sqrt2$, and the law is $u = -2 - (1 + \sqrt2)(x - 2)$, with $e' = -\sqrt2 \, e$.
:::

::: solution exr:lqrg-free-mode
Let $P$ have the entries $p_{11}$, $p_{12}$, $p_{22}$. The entry $(1, 2)$ of @eq:lqrg-are is $-p_{12} (p_{11} + p_{22}) = 0$, since the diagonal entries of $A$ add to $0$. If $p_{12} \ne 0$, then $p_{22} = -p_{11}$, and the diagonal entries give $2 p_{11} - p_{11}^2 = p_{12}^2$ and $2 p_{11} - p_{11}^2 + 1 = p_{12}^2$, a contradiction. So $p_{12} = 0$, $2 p_{11} - p_{11}^2 = 0$ and $1 - 2 p_{22} - p_{22}^2 = 0$. The four solutions are $\operatorname{diag}(p_{11}, p_{22})$ with $p_{11} \in \{0, 2\}$ and $p_{22} \in \{-1 - \sqrt2, -1 + \sqrt2\}$. Two are positive semidefinite, and the least one, $\operatorname{diag}(0, \sqrt2 - 1)$, is the matrix of @thm:lqrg-infinite. Its loop $A - P = \operatorname{diag}(1, -\sqrt2)$ is not Hurwitz. The stabilizing solution is $\operatorname{diag}(2, \sqrt2 - 1)$, with the loop $\operatorname{diag}(-1, -\sqrt2)$. Detectability fails: $A e_1 = e_1$ and $Q e_1 = 0$.
:::

::: solution exr:lqrg-half
Put $F = A + \frac12 B K$. @eq:lqrg-margin with $M = \frac12 I$ gives $F^{\mathsf T} P + P F = -Q$. If $F v = \lambda v$ with $v \ne 0$ and $\operatorname{Re} \lambda \ge 0$, then $2 \operatorname{Re} \lambda \, v^* P v = -v^* Q v < 0$, but the left side is at least $0$. So $F$ is Hurwitz. In @ex:lqrg-margin-sharp, $p = 1 + \sqrt{1 + q} > 2$ for $q > 0$, and the gain margin is $(1/p, \infty)$, which contains $\frac12$.
:::

::: solution exr:lqrg-compute
1. On our test machine the errors for $i = 0, \dots, 5$ are $22.50$, $3.362$, $0.1165$, $1.398 \cdot 10^{-4}$, about $2 \cdot 10^{-10}$, and then a level between $10^{-12}$ and $10^{-10}$. The last two numbers depend on the Lyapunov solver and on the way we compute $P$. Two solvers on our test machine gave $1.9 \cdot 10^{-10}$ and $1.7 \cdot 10^{-10}$ for $i = 4$. The correct digits double until the rounding errors of the solver take over.
2. The steps $0.001, \dots, 0.065$ converge. The step $0.066$ leaves $\mathcal{S}$ at the third iterate, $k_3 \approx -0.4395$. For $\eta = 0.065$ the price rises at the second step, from $1.956$ to $3.382$ above $C^*$, before it converges. Here $C''(k^*) = 12.261$, and for $\eta = 0.05$ we get $1/(1 - \eta C''(k^*))^2 = 6.679$. The ratios $(C(k_j) - C^*) / (C(k_{j+1}) - C^*)$ in @ex:lqrg-descent-scalar for $j = 8, 9, 10$ are $6.681$, $6.680$ and $6.679$.
:::

::: solution exr:lqrg-one-step
The derivative of $x_0^2 + u_0^2 + s (2 x_0 + u_0)^2$ in $u_0$ vanishes at $u_0 = -2 s x_0 / (1 + s)$, and the least price is $x_0^2 (1 + 4s/(1 + s))$. By @eq:lqrg-riccati-map, $\mathcal{F}(s) = 1 + 4s - 4s^2/(1 + s) = 1 + 4s/(1 + s)$ and $K_s = -2s/(1 + s)$, the same. As $s \to \infty$, $u_0 \to -2 x_0$, so $x_1 \to 0$, and the price tends to $5 x_0^2$.
:::

::: solution exr:lqrg-largest
Subtract the two equations: $A^{\mathsf T} D + D A - P G P + X G X = 0$. With $X = P - D$, $X G X = P G P - P G D - D G P + D G D$, so $A^{\mathsf T} D + D A - P G D - D G P + D G D = 0$, which is $A_P^{\mathsf T} D + D A_P = -D G D$. Since $A_P$ is Hurwitz and $D G D \succeq 0$, @lem:lqrg-lyapunov gives $D \succeq 0$. In @exr:lqrg-free-mode, $\operatorname{diag}(2, \sqrt2 - 1)$ dominates all four solutions.
:::

::: solution exr:lqrg-discount
$z' = -\frac{\delta}{2} z + e^{-\delta t/2} (A x + B u) = (A - \frac{\delta}{2} I) z + B v$, and the price is $\int_0^\infty (z^{\mathsf T} Q z + v^{\mathsf T} R v) \, dt$. The map $u \mapsto v$ is a bijection of the controls in $L^2_{\mathrm{loc}}$. If $A + B K_0$ is Hurwitz, so is $A - \frac{\delta}{2} I + B K_0$, since its eigenvalues are those of $A + B K_0$ moved left by $\delta/2$. So $(A - \frac{\delta}{2} I, B)$ is stabilizable, and @thm:lqrg-infinite applies. If $P_\delta$ is the matrix of @thm:lqrg-infinite for $A - \frac{\delta}{2} I$, the optimal $v = -R^{-1} B^{\mathsf T} P_\delta z$ gives $u = -R^{-1} B^{\mathsf T} P_\delta x$, a law that does not depend on time. For $x' = x + u$ and $q = r = 1$, put $a = 1 - \delta/2$: then $p = a + \sqrt{a^2 + 1}$ and $u = -p x$. The control $u = 0$ costs $\int_0^\infty e^{(2 - \delta) t} (x^0)^2 \, dt$, finite exactly for $\delta > 2$.
:::

::: solution exr:lqrg-sdp
1. With $E = \begin{bmatrix} I & -N R^{-1} \\ 0 & I \end{bmatrix}$, the product $E \begin{bmatrix} M & N \\ N^{\mathsf T} & R \end{bmatrix} E^{\mathsf T}$ is block diagonal with the blocks $M - N R^{-1} N^{\mathsf T}$ and $R$. Since $E$ is invertible, one matrix is positive semidefinite if and only if the other is.
2. Along each control, $\frac{d}{dt} x^{\mathsf T} X x = x^{\mathsf T} (A^{\mathsf T} X + X A) x + 2 x^{\mathsf T} X B u$. The block matrix at $(x, u)$ gives $\frac{d}{dt} x^{\mathsf T} X x \ge -(x^{\mathsf T} Q x + u^{\mathsf T} R u)$. So the price on $[0, T]$ is at least $(x^0)^{\mathsf T} X x^0 - x(T)^{\mathsf T} X x(T)$. For the optimal law, $x(T) \to 0$ by @thm:lqrg-detectable, so $(x^0)^{\mathsf T} P x^0 \ge (x^0)^{\mathsf T} X x^0$ for each $x^0$.
3. By part 1 with $M = A^{\mathsf T} P + P A + Q$ and $N = P B$, the block matrix of $P$ is positive semidefinite, since $M - N R^{-1} N^{\mathsf T} = 0$. So $P$ is admissible, and $\operatorname{tr} X \le \operatorname{tr} P$ for each admissible $X$ by part 2. If $\operatorname{tr} X = \operatorname{tr} P$, then $P - X \succeq 0$ has trace $0$, so $X = P$.
:::

::: solution exr:lqrg-convex-gains
By @thm:stbz-ackermann, each monic real polynomial $p$ of degree $n$ is $\det(sI - A - bK)$ for exactly one $K$, namely $K = -e_n^{\mathsf T} \mathcal{C}(A, b)^{-1} p(A)$. This $K$ is an affine function of the $n$ coefficients of $p$. Each $K$ comes from its own polynomial, so this affine map from $\mathbb{R}^n$ to $\mathbb{R}^{1 \times n}$ is a bijection. Its inverse is affine too. So the coefficients of $\det(sI - A - bK)$ are affine functions of $K$, and each monic real polynomial is reached by exactly one $K$.

1. A monic quadratic $s^2 + c_1 s + c_0$ is Hurwitz exactly when $c_1 > 0$ and $c_0 > 0$: the roots have the sum $-c_1$ and the product $c_0$. This set is convex, and so is its preimage under an affine map.
2. Routh's step @thm:fbck-routh gives, for $s^3 + c_2 s^2 + c_1 s + c_0$ with $c_2 > 0$, the quadratic $c_2 s^2 + (c_1 - c_0/c_2) s + c_0$. So the cubic is Hurwitz exactly when $c_2 > 0$, $c_0 > 0$ and $c_2 c_1 > c_0$. The two given cubics satisfy this, since $1 > 0.99$ and $9 > 8.9$. Their mean $s^3 + 2 s^2 + 2 s + 4.945$ does not, since $4 < 4.945$. The mean of the two gains gives the mean polynomial, so it does not stabilize.
:::

::: solution exr:lqrg-lean-square
Expand the right side: $r (u + bpx/r)^2 = r u^2 + 2 b p x u + b^2 p^2 x^2 / r$. The difference of the two sides is $x^2 (2ap - p^2 b^2 / r + q) = 0$. The proof first proves this expansion with `field_simp` and `ring`, then closes the goal with $x^2$ times the hypothesis. Lean with Mathlib accepts this proof.

```lean
import Mathlib

/-- The completion of the square for a scalar system. If `p` solves the
algebraic Riccati equation `2 a p - p² b² / r + q = 0`, then
`q x² + r u² + 2 p x (a x + b u) = r (u + b p x / r)²`. -/
theorem lqrg_square (a b q r p x u : ℝ) (hr : r ≠ 0)
    (h : 2 * a * p - p ^ 2 * b ^ 2 / r + q = 0) :
    q * x ^ 2 + r * u ^ 2 + 2 * p * x * (a * x + b * u) = r * (u + b * p * x / r) ^ 2 := by
  have e : r * (u + b * p * x / r) ^ 2 = r * u ^ 2 + 2 * b * p * x * u + b ^ 2 * p ^ 2 * x ^ 2 / r := by
    field_simp
    ring
  rw [e]
  linear_combination x ^ 2 * h
```
:::
