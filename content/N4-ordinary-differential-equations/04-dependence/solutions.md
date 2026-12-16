---
title: Solutions
---

## Check yourself

::: answer chk:dep-gronwall
1. @thm:dep-gronwall with $\alpha = 2$ and $\beta = 3$ gives $u(t) \le 2e^{3t}$, so $u(1) \le 2e^3 \approx 40.2$.
2. The hypothesis is $u(t) \le 0 + \int_0^t (u(s) + 1) \, ds$, so $C = 0$, $L = 1$ and $\varepsilon = 1$, and $u(t) \le e^t - 1$.
3. $u(t) = C e^{L(t - a)}$ satisfies the hypothesis with equality and equals the bound.
:::

::: answer chk:dep-continuous
1. By @eq:dep-two-starts the distance is at most $10^{-6} e^6 \approx 4.0 \cdot 10^{-4}$.
2. By @eq:dep-continuous with equal starts, at most $10^{-3}(e^2 - 1) \approx 6.4 \cdot 10^{-3}$.
3. Near the end of the maximal interval, solutions through nearby points may stop earlier, as for $x' = x^2$. A compact interval gives a compact tube, a Lipschitz constant on it and a finite factor $e^{L(t_1 - t_0)}$.
:::

::: answer chk:dep-variational
1. Here $f'(x) = 2x$, so $X' = \frac{2}{1 - t} X$ with $X(0) = 1$. The solution is $X(t) = (1 - t)^{-2}$ on $(-\infty, 1)$.
2. $X(t) = e^{(t - t_0) A}$ with the constant matrix $A = D\mathbf{f}(\mathbf{x}^*)$.
3. The matrix $A(t)$ depends only on the known solution $\mathbf{x}$, and the unknown $X$ enters only through the product $A(t)X$.
:::

::: answer chk:dep-differentiable
1. $z = \partial_\mu e^{\mu t} = t e^{\mu t}$. Here $D_x f = \mu$ and $D_\mu f = x = e^{\mu t}$, and $z' = e^{\mu t} + \mu t e^{\mu t} = \mu z + x$, with $z(0) = 0$.
2. No. The function $x^{1/3}$ is not differentiable at $0$, and not even locally Lipschitz there. Through $0$ there are many solutions, so there is no flow near $0$.
3. Step 1 needs one $\rho$ for all $t \in [t_0, t_1]$ and all points of a ball about $\mathbf{x}(t)$, and Step 2 needs $A_k \to A$ uniformly in $t$. Continuity gives a $\rho$ for each $t$, not one for all $t$.
:::

::: answer chk:dep-liouville
1. $\operatorname{tr} A = -3$, so $\det e^{tA} = e^{-3t}$ by @eq:dep-det-exp.
2. The divergence is $\partial y/\partial x + \partial(x - x^3 - y)/\partial y = -1$, so the flow does not keep area. By @prop:dep-volume the image of the unit square at $t = 2$ has the area $e^{-2} \approx 0.135$.
3. By @eq:dep-liouville it is the exponential of a real number.
:::

::: answer chk:dep-one-step
1. The order is $2$. By @eq:dep-global-error the bound falls by the factor $10^2 = 100$.
2. The bound @eq:dep-global-error with $p = 1$, $C = 2$ and $\Lambda = 2$ is $\frac{2h}{2}(e^2 - 1) = (e^2 - 1)h \approx 6.4h$.
3. It compares the end values of runs with $n$, $2n$ and $4n$ steps. If the error is about $\mathbf{C}h^p$, the two differences have the ratio $2^p$, and the exact solution cancels.
:::

::: answer chk:dep-step-control
1. Heun's method has $p = 2$, so the error of the two steps is about $3 \cdot 10^{-6}/(2^2 - 1) = 10^{-6}$.
2. It is rejected, since $\mathrm{est} > \mathrm{tol}$. The factor is $0.9 \cdot 32^{-1/5} = 0.9/2 = 0.45$, so the solver tries the step $0.45h$ from the same point.
3. The steps are limited by stability, not by accuracy. For the linear part $-50y$ one step multiplies an error by $R(-50h)$, and $|R(-50h)| \le 1$ needs $50h \le 3.3$, so $h \le 0.066$.
:::

