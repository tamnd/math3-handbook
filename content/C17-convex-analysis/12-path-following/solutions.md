---
title: Solutions
---

## Check yourself

::: answer chk:pfol-opening
(a) The dual program asks $y_1 + y_2 + y_3 \ge 3$, $y_1 + 3 y_2 \ge 2$ and $y \ge 0$. For $p = (2, 0, 1)$ the sums are $3$ and $2$, and the value is $4 \cdot 2 + 6 \cdot 0 + 3 \cdot 1 = 11$. (b) The slacks are $s = (0.8835, 1.3701, 0.6402, 2.3598, 0.7567)$, so $(y_1, y_2, y_3) = (1.1319, 0.7299, 1.5620)$. The value is $13.5927$, which agrees with $8.5928 + 5$ to the digits of $x(1)$. (c) $k \ge \log(5 \cdot 10^6) / \log 1.0592 = 15.4249 / 0.05749 \approx 268.3$, so $k = 269$.
:::

::: answer chk:pfol-path
(a) The path solves $t - 1/x + 1/(1 - x) = 0$, that is, $t x^2 - (t + 2) x + 1 = 0$. The root in $(0, 1)$ is $x(t) = (t + 2 - \sqrt{t^2 + 4})/(2t)$. Since $t - 2 \le \sqrt{t^2 + 4}$, we get $t + 2 - \sqrt{t^2 + 4} \le 4$ and $x(t) \le 2/t$. (b) The bracket is $100 + (1/9 + 10)/8 = 101.264$, so the factor is $1.0126$. (c) The half plane is not bounded. It contains the line $x + \tau (0, 1)$, and $\varphi$ is constant on this line, so $\langle \varphi''(x) h, h \rangle = 0$ for $h = (0, 1)$.
:::

::: answer chk:pfol-short-step
(a) $1 + (5/36)/(1/9 + 10) = 1.013736$. (b) $\beta + \gamma = 4/36 + 5/36 = 1/4$, and $((1/4)/(3/4))^2 = 1/9 = \beta$. (c) @thm:scbr-newton needs a decrement below $1$. For $\beta + \gamma \ge 1$ the full Newton step may leave $Q$, and the bound $(\lambda/(1 - \lambda))^2$ says nothing.
:::

::: answer chk:pfol-milestone
(a) $9 \sqrt5 = 20.125$, $\log(2700/0.149) = 9.805$ and $\log(4 \cdot 10^8) = 19.807$. The bound is $3 + 20.125 \cdot 29.612 \approx 598.9$, so at most $598$ Newton steps. (b) Every $s > 0$ is admissible, so $\pi = 0$. (c) As $t \to 0$, $\lambda_t(y_0)$ tends to $\lVert \varphi'(y_0) \rVert_{y_0}^*$. This is $0$ only at $y_0 = x_F$, and in general it is not below $1/9$, so no small $t$ makes $y_0$ a start. The auxiliary path passes exactly through $y_0$, at $\tau = 1$.
:::

::: answer chk:pfol-primal-dual
(a) $- \varphi'(x) = (1/x_1, \dots, 1/x_n)$, which is positive, so it lies in $\operatorname{int} \mathbb{R}^n_+ = \operatorname{int} K^*$. (b) $x(1) = (\sqrt5 - 1)/2 \approx 0.618$, and the gap is $2/1 = 2$. (c) Part (a) gives the largest supports for $x^*$ and for $s^*$ separately. The proof of (b) needs that $s^*_i > 0$ for every $i \notin B$. This holds when some optimal pair is strictly complementary, and the theorem of Goldman and Tucker provides such a pair.
:::

::: answer chk:pfol-scaling
(a) $w = (\sqrt{1/4}, \sqrt{4/1}) = (1/2, 2)$. (b) The trace is $3 > 0$ and the determinant is $1 > 0$. (c) The orthogonality is used in two places: for $\lVert \Delta \tilde X \rVert_F^2 + \lVert \Delta \tilde S \rVert_F^2 = \lVert D \rVert_F^2$, and for $\operatorname{tr}(\Delta \tilde X \Delta \tilde S) = 0$, which gives $\mu^+ = \sigma \mu$.
:::

