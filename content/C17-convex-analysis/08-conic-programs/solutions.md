---
title: Solutions
---

## Check yourself

::: answer chk:cprg-opening
(a) $a_3 - x^* = \frac{1}{193} \big( -162 + 16 \sqrt3 , \, 195 + 138 \sqrt3 \big) = \frac{81 - 8 \sqrt3}{193} \big( -2 , \, 3 + 2 \sqrt3 \big)$. Multiply out to check: $(81 - 8 \sqrt3)(3 + 2 \sqrt3) = 195 + 138 \sqrt3$. Since $81 - 8 \sqrt3 > 0$ and $(-2, 3 + 2 \sqrt3) = s v_3$, this is a positive multiple of $v_3$. (b) The right side is $\sum_i \langle v_i, a_i \rangle - \langle w, x \rangle$. Along $x = \tau w$ it equals $\sum_i \langle v_i, a_i \rangle - \tau \lVert w \rVert^2 \to -\infty$ as $\tau \to \infty$. (c) $v_1 = (a_1 - a_2)/\lVert a_1 - a_2 \rVert$ and $v_2 = -v_1$. Then $\langle v_1, a_1 \rangle + \langle v_2, a_2 \rangle = \langle v_1, a_1 - a_2 \rangle = \lVert a_1 - a_2 \rVert$, the value at $x = a_1$.
:::

::: answer chk:cprg-cones
(a) $2 e^{-1/2} \approx 1.213 > 1$, so $(-1, 2, 1) \notin K_{\exp}$. In @eq:cprg-exp-dual, $u = -1 < 0$ and $-u e^{v/u} = e^{-2} \le e$, so $(-1, 2, 1) \in K_{\exp}^*$. (b) $q = (4, 1, -4)$. By @eq:cprg-pow-dual with $\alpha = \frac12$, $\lvert w \rvert \le 2 \sqrt{u v} = 4$ holds, so $q \in K_{1/2}^*$, and $\langle p, q \rangle = 4 + 4 - 8 = 0$. (c) For $H = \{ x : \langle a, x \rangle \ge 0 \}$ with $a \ne 0$, $H^*$ is the ray $\{ \tau a : \tau \ge 0 \}$. A $y \in H^*$ must be $\ge 0$ on the line $a^\perp \subseteq H$, so $y = \tau a$, and $\tau \ge 0$ from $x = a$. A ray in $\mathbb{R}^2$ has no interior point.
:::

::: answer chk:cprg-representable
(a) The set is $\{ (x, t) : t \le s \text{ and } (2 s, x - 1, x + 1) \in \mathbb{L}^3 \text{ for some } s \}$. The cone condition means $s^2 \le x$, so $x \ge 0$ and $s \le \sqrt x$; conversely take $s = \sqrt x$. (b) $S = [-1, 1]$, with $K = \mathbb{L}^2$, $A = (1, 0)^{\mathsf T}$, no $B$ and $c = (0, 1)$; the point $\bar x = 0$ gives $c \in \operatorname{int} K$. A $\lambda \in K^* = \mathbb{L}^2$ has $\lvert \lambda_1 \rvert \le \lambda_2$, and @eq:cprg-polar asks $\lambda_1 = -y$ and $\lambda_2 \le 1$. So $S^\circ = [-1, 1] = S$. (c) $s = \lambda_1(X)$ and $Z = 0$: then $Z - X + s I = \lambda_1(X) I - X \succeq 0$, and $k s + \operatorname{tr} Z = \lambda_1(X) = s_1(X)$.
:::

::: answer chk:cprg-polyhedral
(a) $\xi_0 = \eta_0 = 1$. With $\varphi_1 = \pi/4$ we get $\xi_1 = \sqrt2$ and $\eta_1 = \lvert -\frac{1}{\sqrt2} + \frac{1}{\sqrt2} \rvert = 0 \le \tan \varphi_1 \, \xi_1$. So $p_1 = (\sqrt2, 0)$, and the least $t$ is $\sqrt2$. Indeed $(1, 1)$ lies on the side of $\sqrt2 \, \Pi_4$ with the angle $\pi/4$, since $\cos \frac{\pi}{4} + \sin \frac{\pi}{4} = \sqrt2$. (b) $N = 2^6 = 64$ sides, $2 k + 6 = 16$ inequalities and $k + 2 = 7$ variables. (c) $L = \lceil \log_2 5 \rceil = 3$ levels, with $c = (2, 1, 1)$ pairs, so $4 = n - 1$ polygons.
:::

::: answer chk:cprg-spectrahedra
(a) Yes. With $u = (\frac14, \frac14)$ the first two matrices have determinant $\frac14 - \frac14 = 0$ and trace $> 0$. The third has determinant $1 - \frac1{16} - \frac1{16} > 0$ and positive diagonal. (b) $\{ (0, 1) \}$, since $x_2 \le 1$ on the disc with equality only there. (c) $A(x) = \operatorname{diag}(1 - x_1, 1 + x_1, 1 - x_2, 1 + x_2)$.
:::

