---
title: Solutions
---

## Check yourself

::: answer chk:hmec-opening
1. $p = m\ell^2v + b$. The inverse is $v = (p - b)/(m\ell^2)$, which is smooth. So $L$ is hyperregular.
2. $p = mv/\sqrt{1 - v^2/c_0^2}$. Its derivative $m(1 - v^2/c_0^2)^{-3/2}$ is positive, and $p \to \pm\infty$ as $v \to \pm c_0$. So the map is a bijection onto $\mathbb{R}$. From $p^2(1 - v^2/c_0^2) = m^2v^2$ we get $v = p/\sqrt{m^2 + p^2/c_0^2}$.
3. With $p_x = mx'$ and $p_y = my'$ we have $r' = (xx' + yy')/r$ and $r^2\theta' = xy' - yx'$. So $p_r = (xp_x + yp_y)/r$ and $p_\theta = xp_y - yp_x$.
:::

::: answer chk:hmec-legendre
1. $\sinh v = p$ gives $v = \operatorname{arsinh}p$ and $\cosh v = \sqrt{1 + p^2}$. So $g(p) = p\operatorname{arsinh}p - \sqrt{1 + p^2}$.
2. The transform of $\frac14v^4$ is $\frac34\lvert p\rvert^{4/3}$ by @ex:hmec-quartic. For $v = 2$ equality holds only at $p = f'(2) = 8$, where both sides are $16$.
3. For $p > 0$ the maximum is at $v = \ln p$, with the value $p\ln p - p$. For $p = 0$ the supremum is $0$, and it is not attained. For $p < 0$ it is $+\infty$, as $v \to -\infty$ shows. The growth fails: $e^v/\lvert v\rvert \to 0$ as $v \to -\infty$.
:::

::: answer chk:hmec-equations
1. $q' = p$ and $p' = -\nu^2q$ give $q = a\cos\nu t$ and $p = -a\nu\sin\nu t$. The state moves on the ellipse $\nu^2q^2 + p^2 = \nu^2a^2$. For $p > 0$ the coordinate $q$ increases, so it runs clockwise.
2. By @ex:hmec-quartic and part 3 of @prop:hmec-legendre-involution, $L = \frac14v^4 - U(q)$. It is not regular, since $W = 3v^2$ is $0$ at $v = 0$. So @def:hmec-hamiltonian-function does not cover it.
3. No. Along each solution $H$ is constant. If the solution from $z$ tends to $z_*$, then $H(z) = H(z_*)$ since $H$ is continuous. If this holds for all $z$ near $z_*$, then $H$ is constant near $z_*$ and all states there are at rest. So they do not tend to $z_*$.
:::

::: answer chk:hmec-symplectic
1. $q' = q$ and $p' = -p$, so $X_H = q\,\partial_q - p\,\partial_p$ and the flow is $(q, p) \mapsto (e^tq, e^{-t}p)$. The curves are the branches of the hyperbolas $qp = \text{const}$, the four half axes and the state of rest $(0, 0)$.
2. $F^*(dq \wedge dp) = d(-p) \wedge dq = dq \wedge dp$. The function $H'$ must satisfy $H'(-p, q) = \frac12(p^2 + \nu^2q^2)$. So $H'(q, p) = \frac12(q^2 + \nu^2p^2)$.
3. $\nabla F = u_3e_3$, so $X_H(u) = u_3\,e_3 \times u$. The two poles and all points of the equator $u_3 = 0$ are at rest. The two halves of the sphere turn in opposite senses.
:::

::: answer chk:hmec-liouville
1. $q' = p$ and $p' = 0$, so $\Phi_t(q, p) = (q + tp, p)$. The square goes to the parallelogram with the corners $(0, 0)$, $(1, 0)$, $(1 + t, 1)$ and $(t, 1)$. Its area is $1$.
2. $c = b/m = 0.3$, so the factor is $e^{-3} \approx 0.050$.
3. Yes. A linear map $M$ carries the form to $\det M\,dq \wedge dp$, and here $\det M = 1$. For $n = 1$ keeping the oriented area and keeping $\omega$ are the same.
:::