::: answer chk:pfol-linear
(a) The values at $(0, 0)$, $(3, 0)$, $(3, 1)$ and $(0, 2)$ are $0$, $9$, $11$ and $4$. Distinct values differ by at least $2$, so a gap below $2$ suffices. (b) The set of $\tau \ge 0$ with $x + \tau d \in P$ contains $0$, and it is closed and bounded, since $P$ is closed and bounded and $d \ne 0$. (c) $\sqrt{m} L = 10^8$ and $n^2 L = 10^{12}$. These are counts of steps, up to constants, and the steps of the two methods cost different amounts.
:::

::: answer chk:pfol-limits
(a) $(0, 1, 1, \frac32)$ at $\lambda = 0$, $(1, 1, 2, \frac32)$ at $\lambda = 1$ and $(2, 1, 2, \frac52)$ at $\lambda = 3$. (b) $20$ variables and $31$ constraints, and at least $2^9 = 512$ iterations. (c) A step from $\mu$ to $q \mu$ changes $\lambda = \log_\rho \mu$ by $\log_\rho q = \log q / \log \rho$, which tends to $0$ as $\rho \to \infty$.
:::

## Exercises

::: solution exr:pfol-steps
(a) $9 \sqrt{\nu} \log 10^6 = 90 \cdot 13.8155 = 1243.4$, so $1244$ steps. (b) The factor is $1.013736$, and $\log 10^6 / \log 1.013736 = 1012.7$, so $1013$ steps. The bound of the theorem is about $23\%$ larger. (c) The bracket is $100 + (1 + 90)/72 = 101.264$, which gives $0.0101$. The simpler bound is $41 \cdot 100 / (36 \cdot 10^4) = 0.0114$.
:::

::: solution exr:pfol-purify
At $x = (2.9433, 0.9392)$ no row is tight, and $c^{\mathsf{T}} d = -3 \le 0$. Along $d = (1, 0)$ the rows $x_1 + x_2 \le 4$, $x_1 + 3 x_2 \le 6$ and $x_1 \le 3$ allow $\tau \le 0.1175$, $0.2391$ and $0.0567$. So $\tau = 0.0567$, and the new point is $(3, 0.9392)$, with the row $x_1 \le 3$ tight. Now $d$ must satisfy $d_1 = 0$, and $d = (0, 1)$ has $c^{\mathsf{T}} d = -2 \le 0$. The rows $x_1 + x_2 \le 4$ and $x_1 + 3 x_2 \le 6$ both allow $\tau \le 0.0608$, so the next point is $(3, 1)$. Three rows are tight there, with rank $2$, so it is a vertex. Its value $-11$ is the minimum.
:::

::: solution exr:pfol-orthant-scaling
Here $\varphi''(w) = \operatorname{Diag}(1/w_i^2)$, so $\varphi''(w) x = s$ means $x_i / w_i^2 = s_i$ for each $i$. The only positive solution is $w_i = \sqrt{x_i / s_i}$. Then $x_i / w_i = x_i \sqrt{s_i / x_i} = \sqrt{x_i s_i}$ and $w_i s_i = s_i \sqrt{x_i / s_i} = \sqrt{x_i s_i}$.
:::

::: solution exr:pfol-description
The path solves $t - k/x + 1/(1 - x) = 0$, that is, $t x^2 - (t + k + 1) x + k = 0$. The quadratic is $k > 0$ at $0$ and $-1$ at $1$, so
$$ x(t) = \frac{t + k + 1 - \sqrt{(t + k + 1)^2 - 4 t k}}{2 t} $$
is its root in $(0, 1)$. For $t = 0$ the condition gives the analytic centre $k/(k + 1)$. Multiply the condition by $x$: $t x(t) = k - x(t)/(1 - x(t))$. By @eq:pfol-path-gap, $x(t) \le (k + 1)/t \to 0$, so $t x(t) \to k$. The gap on the path is about $k/t$, and the centre moves to the far end of the interval as $k$ grows. The set $Q$ is the same for each $k$, but the path and the number of short steps depend on the rows that describe $Q$. Repeated or redundant rows cost steps.
:::