::: answer chk:cprg-s-lemma
(a) $f - g = 2 x_2^2 - 2 x_1 + 2$, which is $-2 < 0$ at $(2, 0)$. (b) By @prop:cprg-robust-lp with $\bar a = (1, 0)$ and $P = I$: $x_1 + \lVert x \rVert \le 2$, that is $(x, 2 - x_1) \in \mathbb{L}^3$. (c) $W = \{ (\lVert x \rVert^2, 0) \}$, the ray $\{ (\tau, 0) : \tau \ge 0 \}$.
:::

::: answer chk:cprg-rank
(a) There are $m = 3$ equations, so $r (r + 1)/2 \le 3$ gives $r \le 2$. The matrix $E_{11}$ lies in the set and has rank 1. (b) The diagonal is $\frac12 + \frac12 = 1$, and $X$ is a sum of two semidefinite matrices. So $X$ is in the elliptope, with $a = b = c = \frac12$. Its eigenvalues are $2$ on $\mathbf 1$ and $\frac12$ twice on $\mathbf 1^\perp$, so it has rank 3. (c) A triangle is an odd cycle, so at most 2 edges are cut, and $x = (1, 1, -1)$ cuts 2. Here $L = 3 I - \mathbf 1 \mathbf 1^{\mathsf T}$ has the eigenvalues $0, 3, 3$, so $\lambda_1(L) = 3$, $y = \frac34 \mathbf 1$ and $d = \frac94$.
:::

::: answer chk:cprg-symmetric
(a) $u = (0, 5)$ and $s = 3$, so the eigenvalues are $3 \pm 5$, that is $8$ and $-2$. The idempotents are $c_\pm = (0, \pm \frac12, \frac12)$, and $8 c_+ - 2 c_- = (0, 5, 3)$. Since $-2 < 0$, $x \notin \mathbb{L}^3$, as $5 > 3$ shows directly. (b) $X = 1 \cdot c_1 + 3 \cdot c_2$ with $c_1 = \frac12 \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ and $c_2 = \frac12 \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$. Both are idempotent, $c_1 c_2 = 0$ and $c_1 + c_2 = I$. (c) The cone is $M \mathbb{R}^3_+$, where $M$ has the columns $a_1, a_2, a_3$ and is invertible. If $g \in \operatorname{Aut}(\mathbb{R}^3_+)$, then $M g M^{-1}$ lies in the automorphism group of $M \mathbb{R}^3_+$. Diagonal maps make $\mathbb{R}^3_+$ homogeneous, so the cone over the triangle is homogeneous too. The square has four corners, one too many for this.
:::

## Exercises

::: solution exr:cprg-abs-square
In $\mathbb{L}^2$ the first entry lies in $\mathbb{R}^1$, so $(x, t) \in \mathbb{L}^2$ means $\lvert x \rvert \le t$. Also $t - x \ge 0$ and $t + x \ge 0$ mean $-t \le x \le t$. For the last claim, $\lVert (2 x, t - 1) \rVert^2 = 4 x^2 + (t - 1)^2$, and this is at most $(t + 1)^2$ exactly when $x^2 \le t$. If $(2 x, t - 1, t + 1) \in \mathbb{L}^3$, then squaring gives $x^2 \le t$. Conversely, $x^2 \le t$ gives $t + 1 > 0$, so the inequality of the squares gives the cone condition.
:::

::: solution exr:cprg-dual-product
If $y_1 \in K_1^*$ and $y_2 \in K_2^*$, then $\langle x_1, y_1 \rangle + \langle x_2, y_2 \rangle \ge 0$ for all $(x_1, x_2) \in K_1 \times K_2$. Conversely, let $(y_1, y_2) \in (K_1 \times K_2)^*$. A nonempty closed cone contains $0$, the limit of $\tau x$ as $\tau \to 0$. So $(x_1, 0) \in K_1 \times K_2$ for $x_1 \in K_1$, which gives $\langle x_1, y_1 \rangle \ge 0$ and $y_1 \in K_1^*$. In the same way $y_2 \in K_2^*$.
:::

::: solution exr:cprg-pencil
$A(x) = I + x T$, where $T$ has the eigenvectors $(1, 0, -1)$, $(1, \sqrt2, 1)$ and $(1, -\sqrt2, 1)$, with the eigenvalues $0$, $\sqrt2$ and $-\sqrt2$. So $A(x)$ has the eigenvalues $1$ and $1 \pm \sqrt2 \, x$. At $x = 0$ it is $I \succeq 0$. At $x = \frac12$ the eigenvalues are $1$ and $1 \pm 0.707$, all positive. At $x = 1$ the vector $v = (1, -\sqrt2, 1)$ gives $v^{\mathsf T} A(1) v = 4 (1 - \sqrt2) < 0$. In general $A(x) \succeq 0$ exactly when $\lvert x \rvert \le 1/\sqrt2$.
:::