::: answer chk:hmec-recurrence
1. No. The region $D$ would be the line, or a set such as $(0, \infty)$ that the map sends into itself, and these are not bounded.
2. For $x \in (\frac12, 1)$ all iterates $x/2^k$ with $k \ge 1$ are less than $\frac12$. The hypothesis on the volume fails, since $\lvert\det D\Phi\rvert = \frac12$.
3. $V/a^d = 1/0.01 = 100$, so $1 \le k \le 100$.
:::

::: answer chk:hmec-examples
1. $16m\ell^2\nu = 50.08$, so about $50.1$ in the unit kg m$^2$/s, which is the same as joule times second.
2. $L = \frac12m(r'^2 + r^2\theta'^2 + r^2\sin^2\theta\,\varphi'^2)$. So $H = \dfrac{1}{2m}\Bigl( p_r^2 + \dfrac{p_\theta^2}{r^2} + \dfrac{p_\varphi^2}{r^2\sin^2\theta} \Bigr)$.
3. $H = \frac12\bigl( p_x^2 + (p_y - x)^2 + p_z^2 \bigr)$ does not contain $y$, so $p_y' = 0$. Since $p_y = y' + x$, we have $y' = p_y - x$. At $x = p_y$ the velocity has no $y$ component. So $p_y$ is the first coordinate of the center of the circle, here $1$.
:::

## Exercises

::: solution exr:hmec-polar
$L = \frac12m(r'^2 + r^2\theta'^2) - U(r)$ gives $p_r = mr'$ and $p_\theta = mr^2\theta'$. With $r' = p_r/m$ and $\theta' = p_\theta/(mr^2)$,
$$ H = p_rr' + p_\theta\theta' - L = \frac{p_r^2}{2m} + \frac{p_\theta^2}{2mr^2} + U(r) . $$
Hamilton's equations are
$$ r' = \frac{p_r}{m} , \qquad \theta' = \frac{p_\theta}{mr^2} , \qquad p_r' = \frac{p_\theta^2}{mr^3} - U'(r) , \qquad p_\theta' = 0 . $$
The momentum $p_\theta$ is constant.
:::

::: solution exr:hmec-shifted-quadratic
$f'(v) = av + b = p$ gives $v = (p - b)/a$. Then
$$ g(p) = pv - \tfrac12av^2 - bv = (p - b)v - \tfrac12av^2 = \frac{(p - b)^2}{2a} . $$
For the second transform solve $g'(p) = (p - b)/a = v$, so $p = av + b$. The value is $pv - g(p) = av^2 + bv - \frac12av^2 = \frac12av^2 + bv = f(v)$.
:::

::: solution exr:hmec-natural
For a quadratic form $T_2 = \frac12\sum W_{ij}v^iv^j$ we have $\sum v^i\,\partial T_2/\partial v^i = 2T_2$, and for a linear form $\sum v^i\,\partial T_1/\partial v^i = T_1$. For a natural system $E = 2T - (T - U) = T + U$, and $H$ is this function in the variables $(q, p)$. For $L = T_2 + T_1 - U$ we get
$$ E = 2T_2 + T_1 - (T_2 + T_1 - U) = T_2 + U . $$
The linear term does not occur in $E$. But it changes the momenta, and so it changes $H(q, p)$.
:::

::: solution exr:hmec-half-time
The divergence is $-0.2$, so the area is $e^{-0.2t}$ times the first one. It is half of it at $t = 5\ln2 \approx 3.47$. The factor is the same for every region, by @prop:hmec-damped with $n = 1$ and $c = 0.2$.
:::

::: solution exr:hmec-involution
Since $f'' > 0$, $f'$ is strictly increasing, and it takes every real value. So $f'(v) = p$ has exactly one solution $v(p)$, and $v$ is of class $C^1$ with $v'(p) = 1/f''(v(p))$ by the inverse function theorem. Then
$$ g'(p) = v + pv'(p) - f'(v)v'(p) = v , \qquad g''(p) = v'(p) = \frac{1}{f''(v)} > 0 . $$
The function $g'$ takes every real value $v$, namely at $p = f'(v)$. So the formula can be used for $g$. Its value at $v$ is $vp - g(p)$ with $g'(p) = v$, that is, with $p = f'(v)$. This is $vp - (pv - f(v)) = f(v)$.
:::

::: solution exr:hmec-charge
Write $v_i = (p_i - eA_i)/m$. The first half of Hamilton's equations is $x_i' = \partial H/\partial p_i = v_i$. The second half is
$$ p_i' = -\frac{\partial H}{\partial x_i} = e\sum_jv_j\frac{\partial A_j}{\partial x_i} - e\frac{\partial\phi}{\partial x_i} . $$
Along the motion $\frac{d}{dt}A_i = \partial A_i/\partial t + \sum_jv_j\,\partial A_i/\partial x_j$. From $mv_i = p_i - eA_i$,
$$ mv_i' = e\Bigl( -\frac{\partial\phi}{\partial x_i} - \frac{\partial A_i}{\partial t} \Bigr) + e\sum_jv_j\Bigl( \frac{\partial A_j}{\partial x_i} - \frac{\partial A_i}{\partial x_j} \Bigr) . $$
The first bracket is the component $E_i$ of the electric field. For $i = 1$ the sum is $v_2(\partial_1A_2 - \partial_2A_1) - v_3(\partial_3A_1 - \partial_1A_3) = v_2B_3 - v_3B_2$, the first component of $\mathbf{v} \times \mathbf{B}$. The other two follow by a cyclic change of the indices.
:::

::: solution exr:hmec-levels
Since $\frac12p^2 \ge 0$ and $-\cos q \ge -1$, there are these cases.

- For $E < -1$ the set is empty.
- For $E = -1$ it is the state of rest $(0, 0)$, which is one orbit.
- For $-1 < E < 1$ it is one closed curve about $(0, 0)$, with $\lvert q\rvert \le \arccos(-E)$. There is no state of rest on it, so it is one orbit, a swing.
- For $E = 1$ it is the state of rest $(\pi, 0)$ with the two curves $p = \pm2\cos(q/2)$, $\lvert q\rvert < \pi$. These are three orbits. Together they look like a figure eight that is drawn around the cylinder.
- For $E > 1$ it consists of the two graphs $p = \pm\sqrt{2(E + \cos q)}$, two closed curves around the cylinder. These are two orbits, the rotations in the two senses.
:::

::: solution exr:hmec-linear
Take $H(\mathbf{x}) = \frac12\mathbf{x} \cdot S\mathbf{x}$. Since $S$ is symmetric, $\nabla H = S\mathbf{x}$, and $\mathbf{x}' = J\nabla H = JS\mathbf{x}$. The trace of a matrix and of its transpose are equal, so
$$ \operatorname{tr}(JS) = \operatorname{tr}\bigl( (JS)^{\mathsf T} \bigr) = \operatorname{tr}(SJ^{\mathsf T}) = -\operatorname{tr}(SJ) = -\operatorname{tr}(JS) . $$
Hence $\operatorname{tr}(JS) = 0$, and $\det e^{tJS} = e^{t\operatorname{tr}(JS)} = 1$ by @eq:dep-det-exp.
:::

::: solution exr:hmec-linear-term
$p = v + A(q)$, with the smooth inverse $v = p - A(q)$. So $L$ is hyperregular and
$$ H = p \cdot v - \tfrac12\lvert v\rvert^2 - A \cdot v = \tfrac12\lvert v\rvert^2 = \tfrac12\lvert p - A(q)\rvert^2 . $$
Lagrange's equations are $\frac{d}{dt}(q' + A(q)) = \nabla_q(A(q) \cdot v)$ at $v = q'$. The left side is $q'' + DA\,q'$, and the right side is $DA^{\mathsf T}q'$. So $q'' = (DA^{\mathsf T} - DA)q'$. If $A = \nabla\chi$, then $DA$ is the Hessian of $\chi$, which is symmetric. So $q'' = 0$, and the motions are the uniform motions on straight lines.
:::

