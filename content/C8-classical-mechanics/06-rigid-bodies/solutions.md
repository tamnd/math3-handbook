---
title: Solutions
---

## Check yourself

::: answer chk:rigb-opening
1. The position is the direction of the rod, a unit vector. So $Q = S^2$. A turn of the rod about itself moves no point.
2. The matrix $R$ is $R(\mathbf{e}_3, \pi/2)$. The point has the space components $R\mathbf{b} = \mathbf{e}_2 + 2\mathbf{e}_3 = (0, 1, 2)$. The body components of $\mathbf{e}_1$ are $R^{\mathsf T}\mathbf{e}_1 = -\mathbf{e}_2$.
3. $R\mathbf{e}_3 = \mathbf{e}_3$, so $\theta = 0$. Then $R = R(\mathbf{e}_3, \varphi + \psi)$, and all pairs with $\varphi + \psi = \pi/2$ modulo $2\pi$ give $R$. The rotation lies on the circle $C_+$.
:::

::: answer chk:rigb-angular-velocity
1. Let $P = R(\mathbf{e}_3, t)$ and $S = R(\mathbf{e}_1, t)$. Then $R'R^{\mathsf T} = \hat{\mathbf{e}}_3 + P\hat{\mathbf{e}}_1P^{\mathsf T}$, so $\boldsymbol{\Omega}_s = \mathbf{e}_3 + P\mathbf{e}_1 = (\cos t, \sin t, 1)$. In the body $\boldsymbol{\Omega} = S^{\mathsf T}\mathbf{e}_3 + \mathbf{e}_1 = (1, \sin t, \cos t)$. At $t = 0$ both are $(1, 0, 1)$. At $t = \pi/2$ they are $\boldsymbol{\Omega}_s = (0, 1, 1)$ and $\boldsymbol{\Omega} = (1, 1, 0)$.
2. $(BR)^{\mathsf T}(BR)' = R^{\mathsf T}R'$, so $\boldsymbol{\Omega}$ does not change. $\boldsymbol{\Omega}_s$ becomes $BR\boldsymbol{\Omega} = B\boldsymbol{\Omega}_s$.
3. With $\theta' = 0$ and $\psi' = 0$, @eq:rigb-euler-omega gives $\varphi'(\sin\theta\sin\psi, \sin\theta\cos\psi, \cos\theta)$ with constant $\psi$. If $\varphi' \ne 0$, the first component is zero for all $t$ exactly when $\sin\theta\sin\psi = 0$, the second when $\sin\theta\cos\psi = 0$, and the third when $\theta = \pi/2$. In general none is zero.
:::

::: answer chk:rigb-inertia
1. Let the corners be $(\pm d, \pm d, 0)$ and each mass $m$. Then $\sum m b_1^2 = \sum mb_2^2 = 4md^2$ and $\sum mb_1b_2 = 0$. So $I_1 = I_2 = 4md^2$ and $I_3 = 8md^2$. A turn of the square in its plane changes neither $\mathbb{I}$ nor the result, since $\mathbb{I}$ is a multiple of the unit matrix on this plane.
2. For those whose mass lies on one line through $\mathbf{0}$. This includes a single point.
3. About the axis through the center of mass it is $5 - 2 \cdot 1^2 = 3$. At the distance $2$ it is $3 + 2 \cdot 2^2 = 11$.
:::

::: answer chk:rigb-euler
1. All right sides are $0$, so $\boldsymbol{\Omega}$ is constant. By @prop:rigb-stationary the body turns uniformly about a fixed axis, and every axis is possible.
2. $\Omega_1\Omega_1' = -\Omega_1\Omega_2\Omega_3 < 0$, $2\Omega_2\Omega_2' = 2\Omega_1\Omega_2\Omega_3 > 0$ and $3\Omega_3\Omega_3' = -\Omega_1\Omega_2\Omega_3 < 0$. So only $\lvert\Omega_2\rvert$ grows.
3. The body. The vector $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$ is about the same, and $\boldsymbol{\Omega}$ has the opposite sign. So $R\mathbf{e}_2$ has turned from near the direction of $\mathbf{M}_s$ to near the opposite direction.
:::