::: solution exr:cprg-four-towns
The dual is to maximize $\sum_{i=1}^4 \langle v_i, a_i \rangle$ subject to $\lVert v_i \rVert \le 1$ and $v_1 + v_2 + v_3 + v_4 = 0$. The lower bound of @sec:cprg-opening holds for four towns with the same proof. Take $x^* = (2, \frac32)$, the crossing of the diagonals, at the distance $\frac52$ from each town. Its sum of distances is $10$. Put $v_i = (a_i - x^*)/\frac52$: $v_1 = (-0.8, -0.6)$, $v_2 = (0.8, -0.6)$, $v_3 = (-0.8, 0.6)$ and $v_4 = (0.8, 0.6)$. They are unit vectors with sum $0$. The dual value is $0 + 3.2 + 1.8 + 5 = 10$. So the least sum is $10$, at $x^*$.
:::

::: solution exr:cprg-rank-one
$X = \begin{pmatrix} 1 & \frac12 \\ \frac12 & 1 \end{pmatrix}$ lies in $F$ and has the eigenvalues $\frac32$ and $\frac12$, so rank 2. A matrix of rank 1 in $\mathbb{S}^2_+$ is $v v^{\mathsf T}$ with $v = (a, b) \ne 0$. The conditions are $a^2 + b^2 = 2$ and $2 a b = 1$. So $(a + b)^2 = 3$ and $(a - b)^2 = 1$. Up to the sign of $v$, $v = (\frac{\sqrt3 + 1}{2}, \frac{\sqrt3 - 1}{2})$ or $v = (\frac{\sqrt3 - 1}{2}, \frac{\sqrt3 + 1}{2})$. The two matrices are $\begin{pmatrix} 1 + \frac{\sqrt3}{2} & \frac12 \\ \frac12 & 1 - \frac{\sqrt3}{2} \end{pmatrix}$ and the one with the diagonal swapped. They confirm part 1 of @thm:cprg-barvinok-pataki with $m = 2$, which promises $r \le 1$.
:::

::: solution exr:cprg-hyperbolic
$\lVert (2 z, x - y) \rVert^2 = 4 \lVert z \rVert^2 + (x - y)^2$, and $(x + y)^2 - (x - y)^2 = 4 x y$. So the cone condition says $x + y \ge 0$ and $\lVert z \rVert^2 \le x y$. If $x, y \ge 0$ and $x y \ge \lVert z \rVert^2$, both hold. Conversely, $x y \ge 0$ and $x + y \ge 0$ force $x, y \ge 0$: if $x < 0$, then $y \le 0$ and $x + y < 0$.
:::

::: solution exr:cprg-three-halves
By @exr:cprg-hyperbolic, $(2 x, t - s, t + s) \in \mathbb{L}^3$ means $t \ge 0$, $s \ge 0$ and $x^2 \le t s$. Also $(2 s, x - 1, x + 1) \in \mathbb{L}^3$ means $x \ge 0$ and $s^2 \le x$. If $x \ge 0$ and $x^{3/2} \le t$, take $s = \sqrt x$: then $s^2 = x$ and $t s \ge x^{3/2} \sqrt x = x^2$. Conversely, from $0 \le s \le \sqrt x$ we get $x^2 \le t s \le t \sqrt x$. For $x > 0$ divide by $\sqrt x$ to get $x^{3/2} \le t$; for $x = 0$ use $t \ge 0$.
:::

::: solution exr:cprg-two-largest
For a fixed $s$, a feasible $Z$ has $Z_{ii} \ge 0$ and $Z_{ii} \ge X_{ii} - s$. So $\operatorname{tr} Z \ge \sum_i (X_{ii} - s)_+$, with equality for $Z = \operatorname{diag}((X_{ii} - s)_+)$. Minimize $g(s) = 2 s + (3 - s)_+ + (1 - s)_+ + (-s)_+ + (-2 - s)_+$. Its slope is $2$ minus the number of $X_{ii} > s$: negative for $s < 0$, zero on $(0, 1)$, positive for $s > 1$. So the optimal $s$ are those in $[0, 1]$, with $Z = \operatorname{diag}(3 - s, 1 - s, 0, 0)$ and the value $4 = s_2(X)$.

Take $U = \operatorname{diag}(1, 1, 0, 0)$, so $\langle U, X \rangle = 4$. For feasible $(s, Z)$, the trace of a product of two semidefinite matrices is $\ge 0$ (write it as $\operatorname{tr}(A^{1/2} B A^{1/2})$ by @thm:spec-square-root). So
$$ 2 s + \operatorname{tr} Z \ge s \operatorname{tr} U + \operatorname{tr}(U Z) \ge s \operatorname{tr} U + \operatorname{tr}(U (X - s I)) = \langle U, X \rangle = 4 , $$
using $\operatorname{tr}((I - U) Z) \ge 0$ and $\operatorname{tr}(U (Z - X + s I)) \ge 0$. No pair does better than $4$.
:::

