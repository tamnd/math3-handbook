---
title: Solutions
---

## Check yourself

::: answer chk:fbck-opening
1. $\lambda = \sqrt{9.81 / 2} = 2.2147$ per second, so $1 / \lambda = 0.452$ s, and the time is $\operatorname{arccosh} 1000 / \lambda = 7.601 / 2.2147 = 3.43$ s.
2. The closed loop is $\theta'' = \lambda^2 \theta - a / \ell = -\theta - 2 \theta'$, so $\theta'' + 2 \theta' + \theta = 0$ with the double root $-1$. Then $\theta(t) = \theta_0 (1 + t) e^{-t}$.
3. Both angles obey $\theta'' = \lambda^2 \theta - a / \ell$ with the same $a$. The term $a / \ell$ cancels in the difference, so $e'' = \lambda^2 e$.
:::

::: answer chk:fbck-systems
1. $x(t) = 1 - e^{-t}$ on $[0, 1]$ and $x(t) = (e - 1) e^{-t}$ for $t \ge 1$. At $t = 1$ the left derivative is $e^{-1}$ and the right one is $e^{-1} - 1$, so $x$ has no derivative there.
2. Yes. For $|v| \le r$ we get $|x v^2| \le r^2 |x| \le r^2 (1 + |x|)$, so $c_r = r^2$ works.
3. $J_{\max} = [0, \pi / 2)$, since $\tan t \to \infty$ as $t \to \pi / 2$.
:::

::: answer chk:fbck-endpoint
1. $E_T(0, u) = \int_0^T e^{-(T - s)} u(s) \, ds$. The map is linear in $u$, so $D E_T(0, u)(0, v) = \int_0^T e^{-(T - s)} v(s) \, ds$, as @eq:fbck-endpoint-derivative gives with $\Phi(T, s) = e^{-(T - s)}$ and $B = 1$.
2. Then $z(t) \le 0 \cdot e^{\int_0^t \beta} = 0$, and $z \ge 0$, so $z = 0$.
3. $x_k(T) = \exp \int_0^T u_k^2 = e^{1/k}$ for $T \ge 1/k$, so $x_k(T) \to 1$. This is the endpoint for $u = 0$, and $u_k \to 0$ in $L^1$, as @prop:fbck-continuity asks.
:::

::: answer chk:fbck-linear
1. Here $A^2 = 0$, so $A_d = I + h A = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix}$ and $B_d = (h^2 / 2, h)^T = (0.125, 0.5)^T$.
2. At $(0, 0)$: $A = 1 - 3 \cdot 0^2 = 1$ and $B = 1$, so $x' = x + u$. At $(1, 0)$, where $f(1, 0) = 0$: $A = 1 - 3 = -2$ and $B = 1$.
3. $A_d = e^{-h}$ and $B_d = \int_0^h e^{-s} \, ds = 1 - e^{-h}$.
:::

::: answer chk:fbck-feedback
1. The closed loop is $x' = -2 x + d$, so $x \to d / 2$.
2. Here $a = -1$, $b = 1$ and $\kappa = 0$, so $b \kappa > a$ holds. @prop:fbck-integral then asks for $\kappa_I > 0$.
3. By the proof of @prop:fbck-integral, $x$ runs through the solutions of $x'' + p x' + q x = 0$ with $p = b \kappa - a$ and $q = b \kappa_I$. So $s^2 + p s + q$ must be Hurwitz. For $q = 0$ it has the root $0$, and the constants $x = c$ are solutions that do not tend to $0$. For $q < 0$ it has a positive real root, and solutions grow.
:::

::: answer chk:fbck-routh
1. Here $a_1 = 3$, $a_2 = 3$ and $a_3 = 1$, so $\Delta_1 = 3$, $\Delta_2 = 9 - 1 = 8$ and $\Delta_3 = a_3 \Delta_2 = 8$. All are positive, and the polynomial is Hurwitz. Indeed it is $(s + 1)^3$.
2. The test for $n = 3$ asks $K > 0$ and $2 \cdot 3 > K$, so $0 < K < 6$.
3. The zero polynomial has no degree, and each number is a root of it. So the roots of $p_k$ need not follow anything: $p_k = (s - c) / k$ tends to $0$ for each fixed $c$, and its root is $c$.
:::