::: answer chk:rigb-euler-poinsot
1. By @eq:rigb-box the moments are proportional to $13$, $10$ and $5$ for the axes along the sides $1$, $2$ and $3$. The middle one belongs to the side $2$.
2. The equation is $\frac12M_1^2 = \frac16M_3^2$, so $M_3 = \pm\sqrt3M_1$. The planes make the angles $\pm60°$ with the first axis, and the angle between them is $60°$.
3. The contact point is $\pm$ the end of a principal axis of $\mathcal{E}$. It is fixed in the body and in space, and the ellipsoid turns about the line through this point and the center.
:::

::: answer chk:rigb-quadrature
1. $2E = 6$ and $\lvert\mathbf{M}\rvert^2 = 14$. So $A^2 = (18 - 14)/2 = 2$ and $B^2 = (14 - 6)/2 = 4$. Since $A < B$, $\Omega_2$ turns back at $\pm\sqrt2$, where $\Omega_1 = 0$, and $\Omega_3$ never vanishes.
2. Now $2E = 2 + 3\varepsilon^2$ and $\lvert\mathbf{M}\rvert^2 = 4 + 9\varepsilon^2$, so $A^2 = 1$ and $B^2 = 1 + 3\varepsilon^2$. So $B$ is larger, $\Omega_3$ keeps its sign, and the polhode goes around the third axis.
3. Unstable means this: some fixed distance from the axis is reached by solutions that start as near to the axis as we like. It says nothing about the time. The time grows like $\ln(1/\varepsilon)$, and at $\varepsilon = 0$ the body never leaves.
:::

::: answer chk:rigb-top
1. Now $M_z = -3\cos60° = -\frac32$, and $\varphi' = (M_z - M_3\cos\theta)/\sin^2\theta = -3(\frac12 - \cos\theta)/\sin^2\theta$. For $\theta > 60°$ this is negative. So the nutation is the same, and the precession has the other direction.
2. No. Here $\varphi' = 0$ and $I_1\theta'' = mgl > 0$ at the start, so the axis falls at first. For the axis to stay horizontal, $M_3\varphi' = mgl$ is needed.
3. By the factor $1$. All moments and $m$ double, so both sides of $I_3^2\Omega_3^2 = 4I_1mgl$ grow by the factor $4$.
:::

::: answer chk:rigb-computing
1. $R' = R\hat{\boldsymbol{\Omega}}$ has $\hat{\boldsymbol{\Omega}}$ on the right, since $\boldsymbol{\Omega}$ holds body components. With the components in space the factor $e^{h\hat{\boldsymbol{\Omega}}_s}$ would stand on the left.
2. $r = \pi$ gives $q_{k+1} = \cos\frac\pi2 + \sin\frac\pi2\,\mathbf{e}_3 = \mathbf{e}_3$. By @thm:lgp-su2-so3 this is $R(\mathbf{e}_3, \pi)$, a half turn.
3. No. The two tests say that $\boldsymbol{\Omega}(100)$ is near the right polhode. The point can still be ahead or behind on the curve.
:::

## Exercises

::: solution exr:rigb-rod
From the end, $\int b_3^2 = \frac ml\int_0^lz^2\,dz = \frac13ml^2$. So $I_1 = I_2 = \frac13ml^2$ and $I_3 = 0$. About the center $I_1 = \frac{1}{12}ml^2$. The center of mass has the distance $l/2$ from the end, and @prop:rigb-parallel-axis adds $m(l/2)^2 = \frac14ml^2$ to $I_1$ and $I_2$. It adds nothing to $I_3$, since $\mathbf{a}$ is parallel to $\mathbf{e}_3$. The sum $\frac{1}{12} + \frac14 = \frac13$ agrees.
:::

::: solution exr:rigb-cube
About the center $\mathbb{I}_c = \frac16ma^2I$. From the corner the center of mass is at $\mathbf{a} = \frac a2(1, 1, 1)$, so $\lvert\mathbf{a}\rvert^2 = \frac34a^2$ and $\mathbf{a}\mathbf{a}^{\mathsf T} = \frac14a^2J$ with the matrix $J$ of ones. By @eq:rigb-parallel-axis
$$ \mathbb{I} = ma^2\Bigl(\bigl(\tfrac16 + \tfrac34\bigr)I - \tfrac14J\Bigr) = ma^2\begin{pmatrix} \frac23 & -\frac14 & -\frac14 \\ -\frac14 & \frac23 & -\frac14 \\ -\frac14 & -\frac14 & \frac23 \end{pmatrix} . $$
The matrix $J$ has the eigenvalue $3$ on the diagonal $(1, 1, 1)$ and $0$ on the plane orthogonal to it. So the diagonal is a principal axis with the moment $ma^2(\frac{11}{12} - \frac34) = \frac16ma^2$, and the other two moments are $\frac{11}{12}ma^2$. The diagonal goes through the center of mass, so its moment is the one of @ex:rigb-rod-box-cube.
:::