::: solution exr:cprg-entropy
For $x > 0$, $(-t, x, y) \in K_{\exp}$ means $x e^{-t/x} \le y$, that is $-t/x \le \log (y/x)$, that is $t \ge x \log (x/y)$. For $x = 0$, the closure points of @sec:cprg-cones give $(-t, 0, y) \in K_{\exp}$ exactly when $-t \le 0$, and $0 \log 0 = 0$. The program is to minimize $t_1 + \dots + t_n$ over $(p, t)$ with $(-t_i, p_i, q_i) \in K_{\exp}$ and $\sum_i p_i = 1$; membership already gives $p_i \ge 0$. The point $p = q$ gives the value $0$. For the bound, $\log s \le s - 1$ gives
$$ \sum_{p_i > 0} p_i \log \frac{q_i}{p_i} \le \sum_{p_i > 0} (q_i - p_i) \le 1 - 1 = 0 . $$
So $\sum_i p_i \log(p_i/q_i) \ge 0$, and the value is $0$.
:::

::: solution exr:cprg-enclosing-ball
Minimize $r$ over $(x, r)$ subject to $(a_i - x, r) \in \mathbb{L}^{n+1}$ for $i = 1, \dots, m$. For feasible $(x, r)$ and $(y_i, s_i)$ as given, $\sum_i y_i = 0$ and Cauchy-Schwarz give
$$ \sum_i \langle a_i, y_i \rangle = \sum_i \langle a_i - x, y_i \rangle \le \sum_i \lVert a_i - x \rVert \lVert y_i \rVert \le \sum_i r s_i = r . $$
For the towns $(0, 0)$, $(4, 0)$, $(0, 3)$, the angle at $(0, 0)$ is right, so all three lie on the circle with the diameter from $(4, 0)$ to $(0, 3)$. Take $x = (2, \frac32)$ and $r = \frac52$. On the dual side take $s_1 = 0$, $y_1 = 0$, $s_2 = s_3 = \frac12$, $y_2 = (0.4, -0.3)$ and $y_3 = (-0.4, 0.3)$. Then $\lVert y_i \rVert = s_i$ and $\sum_i y_i = 0$, and the dual value is $1.6 + 0.9 = 2.5 = r$. So both are optimal, and no smaller disc contains the towns.
:::

::: solution exr:cprg-robust-ls
Let $f(u) = \tau - \lVert r - P u \rVert^2$ and $g(u) = 1 - \lVert u \rVert^2$, so $g(0) > 0$. By @thm:cprg-s-lemma, $g \ge 0 \Rightarrow f \ge 0$ holds exactly when $f - \lambda g \ge 0$ on $\mathbb{R}^k$ for some $\lambda \ge 0$. Here $f - \lambda g = u^{\mathsf T} (\lambda I - P^{\mathsf T} P) u + 2 (P^{\mathsf T} r)^{\mathsf T} u + \tau - \lambda - \lVert r \rVert^2$. By @eq:cprg-homogenize this is $\ge 0$ exactly when
$$ \begin{pmatrix} \lambda I - P^{\mathsf T} P & P^{\mathsf T} r \\ r^{\mathsf T} P & \tau - \lambda - \lVert r \rVert^2 \end{pmatrix} = D - G^{\mathsf T} G \succeq 0 , $$
with $D = \operatorname{diag}(\lambda I_k, \tau - \lambda)$ and $G = (P, \, -r)$. By @eq:cprg-schur with the block $I_m$ in the place of $C$, this holds exactly when $\begin{pmatrix} D & G^{\mathsf T} \\ G & I_m \end{pmatrix} \succeq 0$. Moving the last block row and column to the front is a congruence by a permutation, and it gives the matrix of the exercise. Its entries are affine in $(x, \lambda, \tau)$, because $r = A x - b$.

For $m = n = k = 1$ the worst case is $\max_{\lvert u \rvert \le 1} (x - \rho u)^2 = (\lvert x \rvert + \rho)^2$. By the Schur step on the entry $1$, the condition reads $\begin{pmatrix} \lambda - \rho^2 & \rho x \\ \rho x & \tau - \lambda - x^2 \end{pmatrix} \succeq 0$. For $x \ne 0$ it needs $\mu = \lambda - \rho^2 > 0$ and $\tau \ge \rho^2 + x^2 + \mu + \rho^2 x^2/\mu$. The least such $\tau$ is at $\mu = \rho \lvert x \rvert$, namely $\rho^2 + x^2 + 2 \rho \lvert x \rvert = (\lvert x \rvert + \rho)^2$. For $x = 0$ take $\lambda = \rho^2$ and $\tau = \rho^2$.
:::