::: solution exr:pfol-length
By @sec:pfol-path, $x'(t) = - \varphi''(x(t))^{-1} c$, so $\lVert x'(t) \rVert_{x(t)} = \lVert c \rVert_{x(t)}^*$. By @eq:pfol-centrality, $t c = - \varphi'(x(t))$, and the barrier inequality gives $\lVert c \rVert_{x(t)}^* \le \sqrt{\nu}/t$. The integral of $\sqrt{\nu}/t$ from $t_0$ to $t_1$ is $\sqrt{\nu} \log(t_1 / t_0)$. A method that stays near the path moves by at most a constant in each step, and the local norms change little within a Dikin ellipsoid. So the method needs about $\sqrt{\nu} \log(t_1/t_0)$ steps, up to a constant, and this is a factor $e^{O(1/\sqrt{\nu})} = 1 + O(1/\sqrt{\nu})$ for $t$ in each step.
:::

::: solution exr:pfol-lorentz
Put $q = x_0^2 - \lvert \bar x \rvert^2 > 0$. Then $\varphi'(x) = - (2 x_0, - 2 \bar x)/q$, so $- \varphi'(x) = (2/q)(x_0, - \bar x)$. Since $x_0 > \lvert \bar x \rvert = \lvert - \bar x \rvert$, this point lies in $\operatorname{int} L$. Also $\langle - \varphi'(x), x \rangle = (2/q)(x_0^2 - \lvert \bar x \rvert^2) = 2$. So $\nu = 2$, and by @thm:pfol-conic-path the gap on the path is $2/t$, for every $k$.
:::

::: solution exr:pfol-correlation
In the form (P), $C = I - J$ and $S = C - \operatorname{Diag}(y)$. The matrix $X = (1 - x) I + x J$ has the eigenvalue $1 + (n - 1) x$ on $\mathbf{1}$ and $1 - x$ on $\mathbf{1}^\perp$, and $S = (1 - y) I - J$ has $1 - y - n$ and $1 - y$. The condition $t S = X^{-1}$ says $t (1 - y) = 1/(1 - x)$ and $t (1 - y - n) = 1/(1 + (n - 1) x)$. Subtract:
$$ t n = \frac{1}{1 - x} - \frac{1}{1 + (n - 1) x} = \frac{n x}{(1 - x)(1 + (n - 1) x)} . $$
The function $x \mapsto x / ((1 - x)(1 + (n - 1) x))$ grows from $0$ to $\infty$ on $(0, 1)$, since its inverse $1/x + (n - 2) - (n - 1) x$ decreases. So each $t > 0$ gives one $x \in (0, 1)$, and by uniqueness this is the path. As $t \to \infty$, $x \to 1$ and $X^* = J$. The eigenvalues of $S$ are $(1 - x)/x \to 0$ on $\mathbf{1}$ and $(1 + (n - 1) x)/x \to n$ on $\mathbf{1}^\perp$, so $S^* = n I - J$. Then $X^* S^* = n J - n J = 0$ and $X^* + S^* = n I$ is positive definite.
:::

::: solution exr:pfol-embedding
1. $x^{\mathsf{T}} s = x^{\mathsf{T}} (c \tau - A^{\mathsf{T}} y) = \tau c^{\mathsf{T}} x - (A x)^{\mathsf{T}} y = \tau (c^{\mathsf{T}} x - b^{\mathsf{T}} y) = - \tau \kappa$.
2. By part 1, $\kappa = 0$. The first two rows divided by $\tau$ say that $x/\tau$ and $(y/\tau, s/\tau)$ are feasible, and the third says that their values agree. By weak duality both are optimal.
3. By part 1, $\tau = 0$, so $A x = 0$, $A^{\mathsf{T}} y = - s \le 0$ and $c^{\mathsf{T}} x - b^{\mathsf{T}} y = - \kappa < 0$. If $b^{\mathsf{T}} y > 0$ and $\bar x$ is feasible for (P), then $b^{\mathsf{T}} y = \bar x^{\mathsf{T}} A^{\mathsf{T}} y \le 0$, a contradiction. If $c^{\mathsf{T}} x < 0$ and $(\bar y, \bar s)$ is feasible for (D), then $c^{\mathsf{T}} x = \bar y^{\mathsf{T}} A x + \bar s^{\mathsf{T}} x = \bar s^{\mathsf{T}} x \ge 0$, a contradiction.
4. For $b = 1$: $x = \tau$, $s = \tau - y \ge 0$ and $\kappa = y - \tau \ge 0$, so the solutions are $\tau (1, 1, 1, 0, 0)$ with $\tau \ge 0$. For $\tau = 1$ they give $x = 1$ and $y = 1$, the solutions of (P) and (D). For $b = -1$: $x = - \tau$ forces $x = \tau = 0$, and then $s = \kappa = - y$. The solutions are $(y, 0, 0, - y, - y)$ with $y \le 0$. For $y = -1$, $\kappa = 1$, and $b^{\mathsf{T}} y = 1 > 0$ with $A^{\mathsf{T}} y = -1 \le 0$ proves that $x = -1$, $x \ge 0$ has no solution.
:::