::: solution exr:rigb-disk
The density is $m/(\pi r^2)$. So $I_3 = \frac{m}{\pi r^2}\int_0^r2\pi t \cdot t^2\,dt = \frac12mr^2$. By symmetry $I_1 = I_2$, and $I_1 + I_2 = I_3$ by @prop:rigb-triangle. So $I_1 = I_2 = \frac14mr^2$.

The point of the rim has the distance $r$ from the center, and the vector $\mathbf{a}$ lies along the diameter. The normal axis gets $\frac12mr^2 + mr^2 = \frac32mr^2$. The tangent has the distance $r$ from the parallel diameter, so its moment is $\frac14mr^2 + mr^2 = \frac54mr^2$. The diameter goes through the center, and its moment stays $\frac14mr^2$. The sum rule for a flat body holds again: $\frac54 + \frac14 = \frac32$.
:::

::: solution exr:rigb-wobble
The disk is flat, so $I_3 = I_1 + I_2 = 2I_1$. The axis goes around $\mathbf{M}_s$ with the rate $\lvert\mathbf{M}\rvert/I_1$. For a small error $\lvert\mathbf{M}\rvert \approx I_3\Omega_3$, so the rate is about $I_3\Omega_3/I_1 = 2\Omega_3$. The wobble in space is about twice as fast as the spin. The rate exactly is $\sqrt{4\Omega_3^2 + \Omega_1^2 + \Omega_2^2}$, since $M_1 = I_1\Omega_1$ and $M_2 = I_1\Omega_2$.
:::

::: solution exr:rigb-konig
$\mathbf{x}_i' = \mathbf{y}' + R(\boldsymbol{\Omega} \times \mathbf{b}_i)$. In $\frac12\sum_im_i\lvert\mathbf{x}_i'\rvert^2$ the mixed term is $\mathbf{y}' \cdot R(\boldsymbol{\Omega} \times \sum_im_i\mathbf{b}_i) = 0$. The two squares give $\frac12m\lvert\mathbf{y}'\rvert^2$ and $\frac12\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega}$. The potential energy is $\sum_im_ig\,(\mathbf{x}_i)_3 = mg\,y_3 + g\,(R\sum_im_i\mathbf{b}_i)_3 = mg\,y_3$.

The configuration space is $\mathbb{R}^3 \times SO(3)$, and $L$ is a sum of a function of $(\mathbf{y}, \mathbf{y}')$ and a function of $(R, R')$. So Lagrange's equations split. The center of mass falls as a point does, and $R$ moves as a free body with the fixed point at the center of mass. The air is neglected here.
:::

