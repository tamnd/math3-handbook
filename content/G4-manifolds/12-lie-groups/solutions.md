---
title: Solutions
---

## Check yourself

::: answer chk:lgp-lie-groups
1. The product of the matrices of $(x, y, z)$ and $(x', y', z')$ is the matrix of $(x + x', y + y', z + z' + xy')$, and the inverse of $(x, y, z)$ is $(-x, -y, xy - z)$. Both are polynomial, so the group is a Lie group on the manifold $\mathbb{R}^3$.
2. $(1 + i)(1 + j) = 1 + i + j + k$ and $(1 + j)(1 + i) = 1 + i + j - k$. Both have the norm $2 = \sqrt{2} \cdot \sqrt{2}$.
3. $L_{(a, b)}(x, y) = (ax, by)$ has the differential $\operatorname{diag}(a, b)$, so $E_1 = x \, \partial/\partial x$ and $E_2 = y \, \partial/\partial y$.
:::

::: answer chk:lgp-matrix-groups
1. $6$, $8$ and $9$.
2. With $a = b = c = d = \frac{1}{2}$ the matrix is $\frac{1}{2}\begin{pmatrix} 1 + i & -1 - i \\ 1 - i & 1 - i \end{pmatrix}$, with determinant $\frac{1}{4}\big( (1 + i)(1 - i) + (1 + i)(1 - i) \big) = 1$.
3. The two sets are open, disjoint and cover $\mathrm{GL}_n(\mathbb{R})$. The second is the image of the first under $A \mapsto \operatorname{diag}(-1, 1, \dots, 1) A$, a homeomorphism, so it is connected too. The identity component is $\det > 0$.
:::

::: answer chk:lgp-lie-algebra
1. $L_a(x) = ax$, so the left-invariant fields are $c \, x \, \partial/\partial x$. For $c = 1$ the integral curve through $1$ solves $x' = x$, so it is $e^t$.
2. $\mathbf{a} \times \mathbf{b} = (0, -1, 1)$, and the commutator of the two matrices is the matrix $\hat{\mathbf{w}}$ of $\mathbf{w} = (0, -1, 1)$.
3. $EF = \operatorname{diag}(1, 0)$ and $FE = \operatorname{diag}(0, 1)$, so $EF - FE = H$.
:::

::: answer chk:lgp-exponential
1. $\operatorname{diag}(e^t, e^{-t})$, and $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$, since the square of the second matrix is $0$.
2. $\gamma(t) = (1, t)$: by @eq:lgp-affine, $(1, s)(1, t) = (1, s + t)$, and $\gamma'(0) = \partial/\partial b$.
3. No. Its trace is $-2$, and by the proof of @prop:lgp-sl2-not-onto an exponential of trace $-2$ is $-I$.
:::

::: answer chk:lgp-closed-subgroups
1. For $\mathbf{x} \in \mathbb{R}^3$, $R \hat{\mathbf{w}} R^{\mathsf{T}} \mathbf{x} = R(\mathbf{w} \times R^{\mathsf{T}}\mathbf{x}) = R\mathbf{w} \times RR^{\mathsf{T}}\mathbf{x} = R\mathbf{w} \times \mathbf{x}$.
2. If $e^{tX}$ is upper triangular with $1$ on the diagonal for all $t$, its derivative $X$ at $t = 0$ is strictly upper triangular. Conversely $e^{tcE} = I + tcE$. So the Lie algebra is spanned by $E$.
3. Yes: $e^{i\theta} \mapsto R_{2\theta}$ is smooth and multiplicative. Its derivative sends $i$ to $2J_2$, and its kernel is $\{1, -1\}$.
:::

::: answer chk:lgp-actions
1. The orbits are $\{0\}$, with stabilizer $SO(2)$, and the circles $\lVert x \rVert = r > 0$, with trivial stabilizers. Each circle is $SO(2)/\{I\}$, and the point is $SO(2)/SO(2)$.
2. $\operatorname{Im}\frac{az + b}{cz + d} = \frac{\operatorname{Im} z}{|cz + d|^2} > 0$, and composing the maps multiplies the matrices. The equation $ai + b = i(ci + d)$ gives $a = d$ and $b = -c$, with $a^2 + b^2 = 1$, a rotation matrix. The difference of dimensions is $3 - 1 = 2$.
3. $\exp(tv_1) = (e^t, 0)$ acts by $x \mapsto e^t x$, with generator $V_1 = x \, \partial/\partial x$. $\exp(tv_2) = (1, t)$ acts by $x \mapsto x + t$, with generator $V_2 = \partial/\partial x$. Then $[V_1, V_2] = -\partial/\partial x = -V_2$, while $[v_1, v_2] = v_2$, as the rule of @sec:lgp-actions says.
:::

::: answer chk:lgp-su2-so3
1. $q = \cos\frac{\pi}{4} + \sin\frac{\pi}{4} j$ gives the rotation by $\pi/2$ about $e_2$. With $a = c = 1/\sqrt{2}$ and $b = d = 0$, @eq:lgp-rotation-matrix gives the matrix with the rows $(0, 0, 1)$, $(0, 1, 0)$, $(-1, 0, 0)$, which sends $e_1$ to $-e_3$ and $e_3$ to $e_1$.
2. $\pm\mathbf{n}$ give the rotation by $\pi$ about $\mathbf{n}$, and $\pm 1$ give the identity.
3. Since $\mathbf{n}^2 = -1$, the curve $\varphi \mapsto \cos\varphi + \sin\varphi \, \mathbf{n}$ is a one-parameter subgroup of $S^3$ with velocity $\mathbf{n}$, as for $e^{i\varphi}$. So it is $\exp(\varphi\mathbf{n})$. By part 2 of @thm:lgp-su2-so3 and @eq:lgp-rodrigues, $\rho(\exp(\frac{\theta}{2}\mathbf{n})) = R(\mathbf{n}, \theta) = \exp(\theta\hat{\mathbf{n}})$, and $d\rho_1(\frac{\theta}{2}\mathbf{n}) = \theta\hat{\mathbf{n}}$.
:::

::: answer chk:lgp-link-g2
1. $RK_1 - K_1R = E_{23} + E_{32} = K_2$, and $K_1K_2 - K_2K_1 = E_{12} - E_{21} = -R$, where $E_{ij}$ is the matrix with $1$ in place $(i, j)$.
2. $[K_2 - R, K_2 + R] = 2[K_2, R] = -2[R, K_2] = 2K_1$, the image of $H$.
3. The matrices $\operatorname{diag}(Q, 1)$ with $Q \in O(2)$. Those with $\det Q = -1$, the reflections in the planes through $e_3$, reverse the orientation.
:::

## Exercises

::: solution exr:lgp-so4-dimension
The matrices $E_{ij} - E_{ji}$ with $i < j$ form a basis of $\mathfrak{so}(4)$, and there are $\binom{4}{2} = 6$ of them. $\dim U(2) = 4$. The group $SL(2, \mathbb{C})$ is cut out of $\mathrm{GL}_2(\mathbb{C})$, of real dimension $8$, by the complex equation $\det = 1$, two real equations, so its dimension is $6$. The groups $SO(4)$ and $U(2)$ are compact, as closed and bounded sets of matrices. $SL(2, \mathbb{C})$ is not, since it contains $\operatorname{diag}(t, 1/t)$ for all $t > 0$.
:::

::: solution exr:lgp-so3-commutator
$\mathbf{a} \times \mathbf{b} = (2 \cdot (-1) - 0 \cdot 1, \ 0 \cdot 0 - 1 \cdot (-1), \ 1 \cdot 1 - 2 \cdot 0) = (-2, 1, 1)$. The product of the matrices gives $\hat{\mathbf{a}}\hat{\mathbf{b}} - \hat{\mathbf{b}}\hat{\mathbf{a}} = \begin{pmatrix} 0 & -1 & 1 \\ 1 & 0 & 2 \\ -1 & -2 & 0 \end{pmatrix}$, which is $\hat{\mathbf{w}}$ for $\mathbf{w} = (-2, 1, 1)$.
:::

::: solution exr:lgp-rotation-exp
$J_2^{2m} = (-1)^m I$ and $J_2^{2m+1} = (-1)^m J_2$, so $e^{tJ_2} = \cos t \, I + \sin t \, J_2 = R_t$. Then $e^{sJ_2}e^{tJ_2} = e^{(s + t)J_2}$ since $sJ_2$ and $tJ_2$ commute, and $R_t = I$ exactly when $t \in 2\pi\mathbb{Z}$.
:::

::: solution exr:lgp-gl-bracket
With $g = \begin{pmatrix} p & q \\ r & s \end{pmatrix}$, $A^L = (0, p, 0, r)$ and $B^L = (q, 0, s, 0)$ in the coordinates $(p, q, r, s)$. Then $D B^L \, A^L = (p, 0, r, 0)$ and $D A^L \, B^L = (0, q, 0, s)$, so $[A^L, B^L] = (p, -q, r, -s)$. This is $gH$ with $H = AB - BA = \operatorname{diag}(1, -1)$. For the right-invariant fields, $A^R = (r, s, 0, 0)$ and $B^R = (0, 0, p, q)$, so $[A^R, B^R] = (0, 0, r, s) - (p, q, 0, 0) = (-p, -q, r, s)$, which is $-Hg$. The sign is reversed.
:::

::: solution exr:lgp-log-rotation
1. By @lem:smf-axis, $R = R(\mathbf{n}, \theta)$ with $0 \le \theta \le \pi$. From @eq:lgp-rodrigues, $\operatorname{tr} R = 3 + (1 - \cos\theta) \operatorname{tr} K^2 = 3 - 2(1 - \cos\theta) = 1 + 2\cos\theta$, since $\operatorname{tr} K^2 = -2$. The conditions exclude $\theta = 0$ and $\theta = \pi$. The terms $I$ and $K^2$ are symmetric and $K$ is skew, so $R - R^{\mathsf{T}} = 2\sin\theta \, K$.
2. The matrix has the columns $e_2, e_3, e_1$ and trace $0$, so $\cos\theta = -\frac{1}{2}$ and $\theta = 2\pi/3$. Then $R - R^{\mathsf{T}} = \hat{\mathbf{w}}$ with $\mathbf{w} = (1, 1, 1)$, and $\mathbf{n} = (1, 1, 1)/\sqrt{3}$.
:::

::: solution exr:lgp-det-diagonal
$e^A = P e^D P^{-1}$ from the series, so $\det e^A = \det e^D = \prod e^{d_i} = e^{\sum d_i} = e^{\operatorname{tr} D} = e^{\operatorname{tr} A}$. A matrix with $n$ distinct eigenvalues is diagonalizable, and each matrix is a limit of such matrices, by a small change of the diagonal of its triangular form. Both $\det e^A$ and $e^{\operatorname{tr} A}$ are continuous in $A$, so the identity holds on the closure, which is all of $M(n, \mathbb{C})$.
:::

::: solution exr:lgp-unitary-sphere
1. Each unit vector $z$ is the last column of a unitary matrix: complete it to an orthonormal basis of $\mathbb{C}^n$ by Gram-Schmidt. If $Ae_n = e_n$, the other columns are orthogonal to $e_n$, so $A = \operatorname{diag}(B, 1)$ with $B \in U(n - 1)$.
2. $n^2 - (n - 1)^2 = 2n - 1$.
3. By @eq:lgp-su2 a matrix of $SU(2)$ is fixed by its first column $(\alpha, \beta)$, which can be any unit vector of $\mathbb{C}^2$. So $A \mapsto Ae_1$ is a bijection $SU(2) \to S^3$, and the stabilizer of $e_1$ is $\{I\}$.
:::

::: solution exr:lgp-section
1. $A$ fixes $e_1$ and sends $e_2 \mapsto e_3$ and $e_3 \mapsto -e_2$, so $\operatorname{tr} A = 1$, $A_{32} = 1$ and $A_{23} = -1$. Then $a = \frac{1}{2}\sqrt{2}$, $b = 2/(4a) = \frac{1}{2}\sqrt{2}$ and $c = d = 0$. So $s(A) = (1 + i)/\sqrt{2} = \cos\frac{\pi}{4} + \sin\frac{\pi}{4} i$, as part 2 of the theorem gives for $\mathbf{n} = i$ and $\theta = \pi/2$.
2. On the open set of $M(3, \mathbb{R})$ where $1 + \operatorname{tr} A > 0$, the formulas of @eq:lgp-section are smooth, since the square root is smooth on $(0, \infty)$ and $4a > 0$. So $s$ is the restriction of a smooth map to the submanifold $V_I$.
3. If $S$ existed, then $t \mapsto S(\gamma(t))$ would be a continuous lift of $\gamma$ from $q_0 = S(I)$, with the same value $S(I)$ at $t = 2\pi$. The lift $q_0 \tilde{\gamma}(t)$ also starts at $q_0$, so by uniqueness in @lem:lgp-lifting the two agree. But $q_0 \tilde{\gamma}(2\pi) = -q_0 \ne q_0$.
:::

::: solution exr:lgp-right-invariant
$R_{(c, d)}(a, b) = (ac, ad + b)$, so $v_1^R(c, d) = c \, \partial/\partial a + d \, \partial/\partial b$ and $v_2^R = \partial/\partial b$. By @prop:vff-bracket-coordinates, $[v_1^R, v_2^R] = -\partial/\partial b = -v_2^R$, while $[E_1, E_2] = E_2$. For the general claim, $\iota \circ L_g = R_{g^{-1}} \circ \iota$, and $d\iota_e = -\mathrm{id}$, since $\iota(\exp tv) = \exp(-tv)$. So $d\iota_g\big( v^L(g) \big) = d(R_{g^{-1}})_e(-v) = -v^R(g^{-1})$: the field $v^L$ is $\iota$-related to $-v^R$. By item 4 of @thm:vff-bracket-jacobi, $[v, w]^L$ is $\iota$-related to $[-v^R, -w^R] = [v^R, w^R]$, and it is also $\iota$-related to $-[v, w]^R$. So $[v^R, w^R] = -[v, w]^R$.
:::

::: solution exr:lgp-gl2-not-onto
1. $-I = e^{\pi J_2}$ with $J_2$ of @exr:lgp-rotation-exp. If $X$ has a real eigenvalue $\lambda$, then $e^X$ has the eigenvalue $e^\lambda > 0$, so $e^X \ne -I$.
2. $X$ commutes with each power of $X$, so with $e^X = g$. Since $g = -I + E$, it commutes with $E$. Writing $X = \begin{pmatrix} p & q \\ r & s \end{pmatrix}$, the relation $XE = EX$ gives $r = 0$ and $p = s$, so $X = pI + qE$.
3. Then $e^X = e^p(I + qE)$, with the eigenvalue $e^p > 0$. But $g$ has the eigenvalue $-1$.
:::

::: solution exr:lgp-so4
1. $|p x \bar{q}| = |x|$, so $F_{(p, q)}$ is orthogonal, and $F_{(p, q)}F_{(p', q')}(x) = pp' x \bar{q}' \bar{q} = F_{(pp', qq')}(x)$. The entries are polynomial, and $\det F = 1$ on the connected $S^3 \times S^3$ since it is $1$ at $(1, 1)$.
2. If $p x \bar{q} = x$ for all $x$, then $x = 1$ gives $p = q$, and then $p$ commutes with all $x$, so $p = \pm 1$. The kernel is $\{(1, 1), (-1, -1)\}$.
3. The derivative is $(u, w) \mapsto (x \mapsto ux - xw)$ for pure $u$ and $w$. If $ux = xw$ for all $x$, then $x = 1$ gives $u = w$, and then $u$ commutes with all $x$, so $u = 0$. So the derivative is one to one from a space of dimension $6$ to $\mathfrak{so}(4)$, of dimension $6$.
:::

::: solution exr:lgp-closed-real
1. The set is a linear subspace of $\mathbb{R}$, so it is $\{0\}$ or $\mathbb{R}$.
2. If there were $x_k \in H$ with $x_k \ne 0$ and $x_k \to 0$, then for each $t$ the multiples $m_k x_k$ with $m_k$ the integer part of $t/x_k$ lie in $H$ and tend to $t$. So $t \in H$, and the set of part 1 is $\mathbb{R}$. So in the first case $H \cap (-\varepsilon, \varepsilon) = \{0\}$, and $H$ is discrete. If $H \ne \{0\}$, let $c$ be the least positive element, which exists since $H$ is closed and discrete. For $h \in H$, $h - c\lfloor h/c \rfloor \in H \cap [0, c)$, so it is $0$, and $H = c\mathbb{Z}$. In the second case $H = \mathbb{R}$.
3. A closed subgroup of $S^1$ has a closed preimage $H$ in $\mathbb{R}$ under $t \mapsto e^{it}$, which contains $2\pi\mathbb{Z}$. So $H = \mathbb{R}$ or $H = c\mathbb{Z}$ with $2\pi = mc$, and the image is $S^1$ or the cyclic group of order $m$.
:::

::: solution exr:lgp-lie1888
1. $e^{tE}$ acts by $x \mapsto x + t$, $e^{tH}$ by $x \mapsto e^{2t}x$ and $e^{tF}$ by $x \mapsto x/(tx + 1)$. Their derivatives at $t = 0$ are $1$, $2x$ and $-x^2$.
2. On the line $[f\,\partial/\partial x, g\,\partial/\partial x] = (fg' - gf')\,\partial/\partial x$. So $[V_E, V_H] = 2V_E$, $[V_F, V_H] = -2V_F$ and $[V_E, V_F] = -2x\,\partial/\partial x = -V_H$. Each is $-V$ of the bracket in @eq:lgp-sl2-brackets, the sign of a left action.
3. $[x^2\,\partial/\partial x, x^3\,\partial/\partial x] = (3x^4 - 2x^4)\,\partial/\partial x = x^4\,\partial/\partial x$, which is not in the span.
:::

::: solution exr:lgp-vonneumann1929
1. $\gamma$ is continuous with $\gamma(0) = I$, and the domain of $\log$ is a neighbourhood of $I$.
2. $\gamma(t/2)^2 = \gamma(t)$, and both $2\log\gamma(t/2)$ and $\log\gamma(t)$ are small logarithms of $\gamma(t)$, so they are equal by the injectivity of $\exp$ near $0$. By induction $\log\gamma(t/2^k) = 2^{-k}\log\gamma(t)$, and then $\log\gamma(mt/2^k) = m 2^{-k} \log\gamma(t)$ while $m/2^k \le 1$, since $\gamma(mt/2^k) = \gamma(t/2^k)^m$ stays near $I$.
3. Fix a small $t_0$ and let $A = \log\gamma(t_0)/t_0$. Then $\gamma(s) = e^{sA}$ for $s = rt_0$ with $r$ dyadic in $[0, 1]$, by continuity for all $s \in [0, t_0]$, and by the homomorphism property for all $s$.
:::

::: solution exr:lgp-hamilton1844
1. For $q = a + v$ with $v$ pure, $q\bar{q} = (a + v)(a - v) = a^2 - v^2 = a^2 + |v|^2$. So $q \cdot \bar{q}/|q|^2 = 1$.
2. Write $p = a + bi + cj + dk$ and $q = e + fi + gj + hk$, and expand $|p|^2 |q|^2 = |pq|^2$. The real part of $pq$ is $ae - bf - cg - dh$, and the other parts give Euler's identity $(a^2 + b^2 + c^2 + d^2)(e^2 + f^2 + g^2 + h^2) = (ae - bf - cg - dh)^2 + (af + be + ch - dg)^2 + (ag - bh + ce + df)^2 + (ah + bg - cf + de)^2$.
3. For $q = a + v$, $q^2 = a^2 - |v|^2 + 2av$. If $q^2 = -1$, then $av = 0$ and $a^2 - |v|^2 = -1$. The case $v = 0$ gives $a^2 = -1$, which is impossible, so $a = 0$ and $|v| = 1$.
:::

::: solution exr:lgp-rodrigues1840
1. $\cos\frac{\theta}{2}(1 + \tan\frac{\theta}{2}\mathbf{n}) = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$, and @thm:lgp-su2-so3 part 2 applies.
2. $q_2 q_1 = c_1 c_2 (1 + \mathbf{r}_2)(1 + \mathbf{r}_1) = c_1 c_2 (1 - \mathbf{r}_2 \cdot \mathbf{r}_1 + \mathbf{r}_1 + \mathbf{r}_2 + \mathbf{r}_2 \times \mathbf{r}_1)$ by @eq:lgp-pure-product, with $c_i = \cos\frac{\theta_i}{2}$. Its vector part divided by its real part is $\mathbf{r}$.
3. $\mathbf{r}_1 = e_1$ and $\mathbf{r}_2 = e_2$ give $\mathbf{r} = e_1 + e_2 - e_3$. So $\tan\frac{\theta}{2} = \sqrt{3}$, the rotation by $2\pi/3$ about $(1, 1, -1)/\sqrt{3}$.
:::

::: solution exr:lgp-compute
1. For $\mathbf{w} = (1, 2, 2)$ the two matrices agree to about $10^{-15}$. For $t = 10, 100, 1000$ the differences are about $2 \cdot 10^{-14}$, $2 \cdot 10^{-13}$ and $10^{-12}$. The error grows about in proportion to $\lVert t\mathbf{w} \rVert$, from the squarings, and stays far below any visible error.
2. In the real coordinates $(x_1, y_1, x_2, y_2)$ of $\mathbb{C}^2$, reordered from those of @sec:lgp-matrix-groups, the real form of $\operatorname{diag}(i, -i)$ is the block matrix $\operatorname{diag}(J_2, -J_2)$, and its exponential is $\operatorname{diag}(R_t, R_{-t})$. It is $-I$ first at $t = \pi$, and $I$ first at $t = 2\pi$, which the program finds to the step of its search.
3. For the random matrix with seed $7$ both sides are $1.82005310643$, with a relative difference near $6 \cdot 10^{-15}$. For $q = \frac{1}{2}(1 + i - j + k)$ the matrices of $q$ and $-q$ agree exactly, since each entry is a product of two coordinates.
:::

::: solution exr:lgp-lean
```lean
import Mathlib.Geometry.Manifold.Instances.Sphere
open scoped Manifold ContDiff

example : LieGroup (𝓡 1) ω Circle := inferInstance

example : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => z⁻¹) :=
  contMDiff_inv (𝓡 1) ω

example (w : Circle) : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => w * z) :=
  contMDiff_const.mul contMDiff_id
```
The instance is found by `inferInstance`, from the file on spheres that proves it. The inversion is analytic by `contMDiff_inv`, which holds in any Lie group. A left translation is the product of a constant map and the identity, so `ContMDiff.mul` applies. The file was checked against Mathlib.
:::