::: solution exr:hmec-scaling
$F^*(dq \wedge dp) = d(aq) \wedge d(p/a) = dq \wedge dp$, so $F$ keeps $\omega$ for each $a$. Let $H'(q, p) = \frac12\nu(q^2 + p^2)$. Then $H' \circ F = \frac12(\nu a^2q^2 + \nu p^2/a^2)$, and this is $H$ for $a = \sqrt\nu$. By part 2 of @prop:hmec-coordinates, $F$ carries the motions of $H$ to those of $H'$. The orbit of $H'$ with the energy $E$ is the circle of radius $\sqrt{2E/\nu}$, with the area $2\pi E/\nu$. Since $F$ keeps area, the orbit of $H$ has the area $2\pi E/\nu$ inside it as well. The period is $2\pi/\nu$, the derivative of the area with respect to $E$.
:::

::: solution exr:hmec-equations
In the variables $(t, q, v)$, with $p_i = \partial L/\partial v^i$,
$$ dH = \sum_i\Bigl( v^i\,dp_i + p_i\,dv^i - \frac{\partial L}{\partial q^i}dq^i - \frac{\partial L}{\partial v^i}dv^i \Bigr) - \frac{\partial L}{\partial t}dt = \sum_i\Bigl( v^i\,dp_i - \frac{\partial L}{\partial q^i}dq^i \Bigr) - \frac{\partial L}{\partial t}dt . $$
Since $L$ is hyperregular, $(t, q, p)$ are also coordinates, and in them
$$ dH = \sum_i\Bigl( \frac{\partial H}{\partial p_i}dp_i + \frac{\partial H}{\partial q^i}dq^i \Bigr) + \frac{\partial H}{\partial t}dt . $$
The differentials of coordinates are independent. So $\partial H/\partial p_i = v^i$, $\partial H/\partial q^i = -\partial L/\partial q^i$ and $\partial H/\partial t = -\partial L/\partial t$.

