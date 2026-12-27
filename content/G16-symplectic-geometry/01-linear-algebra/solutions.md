---
title: Solutions
---

## Check yourself

::: answer chk:slin-opening
1. The shadow on the plane of $q_1$ and $p_1$ has the signed area $1 \cdot 3 - 0 \cdot 0 = 3$, and the other one has $2 \cdot (-1) - 1 \cdot 1 = -3$. So $\omega_0(v, w) = 0$.
2. The map multiplies the first area by $ac$ and the second by $bd$. So the condition is $ac = 1$ and $bd = 1$.
3. Take $q_1' = q_1 + tp_2$ and $q_2' = q_2 + tp_1$, and keep $p_1$ and $p_2$. As in @ex:slin-shear the map keeps the form, and the shadow has the half axes $\sqrt{1 + t^2}$ and $1$. So $t = \sqrt{10^6 - 1}$.
:::

::: answer chk:slin-subspaces
1. For $v = (1, 0, 0, 1)$ we have $\omega_0(v, w) = p_1(w) - q_2(w)$. The complement is the hyperplane $p_1 = q_2$, and it contains $v$.
2. With $v = (1, 0, 0, 1)$ and $w = (0, 1, 1, 0)$ we get $\omega_0(v, w) = 1 \cdot 1 - 1 \cdot 1 = 0$. So the plane is Lagrangian. It is the graph of the symmetric matrix that exchanges the two coordinates.
3. $r = \dim W - 2k = 5 - 2 = 3$. The rank of an alternating form is even, so it cannot be $3$.
4. The space $0$ is isotropic and symplectic. Each line is Lagrangian. The whole plane is coisotropic and symplectic.
:::

::: answer chk:slin-group
1. The conjugate is $\frac12(1 - i)$, and the inverses are $1 - i$ and $1 + i$.
2. No. The multiplicities of $1$ and of $-1$ are even.
3. $S = J_0X = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$ and $H = \frac12p^2$. This is the free motion.
4. We have $P^{\mathsf T} = P$ and $P^{\mathsf T}P = I$, so $P^2 = I$. By @prop:slin-unitary $P$ is in $U(n)$, and so it commutes with $J_0$.
:::

::: answer chk:slin-compatible
1. The first and the third. For $n = 1$ tamed and compatible are the same, and the condition is that the entry $c$ in the lower left corner is positive. The entries are $1$, $-1$ and $\frac14$, and the third matrix also has the square $-1$.
2. Here $a = 0$ and $c = 3$, so $\sigma = i/3$. Then $w = (1 - \frac13)/(1 + \frac13) = \frac12$.
3. From $\langle J_0v, w \rangle = g(Av, w)$ we get $A = \operatorname{diag}(4, 1)^{-1}J_0 = \begin{pmatrix} 0 & -\frac14 \\ 1 & 0 \end{pmatrix}$ and $-A^2 = \frac14I$. So $J = 2A = \begin{pmatrix} 0 & -\frac12 \\ 2 & 0 \end{pmatrix}$. Its inner product is $g_J = 2dq^2 + \frac12dp^2$, which is half of $g$.
:::

::: answer chk:slin-topology
1. If $P$ is unitary, then $P^{\mathsf T}P = I$ and $S = I$. If $P$ is symmetric and positive definite, then $S = P$ and $U = I$.
2. The determinant is $e^{4\pi it - 2\pi it} = e^{2\pi it}$, so the index is $1$.
3. The constant loop $A$ has the index $0$. By @eq:slin-index-product $\mu(AP) = \mu(P)$, and $\mu(P^{-1}) + \mu(P) = 0$ gives $\mu(P^{-1}) = -\mu(P)$.
4. For $n = 1$ the sphere $S^{2n-1}$ is a circle, of the same dimension as the interval. A smooth loop can cover it, and then no point $a$ exists.
:::

::: answer chk:slin-lagrangian-grassmannian
1. The unit vector is $e^{i\pi/4}$, and $\rho = e^{i\pi/2} = i$. For $i\mathbb{R}^2$ take $u = iI$. Then $\det u = -1$ and $\rho = 1$.
2. By rule 2 the index is $2 - 1 = 1$.
3. $3 \cdot 4/2 = 6$.
4. The loop is $e^{-2\pi it}\mathbb{R}^n$, with $\rho = (e^{-2\pi int})^2 = e^{-4\pi int}$. So the index is $-2n$. By rule 3 it is $0 + 2 \cdot (-n)$, because the flow has the index $-n$.
:::