::: solution exr:cprg-polygon-error
The function `FoldError` of the program gives $\delta(k)$, and `MeasuredError` finds the largest radius in many directions by bisection. Both agree to the accuracy of the bisection.

| $k$ | sides $N$ | variables | inequalities | $\delta(k)$ | $N^2 \delta(k)$ |
|---|---|---|---|---|---|
| 2 | 8 | 4 | 10 | $8.239 \cdot 10^{-2}$ | 5.273 |
| 3 | 16 | 5 | 12 | $1.959 \cdot 10^{-2}$ | 5.015 |
| 4 | 32 | 6 | 14 | $4.839 \cdot 10^{-3}$ | 4.955 |
| 5 | 64 | 7 | 16 | $1.206 \cdot 10^{-3}$ | 4.940 |
| 6 | 128 | 8 | 18 | $3.013 \cdot 10^{-4}$ | 4.936 |
| 7 | 256 | 9 | 20 | $7.530 \cdot 10^{-5}$ | 4.935 |
| 8 | 512 | 10 | 22 | $1.883 \cdot 10^{-5}$ | 4.935 |

Each fold costs one variable and two inequalities, and divides the error by about 4. Since $1/\cos \theta - 1 = \theta^2/2 + O(\theta^4)$ with $\theta = \pi/N$, $4^{k+1} \delta(k) = N^2 \delta(k) \to \pi^2/2 \approx 4.9348$. For $k = 8$, @eq:cprg-polygon-bound asks for at least $\pi/\sqrt{3 \delta(8)} \approx 418$ sides in the plane, while the folds use 22 inequalities.
:::

::: solution exr:cprg-not-exposed
Both discs lie in $\{ y \le 1 \}$, and they meet the line $y = 1$ only at $(-1, 1)$ and $(1, 1)$. So $S \subseteq \{ y \le 1 \}$, and $S \cap \{ y = 1 \}$ is the segment from $(-1, 1)$ to $(1, 1)$: a convex combination with $y = 1$ uses only points with $y = 1$.

Face: let $(1, 1)$ lie in the open segment between $p, q \in S$. Then $p_2, q_2 \le 1$ with mean $1$, so $p$ and $q$ lie on the segment above. Since $(1, 1)$ is its end, $p = q = (1, 1)$.

Not exposed: let $\langle a, z \rangle \le \beta$ on $S$ with equality at $(1, 1)$. The points $(1 - \tau, 1)$, $0 < \tau \le 2$, give $a_1 \ge 0$. The points $(1 + \sin \theta, \cos \theta)$ of the right disc give $a_1 \sin \theta + a_2 (\cos \theta - 1) \le 0$. Divide by $\sin \theta > 0$ and let $\theta \to 0$: $a_1 \le 0$. So $a_1 = 0$, and $S \cap \{ a_2 y = a_2 \}$ is the whole segment if $a_2 > 0$, and $S$ if $a_2 = 0$. Neither is $\{ (1, 1) \}$. The case $a_2 < 0$ is impossible, since $S$ has points with $y < 1$. By @prop:cprg-faces-exposed, $S$ is no spectrahedron.
:::

::: solution exr:cprg-nuclear
For $X = 0$ take $W_1 = W_2 = 0$. Otherwise let $X = U \Sigma V^{\mathsf T}$ by @thm:svd, keeping only the $q$ positive singular values: $U$ and $V$ have orthonormal columns and $\Sigma$ is positive diagonal. Call the block matrix $M$.

If $\lVert X \rVert_* \le 1$, take $W_1 = U \Sigma U^{\mathsf T}$ and $W_2 = V \Sigma V^{\mathsf T}$. Then $M = \binom{U}{V} \Sigma \binom{U}{V}^{\mathsf T} \succeq 0$ and $\operatorname{tr} W_1 + \operatorname{tr} W_2 = 2 \operatorname{tr} \Sigma \le 2$.

Conversely, let $M \succeq 0$ with $\operatorname{tr} W_1 + \operatorname{tr} W_2 \le 2$. With $N = \binom{U}{-V}$, $\operatorname{tr}(N^{\mathsf T} M N) \ge 0$ reads
$$ \operatorname{tr}(U^{\mathsf T} W_1 U) + \operatorname{tr}(V^{\mathsf T} W_2 V) - 2 \operatorname{tr}(U^{\mathsf T} X V) \ge 0 . $$
Here $\operatorname{tr}(U^{\mathsf T} X V) = \operatorname{tr} \Sigma = \lVert X \rVert_*$. The blocks $W_1$, $W_2$ are $\succeq 0$, and $I - U U^{\mathsf T} \succeq 0$, so $\operatorname{tr}(U^{\mathsf T} W_1 U) = \operatorname{tr} W_1 - \operatorname{tr}(W_1 (I - U U^{\mathsf T})) \le \operatorname{tr} W_1$, as in @exr:cprg-two-largest. In the same way for $W_2$. So $2 \lVert X \rVert_* \le \operatorname{tr} W_1 + \operatorname{tr} W_2 \le 2$.
:::