::: answer chk:fbck-limits
1. The starts with $|x^0| < 1/2$, by @prop:fbck-bounded with $a = 2$. For $x^0 = 0.25$, the time is $T = \frac12 \ln \frac{1}{1 - 0.5} = \frac12 \ln 2 = 0.34657$.
2. No. Here $a \tau = 2 \ge 1$, so by @prop:fbck-delay each real $\kappa$ leaves a solution $e^{\lambda t}$ with $\operatorname{Re} \lambda \ge 0$.
3. $g(0) = 0 - a + \kappa e^0 = \kappa - a = 0$. The proposition asks $a < \kappa < 1 / \tau$, and $\kappa = a$ is not in this range. So the root $\lambda = 0$ only shows that the bound $\kappa > a$ is needed.
:::

::: answer chk:fbck-map
1. The second row, "Can we find the state from the output?", of Chapter 3. With only the angle measured, the law of Section 1.1 also needs the rate $\theta'$. A law that also keeps the cart near its start needs the cart's position and speed. So we must first find the state.
2. The sixth row, "What if the model is wrong?". The model $x' = a x + u$ has no delay, the true loop has one, and @prop:fbck-delay shows that this error can turn a stable loop into an unstable one.
:::

## Exercises

::: solution exr:fbck-spring
With $x = (y, y')$ we get $x_1' = x_2$ and $x_2' = (F - k x_1 - c x_2) / m$. So
$$ A = \begin{bmatrix} 0 & 1 \\ -k / m & -c / m \end{bmatrix} , \quad B = \begin{bmatrix} 0 \\ 1 / m \end{bmatrix} , \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix} , \quad D = 0 . $$
:::

::: solution exr:fbck-time-constant
1. $x(t) = 1 - e^{-t / 4}$. It reaches $0.95$ when $e^{-t/4} = 0.05$, at $t = 4 \ln 20 = 11.98$ s.
2. The limit is $0.9$. An error of $10$ percent in the gain gives an error of $10$ percent in the result, since nothing in the open loop looks at $x$.
:::

::: solution exr:fbck-gain
The closed loop is $x' = (2 - \kappa) x$, so each solution goes to $0$ exactly when $\kappa > 2$. The rate $10$ needs $\kappa - 2 = 10$, so $\kappa = 12$. For the true system, $x' = (2 - 0.9 \cdot 12) x = -8.8 x$, and the loop still decays, a little slower.
:::

::: solution exr:fbck-sample-scalar
$A_d = e^{a h}$. For $a \ne 0$, $B_d = \int_0^h e^{a s} \, ds = (e^{a h} - 1) / a$. For $a = 0$, $B_d = h$. Since $e^{a h} = 1 + a h + O(a^2)$ as $a \to 0$, $(e^{a h} - 1) / a \to h$.
:::

::: solution exr:fbck-three-polys
- $s^2 + 3 s + 2$: $\Delta_1 = 3$ and $\Delta_2 = a_2 \Delta_1 = 6$, so it is Hurwitz. The roots are $-1$ and $-2$.
- $s^3 + s^2 + s + 1$: $\Delta_2 = a_1 a_2 - a_3 = 0$, so it is not Hurwitz. It is $(s + 1)(s^2 + 1)$, with the roots $\pm i$ on the imaginary axis.
- $s^3 + 4 s^2 + 5 s + 2$: $\Delta_1 = 4$, $\Delta_2 = 20 - 2 = 18$ and $\Delta_3 = 2 \cdot 18 = 36$, so it is Hurwitz. It is $(s + 1)^2 (s + 2)$.
:::