::: answer chk:dep-sensitive
1. With $x = y = \sqrt{72}$ and $z = 27$: $x' = 10 \cdot 0 = 0$, $y' = \sqrt{72}(28 - 27) - \sqrt{72} = 0$ and $z' = 72 - \tfrac83 \cdot 27 = 0$.
2. The error $10^{-6} e^{0.9t}$ reaches $0.1$ when $t = \ln(10^5)/0.9 \approx 12.8$. With $10^{-12}$ the time is $\ln(10^{11})/0.9 \approx 28.1$. Six more digits give only about $15$ more units of time.
3. No. The flow of the rotation is a rotation of the plane, so $\lVert \varphi_t(\boldsymbol{\eta}) - \varphi_t(\boldsymbol{\xi}) \rVert = \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert$ for all $t \ge 0$. For a given $\delta > 0$ take $\varepsilon = \delta$: every $\boldsymbol{\eta}$ with $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \varepsilon$ stays closer than $\delta$ to $\varphi_t(\boldsymbol{\xi})$, so no $\delta$ has the property of @def:dep-sensitive.
:::

## Exercises

::: solution exr:dep-gronwall-2u
@thm:dep-gronwall with $\alpha = 1$ and $\beta = 2$ gives $u(t) \le e^{2t}$. The function $u = e^{2t}$ gives equality, since $1 + \int_0^t 2e^{2s} \, ds = e^{2t}$. The function $u = 0$ satisfies the hypothesis, since $0 \le 1$. The theorem gives only an upper bound.
:::

::: solution exr:dep-variational-square
Along $x(t) = \xi/(1 - t\xi)$ the variational equation is $X' = 2x(t) X = \frac{2\xi}{1 - t\xi} X$, $X(0) = 1$. Since $\int_0^t \frac{2\xi}{1 - s\xi} \, ds = -2\log(1 - t\xi)$, $X(t) = (1 - t\xi)^{-2}$. Directly, $\partial_\xi \frac{\xi}{1 - t\xi} = \frac{(1 - t\xi) + t\xi}{(1 - t\xi)^2} = (1 - t\xi)^{-2}$, the same function, on the interval where the solution exists.
:::

::: solution exr:dep-divergence
1. $\operatorname{div} = \partial y/\partial x + \partial(-x^3)/\partial y = 0$. The flow keeps area, as for each equation $x'' = g(x)$.
2. $\operatorname{div} = (1 - y) + (-1 + x) = x - y$. It is not $0$, so the flow does not keep area: near points with $x > y$ areas grow and near points with $x < y$ they shrink.
3. $\operatorname{div} = -1 - 2 = -3$. Areas shrink by the factor $e^{-3t}$.
:::

::: solution exr:dep-linear-lambda
The solution is $(\xi e^{-t}, \eta e^{\lambda t})$, with the derivative $\begin{bmatrix} e^{-t} & 0 \\ 0 & e^{\lambda t} \end{bmatrix}$ with respect to $(\xi, \eta)$, and the derivative $\mathbf{z} = (0, t\eta e^{\lambda t})$ with respect to $\lambda$. In @eq:dep-parameter-variational, $D_{\mathbf{x}} \mathbf{f} = \begin{bmatrix} -1 & 0 \\ 0 & \lambda \end{bmatrix}$ and $D_\lambda \mathbf{f} = (0, y)$. So $z_1' = -z_1$, $z_1(0) = 0$ gives $z_1 = 0$, and $z_2' = \lambda z_2 + \eta e^{\lambda t}$, $z_2(0) = 0$, is solved by $z_2 = t\eta e^{\lambda t}$, since $z_2' = \eta e^{\lambda t} + \lambda t \eta e^{\lambda t}$.
:::

::: solution exr:dep-initial-time
For each $s$ near $0$, the solution through $(t_0 + s, \mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi}))$ is the same solution, by uniqueness:
$$ \mathbf{x}\big(t; t_0 + s, \mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi})\big) = \mathbf{x}(t; t_0, \boldsymbol{\xi}) . $$
The right side does not depend on $s$. The left side is of class $C^1$ in $s$, by @thm:dep-differentiable applied to the autonomous system with $\tau' = 1$. Differentiate at $s = 0$ with the chain rule:
$$ \frac{\partial \mathbf{x}}{\partial t_0}(t; t_0, \boldsymbol{\xi}) + X(t) \, \mathbf{f}(t_0, \boldsymbol{\xi}) = \mathbf{0} , $$
since the derivative of $\mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi})$ in $s$ at $0$ is $\mathbf{f}(t_0, \boldsymbol{\xi})$, and the derivative in the initial value is $X(t)$. For $x' = tx$ the solution is $\xi e^{(t^2 - t_0^2)/2}$. Its derivative in $t_0$ is $-t_0 \xi e^{(t^2 - t_0^2)/2}$, and $X(t) = e^{(t^2 - t_0^2)/2}$, $f(t_0, \xi) = t_0 \xi$, as the formula says.
:::