::: answer chk:slin-williamson
1. The half axes are $1$ and $\frac13$, so $r_1^2 = \frac13$ and $r_1 = 1/\sqrt3 = .577$. With $P = \operatorname{diag}(\sqrt3, 1/\sqrt3)$ we get $Q(Pz) = 3q^2 + 3p^2$.
2. Only the product $r_1r_2$.
3. The numbers of $B^4(r)$ are $r, r$. By @cor:slin-williamson-monotone $1 \le r_1 \le r_2 \le 2$.
:::

::: answer chk:slin-nonsqueezing
1. The rows are $u = (1, 3)$ and $v = (0, 1)$, so the area is $\pi\sqrt{10 - 9} = \pi$. For $n = 1$ the shadow is the image itself, and a symplectic map of the plane keeps areas.
2. The smallest area is $3\pi = \pi r_1^2$, so the radius is $\sqrt3$.
3. The width is $\infty$. The map $q_j \mapsto q_j/r$, $p_j \mapsto rp_j$ is symplectic and puts $B^4(r)$ into the set for each $r$.
:::

::: answer chk:slin-rigidity
1. Both do. With $T = P^{\mathsf T}$ and the two signed areas $a_1$ and $a_2$ of a pair we have $\omega_0(u, v) = a_1 + a_2$ and $\omega_0(Tu, Tv) = 2a_1 + a_2$. For $a_1 = -1$ and $a_2 = 2$ the value falls from $1$ to $0$, so $P$ squeezes. For $a_1 = 1$ and $a_2 = 0$ it grows from $1$ to $2$, so $P^{-1}$ squeezes.
2. For $n = 1$ they are the matrices with the determinant $-1$. For $n = 2$ the map keeps $\omega_0 \wedge \omega_0$, so the determinant is $1$.
3. In Step 1 it uses $T^{-1}$. In Step 2 it needs that $\omega_0(Tu, Tv)$ is not zero for all pairs, because it divides by $\lambda$ later.
:::

## Exercises

::: solution exr:slin-coordinate-planes
Let $e_j$ and $f_j$ be the vectors of $q_j$ and $p_j$. The plane of $e_1$ and $f_1$ and the plane of $e_2$ and $f_2$ are symplectic, and each is the complement of the other. The form is zero on the four planes $(e_1, e_2)$, $(e_1, f_2)$, $(f_1, e_2)$ and $(f_1, f_2)$. So they are Lagrangian, and each is its own complement.
:::

::: solution exr:slin-lines
For a line $W = \mathbb{R}v$ we have $\omega(av, bv) = ab\,\omega(v, v) = 0$, so $W$ is isotropic. For a hyperplane $H$ the complement $H^\omega$ is a line. So $H^\omega \subseteq H^{\omega\omega} = H$. A line is Lagrangian exactly if its dimension $1$ is $n$, that is, in the plane.
:::

::: solution exr:slin-sl2
For $n = 1$ the value $\omega_0(v, w) = q(v)p(w) - p(v)q(w)$ is the determinant of the matrix with the columns $v$ and $w$. So $\omega_0(Pv, Pw) = \det(P)\,\omega_0(v, w)$, and $P$ is symplectic exactly if $\det P = 1$. In $\mathbb{R}^4$ the matrix $\operatorname{diag}(\frac13, \frac13, 3, 3)$ in the order $(q_1, p_1, q_2, p_2)$ has the determinant $1$ and multiplies the first area by $\frac19$.
:::

::: solution exr:slin-small-williamson
The half axes are $s = 1$ and $t = \frac12$, and $r_1^2 = st = \frac12$ by @ex:slin-half-axes. The matrix $P = \operatorname{diag}(\sqrt2, 1/\sqrt2)$ gives $Q(Pz) = 2q^2 + 2p^2$. The area of the ellipse is $\pi st = \pi/2$. This is $\pi r_1^2$, because a symplectic map of the plane keeps areas.
:::