::: hint exr:cprg-tower
Each $G_k$ grows with $\lvert a \rvert$ and $\lvert b \rvert$, and @eq:cprg-fold-error holds for each pair. Sum the squares over a level.
:::

::: solution exr:cprg-tower
Put $m_0 = n$. Level $\ell$ has $c_\ell = \lfloor m_{\ell-1}/2 \rfloor$ pairs and leaves $m_\ell = \lceil m_{\ell-1}/2 \rceil = \lceil n/2^\ell \rceil$ entries, so after $L$ levels one entry $y_L$ is left. Let $P$ be the cone of all $(x, t, u)$ that satisfy the copies and $y_L = t$, where $u$ collects the new variables.

(a) By @lem:cprg-folds a copy for $(a, b, y)$ has a solution if and only if $G_{k_\ell}(a, b) \le y$. Each $G_k$ grows with $\lvert a \rvert$ and $\lvert b \rvert$, and the next level uses only absolute values. So a solution exists if and only if the equality choice $y = G_{k_\ell}(a, b)$ on every level ends with $V(x) \le y_L$.

(b) Let $y^{(\ell)}$ be the list of the entries after level $\ell$, with $y^{(0)} = x$ and $\lVert y^{(L)} \rVert = V(x)$. Apply @eq:cprg-fold-error to each pair, and sum the squares:
$$ \lVert y^{(\ell)} \rVert \le \lVert y^{(\ell-1)} \rVert \le (1 + \delta(k_\ell)) \lVert y^{(\ell)} \rVert . $$
Multiply over the levels.

(c) By @eq:cprg-fold-error, $\delta(k_\ell) \le \varepsilon/2^{\ell+1}$ holds when $2 (k_\ell + 1) \ge 2 \log_2 \pi + \ell + 1 + \beta$. So take
$$ k_\ell = \Big\lceil \log_2 \pi + \frac{\ell + 1}{2} + \frac{\beta}{2} \Big\rceil - 1 \ \ge 2 . $$
Then $\prod_\ell (1 + \delta(k_\ell)) \le \exp(\sum_\ell \varepsilon/2^{\ell+1}) \le e^{\varepsilon/2} \le 1 + \varepsilon$. The last step uses $e^s \le 1 + 2 (e^{1/2} - 1) s \le 1 + 2 s$ for $0 \le s \le \frac12$, by convexity. So $V(x) \le \lVert x \rVert \le (1 + \varepsilon) V(x)$. If $\lVert x \rVert \le t$, then $V(x) \le t$, and $(x, t) \in S$. If $(x, t) \in S$, then $V(x) \le t$, so $\lVert x \rVert \le (1 + \varepsilon) t$.

(d) Each copy removes one entry, so there are $n - 1$ copies, and $n - 2$ variables $y$ besides the last one. A copy with $k$ folds has $k + 2$ variables and $2 k + 6$ inequalities. From $\lceil s \rceil - 1 < s$ and $\log_2 \pi < 1.66$ we get $k_\ell + 2 < 4.16 + \ell/2 + \beta/2$. Next, $c_\ell \le m_{\ell-1}/2 < n/2^\ell + \frac12$, so
$$ \sum_{\ell=1}^L \ell c_\ell < n \sum_{\ell \ge 1} \frac{\ell}{2^\ell} + \frac{L (L + 1)}{4} \le 2 n + 2^{L-1} < 3 n , $$
because $L (L + 1) \le 2^{L+1}$ for $L \ge 1$ and $2^{L-1} < n$. Since $\sum_\ell c_\ell = n - 1$,
$$ p = \sum_\ell c_\ell (k_\ell + 2) + n - 2 < n \Big( 4.16 + \frac{\beta}{2} \Big) + \frac{3 n}{2} + n < n \Big( 7 + \frac{\beta}{2} \Big) , $$
and in the same way $\sum_\ell c_\ell (2 k_\ell + 6) < 2 n (5.16 + \beta/2) + 3 n < n (14 + \beta)$.

For $n = 1000$ and $\varepsilon = 10^{-6}$ this choice gives $k_\ell = 12, 13, 13, 14, 14, 15, 15, 16, 16, 17$, with $15646$ variables and $31294$ inequalities. The bounds are $16966$ and $33932$.
:::

::: hint exr:cprg-rank-sharp
For (a), look at the matrices $X(t)$ in the proof of @thm:cprg-barvinok-pataki for small $\lvert t \rvert$ of both signs.
:::