::: solution exr:dep-volume-rate
Let $v(t) = \operatorname{vol} \varphi_t(D)$. By the group property $\varphi_{t + s}(D) = \varphi_s(\varphi_t(D))$ when both sides are defined, so by @prop:dep-volume applied to the compact set $\varphi_t(D)$,
$$ v(t + s) = \int_{\varphi_t(D)} \exp\Big( \int_0^s \operatorname{div} \mathbf{f}(\varphi_r(\boldsymbol{\eta})) \, dr \Big) \, d\boldsymbol{\eta} . $$
For small $|s|$ the integrand is $1 + s \operatorname{div} \mathbf{f}(\boldsymbol{\eta}) + R(s, \boldsymbol{\eta})$ with $|R(s, \boldsymbol{\eta})| \le \epsilon(s) |s|$, where $\epsilon(s) \to 0$ uniformly on the compact set $\varphi_t(D)$, by the uniform continuity of $\operatorname{div} \mathbf{f}$ and of the flow there. So $\big(v(t + s) - v(t)\big)/s \to \int_{\varphi_t(D)} \operatorname{div} \mathbf{f}$.
:::

::: solution exr:dep-rk4-lipschitz
Let $d = \lVert \mathbf{u} - \mathbf{v} \rVert$, and let $\mathbf{s}_i$ and $\tilde{\mathbf{s}}_i$ be the slopes from $\mathbf{u}$ and $\mathbf{v}$. Then $\lVert \mathbf{s}_1 - \tilde{\mathbf{s}}_1 \rVert \le Ld$, and
$$ \lVert \mathbf{s}_2 - \tilde{\mathbf{s}}_2 \rVert \le L\big(d + \tfrac12 h Ld\big) , \quad \lVert \mathbf{s}_3 - \tilde{\mathbf{s}}_3 \rVert \le Ld\big(1 + \tfrac12 hL + \tfrac14 h^2L^2\big) , \quad \lVert \mathbf{s}_4 - \tilde{\mathbf{s}}_4 \rVert \le Ld\big(1 + hL + \tfrac12 h^2L^2 + \tfrac14 h^3L^3\big) . $$
The weighted sum $\tfrac16(1 \cdot \mathbf{s}_1 + 2\mathbf{s}_2 + 2\mathbf{s}_3 + \mathbf{s}_4)$ gives
$$ \tfrac16 Ld \big( 6 + 3hL + h^2L^2 + \tfrac14 h^3L^3 \big) = Ld \big( 1 + \tfrac12 hL + \tfrac16 h^2L^2 + \tfrac1{24} h^3L^3 \big) . $$
:::

::: solution exr:dep-euler-local
The exact solution is $e^t$, so $\tau(t, h) = e^{t + h} - e^t - he^t = e^t(e^h - 1 - h)$, which is about $\tfrac12 e^t h^2$. The method gives $y_k = (1 + h)^k$, and at $t = 1$, $k = N = 1/h$, so the error is $e - (1 + h)^{1/h}$. Since $\tfrac1h \log(1 + h) = 1 - \tfrac12 h + O(h^2)$, $(1 + h)^{1/h} = e \cdot e^{-h/2 + O(h^2)} = e - \tfrac12 eh + O(h^2)$. For $h = 0.01$ the error is $0.01347$ and $\tfrac12 eh = 0.01359$. @thm:dep-global-error with $\Lambda = 1$ and $C = \tfrac12 e^{1 + h}$ gives about $\tfrac12 e(e - 1) h \approx 2.3h$, which is larger than the true $1.36h$ by a factor less than $2$.
:::

::: solution exr:dep-heun-global
$\Phi(t, y, h) = \tfrac12\big(-y - (y - hy)\big) = -y(1 - \tfrac12 h)$, so $\Lambda = 1 - \tfrac12 h \le 1$, and we may take $\Lambda = 1$. The exact solution is $e^{-t}$, and $\tau(t, h) = e^{-t}\big(e^{-h} - 1 + h - \tfrac12 h^2\big)$. By Taylor's theorem $|e^{-h} - 1 + h - \tfrac12 h^2| \le \tfrac16 h^3$, so $|\tau| \le \tfrac16 h^3$, with $p = 2$ and $C = \tfrac16$. The bound at $t = 1$ is $\tfrac{h^2}{6}(e - 1) \approx 2.9 \cdot 10^{-3}$ for $h = 0.1$. The method gives $y_{10} = 0.905^{10} = 0.368541$, and $e^{-1} = 0.367879$, so the true error is $6.6 \cdot 10^{-4}$, about a quarter of the bound.
:::