::: solution exr:slin-mixed-kind
The planes $V_j$ are orthogonal to each other for $\omega_0$. So $\omega_0(v, w) = \sum_j \omega_0(v_j, w_j)$ for the parts in $V_j$, and $v \in W^\omega$ exactly if each $v_j$ is in the complement $W_j'$ of $W_j$ inside $V_j$. So $W^\omega = \bigoplus_j W_j'$, where $W_j' = V_j$ if $W_j = 0$, $W_j' = W_j$ if $W_j$ is a line, and $W_j' = 0$ if $W_j = V_j$.

The space $W \cap W^\omega$ is the sum of the lines. So $r$ is the number of the $j$ with $\dim W_j = 1$, and $k$ is the number of the $j$ with $\dim W_j = 2$. The subspace $W$ is Lagrangian exactly if each $W_j$ is a line, and it is symplectic exactly if no $W_j$ is a line.
:::

::: solution exr:slin-common-complement
1. Choose a basis $e_1, \dots, e_r$ of $K = L \cap L'$ and extend it to a basis $e_1, \dots, e_n$ of $L$. The map that sends $v \in L'$ to the function $\omega(\cdot, v)$ on $L$ has the kernel $L' \cap L^\omega = K$, so its image has the dimension $n - r$. Each function in the image is zero on $K$, because $\omega$ is zero on $L'$. The functions on $L$ that are zero on $K$ form a space of dimension $n - r$ too. So there are $f_{r+1}, \dots, f_n$ in $L'$ with $\omega(e_j, f_k) = \delta_{jk}$ for all $j$. If $\sum_{j \le r} a_je_j + \sum_{k > r} b_kf_k = 0$, then the values with $e_k$ give $b_k = 0$, and then $a_j = 0$. So these $n$ vectors are a basis of $L'$.

   The span $S$ of the $e_j$ and $f_j$ with $j > r$ is symplectic. The space $S^\omega$ is symplectic of dimension $2r$ and contains $K$. By @thm:slin-adapted-basis the basis $e_1, \dots, e_r$ of $K$ extends to a symplectic basis of $S^\omega$ with vectors $f_1, \dots, f_r$. The two parts together are the basis that we want.
2. Let $L''$ be the span of $f_1, \dots, f_r$ and of $e_j + f_j$ for $j > r$. For $j, k > r$ we have $\omega(e_j + f_j, e_k + f_k) = \delta_{jk} - \delta_{jk} = 0$, and the other values are $0$ too. So $L''$ is Lagrangian. Let $v = \sum_{i \le r} a_if_i + \sum_{j > r} b_j(e_j + f_j)$. If $v \in L$, then no $f$ occurs in it, and all $a_i$ and $b_j$ are $0$. If $v \in L'$, then no $e_j$ with $j > r$ and no $f_i$ with $i \le r$ occurs, and again all are $0$.
:::

::: solution exr:slin-transversal-pairs
By @exr:slin-common-complement with $r = 0$ there is a symplectic basis with $L = \operatorname{span}(e_1, \dots, e_n)$ and $L' = \operatorname{span}(f_1, \dots, f_n)$. The matrix with these columns is in $\operatorname{Sp}(2n)$, and it maps the pair $(\mathbb{R}^n, i\mathbb{R}^n)$ to $(L, L')$. So the action on the pairs is transitive.

A matrix that keeps both $\mathbb{R}^n$ and $i\mathbb{R}^n$ is $P = \operatorname{diag}(A, D)$ with blocks of size $n$. The condition $P^{\mathsf T}J_0P = J_0$ becomes $A^{\mathsf T}D = I$. So the stabilizer consists of the matrices $\operatorname{diag}(A, (A^{\mathsf T})^{-1})$ with $A \in \mathrm{GL}_n(\mathbb{R})$.
:::

::: solution exr:slin-palindrome
The matrix $P^{-1}$ is similar to $P^{\mathsf T}$, so it has the characteristic polynomial $\chi$. With $\det P = 1$ and the even size $2n$ we get
$$ \chi(\lambda) = \det(\lambda - P^{-1}) = \det(P)\det(\lambda - P^{-1}) = \det(\lambda P - 1) = \lambda^{2n}\det(P - 1/\lambda) = \lambda^{2n}\chi(1/\lambda) . $$
So the coefficient of $\lambda^k$ is that of $\lambda^{2n-k}$. For $n = 2$ divide $\chi(\lambda) = 0$ by $\lambda^2$. With $\lambda^2 + 1/\lambda^2 = x^2 - 2$ we get $x^2 - ax + b - 2 = 0$.
:::