::: solution exr:fbck-pendulum
With $x = (\theta, \theta')$ the system is $x_1' = x_2$, $x_2' = -(g / \ell) \sin x_1 - c x_2 + u$. Both points are rest points for $u = 0$, and $B = (0, 1)^T$ at both. The derivative of $-(g / \ell) \sin x_1$ is $-(g / \ell) \cos x_1$, which is $-g / \ell$ at $0$ and $g / \ell$ at $\pi$. So
$$ A_{\mathrm{bottom}} = \begin{bmatrix} 0 & 1 \\ -g / \ell & -c \end{bmatrix} , \qquad A_{\mathrm{top}} = \begin{bmatrix} 0 & 1 \\ g / \ell & -c \end{bmatrix} . $$
The characteristic polynomial at the top is $\lambda^2 + c \lambda - g / \ell$. The product of its roots is $-g / \ell < 0$, so the roots are real with opposite signs, and one is positive.
:::

::: solution exr:fbck-same-endpoint
By @eq:fbck-linear-solution, $x(T) = \int_0^T e^{T - s} u(s) \, ds$. For $k = 1, 2, \dots$ put $v_k(s) = e^s \sin(2 \pi k s / T)$. Then $\int_0^T e^{T - s} v_k(s) \, ds = e^T \int_0^T \sin(2 \pi k s / T) \, ds = 0$. So each control $u + c v_k$ with $c \in \mathbb{R}$ has the endpoint of $u$. These controls are bounded and measurable, so they are admissible, and they are all different.
:::

::: solution exr:fbck-nowhere-c1
Each partial sum is a step function, and the series converges uniformly since $\sum_j 2^{-j} = 1$. So $u$ is measurable, nondecreasing and has values in $[0, 1]$, and it is admissible. By @prop:fbck-linear with $A = 0$ and $b = u$, the solution is $x(t) = \int_0^t u$, and @thm:ldiff-ftc gives $x' = u$ almost everywhere.

Fix $j$ and put $q = q_j$. For $t > q$ the sum $u(t)$ contains the term $2^{-j}$ and all terms with $q_i \le q$. The other terms of $u(t)$ have $q < q_i < t$. Let $N \ge 1$. For $t$ closer to $q$ than each $q_i \ne q$ with $i \le N$, these terms all have $i > N$, and their total is at most $2^{-N}$. So $u(q+) = \sum_{q_i \le q} 2^{-i}$, and in the same way $u(q-) = \sum_{q_i < q} 2^{-i}$. Hence $u(q+) - u(q-) = 2^{-j}$.

Since $u$ is nondecreasing, $u(q+) \le u(s) \le u(q + h)$ for $q < s < q + h$. So
$$ u(q+) \le \frac{x(q + h) - x(q)}{h} \le u(q + h) \to u(q+) \quad (h \downarrow 0) , $$
and the right derivative of $x$ at $q$ is $u(q+)$. In the same way the left derivative is $u(q-)$. They differ by $2^{-j}$, so $x$ has no derivative at $q$. The rational points are dense in $(0, 1)$.
:::

::: solution exr:fbck-actuator
1. The closed loop is linear with constant coefficients and a constant input, so its solutions are smooth. From $T v' = -v - \kappa x - \kappa_I z$ and $b v = x' - a x - d$ we get
$$ T x'' = a T x' + b T v' = a T x' - x' + a x + d - b \kappa x - b \kappa_I z . $$
Differentiate once more and use $z' = x$ and $d' = 0$:
$$ T x''' + (1 - a T) x'' + (b \kappa - a) x' + b \kappa_I x = 0 . $$
2. First, each triple $(y_0, y_1, y_2)$ is $(x(0), x'(0), x''(0))$ for some $x(0)$, $v(0)$ and $d$, with $z(0) = 0$. Indeed $x'(0) = a x(0) + b v(0) + d$ and $T x''(0) = a T x'(0) - b v(0) - b \kappa x(0)$. Take $x(0) = y_0$, then $v(0)$ from the second equation, then $d$ from the first, which works since $b \ne 0$. So the solutions $x$ are exactly the solutions of the equation of part 1. By @thm:lsys-order-n-basis they are the combinations of the functions $t^j e^{\lambda t}$ for the roots $\lambda$, so they all tend to $0$ exactly when the polynomial is Hurwitz. A root with $\operatorname{Re} \lambda \ge 0$ gives the real solution $\operatorname{Re} e^{\lambda t}$, which does not tend to $0$. Divided by $T$, the test for $n = 3$ of Section 1.6 asks $(1 - a T) / T > 0$, $b \kappa_I / T > 0$ and $(1 - a T)(b \kappa - a) / T^2 > b \kappa_I / T$. These are the four conditions, and $b \kappa > a$ follows from the last one with the first two.
3. Here $1 - a T = 0.9$ and $b \kappa - a = 2$, so $0 < \kappa_I < 18$. At $\kappa_I = 18$ the polynomial is $0.1 (s + 9)(s^2 + 20)$, and $x$ oscillates with $\omega = \sqrt{20} = 4.47$ without decay. Without the lag, @prop:fbck-integral allows each $\kappa_I > 0$.
:::

::: solution exr:fbck-positive-coeffs
The polynomial is $(s^5 - 1)/(s - 1)$, so its roots are $e^{2 \pi i k / 5}$ for $k = 1, 2, 3, 4$. For $k = 1$ and $k = 4$ the real part is $\cos(2 \pi / 5) = 0.309 > 0$. The minors are $\Delta_1 = 1$ and $\Delta_2 = a_1 a_2 - a_0 a_3 = 1 - 1 = 0$, so $\Delta_2$ fails.
:::

::: solution exr:fbck-pendulum-sampled
With $\omega = \sqrt{9.81} = 3.1321$ and $\omega h = 0.31321$, @prop:fbck-sampling gives
$$ A_d = \begin{bmatrix} \cos \omega h & \sin(\omega h) / \omega \\ -\omega \sin \omega h & \cos \omega h \end{bmatrix} = \begin{bmatrix} 0.9513 & 0.0984 \\ -0.9650 & 0.9513 \end{bmatrix} , $$
and $B_d = ((1 - \cos \omega h) / \omega^2, \sin(\omega h) / \omega)^T = (0.0050, 0.0984)^T$. The determinant is $\cos^2 \omega h + \sin^2 \omega h = 1$; with the rounded entries it is $0.90497 + 0.09496 = 0.99993$.
:::

::: solution exr:fbck-affine
1. The map $(x, u) \mapsto G(x) u$ is a sum of products $G_{ij}(x) u_j$ of $C^1$ functions, so $f$ is $C^1$. Along a solution, $A(s) = D g(x(s)) + \sum_j u_j(s) \, D G_j(x(s))$, where $G_j$ is column $j$ of $G$, and $B(s) = G(x(s))$.
2. The equation is $x' = (u - 1) x$, so $E_T(\xi, u) = \xi \exp(-T + \int_0^T u)$. Its derivative at $(1, 0)$ in the direction $(\eta, v)$ is $e^{-T} \eta + e^{-T} \int_0^T v$. On the other side, $x(s) = e^{-s}$, $A(s) = -1$, $B(s) = e^{-s}$ and $\Phi(T, s) = e^{-(T - s)}$. So @eq:fbck-endpoint-derivative gives $e^{-T} \eta + \int_0^T e^{-(T - s)} e^{-s} v(s) \, ds$, the same value.
:::

::: solution exr:fbck-quadratic-bounded
Let $x^0 \le 1$ and take $u = -1$, so $x' = x^2 - 1$. The constants $1$ and $-1$ are solutions, and by part 1 of @thm:fbck-caratheodory no other solution meets them. So a solution from $(-1, 1)$ stays in $(-1, 1)$, and one from $(-\infty, -1)$ increases and stays in $[x^0, -1)$. In each case it stays in a compact set, so by part 3 of @thm:fbck-caratheodory it lives on $[0, \infty)$ and is bounded.

Let $x^0 > 1$, and let $x$ be the solution for some control. Put $t^* = \frac12 \ln \frac{x^0 + 1}{x^0 - 1}$ and $w(t) = \coth(t^* - t)$ for $0 \le t < t^*$. Then $w(0) = x^0$, $w' = w^2 - 1$, and $w \to \infty$ as $t \to t^*$. On the common interval, $z = x - w$ is absolutely continuous with $z(0) = 0$ and $z' = x^2 + u - w^2 + 1 \ge (x + w) z$ almost everywhere. With $m(t) = \exp(-\int_0^t (x + w))$ we get $(m z)' \ge 0$, so $z \ge 0$ and $x \ge w$. So either $x$ dies before $t^*$, or $x(t) \to \infty$ as $t \to t^*$. In both cases $x$ is not a bounded solution on $[0, \infty)$.
:::

::: solution exr:fbck-hurwitz-four
@thm:fbck-routh with $n = 4$ gives: $p$ is Hurwitz if and only if $a_1 > 0$ and
$$ q = p - \frac{a_0}{a_1} s O(s) = p - \frac{a_0}{a_1} (a_1 s^4 + a_3 s^2) = a_1 s^3 + b_1 s^2 + a_3 s + a_4 , \qquad b_1 = \frac{a_1 a_2 - a_0 a_3}{a_1} , $$
is Hurwitz. The test for $n = 3$, divided by the leading coefficient $a_1 > 0$, asks $b_1 > 0$, $a_4 > 0$ and $b_1 a_3 > a_1 a_4$. Multiplied by $a_1$, these are $a_1 a_2 - a_0 a_3 > 0$, $a_4 > 0$ and $a_3 (a_1 a_2 - a_0 a_3) - a_1^2 a_4 > 0$. The minors of $H(p)$ are $\Delta_1 = a_1$, $\Delta_2 = a_1 a_2 - a_0 a_3$, $\Delta_3 = a_3 \Delta_2 - a_1^2 a_4$ and $\Delta_4 = a_4 \Delta_3$, so the four conditions say that they are positive.
:::

::: solution exr:fbck-weak
1. Here $|u_k| \le 1$, so $r = 1$ works. Let $F_k(t) = \int_0^t u_k$. On each interval $[j / k, (j + 1) / k]$ the function $F_k$ rises from $0$ to $1 / (2 k)$ and falls back to $0$, so $0 \le F_k \le 1 / (2 k)$. Hence $|\int_a^b u_k| = |F_k(b) - F_k(a)| \le 1 / (2 k) \to 0$.
2. $u_k^2 = 1$ almost everywhere, so $x_k(T) = T$ for each $k$, while $u = 0$ gives $x(T) = 0$.
3. Since $|g(y) + G(y) v| \le |g(0)| + \lVert G(0) \rVert r + L (1 + r) |y|$ for $|v| \le r$, @cor:fbck-linear-growth gives the solutions on $[0, T]$. Subtract the integral equations:
$$ x_k(t) - x(t) = \int_0^t ( (g(x_k) - g(x)) + (G(x_k) - G(x)) u_k ) + w_k(t) , $$
where
$$ w_k(t) = \int_0^t G(x(s)) (u_k - u)(s) \, ds . $$
The first integral is at most $L (1 + r) \int_0^t |x_k - x|$. We show that $\max_t |w_k(t)| \to 0$. Let $\varepsilon > 0$. The function $G \circ x$ is uniformly continuous on $[0, T]$, so there is a step function $S$ with $\lVert G(x(s)) - S(s) \rVert \le \varepsilon$. For each $t$, the integral of $S (u_k - u)$ over $[0, t]$ is a finite sum of matrices times integrals of $u_k - u$ over intervals, and it tends to $0$. The rest is at most $2 r T \varepsilon$. So $w_k(t) \to 0$ for each $t$. Also $|w_k(t) - w_k(t')| \le 2 r M |t - t'|$ with $M = \max \lVert G \circ x \rVert$. Take a grid of $[0, T]$ with the step $\delta$. The maximum over the grid tends to $0$, and between grid points $w_k$ changes by at most $2 r M \delta$. So $\max_t |w_k(t)| \to 0$. Now @lem:fbck-gronwall gives $|x_k(t) - x(t)| \le \max |w_k| \, e^{L (1 + r) T} \to 0$.
:::

::: solution exr:fbck-lipschitz-bound
Let $z = |x - y|$, which is continuous. By @eq:fbck-integral-form for both solutions, $z(t) \le z(t_0) + \int_{t_0}^t L z$. @lem:fbck-gronwall, applied to $z(t_0 + \cdot)$ on $[0, t_1 - t_0]$ with $\alpha = z(t_0)$ and $\beta = L$, gives $z(t) \le z(t_0) e^{L (t - t_0)}$. For $x' = L x + u$ the difference solves $e' = L e$, so $e(t) = e^{L (t - t_0)} e(t_0)$, and the bound is an equality. For $x' = -L x + u$ the same constant $L$ works, but $|e(t)| = e^{-L (t - t_0)} |e(t_0)|$, which is smaller than the bound by the factor $e^{-2 L (t - t_0)}$.
:::

::: solution exr:fbck-lean-quadratic
If $b > 0$, $c > 0$ and $z = \mu + i \omega$ is a root, the imaginary part gives $\omega (2 \mu + b) = 0$. If $\mu \ge 0$, then $\omega = 0$ and $\mu^2 + b \mu + c > 0$, which is false. Conversely, for $b^2 \ge 4 c$ the two real roots are negative, so their sum $-b$ is negative and their product $c$ is positive. For $b^2 < 4 c$ we get $c > 0$, and the root $-b/2 + i \sqrt{4 c - b^2}/2$ gives $b > 0$.

```lean
import Mathlib

/-- All complex roots of `s ^ 2 + b * s + c` have a negative real part
exactly when `b > 0` and `c > 0`. -/
theorem quadratic_hurwitz (b c : ℝ) :
    (∀ z : ℂ, z ^ 2 + (b : ℂ) * z + (c : ℂ) = 0 → z.re < 0) ↔ (0 < b ∧ 0 < c) := by
  constructor
  · intro h
    by_cases hD : 0 ≤ b ^ 2 - 4 * c
    · -- two real roots
      set s := Real.sqrt (b ^ 2 - 4 * c) with hs_def
      have hs : s ^ 2 = b ^ 2 - 4 * c := Real.sq_sqrt hD
      have hs0 : 0 ≤ s := Real.sqrt_nonneg _
      have root : ∀ r : ℝ, r ^ 2 + b * r + c = 0 → r < 0 := by
        intro r hr
        have hz : ((r : ℂ)) ^ 2 + (b : ℂ) * r + (c : ℂ) = 0 := by
          have : ((r : ℂ)) ^ 2 + (b : ℂ) * r + (c : ℂ) = ((r ^ 2 + b * r + c : ℝ) : ℂ) := by
            push_cast; ring
          rw [this, hr]; simp
        simpa using h r hz
      have h1 := root ((-b + s) / 2) (by linear_combination (1 / 4 : ℝ) * hs)
      have h2 := root ((-b - s) / 2) (by linear_combination (1 / 4 : ℝ) * hs)
      refine ⟨by linarith, ?_⟩
      have : c = ((-b + s) / 2) * ((-b - s) / 2) := by linear_combination (1 / 4 : ℝ) * hs
      rw [this]
      exact mul_pos_of_neg_of_neg h1 h2
    · -- a pair of complex roots
      rw [not_le] at hD
      set s := Real.sqrt (4 * c - b ^ 2) with hs_def
      have hs : s ^ 2 = 4 * c - b ^ 2 := Real.sq_sqrt (by linarith)
      have hz : (⟨-b / 2, s / 2⟩ : ℂ) ^ 2 + (b : ℂ) * ⟨-b / 2, s / 2⟩ + (c : ℂ) = 0 := by
        apply Complex.ext
        · simp [pow_two]
          linear_combination (-1 / 4 : ℝ) * hs
        · simp [pow_two]
          ring
      have := h _ hz
      simp at this
      constructor
      · linarith
      · nlinarith [sq_nonneg b]
  · rintro ⟨hb, hc⟩ z hz
    have hre := congrArg Complex.re hz
    have him := congrArg Complex.im hz
    simp [pow_two] at hre him
    by_contra hneg
    rw [not_lt] at hneg
    have hy : z.im = 0 := by
      have : z.im * (2 * z.re + b) = 0 := by linarith
      rcases mul_eq_zero.mp this with h0 | h0
      · exact h0
      · linarith
    rw [hy] at hre
    nlinarith
```
:::