::: solution exr:dep-damped
The system $x' = v$, $v' = -kx - cv$ has the matrix $\begin{bmatrix} 0 & 1 \\ -k & -c \end{bmatrix}$ with the trace $-c$. By @eq:dep-det-exp, $\det D\varphi_t = e^{-ct}$. The disc has the area $e^{-0.5 \cdot 4} = e^{-2} \approx 0.135$ at $t = 4$, for every $k$. The stiffness $k$ changes the shape of the image but not its area.
:::

::: solution exr:dep-second-variation
By @cor:dep-ck, $x$ is of class $C^2$ in $(t, \xi)$, and the mixed partial derivatives commute. Differentiate $X' = f'(x) X$ in $\xi$: $Y' = f''(x) X \cdot X + f'(x) Y$. The initial value $X(0; \xi) = 1$ does not depend on $\xi$, so $Y(0) = 0$. For $f(x) = x^2$, $Y = \partial_\xi (1 - t\xi)^{-2} = 2t(1 - t\xi)^{-3}$. Its derivative in $t$ is $\frac{2 + 4t\xi}{(1 - t\xi)^4}$, and $2xY + 2X^2 = \frac{4t\xi}{(1 - t\xi)^4} + \frac{2}{(1 - t\xi)^4}$, the same.
:::

::: solution exr:dep-order-compute
The test `TestOrderRoot` of the package `rk` makes both computations. For the pendulum, $n = 50, 100, 200, 400$ give the measured orders $3.873$, $3.944$, $3.973$ and $3.987$, which tend to $4$. For $y' = \sqrt{t}$ every $n$ gives $1.500$. The field is not differentiable at $t = 0$, so the order condition of @def:dep-order fails. On the first step the exact increment is $\tfrac23 h^{3/2}$, and the method gives $\tfrac16 h \big(0 + 4\sqrt{h/2} + \sqrt{h}\big) \approx 0.638\, h^{3/2}$. So the first step by itself makes an error of about $0.029\, h^{3/2}$, and the global error is of the order $h^{3/2}$.
:::

::: solution exr:dep-lean
The first statement is the Mathlib bound with $\delta = 1$, $K = 2$ and $\varepsilon = 0$; `gronwallBound_ε0` evaluates the bound to $e^{2x}$. The second applies `discrete_gronwall` with the constant sequences $c_k = h$ and $b_k = C$. The file was checked against Mathlib.

```lean
open Set Real
theorem dep_gronwall (f f' : ℝ → ℝ) (b : ℝ)
    (hf : ContinuousOn f (Icc 0 b))
    (hf' : ∀ x ∈ Ico 0 b, HasDerivWithinAt f (f' x) (Ici x) x)
    (h0 : ‖f 0‖ ≤ 1) (hb : ∀ x ∈ Ico 0 b, ‖f' x‖ ≤ 2 * ‖f x‖) :
    ∀ x ∈ Icc 0 b, ‖f x‖ ≤ exp (2 * x) := by
  intro x hx
  have h := norm_le_gronwallBound_of_norm_deriv_right_le (δ := 1) (K := 2) (ε := 0)
    hf hf' h0 (fun y hy => by simpa using hb y hy) x hx
  simpa [gronwallBound_ε0] using h

theorem dep_discrete (u : ℕ → ℝ) (h C : ℝ) (hh : 0 ≤ h) (hC : 0 ≤ C) (u0 : u 0 = 0)
    (hu : ∀ n, u (n + 1) ≤ (1 + h) * u n + C) (n : ℕ) :
    u n ≤ n * C * exp (n * h) := by
  have := discrete_gronwall (u := u) (c := fun _ => h) (b := fun _ => C) (n₀ := 0)
    (by simp [u0]) (fun k _ => hu k) (fun _ _ => hh) (fun _ _ => hC) (Nat.zero_le n)
  simpa [u0, Finset.sum_const, Nat.card_Ico, nsmul_eq_mul] using this
```
:::

::: solution exr:dep-gronwall-zero
@thm:dep-gronwall with $\alpha = 0$ gives $u \le 0$, so $u = 0$. For uniqueness, let $\mathbf{x}$ and $\mathbf{y}$ solve the same problem on $[t_0, t_1]$. Their graphs form a compact subset of $U$, and @lem:exu-compact-lipschitz gives a constant $L$ on it. The integral equations give $\lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \le \int_{t_0}^t L \lVert \mathbf{x}(s) - \mathbf{y}(s) \rVert \, ds$, so $\mathbf{x} = \mathbf{y}$ on $[t_0, t_1]$. The interval to the left is the same after a reversal of time.
:::