::: solution exr:slin-graph
Let $\Omega = \omega \oplus (-\omega)$. It is alternating, and it is not degenerate, because each of the two parts is not. The space $V \oplus V$ has the dimension $4n$, and the graph has the dimension $2n$. So the graph is Lagrangian exactly if $\Omega$ is zero on it. We have
$$ \Omega\bigl( (v, Pv), (w, Pw) \bigr) = \omega(v, w) - \omega(Pv, Pw) . $$
This is $0$ for all $v$ and $w$ exactly if $P$ is symplectic.
:::

::: solution exr:slin-cayley-disc
The upper half plane is the set of the points $\sigma$ that are closer to $i$ than to $-i$, that is, with $|i - \sigma| < |i + \sigma|$. So $|w| < 1$ exactly if $\operatorname{Im}\sigma > 0$. The equation $w(i + \sigma) = i - \sigma$ has the solution $\sigma = i(1 - w)/(1 + w)$ for each $w$ with $|w| < 1$, and no other solution. So the map is a bijection.

The matrix $U$ commutes with $J_0$. So the transform of $UJU^{-1}$ is $UWU^{-1}$. This is the map $z \mapsto e^{i\theta}w\,\overline{e^{-i\theta}z} = e^{2i\theta}w\bar z$. So $w$ becomes $e^{2i\theta}w$: the disc turns by the double angle.
:::

::: solution exr:slin-tamed-only
We have $|Wz| = c|z_2| \le c|z|$, so $\lVert W \rVert < 1$, and $W(iz) = -iWz$. Also $W^2 = 0$, so $(1 - W)^{-1} = 1 + W$, and
$$ J = J_0(1 + W)^2 = J_0(1 + 2W) , \qquad J(z_1, z_2) = (iz_1 + 2ic\bar z_2, \ iz_2) . $$
The second coordinate of $J^2z$ is $-z_2$. The first one is $i(iz_1 + 2ic\bar z_2) + 2ic\,\overline{iz_2} = -z_1 - 2c\bar z_2 + 2c\bar z_2 = -z_1$. So $J^2 = -1$.

For the form, $\omega_0(z, Jz) = \langle z, z + 2Wz \rangle = |z|^2 + 2c\operatorname{Re}(z_1z_2)$. Since $2|z_1z_2| \le |z|^2$, this is at least $(1 - c)|z|^2$. So $J$ is tamed. Now let $v = (1, 0)$ and $w = (0, 1)$. Then $\omega_0(v, Jw) = \langle v, w + 2Ww \rangle = 2c$, and $\omega_0(w, Jv) = \langle w, v \rangle = 0$. So $g_J$ is not symmetric.
:::