::: solution exr:pfol-geometric-mean
(a) Put $M = A^{-1/2} B A^{-1/2}$. Then $Z A^{-1} Z = A^{1/2} M^{1/2} M^{1/2} A^{1/2} = B$, and $Z$ is positive definite as a congruence of $M^{1/2}$. Uniqueness is @thm:pfol-scaling-point with $S = A^{-1}$ and $X = B$. (b) $Z' = B \# A$ satisfies $Z' B^{-1} Z' = A$. Invert both sides: $Z'^{-1} B Z'^{-1} = A^{-1}$, that is, $Z' A^{-1} Z' = B$. By (a), $Z' = A \# B$. (c) $W S W = X$ says $W (S^{-1})^{-1} W = X$, so $W = S^{-1} \# X = X \# S^{-1}$ by (a) and (b). If $A$ and $B$ commute, then $Z = (A B)^{1/2}$ is positive definite and commutes with $A$, and $Z A^{-1} Z = Z^2 A^{-1} = B$.
:::

::: solution exr:pfol-predictor
(a) The factor is $1.0591727$, and $\log 10^6 / \log 1.0591727 = 240.3$, so $241$ short steps, each with one linear system. (b) Our program needs $32$ rounds. Each predictor multiplies $t$ by a factor that falls from $1.63$ in the first round to $1.54$, and each round has exactly two correctors. So $32$ tangents and $64$ Newton steps make $96$ linear systems, without those of the bisection that finds each new $t$, and the final gap is $2.5 \cdot 10^{-6}$. Other choices of the bisection or of the stopping rule give slightly different counts.
:::

::: solution exr:pfol-lean
Replace $b$ and $c$ by their definitions. Then $(A^{\mathsf{T}} y)^{\mathsf{T}} x = (A x)^{\mathsf{T}} y$ cancels, and $s^{\mathsf{T}} x = \sum_i 1/t = n/t$.
```lean
open Matrix in
theorem pfol_lp_gap {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x s : Fin n → ℝ) (y : Fin m → ℝ) (t : ℝ)
    (hx : A *ᵥ x = b) (hs : Aᵀ *ᵥ y + s = c) (hxs : ∀ i, x i * s i = 1 / t) :
    c ⬝ᵥ x - b ⬝ᵥ y = n / t := by
  subst hx hs
  have h1 : (Aᵀ *ᵥ y) ⬝ᵥ x = (A *ᵥ x) ⬝ᵥ y := by
    rw [mulVec_transpose, dotProduct_comm (A *ᵥ x), dotProduct_mulVec]
  have h2 : s ⬝ᵥ x = n / t := by
    simp only [dotProduct, mul_comm (s _), hxs, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
    ring
  rw [add_dotProduct, h1, h2]
  ring
```
:::