Part 1: along $(q, p)(t) = \mathbb{F}L(q, q')$ we have $v = q'$, so $q'^i = \partial H/\partial p_i$ always holds. The equation $p_i' = -\partial H/\partial q^i$ says $\frac{d}{dt}\partial L/\partial v^i = \partial L/\partial q^i$, which is Lagrange's equation. Part 3: put a solution into the second formula for $dH$. Then $dH/dt = \sum(q'^ip_i' - p_i'q'^i) + \partial H/\partial t = \partial H/\partial t$.
:::

::: solution exr:hmec-recurrence
Let $U$ be an open subset of the torus that is not empty, and let $K \subseteq U$ be a closed cube of side $a < 1$. The images $K, \Phi(K), \dots, \Phi^N(K)$ have the volume $a^d$ each. To see this, cut $K$ into finitely many small cubes whose images lie in charts, and use @thm:change-of-variables and @prop:volume-additive. If $N + 1 > 1/a^d$, the images cannot be pairwise disjoint, since the torus has the volume $1$. So $\Phi^i(x') = \Phi^j(x)$ with $i < j \le N$ and $x, x' \in K$. As $\Phi^i$ is injective, $\Phi^{j-i}(x) \in K$. This is part 1. The powers $\Phi^m$ satisfy the same hypotheses. So the nested balls in the proof of part 2 can be chosen in the same way, and they are compact subsets of the torus. This gives $y \in U$ and $k_1 < k_2 < \cdots$ with $\Phi^{k_i}(y) \to y$.

For $\Phi(x) = x + \alpha$ we have $\Phi^k(x) - x = k\alpha$ on the torus, for every $x$. From $\Phi^{k_i}(y) \to y$ we get $k_i\alpha \to 0$ on the torus. So $\Phi^{k_i}(x) = x + k_i\alpha \to x$ for every $x$, with the same numbers $k_i$.
:::

::: solution exr:hmec-liouville
Hamilton's equations are $z' = J\nabla H(t, z)$. The derivative of the right side in $z$ is $JS(t)$, with the Hessian $S(t)$ of $H(t, \cdot)$ at the point $\Phi_{t,s}(z)$. By @thm:dep-differentiable, $X' = JS(t)X$ and $X(s) = I$. We use $J^{\mathsf T} = -J$, $J^2 = -I$ and $S^{\mathsf T} = S$:
$$ (X^{\mathsf T}JX)' = X^{\mathsf T}SJ^{\mathsf T}JX + X^{\mathsf T}JJSX = X^{\mathsf T}SX - X^{\mathsf T}SX = 0 . $$
So $X^{\mathsf T}JX$ keeps its first value $J$. Taking determinants, $(\det X)^2\det J = \det J$ with $\det J \ne 0$, so $\det X = \pm1$. The function $\det X(t)$ is continuous and is $1$ at $t = s$, so it is $1$.

The map $\Phi_{t,s}$ is a diffeomorphism of the open set $P_{t,s}$ onto $P_{s,t}$. For a compact Jordan measurable set $D \subseteq P_{t,s}$, @thm:change-of-variables with $f = 1$ gives $\operatorname{vol}\Phi_{t,s}(D) = \int_D\lvert\det D\Phi_{t,s}\rvert = \operatorname{vol}D$.
:::

::: solution exr:hmec-damped
Let $H = \lvert p\rvert^2/(2m) + U(q)$, and let $R = \begin{pmatrix} 0 & 0 \\ 0 & I \end{pmatrix}$ be the projection to the momenta. The system is $z' = J\nabla H - cRz$, so $X' = (JS - cR)X$ with the Hessian $S$ of $H$. As in the last solution the terms with $S$ cancel, and
$$ (X^{\mathsf T}JX)' = -c\,X^{\mathsf T}(RJ + JR)X . $$
We compute $RJ = \begin{pmatrix} 0 & 0 \\ -I & 0 \end{pmatrix}$ and $JR = \begin{pmatrix} 0 & I \\ 0 & 0 \end{pmatrix}$, so $RJ + JR = J$. Hence $Z = X^{\mathsf T}JX$ satisfies $Z' = -cZ$ and $Z(0) = J$, which gives $Z = e^{-ct}J$. Since $\omega(a, b) = a \cdot Jb$, this is $\Phi_t^*\,\omega = e^{-ct}\omega$.

The matrices have size $2n$, so the determinants give $(\det X)^2 = e^{-2nct}$. As $\det X$ is continuous, never $0$, and $1$ at $t = 0$, we get $\det X = e^{-nct}$. By @thm:change-of-variables the volume of $\Phi_t(D)$ is $e^{-nct}\operatorname{vol}(D)$.
:::

::: solution exr:hmec-liouville1838
1. Let $\rho_i$ be row $i$, with the entries $\partial x^{(i-1)}/\partial a_k$. The derivative of a determinant is the sum of the $n$ determinants in which one row is replaced by its derivative. For $i < n$ we have $\rho_i' = \rho_{i+1}$, so this determinant has two equal rows and is $0$. We differentiate the equation $x^{(n)} = P$ with respect to $a_k$. This gives
    $$ \rho_n' = \sum_{j=1}^n\frac{\partial P}{\partial x^{(j-1)}}\,\rho_j . $$
    The terms with $j < n$ give determinants with two proportional rows. Only $j = n$ stays, and $u' = u\,\partial P/\partial x^{(n-1)}$.
2. If $P$ does not contain $x^{(n-1)}$, then $u' = 0$. If $a_k = x^{(k-1)}(t_0)$, the matrix is the identity at $t_0$, so $u(t_0) = 1$, and $u = 1$ at all times.
3. Here $n = 2$ and $P = F(t, q)/m$ does not contain $q'$. Take the initial values of $q$ and $q'$ as the constants. By part 2 the derivative of the map from the initial $(q, q')$ to the state $(q, q')$ at the time $t$ has determinant $1$. The change from $q'$ to $p = mq'$ multiplies all areas by $m$, at the start and at the time $t$. So the map in the plane of $q$ and $p$ also has the determinant $1$, and it keeps area by @thm:change-of-variables.
:::

::: solution exr:hmec-poincare1890
1. Suppose that $\Phi^i(x) = \Phi^j(z)$ with $x, z \in A$ and $i < j$. Since $\Phi^i$ is injective, $x = \Phi^{j-i}(z)$. But $x \in K$ and $j - i \ge 1$, so $z$ is not in $A$. This is a contradiction.
2. Let $C \subseteq A$ be compact and Jordan measurable with the volume $\kappa$. The sets $C, \Phi(C), \dots, \Phi^N(C)$ are pairwise disjoint by part 1. Each has the volume $\kappa$ by @thm:change-of-variables. They lie in a box of volume $V$, so $(N + 1)\kappa \le V$ for every $N$. Hence $\kappa = 0$.
3. Use the map $\Phi^h$ in place of $\Phi$. A point $x$ of the new set satisfies $(\Phi^h)^k(x) \notin K$ for all $k \ge 1$. So the new set is contained in the set $A$ that belongs to $\Phi^h$, and part 2 applies.

The points of $K$ that come back only finitely often are the union of the sets of part 3 over all $h$. To say that this union has the volume $0$ in a useful sense, one needs a measure that is additive for sequences of sets, as in N6.
:::

::: solution exr:hmec-compute
The call `PhaseArea(Circle(Point{0, 1.4}, 0.5), Flow(Pendulum(0), 5, 500), 2000, 0)` of the package gives the area $0.785394$. It differs from $\pi/4 = 0.785398$ by less than $10^{-5}$. The boundary has the length $6.82$ at this time, and the largest distance of two neighbors is $0.008$. Most of the error comes from the polygon, not from the Runge-Kutta method.

With `Pendulum(0.2)` and $8000$ points the area is $0.288932$. This is $e^{-1}\pi/4$ to the printed digits.
:::

::: solution exr:hmec-lean
Take determinants in $AJA^{\mathsf T} = J$. Since $\det J$ is a unit, $(\det A)^2 = 1$. For $2 \times 2$ matrices the entry in the first row and the second column of $A^{\mathsf T}JA = J$ is $ad - bc = 1$. Mathlib also has the general statement $\det A = 1$, as `SymplecticGroup.det_eq_one`.

```lean
open Matrix

/-- A symplectic matrix has an invertible determinant. -/
theorem unit_det {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix (n ⊕ n) (n ⊕ n) ℝ) (hA : A ∈ symplecticGroup n ℝ) :
    IsUnit A.det := by
  have h := congrArg det (SymplecticGroup.mem_iff.mp hA)
  rw [det_mul, det_mul, det_transpose] at h
  have hJ : IsUnit (J n ℝ).det := isUnit_det_J n ℝ
  have h1 : A.det * A.det = 1 := by
    apply mul_right_cancel₀ hJ.ne_zero
    linarith
  exact IsUnit.of_mul_eq_one _ h1

/-- For one degree of freedom the determinant is 1. -/
theorem det_two (a b c d : ℝ)
    (h : !![a, b; c, d]ᵀ * !![0, 1; -1, 0] * !![a, b; c, d] = !![0, 1; -1, 0]) :
    a * d - b * c = 1 := by
  have h01 := congrFun (congrFun h 0) 1
  simp [Matrix.mul_apply, Fin.sum_univ_two] at h01
  linarith

/-- The general case is in Mathlib. -/
theorem det_one {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix (n ⊕ n) (n ⊕ n) ℝ) (hA : A ∈ symplecticGroup n ℝ) :
    A.det = 1 :=
  SymplecticGroup.det_eq_one hA
```
:::