::: solution exr:slin-complex-line
1. Take $|a| = 1$. The map $\zeta \mapsto \zeta a$ sends the plane to $\mathbb{C}a$, and it keeps areas, because $\omega_0(a, ia) = |a|^2 = 1$. The point $\zeta a$ lies in $E$ exactly if $|\zeta|^2\kappa < 1$ with $\kappa = \sum_j |a_j|^2/r_j^2$. So the section has the area $\pi/\kappa$. Since $\kappa \le \sum_j |a_j|^2/r_1^2 = 1/r_1^2$, the area is at least $\pi r_1^2$, with equality for $a = (1, 0, \dots, 0)$. By @thm:slin-width-ellipsoid this is $w_L(E)$.
2. By @thm:slin-williamson $E = P(E')$ with $P \in \operatorname{Sp}(2n)$ and an ellipsoid $E'$ as in part 1. Let $J = PJ_0P^{-1}$, which is compatible by @lem:slin-unitary-basis. The $J$-complex lines are the images $P(\mathbb{C}a)$, and $P$ keeps the areas for $\omega_0$. So the least area is $w_L(E') = w_L(E)$.
3. The matrix is symplectic, so $w_L(E) = \pi$. With $\zeta = x + iy$ the point $\zeta a = (\zeta, i\zeta)$ has the coordinates $q_1 = x$, $p_1 = y$, $q_2 = -y$, $p_2 = x$. The form of $E$ is
$$ 9q_1^2 + \tfrac19p_1^2 + 9q_2^2 + \tfrac19p_2^2 = \bigl( 9 + \tfrac19 \bigr)(x^2 + y^2) = \tfrac{82}{9}|\zeta|^2 . $$
The section is the disc $|\zeta|^2 < \frac{9}{82}$. Since $\omega_0(a, ia) = 2$, its area is $2\pi \cdot \frac{9}{82} = \frac{9\pi}{41} = .690$. This is less than $w_L(E) = 3.142$. So $J_0$ is not the structure of part 2 for this $E$.
:::

::: solution exr:slin-exp
The matrices of $\mathfrak{sp}(2)$ are the real $2 \times 2$ matrices $X$ with the trace $0$. By @thm:minp-cayley-hamilton $X^2 = \delta I$ with $\delta = -\det X$. Let $\mu$ be a complex number with $\mu^2 = \delta$. The series of the exponential gives $e^X = \cosh(\mu)I + \frac{\sinh\mu}{\mu}X$, with the factor $1$ of $X$ for $\mu = 0$.

*Necessary.* The number $\mu$ is real or purely imaginary, so $\operatorname{tr}e^X = 2\cosh\mu \ge -2$. If the trace is $-2$, then $\mu = i\pi(2m + 1)$ with an integer $m$. So $\sinh\mu = 0$ and $\mu \ne 0$, and $e^X = -I$.

*Enough.* First $-I = e^{\pi J_0}$. Now let $\tau = \frac12\operatorname{tr}P > -1$, and let $Y = P - \tau I$. This matrix has the trace $0$, and $P^2 - 2\tau P + I = 0$ gives $Y^2 = (\tau^2 - 1)I$. If $\tau > 1$, write $\tau = \cosh\mu$ with $\mu > 0$ and put $X = \frac{\mu}{\sinh\mu}Y$. Then $X^2 = \mu^2I$ and $e^X = \tau I + Y = P$. If $-1 < \tau < 1$, write $\tau = \cos\theta$ with $0 < \theta < \pi$ and put $X = \frac{\theta}{\sin\theta}Y$. Then $X^2 = -\theta^2I$ and $e^X = \cos(\theta)I + \frac{\sin\theta}{\theta}X = P$. If $\tau = 1$, then $Y^2 = 0$ and $e^Y = I + Y = P$.

So $\operatorname{diag}(-2, -\frac12)$ is not an exponential, and neither is the matrix $-P$ for the shear $P$ of @ex:slin-shear-polar.
:::

::: solution exr:slin-triple
Let $q(v_1, v_2, v_3)$ be the form.

1. A cyclic change of the three subspaces does not change $q$. If $L_1$ and $L_3$ change places, the new form is $\omega(v_3, v_2) + \omega(v_2, v_1) + \omega(v_1, v_3) = -q$, and $s$ changes its sign. Every exchange of two places is this one followed or preceded by cyclic changes. If two of the subspaces are equal, their exchange changes nothing, so $s = -s$ and $s = 0$.
2. We have $V = L_1 \oplus L_3$, so $x_1$ and $x_3$ are linear functions of $v_2$. The form is zero on $L_1$ and on $L_3$, so
$$ q = \omega(v_1, x_3) + \omega(x_1, v_3) - \omega(v_1, v_3) = -\omega(v_1 - x_1, v_3 - x_3) + \omega(x_1, x_3) . $$
Put $y_1 = v_1 - x_1 \in L_1$ and $y_3 = v_3 - x_3 \in L_3$. Then $(y_1, v_2, y_3)$ are new linear coordinates on the sum of the three subspaces. The first term changes its sign with $y_1$, so it has as many positive as negative squares. So $s$ is the difference $n_+ - n_-$ for the form $\omega(x_1, x_3)$ of $v_2 \in L_2$. Since $\dim L_2 = n$, we get $|s| \le n$.
3. Take $v_2 = (\frac12, \frac{\sqrt3}{2})$. Then $x_1 = (1, 0)$ and $x_3 = (-\frac12, \frac{\sqrt3}{2})$, and $\omega_0(x_1, x_3) = \frac{\sqrt3}{2} > 0$. So $s = 1$.
:::

::: solution exr:slin-crossing
Let $a_1(t), \dots, a_n(t)$ be the eigenvalues of $A(t)$. The matrix $1 + iA$ has the columns of a real basis of $L_A$, and its determinant is $\prod_j (1 + ia_j)$. So
$$ \rho(L_A) = \prod_{j=1}^n \frac{(1 + ia_j)^2}{1 + a_j^2} = e^{i\alpha} , \qquad \alpha = 2\sum_{j=1}^n \arctan a_j . $$
The function $\alpha(t)$ is continuous except at the times $t_k$. If an eigenvalue tends to $+\infty$ from the left and to $-\infty$ from the right, its term $2\arctan a_j$ jumps from $\pi$ to $-\pi$, and the other terms have the same limits. So $\alpha$ jumps by $-2\pi$. In the other case it jumps by $2\pi$.

Let $N(t)$ be the number of the $t_k < t$ of the first kind minus the number of those of the second kind. The function $\alpha + 2\pi N$ has a continuous extension $\theta$ to $[0, 1]$, and $\rho(L(t)) = e^{i\theta(t)}$. Since $L(1) = L(0)$, we have $\alpha(1) = \alpha(0)$. So the degree of $\rho \circ L$ is $(\theta(1) - \theta(0))/2\pi = N(1)$.

The line $e^{\pi it}\mathbb{R}$ is the graph of $A(t) = \tan\pi t$. It meets $i\mathbb{R}$ at $t = \frac12$, with $+\infty$ on the left. So the index is $1$, as in @ex:slin-loops.
:::

::: solution exr:slin-compact
*An inner product.* By @thm:lgp-closed-subgroup $K$ is a Lie group. If it is finite, we take sums in place of integrals. In general, take a basis of the cotangent space of $K$ at $1$, move it to all points with the right translations, and let $dk$ be the product of these forms. This is a volume form, and it orients $K$. The right translations keep it, so they keep the orientation and the integral. The volume of the compact group is finite. Put
$$ g(v, w) = \int_K \langle kv, kw \rangle\,dk . $$
This is bilinear and symmetric, and $g(v, v) > 0$ for $v \ne 0$. For $h \in K$ we get $g(hv, hw) = \int_K \langle khv, khw \rangle\,dk = g(v, w)$.

*A structure.* Let $J$ be the structure of $g$ in @prop:slin-polar-structure. Each $k \in K$ is a symplectic isomorphism of $\mathbb{R}^{2n}$ to itself with $k^*g = g$. So the proposition gives $J = k^{-1}Jk$: the group $K$ commutes with $J$.

*A basis.* By @lem:slin-unitary-basis $J = PJ_0P^{-1}$ with $P \in \operatorname{Sp}(2n)$. For $k \in K$ the matrix $P^{-1}kP$ is symplectic and commutes with $J_0$. By @prop:slin-unitary it is in $U(n)$.
:::

::: solution exr:slin-random
The package `examples/G16/linear` has the functions, and its test `TestRandom` makes this experiment. A random symplectic matrix is a product of six shears $\begin{pmatrix} I & A \\ 0 & I \end{pmatrix}$ and $\begin{pmatrix} I & 0 \\ A & I \end{pmatrix}$ in turn. Their blocks $A$ are symmetric, and their entries are normal random numbers.

1. For the first random $M$ the program gives $r_1^2 = .1673$ and $r_2^2 = 10.3348$. For $100$ random $P$ the largest relative change of these numbers is $4 \cdot 10^{-7}$. This is the rounding error.
2. The smallest of the $10^4$ shadows on the plane of $q_1$ and $p_1$ is $1.00004\pi$, a little above the bound $\pi$ of @prop:slin-shadow. On the plane of $q_1$ and $q_2$ the smallest one is $.0864\pi$. There the proposition says nothing.
:::

::: solution exr:slin-lean
The first claim is a lemma of Mathlib. For the second we use the inverse in the group, whose equations are the axioms of a group.

```lean
open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    Aᵀ ∈ symplecticGroup (Fin 2) ℝ :=
  SymplecticGroup.transpose_mem hA

open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    ∃ B ∈ symplecticGroup (Fin 2) ℝ, B * A = 1 ∧ A * B = 1 := by
  let a : symplecticGroup (Fin 2) ℝ := ⟨A, hA⟩
  exact ⟨(a⁻¹).1, (a⁻¹).2, congrArg Subtype.val (inv_mul_cancel a),
    congrArg Subtype.val (mul_inv_cancel a)⟩
```

By `SymplecticGroup.coe_inv` the inverse is the matrix $-J_0A^{\mathsf T}J_0$ of @eq:slin-matrix-tests.
:::