::: solution exr:rigb-angular-velocity
Differentiate $R^{\mathsf T}R = I$. This gives $R'^{\mathsf T}R + R^{\mathsf T}R' = 0$, that is $(R^{\mathsf T}R')^{\mathsf T} = -R^{\mathsf T}R'$. In the same way $RR^{\mathsf T} = I$ shows that $R'R^{\mathsf T}$ is skew. By @prop:lgp-so3-cross each skew matrix is $\hat{\mathbf{w}}$ for exactly one $\mathbf{w}$. So there are exactly one $\boldsymbol{\Omega}$ with $R^{\mathsf T}R' = \hat{\boldsymbol{\Omega}}$ and one $\boldsymbol{\Omega}_s$ with $R'R^{\mathsf T} = \hat{\boldsymbol{\Omega}}_s$. Multiply by $R$ to get $R' = R\hat{\boldsymbol{\Omega}} = \hat{\boldsymbol{\Omega}}_sR$. For each $\mathbf{x}$, by @eq:rigb-cross-rotation,
$$ \hat{\boldsymbol{\Omega}}_s\mathbf{x} = R\hat{\boldsymbol{\Omega}}R^{\mathsf T}\mathbf{x} = R(\boldsymbol{\Omega} \times R^{\mathsf T}\mathbf{x}) = (R\boldsymbol{\Omega}) \times \mathbf{x} . $$
So $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$.

Now let $R' = R\hat{\boldsymbol{\Omega}}$ with a given $\boldsymbol{\Omega}(t)$, and let $P = RR^{\mathsf T}$. Then $P' = R\hat{\boldsymbol{\Omega}}R^{\mathsf T} + R\hat{\boldsymbol{\Omega}}^{\mathsf T}R^{\mathsf T} = 0$. So $P$ keeps its value $P(0) = I$, and $R(t)$ is orthogonal. Its determinant is $\pm1$, it is continuous, and it is $1$ at $t = 0$. So $R(t) \in SO(3)$.
:::

::: solution exr:rigb-triangle
In principal axes put $J_k = \sum_im_i(\mathbf{b}_i)_k^2 \ge 0$. By @eq:rigb-inertia, $I_1 = J_2 + J_3$, $I_2 = J_3 + J_1$ and $I_3 = J_1 + J_2$. So $I_1 + I_2 - I_3 = 2J_3 \ge 0$, and it is $0$ exactly when $(\mathbf{b}_i)_3 = 0$ for all $i$. The other two inequalities follow in the same way.

Let positive numbers $I_1, I_2, I_3$ satisfy the inequalities. Put $J_1 = \frac12(I_2 + I_3 - I_1) \ge 0$ and $J_2, J_3$ in the same way. Take six points with the mass $\frac12$ at $\pm\sqrt{J_k}\,\mathbf{e}_k$, $k = 1, 2, 3$. The mixed sums $\sum m_i(\mathbf{b}_i)_j(\mathbf{b}_i)_k$ are $0$, and $\sum m_i(\mathbf{b}_i)_k^2 = J_k$. So the principal moments are $J_2 + J_3 = I_1$, and $I_2$, $I_3$ in the same way. At most one $J_k$ is $0$, since two zeros would make one moment $0$. So the points do not lie on one line, and the system is a rigid body.
:::

::: solution exr:rigb-integrals
By @eq:rigb-euler, $\mathbf{M}'$ is orthogonal to $\mathbf{M}$ and to $\boldsymbol{\Omega}$. So $(\lvert\mathbf{M}\rvert^2)' = 2\mathbf{M} \cdot \mathbf{M}' = 0$. Since $\mathbb{I}$ is constant and symmetric, $(2E)' = (\mathbf{M} \cdot \boldsymbol{\Omega})' = 2\,\boldsymbol{\Omega} \cdot \mathbf{M}' = 0$. In principal axes the two functions are @eq:rigb-integrals.

All solutions exist for all times: since $I_1, I_2, I_3 > 0$, the set $\{I_1\Omega_1^2 + I_2\Omega_2^2 + I_3\Omega_3^2 = 2E\}$ is an ellipsoid or a point, so it is compact, and a solution stays in it. By @thm:exu-blowup its maximal interval is $\mathbb{R}$.
:::

::: solution exr:rigb-stationary
$\boldsymbol{\Omega}$ is constant exactly when $\mathbf{M} \times \boldsymbol{\Omega} = \mathbf{0}$, since $\mathbb{I}$ is invertible. For $\boldsymbol{\Omega} \ne \mathbf{0}$ this means $\mathbb{I}\boldsymbol{\Omega} = \lambda\boldsymbol{\Omega}$ with a number $\lambda$. So $\boldsymbol{\Omega}$ is an eigenvector, and it lies on a principal axis. If two moments are equal, all directions of their plane are principal axes, and if all three are equal, every direction is.

With constant $\boldsymbol{\Omega}$ the solution of $R' = R\hat{\boldsymbol{\Omega}}$ is $R(t) = R(0)e^{t\hat{\boldsymbol{\Omega}}}$. The vector $\boldsymbol{\Omega}$ is constant in the body. In space $\boldsymbol{\Omega}_s = R(t)\boldsymbol{\Omega} = R(0)e^{t\hat{\boldsymbol{\Omega}}}\boldsymbol{\Omega} = R(0)\boldsymbol{\Omega}$, since $\hat{\boldsymbol{\Omega}}\boldsymbol{\Omega} = \mathbf{0}$. So the axis is fixed in space, and the rate $\lvert\boldsymbol{\Omega}\rvert$ is constant.
:::

::: solution exr:rigb-precession
Let $S(t)$ be the product on the right side, and $\alpha = \lvert\mathbf{M}\rvert/I_1$. Then $S(0) = R(0)$. By the product rule and @eq:rigb-cross-rotation,
$$ S'S^{\mathsf T} = \alpha\hat{\mathbf{m}} - \kappa\,\hat{\mathbf{d}} , \qquad \mathbf{d} = S\mathbf{e}_3 , $$
since the third factor commutes with rotations about $\mathbf{e}_3$ and fixes $\mathbf{e}_3$. So $S$ has the angular velocity $\mathbf{M}_s/I_1 - \kappa\,S\mathbf{e}_3$ in space. By @ex:rigb-symmetric the motion $R$ solves the same equation $R' = \hat{\mathbf{w}}R$ with $\mathbf{w} = \mathbf{M}_s/I_1 - \kappa\,R\mathbf{e}_3$. The right side is a smooth function of $R$, so $S = R$ by the uniqueness of solutions.

The axis is $R(t)\mathbf{e}_3 = R(\mathbf{m}, \alpha t)R(0)\mathbf{e}_3$. It moves on the cone about $\mathbf{m}$ with the angle $\vartheta$, where $\cos\vartheta = \mathbf{m} \cdot R\mathbf{e}_3 = M_3/\lvert\mathbf{M}\rvert$. The axis stands still exactly when it is parallel to $\mathbf{M}_s$, that is, when $\Omega_1 = \Omega_2 = 0$. If $I_1 = I_2 = I_3$, then $\kappa = 0$, and the axis of the coordinates still moves on a cone about the fixed axis of rotation.
:::

::: solution exr:rigb-flip-time
The function `FlipTimes` makes steps of the size $10^{-3}$ and looks for the sign changes of $\Omega_3$, where $\Omega_2'= \Omega_3\Omega_1 = 0$. It finds $28.7314$, $57.4628$ and $86.1943$. The formula @eq:rigb-flip-example gives $T_f = 28.731424$, and the arithmetic-geometric mean computes $K$. So the times are $T_f, 2T_f, 3T_f$ to $10^{-4}$.

With the start $(2 \cdot 10^{-3}, 2, 0)$ all times are halved: the first is $14.3657$. If $\boldsymbol{\Omega}(t)$ solves Euler's equations, then so does $\lambda\boldsymbol{\Omega}(\lambda t)$, since the right side is homogeneous of degree $2$. So the number of turns before the flip does not depend on how fast you throw the book.
:::

::: solution exr:rigb-lean
The first two facts are the definitions of the two groups, in the form of the two named theorems. For the third, the transpose of $R^{\mathsf T}A$ is $A^{\mathsf T}R$, and the sum of the two is zero.

```lean
example (R : Matrix (Fin 3) (Fin 3) ℝ) (h : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) :
    R.transpose * R = 1 := by
  exact (Matrix.mem_orthogonalGroup_iff' _ _).mp h

example (R : Matrix (Fin 3) (Fin 3) ℝ)
    (h : R ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ) : R.det = 1 :=
  (Matrix.mem_specialOrthogonalGroup_iff.mp h).2

example (R A : Matrix (Fin 3) (Fin 3) ℝ)
    (h : A.transpose * R + R.transpose * A = 0) :
    (R.transpose * A).transpose = -(R.transpose * A) := by
  rw [Matrix.transpose_mul, Matrix.transpose_transpose]
  exact eq_neg_of_add_eq_zero_left h
```
:::

::: solution exr:rigb-torque
Let $\mathbf{x}_i = R\mathbf{b}_i$ be the position. For each $\mathbf{w} \in \mathbb{R}^3$ the curve $e^{s\hat{\mathbf{w}}}R$ in $SO(3)$ moves the points with the velocities $\mathbf{w} \times \mathbf{x}_i$ at $s = 0$. So $(\mathbf{w} \times \mathbf{x}_i)_i$ is a virtual displacement. D'Alembert's principle @eq:lagm-dalembert says
$$ 0 = \sum_i(m_i\mathbf{x}_i'' - \mathbf{F}_i) \cdot (\mathbf{w} \times \mathbf{x}_i) = \mathbf{w} \cdot \sum_i\mathbf{x}_i \times (m_i\mathbf{x}_i'' - \mathbf{F}_i) . $$
This holds for all $\mathbf{w}$, so $\sum_im_i\mathbf{x}_i \times \mathbf{x}_i'' = \sum_i\mathbf{x}_i \times \mathbf{F}_i$. The left side is $\mathbf{M}_s'$, since $\mathbf{x}_i' \times \mathbf{x}_i' = \mathbf{0}$. This is the first formula.

With $\mathbf{M}_s = R\mathbf{M}$ we get $R(\mathbf{M}' + \boldsymbol{\Omega} \times \mathbf{M}) = \mathbf{M}_s'$. Multiply by $R^{\mathsf T}$: $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} + \mathbf{N}$. For a free body $\mathbf{F}_i = \mathbf{0}$. Then $\mathbf{M}_s$ is constant and $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$.
:::

::: solution exr:rigb-lagrange-so3
1. In the chart, $\partial_sL = \frac{\partial L}{\partial q}V + \frac{\partial L}{\partial v}V'$, since $\partial_s\partial_tq = \partial_t\partial_sq = V'$. The product rule gives $\frac{d}{dt}\bigl(\frac{\partial L}{\partial v}V\bigr) = \bigl(\frac{d}{dt}\frac{\partial L}{\partial v}\bigr)V + \frac{\partial L}{\partial v}V'$. The difference is $\bigl(\frac{d}{dt}\frac{\partial L}{\partial v} - \frac{\partial L}{\partial q}\bigr)V$. Each smooth $V(t)$ occurs, for the family $q + sV$. So the difference is $0$ for all $V$ exactly when Lagrange's equations hold.
2. From $\partial_tR = R\hat{\boldsymbol{\Omega}}$ and $\partial_sR = R\hat{\boldsymbol{\eta}}$ we get $\partial_s\partial_tR = R(\hat{\boldsymbol{\eta}}\hat{\boldsymbol{\Omega}} + \partial_s\hat{\boldsymbol{\Omega}})$ and $\partial_t\partial_sR = R(\hat{\boldsymbol{\Omega}}\hat{\boldsymbol{\eta}} + \partial_t\hat{\boldsymbol{\eta}})$. They are equal, so $\partial_s\hat{\boldsymbol{\Omega}} = \partial_t\hat{\boldsymbol{\eta}} + [\hat{\boldsymbol{\Omega}}, \hat{\boldsymbol{\eta}}]$. By @prop:lgp-so3-cross the bracket is the matrix of $\boldsymbol{\Omega} \times \boldsymbol{\eta}$.
3. The number $\frac{\partial L}{\partial v}V$ is the derivative of $L$ in the velocity direction $V = R\hat{\boldsymbol{\eta}}$, and as in the proof of @thm:rigb-euler-equations it is $\mathbf{M} \cdot \boldsymbol{\eta}$. By part 2, $\partial_sL = \mathbf{M} \cdot \partial_s\boldsymbol{\Omega} = \mathbf{M} \cdot \boldsymbol{\eta}' + \mathbf{M} \cdot (\boldsymbol{\Omega} \times \boldsymbol{\eta})$, and the last term is $(\mathbf{M} \times \boldsymbol{\Omega}) \cdot \boldsymbol{\eta}$. So the condition of part 1 is
$$ \mathbf{M}' \cdot \boldsymbol{\eta} + \mathbf{M} \cdot \boldsymbol{\eta}' = \mathbf{M} \cdot \boldsymbol{\eta}' + (\mathbf{M} \times \boldsymbol{\Omega}) \cdot \boldsymbol{\eta} . $$
It holds for every $\boldsymbol{\eta}(t)$ exactly when $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$. A curve that leaves the chart is cut into short pieces. Each piece lies in one chart, and the condition is about one time $t$.
:::

::: solution exr:rigb-stability
1. The number $F = 2I_3E - \lvert\mathbf{M}\rvert^2 = I_1(I_3 - I_1)\Omega_1^2 + I_2(I_3 - I_2)\Omega_2^2$ is constant. Both coefficients are positive. Let $k_-$ be the smaller and $k_+$ the larger one. Then
$$ k_-(\Omega_1^2 + \Omega_2^2) \le F = F(0) \le k_+(\Omega_1(0)^2 + \Omega_2(0)^2) , $$
so $C = k_+/k_-$. The energy is constant, so $\Omega_3^2$ stays near $\Omega_3(0)^2$ if $\Omega_1$ and $\Omega_2$ stay small, and $\Omega_3$ cannot change its sign when $\Omega_3(0)$ is near $c \ne 0$. So $(0, 0, c)$ is stable, also for $I_1 = I_2$.
2. Let $\vartheta$ be the angle. In the body, $\mathbf{M}_s$ has the components $\mathbf{M}$ and the axis is $\mathbf{e}_3$. So $\sin^2\vartheta = (I_1^2\Omega_1^2 + I_2^2\Omega_2^2)/\lvert\mathbf{M}\rvert^2$. The denominator is constant. By part 1 the numerator is at most $CI_2^2/I_1^2$ times its value at $t = 0$. So $\sin\vartheta$ stays small. The sign of $\cos\vartheta = I_3\Omega_3/\lvert\mathbf{M}\rvert$ does not change when $\sin\vartheta < 1$, so $\vartheta$ itself stays small.
3. The rotations about the first axis are stable, by the function $\lvert\mathbf{M}\rvert^2 - 2I_1E$, whose coefficients are $I_2(I_2 - I_1)$ and $I_3(I_3 - I_1)$, both positive. The other stationary rotations have the axis in the plane of the second and the third axis. Let $\mathbf{p} = (0, c, 0)$ with $c \ne 0$; each axis in the plane can be taken as the second one. The solution from $(\varepsilon, c, 0)$ has constant $\Omega_1 = \varepsilon$, and $(\Omega_2, \Omega_3)$ turns with the constant rate $\frac{I_1 - I_2}{I_2}\varepsilon \ne 0$. It reaches $(\varepsilon, -c, 0)$. So these rotations are unstable. The equilibrium $\mathbf{0}$ is stable, since $E$ is constant.
:::

::: solution exr:rigb-sleeping-top
Put $\theta(0) = \theta_a$, $\theta'(0) = 0$, $M_3 = M_z = p$. By @eq:rigb-top-rates $\varphi'(0) = p(1 - \cos\theta_a)/(I_1\sin^2\theta_a) = p/(I_1(1 + \cos\theta_a))$ is bounded, so $\Omega_1^2 + \Omega_2^2 = \varphi'^2\sin^2\theta_a \to 0$ as $\theta_a \to 0$. Also $\Omega_3$ is the given rate. So these starts come as near to the upright rotation as we like.

By @eq:rigb-sleeping-potential, with $w = \tan^2(\theta/2)$,
$$ \frac{dU_{\mathrm{eff}}}{dw} = \frac{p^2}{2I_1} - \frac{2mgl}{(1 + w)^2} . $$
It is negative at $w = 0$, since $p^2 < 4I_1mgl$, and it grows with $w$. If $p \ne 0$, it vanishes at one $w_* > 0$, with $(1 + w_*)^2 = 4I_1mgl/p^2$. If $p = 0$, it is always negative, and we take $w_* = 1$. Let $\theta_* \in (0, \pi)$ be the angle of $w_*$. It does not depend on $\theta_a$. Then $U_{\mathrm{eff}}' < 0$ on $(0, \theta_*)$.

Let $\theta_a < \frac12\theta_*$. As long as $\theta_a \le \theta \le \frac12\theta_*$, $I_1\theta'' = -U_{\mathrm{eff}}'(\theta) \ge \eta$, where $\eta > 0$ is the minimum of $-U_{\mathrm{eff}}'$ on $[\theta_a, \frac12\theta_*]$. Hence $\theta'$ is positive for $t > 0$, and $\theta \ge \theta_a + \frac{\eta}{2I_1}t^2$. So $\theta$ reaches $\frac12\theta_*$ in a finite time. There $\lvert\boldsymbol{\gamma} - \mathbf{e}_3\rvert = 2\sin(\theta_*/4)$, a size that does not depend on $\theta_a$. So the upright rotation is unstable.
:::

::: solution exr:rigb-poinsot-cones
1. The tangent plane at $\mathbf{w}$ is $\{\mathbf{v} : \mathbb{I}\mathbf{w} \cdot \mathbf{v} = 1\}$, since $\mathbb{I}\mathbf{w}$ is normal to $\mathcal{E}$ and $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1$. Its distance from $\mathbf{0}$ is $1/\lvert\mathbb{I}\mathbf{w}\rvert$. On the polhode this distance is $\delta$. So $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1 = \delta^2\lvert\mathbb{I}\mathbf{w}\rvert^2$, which is $\sum_iI_iw_i^2 = \delta^2\sum_iI_i^2w_i^2$. This is the cone.
2. The body carries the cone of the lines from $\mathbf{0}$ to the points of the polhode. In space the lines from $\mathbf{0}$ to the points of the herpolhode form a second cone, which is fixed. At each time both contain the line of $\boldsymbol{\Omega}_s$. The points of the body on this line have the velocity $\mathbf{0}$, so there is no slipping. The two cones are tangent there when $\boldsymbol{\Omega}' \ne \mathbf{0}$. To see this, let $\mathbf{x} = R\mathbf{w}$ be the contact point. Then $\mathbf{x}' = R(\mathbf{w}' + \boldsymbol{\Omega} \times \mathbf{w}) = R\mathbf{w}'$, since $\boldsymbol{\Omega}$ is parallel to $\mathbf{w}$. So both curves have the same tangent vector at the contact point, and the same speed: equal lengths of the two curves pass through the contact point in equal times.
3. Here $2E = 6$, $\lvert\mathbf{M}\rvert^2 = 14$ and $\delta^2 = 6/14 = \frac37$. The foot of the perpendicular from $\mathbf{0}$ to $\Pi$ has the distance $\sqrt{\lvert\mathbf{w}\rvert^2 - \delta^2}$ from the contact point. With $x = \Omega_2^2$, @eq:rigb-eliminate gives $\Omega_1^2 = 2 - x$ and $\Omega_3^2 = \frac43 - \frac x3$. So $\lvert\boldsymbol{\Omega}\rvert^2 = \frac{10}{3} - \frac x3$, and $x$ takes the values from $0$ to $A^2 = 2$. So $\lvert\mathbf{w}\rvert^2 = \lvert\boldsymbol{\Omega}\rvert^2/6$ lies between $\frac49$ and $\frac59$. The ring has the radii $\sqrt{\frac49 - \frac37} = \sqrt{\frac1{63}} = 0.126$ and $\sqrt{\frac59 - \frac37} = \sqrt{\frac8{63}} = 0.356$. The herpolhode touches both circles again and again.
:::

::: solution exr:rigb-kovalevskaya
1. Divide @eq:rigb-heavy by $I_3$ and use $\boldsymbol{\gamma} \times \mathbf{e}_1 = (0, \gamma_3, -\gamma_2)$. Then $2\Omega_1' = \Omega_2\Omega_3$, $2\Omega_2' = -\Omega_3\Omega_1 + \mu\gamma_3$ and $\Omega_3' = -\mu\gamma_2$. The equation $\boldsymbol{\gamma}' = \boldsymbol{\gamma} \times \boldsymbol{\Omega}$ gives $\gamma_1' = \gamma_2\Omega_3 - \gamma_3\Omega_2$ and $\gamma_2' = \gamma_3\Omega_1 - \gamma_1\Omega_3$. In complex form
$$ 2z' = -i\Omega_3z + i\mu\gamma_3 , \qquad \zeta' = -i\Omega_3\zeta + i\gamma_3z . $$
2. $(z^2)' = 2zz' = -i\Omega_3z^2 + i\mu\gamma_3z$. Subtract $\mu\zeta' = -i\Omega_3\mu\zeta + i\mu\gamma_3z$. The terms with $\gamma_3$ cancel, and
$$ (z^2 - \mu\zeta)' = -i\Omega_3\,(z^2 - \mu\zeta) . $$
So $(\lvert z^2 - \mu\zeta\rvert^2)' = 2\operatorname{Re}\bigl(-i\Omega_3\lvert z^2 - \mu\zeta\rvert^2\bigr) = 0$, since $\Omega_3$ is real. The real and imaginary parts of $z^2 - \mu\zeta$ are the two numbers in the brackets.
3. The function `Heavy` is the field, and `Kovalevskaya` is the integral. For $I = (2, 2, 1)$, $\mu = 1$, the start $\boldsymbol{\Omega} = (0.5, 0.3, 1.2)$, $\boldsymbol{\gamma} = (0.6, 0, 0.8)$ and the step $10^{-3}$, the value is $0.2836$, and it changes by less than $10^{-9}$ over the time $100$. With $I_3 = 1.1$, the same $mgl = 1$ and the same function, it changes by more than $0.1$, so the condition $I_1 = 2I_3$ matters. Together with $E$, $M_z$ and $\lvert\boldsymbol{\gamma}\rvert^2 = 1$ it is the fourth integral.
:::