::: solution exr:pfol-weighted
Put $w = \sum_i w_i$. For feasible $x'$ and $s'$ the argument of @eq:pfol-orthogonal gives $\langle x', s(t) \rangle + \langle x(t), s' \rangle = w/t + \langle x', s' \rangle$. Take $x'$ and $s'$ optimal, so $\langle x', s' \rangle = 0$, and multiply by $t$. Since $t s_i(t) = w_i / x_i(t)$,
$$ \sum_i \frac{w_i x'_i}{x_i(t)} + \sum_i \frac{w_i s'_i}{s_i(t)} = w . $$
Both sums are nonnegative, so $x'_i \le (w / w_i) x_i(t)$ and $s'_i \le (w / w_i) s_i(t)$. Let $(x^*, s^*)$ be a limit point along $t_k \to \infty$. As in @thm:pfol-limit it is an optimal pair, and $x^*_i \ge (w_i / w) x'_i$, $s^*_i \ge (w_i / w) s'_i$. By the theorem of Goldman and Tucker (@thm:lpcx-goldman-tucker) some optimal pair is strictly complementary, so $x^*_i > 0$ exactly for $i \in B$ and $s^*_i > 0$ exactly for $i \notin B$. Now take $s' = s^*$ and let $t = t_k \to \infty$. The second sum tends to $\sum_{i \notin B} w_i$, so $\sum_{i \in B} w_i x'_i / x^*_i = \sum_{i \in B} w_i$. The weighted inequality of the means gives $\prod_{i \in B} (x'_i / x^*_i)^{w_i} \le 1$, with equality only if $x'_i = x^*_i$ for all $i \in B$. So $x^*$ is the unique maximizer of $\sum_{i \in B} w_i \log x_i$ on the optimal face. Every limit point has the same $x^*$, and the same argument applies to $s^*$. A bounded curve with one limit point converges.
:::

::: solution exr:pfol-not-strict
1. For $X \succeq 0$ with the first block $\left( \begin{smallmatrix} p & x \\ x & z \end{smallmatrix} \right)$ and the last entry $w$, $\langle X, S(a, b) \rangle = p a + 2 x b + z + w b$. If $p = 1$ and $2x + w = 0$, this is $a + z$, so $a \ge -z$ for all feasible points, and $a + z$ is the gap. For every other choice of $p$ or $2x + w$ the expression $a - \langle X, S(a, b) \rangle$ is not constant in $(a, b)$, so $X$ is not feasible for the other program. The entries of $X$ that $S$ does not use may be $0$. Strictly feasible points are $(a, b) = (2, 1)$ and $(x, z, w) = (-\frac12, 1, 1)$.
2. From $a \ge b^2 \ge 0$ the minimum is $0$, only at $(0, 0)$. From $z \ge x^2 \ge 0$ the maximum of $-z$ is $0$, only at $x = z = w = 0$. So $S^* = \operatorname{Diag}(0, 1, 0)$ and $X^* = \operatorname{Diag}(1, 0, 0)$. Their sum has rank $2 < 3$.
3. The path minimizes $t a - \log(a - b^2) - \log b$. The derivative in $a$ gives $a - b^2 = 1/t$, and the derivative in $b$ gives $2 b/(a - b^2) = 1/b$, so $2 b^2 = 1/t$. Hence $b(t) = 1/\sqrt{2t}$ and $a(t) = 3/(2t)$. From $X = S^{-1}/t$ we get $x = - b$, $z = a = 3/(2t)$ and $w = 1/(t b) = \sqrt{2/t}$, and $2x + w = 0$ holds. The gap is $a + z = 3/t$. The distance of $(a(t), b(t))$ from $(0, 0)$ is $1/\sqrt{2t}$ up to a term of smaller order, much more than the gap.
4. Now the path minimizes $t a - \log(a - b^2)$, so $b = 0$ and $a = 1/t$. The distance is $1/t$. The solutions are $\operatorname{Diag}(0, 1)$ and $\operatorname{Diag}(1, 0)$, a strictly complementary pair.
:::

::: solution exr:pfol-doubling
At $x = x(t)$ we have $\varphi_m'(x) = - m/x + 1/(1 - x) = - t$, so $(1 + u) t + \varphi_m'(x) = u t$ and
$$ \lambda_{(1 + u) t}(x) = \frac{u t}{\sqrt{m/x^2 + 1/(1 - x)^2}} = \frac{u \, t x}{\sqrt{m + x^2/(1 - x)^2}} . $$
As in @exr:pfol-description, $x(t) \to 0$ and $t x(t) = m - x/(1 - x) \to m$. So the decrement tends to $u m / \sqrt{m} = u \sqrt{m}$. If it stays at most $1/4$ for all large $t$, then $u \sqrt{m} \le 1/4$, that is, $u \le 1/(4 \sqrt{\nu - 1})$. A method may allow a larger decrement and make several Newton steps for each $t$, as the predictor and corrector steps of @sec:pfol-short-step do. The computation does not bound the total number of its steps.
:::