::: solution exr:cprg-rank-sharp
(a) Let $X \in F$ have rank $r$ with $r (r + 1)/2 > m$. The proof of @thm:cprg-barvinok-pataki gives $V$ of rank $r$ and $Z \ne 0$ with $X(t) = V (I - t Z) V^{\mathsf T} \in F$ for $\lvert t \rvert < 1/\lVert Z \rVert$. Since $V^{\mathsf T} V$ is invertible, $V Z V^{\mathsf T} \ne 0$. So $X = \frac12 (X(t) + X(-t))$ with $X(t) \ne X(-t)$, and $X$ is not extreme. (b) Take the $r (r + 1)/2$ equations $X_{ij} = \delta_{ij}$ for $1 \le i \le j \le r$. The matrix $\operatorname{diag}(I_r, 0)$ lies in $F$. Each $X \in F$ has the leading block $I_r$, so its rank is at least $r$. (c) For $n = r$ the equations fix all entries, and $F = \{ I_r \}$. So the bound $r (r + 1)/2 \le m$ of @thm:cprg-barvinok-pataki cannot be improved.
:::

::: hint exr:cprg-three-forms
Write $q(x) = (\langle Q_1, x x^{\mathsf T} \rangle, \langle Q_2, x x^{\mathsf T} \rangle, \langle Q_3, x x^{\mathsf T} \rangle)$, a linear image of the set of the matrices $x x^{\mathsf T}$.
:::

::: solution exr:cprg-three-forms
For $x = \rho (\cos \theta, \sin \theta)$ we get $q(x) = \rho^2 (\cos 2 \theta, \sin 2 \theta, 1)$. As $\rho \ge 0$ and $\theta$ vary, these are exactly the points with $w = (u^2 + v^2)^{1/2}$. The points $q(1, 0) = (1, 0, 1)$ and $q(0, 1) = (-1, 0, 1)$ lie in the image, but their midpoint $(0, 0, 1)$ does not.

In general, $q(x) = \mathcal L(x x^{\mathsf T})$ with the linear map $\mathcal L(Y) = (\langle Q_i, Y \rangle)_{i=1}^3$ from $\mathbb{S}^2$ to $\mathbb{R}^3$. If the $Q_i$ are linearly independent, $\mathcal L$ is injective, so bijective, since both spaces have dimension 3. The set $\{ x x^{\mathsf T} \}$ is not convex: $e_1 e_1^{\mathsf T}$ and $e_2 e_2^{\mathsf T}$ lie in it, and their midpoint $\frac12 I$ has rank 2. A linear bijection keeps this, so $q(\mathbb{R}^2)$ is not convex.
:::

::: hint exr:cprg-lorentz-transitive
$B_\varphi$ keeps $t^2 - u_1^2$, and $B_{-\varphi}$ is its inverse. Choose $\tanh \varphi = \lVert u \rVert / s$.
:::

::: solution exr:cprg-lorentz-transitive
Write $c = \cosh \varphi$ and $\sigma = \sinh \varphi$, so $c^2 - \sigma^2 = 1$. Then $(t c - u_1 \sigma)^2 - (u_1 c - t \sigma)^2 = (t^2 - u_1^2)(c^2 - \sigma^2) = t^2 - u_1^2$. So $B_\varphi$ keeps $t^2 - \lVert u \rVert^2$. For $(u, t) \in \mathbb{L}^{n+1}$ we have $t \ge \lvert u_1 \rvert$, so the new $t$ is $t c - u_1 \sigma \ge t (c - \lvert \sigma \rvert) = t e^{-\lvert \varphi \rvert} \ge 0$. With $t^2 - \lVert u \rVert^2 \ge 0$ this gives $B_\varphi (u, t) \in \mathbb{L}^{n+1}$. A direct product shows $B_{-\varphi} B_\varphi = I$, and $B_{-\varphi}$ also keeps the cone, so $B_\varphi \in \operatorname{Aut}(\mathbb{L}^{n+1})$.

Let $s > \lVert u \rVert$. An orthogonal $Q$ with $Q u = \lVert u \rVert e_1$ gives $(u, t) \mapsto (Q u, t)$ in $\operatorname{Aut}(\mathbb{L}^{n+1})$, and it sends $(u, s)$ to $(\lVert u \rVert e_1, s)$. Choose $\varphi$ with $\tanh \varphi = \lVert u \rVert / s < 1$. Then $c = s / \sqrt{s^2 - \lVert u \rVert^2}$, and $B_\varphi$ sends $(\lVert u \rVert e_1, s)$ to $(c (\lVert u \rVert - s \tanh \varphi) e_1, \, c (s - \lVert u \rVert \tanh \varphi)) = (0, \sqrt{s^2 - \lVert u \rVert^2})$. The scaling by $1/\sqrt{s^2 - \lVert u \rVert^2}$ gives $(0, 1)$. For two interior points, follow the map of the first by the inverse of the map of the second.
:::

::: hint exr:cprg-polyhedral-symmetric
Each automorphism permutes the extreme rays. The automorphisms that fix every extreme ray are diagonal in the extreme rays. Count the dimension that homogeneity needs.
:::