::: solution exr:dep-abel
The system for $(y, y')$ has the matrix $A(t) = \begin{bmatrix} 0 & 1 \\ -q & -p \end{bmatrix}$, with $\operatorname{tr} A = -p$. The matrix $X = \begin{bmatrix} y_1 & y_2 \\ y_1' & y_2' \end{bmatrix}$ solves $X' = AX$, and $\det X = w$. @lem:dep-det gives $w(t) = w(t_0) \exp\big(-\int_{t_0}^t p\big)$. The exponential is never $0$, so $w$ vanishes at one point exactly when $w(t_0) = 0$, and then everywhere.
:::

::: solution exr:dep-variable-steps
As in the proof of @thm:dep-global-error, $e_{k+1} \le (1 + h_k \Lambda) e_k + C h_k^{p+1} \le (1 + h_k\Lambda) e_k + C h^p h_k$. We claim $e_k \le (Ch^p/\Lambda)(e^{\Lambda(t_k - t_0)} - 1)$. This holds for $k = 0$. If it holds for $k$, then
$$ e_{k+1} \le \frac{Ch^p}{\Lambda} \Big( (1 + h_k\Lambda)\big(e^{\Lambda(t_k - t_0)} - 1\big) + h_k \Lambda \Big) = \frac{Ch^p}{\Lambda} \Big( (1 + h_k\Lambda) e^{\Lambda(t_k - t_0)} - 1 \Big) , $$
and $1 + h_k \Lambda \le e^{h_k \Lambda}$ gives the claim for $k + 1$. An adaptive solver chooses variable steps, and the bound depends only on the largest step.
:::

::: solution exr:dep-gronwall-paper
For $M > 0$, @cor:dep-gronwall-affine with $C = 0$, $L = M$ and $\varepsilon = A$ gives
$$ z(x) \le \frac{A}{M}\big(e^{M(x - x_0)} - 1\big) . $$
Since $e^{s} - 1 = \int_0^s e^r \, dr \le s e^s$ for $s \ge 0$, this is at most $A (x - x_0) e^{M(x - x_0)} \le A h e^{Mh}$, which is the lemma. For $M = 0$ the hypothesis gives $z(x) \le A(x - x_0) \le Ah$ directly. The bound of the corollary is better, by the factor $(1 - e^{-Mh})/(Mh) < 1$ at $x = x_0 + h$.

For a parameter, let $\mathbf{q} = (\mathbf{x}(t; \mu + \Delta\mu) - \mathbf{x}(t; \mu))/\Delta\mu$, and let $\mathbf{z}$ solve @eq:dep-parameter-variational. Their integral equations differ by a term that is small when $\Delta\mu$ is small, as in Step 1 of the proof of @thm:dep-differentiable. So $z = \lVert \mathbf{q} - \mathbf{z} \rVert$ satisfies the hypothesis of the lemma with a small $A$, and the lemma makes it small on the whole interval. So the derivative in the parameter exists and solves the variational equation.
:::

::: solution exr:dep-order-three
With $b = (\tfrac14, 0, \tfrac34)$ and $c = (0, \tfrac13, \tfrac23)$: $\sum b_i = 1$, $\sum b_i c_i = \tfrac34 \cdot \tfrac23 = \tfrac12$, $\sum b_i c_i^2 = \tfrac34 \cdot \tfrac49 = \tfrac13$, and $\sum b_i a_{ij} c_j = b_3 a_{32} c_2 = \tfrac34 \cdot \tfrac23 \cdot \tfrac13 = \tfrac16$. These are the four conditions for the order $3$. But $\sum b_i c_i^3 = \tfrac34 \cdot \tfrac8{27} = \tfrac29 \ne \tfrac14$, so a condition for the order $4$ fails, and by [@hairer1993, Section II.2] the order is exactly $3$.

For $y' = \lambda y$ and $z = h\lambda$ the slopes are $\lambda y$, $\lambda y(1 + \tfrac13 z)$ and $\lambda y\big(1 + \tfrac23 z + \tfrac29 z^2\big)$. So $R(z) = 1 + \tfrac14 z + \tfrac34 z\big(1 + \tfrac23 z + \tfrac29 z^2\big) = 1 + z + \tfrac12 z^2 + \tfrac16 z^3$, the Taylor polynomial of $e^z$ of degree $3$.
:::