::: solution exr:cprg-polyhedral-symmetric
Generators. By @thm:lpsx-minkowski-weyl, $K = \operatorname{conv} \{ v_1, \dots, v_k \} + \operatorname{cone} \{ d_1, \dots, d_l \}$. Since $K$ is a convex cone, this is $\operatorname{cone} \{ v_i, d_j \}$. Take a generating set $g_1, \dots, g_p$ with $p$ least. Suppose that $g_1 = v + w$ with $v = \sum_j \gamma_j g_j$ and $w = \sum_j \epsilon_j g_j$ in $K$. If $\gamma_1 + \epsilon_1 < 1$, then $g_1 \in \operatorname{cone} \{ g_2, \dots, g_p \}$, against the least $p$. Otherwise $(\gamma_1 + \epsilon_1 - 1) g_1 + \sum_{j \ge 2} (\gamma_j + \epsilon_j) g_j = 0$. In a pointed cone a sum of elements is $0$ only if each one is $0$. So $v$ and $w$ lie on the ray $R_1$ of $g_1$. Hence the rays $R_j$ of the $g_j$ are extreme, and they are distinct by the least $p$. Each extreme ray $R$ is one of them: write a point of $R$ as $\sum_j \gamma_j g_j$; extremeness puts each term on $R$.

Automorphisms. Each $g \in \operatorname{Aut}(K)$ permutes the extreme rays, so $g g_i = s_i g_{\sigma(i)}$ with $s_i > 0$ and a permutation $\sigma$. Let $D$ be the linear space of the linear maps $d$ with $d g_i = \tau_i g_i$ for some reals $\tau_i$. If $g$ and $h$ in $\operatorname{Aut}(K)$ have the same $\sigma$, then $h^{-1} g \in D$. Fix $x \in \operatorname{int} K$ and one $h_\sigma$ for each $\sigma$ that occurs. Then $\operatorname{int} K \subseteq \bigcup_\sigma h_\sigma (D x)$, a finite union of linear subspaces. A proper subspace is closed and has no interior point, and a finite union of such sets has none either. So some $h_\sigma(D x)$ is $\mathbb{R}^n$, and $\dim D \ge n$.

Counting. Since $K$ has interior points, the $g_i$ span $\mathbb{R}^n$; let $g_1, \dots, g_n$ be a basis. A $d \in D$ is fixed by $\tau_1, \dots, \tau_n$, so $\dim D = n$, and every choice of $\tau_1, \dots, \tau_n$ occurs. For $j > n$ write $g_j = \sum_{i \le n} a_{ji} g_i$. Then $d g_j = \tau_j g_j$ gives $a_{ji} (\tau_i - \tau_j) = 0$ for all $i \le n$. Choose distinct $\tau_1, \dots, \tau_n$: then at most one $a_{ji}$ is nonzero, and $g_j = a_{ji} g_i$. For $a_{ji} > 0$ the rays agree, and $a_{ji} < 0$ is impossible in a pointed cone. So $p = n$, and $K = M \mathbb{R}^n_+$ with the columns $g_1, \dots, g_n$ of $M$.

A symmetric cone is homogeneous, so it has this form. Conversely $M \mathbb{R}^n_+$ is homogeneous, and self-dual for the inner product $\langle M^{-1} x, M^{-1} y \rangle$.
:::

::: solution exr:cprg-lean
For the direction from the dual cone to the cone, test with $(x, t) = (-y, \lVert y \rVert)$ and with $(x, t) = (0, 1)$. They give $\lVert y \rVert (s - \lVert y \rVert) \ge 0$ and $s \ge 0$, so $\lVert y \rVert \le s$. For the other direction, Cauchy-Schwarz gives $-\langle x, y \rangle \le \lVert x \rVert \lVert y \rVert \le t s$. The file below was checked with Lean 4.36.0 and the Mathlib of this library.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic

open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem lorentz_self_dual (y : E) (s : ℝ) :
    (∀ (x : E) (t : ℝ), ‖x‖ ≤ t → 0 ≤ ⟪x, y⟫_ℝ + t * s) ↔ ‖y‖ ≤ s := by
  constructor
  · intro h
    have h1 := h (-y) ‖y‖ (by rw [norm_neg])
    have h2 := h 0 1 (by simp)
    rw [inner_neg_left, real_inner_self_eq_norm_sq] at h1
    simp only [inner_zero_left, zero_add, one_mul] at h2
    nlinarith [norm_nonneg y]
  · intro hs x t hx
    have hc : -⟪x, y⟫_ℝ ≤ ‖x‖ * ‖y‖ := by
      have := abs_real_inner_le_norm x y
      linarith [neg_abs_le ⟪x, y⟫_ℝ]
    have ht : ‖x‖ * ‖y‖ ≤ t * s :=
      mul_le_mul hx hs (norm_nonneg y) ((norm_nonneg x).trans hx)
    linarith
```
:::
