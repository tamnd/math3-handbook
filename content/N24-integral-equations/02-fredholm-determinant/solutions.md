---
title: Solutions
---

## Check yourself

::: answer chk:fdet-opening
1. The entries of $K_3$ that are not 0 are $\frac13 k(\frac13, \frac13) = \frac13 k(\frac23, \frac23) = \frac{2}{27}$ and $\frac13 k(\frac13, \frac23) = \frac{1}{27}$, twice. So $\det(I - \lambda K_3) = (1 - \frac{2\lambda}{27})^2 - (\frac{\lambda}{27})^2 = (1 - \frac{\lambda}{27})(1 - \frac{\lambda}{9})$, and for $\lambda = 1$ this is $\frac{208}{243}$. In @eq:fdet-opening-exact $\sin \frac s2 = \frac16$ gives $\sin^2 s = \frac{35}{324}$, and $\frac{\sin 3s}{3 \sin s} = 1 - \frac43 \sin^2 s = \frac{208}{243}$.
2. All entries of $K_n$ are $\frac1n$. Its rank is 1 and its trace is 1, so $\det(I - \lambda K_n) = 1 - \lambda$ for each $n$. The equation $u = \lambda \int_0^1 u$ has the constant solutions exactly for $\lambda = 1$.
3. For none. With $\lambda = -t^2$, $t > 0$, the value is $\frac{\sinh t}{t} > 1$.
:::

::: answer chk:fdet-degenerate
1. With $a = (1, x)$ and $b = (1, y)$ we get $A = \begin{bmatrix} 2 & 0 \\ 0 & \frac23 \end{bmatrix}$ and $\det(I - \lambda A) = (1 - 2\lambda)(1 - \frac23\lambda)$.
2. $\cos(x - y) = \cos x \cos y + \sin x \sin y$, and $A = \pi I$. So the determinant is $(1 - \pi\lambda)^2$. The only characteristic value is $\frac1\pi$, and the solutions are all $c_1 \cos x + c_2 \sin x$, a space of dimension 2.
3. Take $g = 1$. Multiply $u(x) - 3x \int_0^1 y \, u(y) \, dy = g(x)$ by $x$ and integrate. The left side becomes 0, so a solution needs $\int_0^1 x \, g(x) \, dx = 0$. For $g = 1$ this integral is $\frac12$.
:::

::: answer chk:fdet-alternative
1. Here $d = 2$, so it is one for $0 \le \alpha < 2$. The measure of the points with a distance less than $\rho$ is $\pi\rho^2$, so $\int_X \frac{dy}{|x - y|} = \int_0^2 \frac1\rho \, 2\pi\rho \, d\rho = 4\pi$.
2. $K^2$ has the exponent $1.5 + 1.5 - 2 = 1$, and $K^3$ has $1 + 1.5 - 2 = 0.5$. For $K^4$ the sum is $0.5 + 1.5 = 2 = d$, so each $\gamma > 0$ is an exponent, and the kernel can be infinite like a logarithm.
3. $\int_X gv = 0$ for each continuous $v$ with $v = Kv$.
:::

::: answer chk:fdet-series
1. $c_0 = 1$, $c_1 = \int_0^1 2x \, dx = 1$, and $c_2 = \iint \big( 4xy - (x + y)^2 \big) = - \iint (x - y)^2 = -\frac16$. The matrix $(x_i + x_j)$ is a sum of two matrices of rank 1, so its determinant is 0 for $n \ge 3$. Hence $D(\lambda) = 1 - \lambda - \frac{\lambda^2}{12}$.
2. For $n = 4$ the bounds are $4^2 = 16$ and $24$. For $n = 10$ they are $10^5 = 100\,000$ and $3\,628\,800$.
3. $k_h \to k$ uniformly, so this is part 3 of @thm:fdet-limit.
:::

::: answer chk:fdet-minor
1. $c_0(x, y) = xy$. The determinants of size 2 or more are 0, since the matrix has rank 1. So $D(x, y; \lambda) = xy$ and $D(\lambda) = 1 - \frac\lambda3$. For $\lambda \ne 3$ the solution is $u(x) = g(x) + \frac{3\lambda x}{3 - \lambda} \int_0^1 y \, g(y) \, dy$.
2. $\frac1\lambda \int_0^1 \sin(\omega x) \sin(\omega(1 - x)) \, dx = \frac{1}{2\lambda} \int_0^1 \big( \cos(\omega(2x - 1)) - \cos\omega \big) dx = \frac{1}{2\lambda} \big( \frac{\sin\omega}{\omega} - \cos\omega \big)$. On the other side $D'(\lambda) = \frac{1}{2\omega} \cdot \frac{\omega\cos\omega - \sin\omega}{\omega^2}$, and this is the same number with the opposite sign.
3. The matrix $(k(x_j, x_i))$ is the transpose of $(k(x_i, x_j))$ and has the same determinant. In the first minor the exchange of rows and columns also exchanges $x$ and $y$.
:::

::: answer chk:fdet-products
1. By @thm:fdet-resolvent with $\lambda = 1$ we have $(I - A)^{-1} = I + R$ with a continuous kernel. Let $B = -R$. Then $(I - A)(I - B) = I$, so $C = 0$ and $D_c(1) = 1$. The product rule gives $D_a(1) D_b(1) = 1$.
2. $K$ is self-adjoint on $L^2$, so $\lambda_0$ is real and $S = I - \lambda_0 K$ is self-adjoint. If $S^2 u = 0$, then $\lVert Su \rVert_2^2 = \langle u, S^2 u \rangle = 0$. So $N = \ker S$, and the order of the zero is the number of linearly independent solutions of $u = \lambda_0 K u$.
3. $N$ is spanned by $\cos x$ and $\sin x$, for $\lambda_0 = \frac1\pi$. The order is 2, and $D(\lambda) = (1 - \pi\lambda)^2$.
:::

::: answer chk:fdet-traces
1. $\int_0^1 k_2(x, x) \, dx = \iint k(x, y)^2 \, dx \, dy = \frac19 + \frac{2}{16} + \frac{1}{25} = \frac{497}{1800}$. On the other side $\mu_1 + \mu_2 = \frac{8}{15}$ and $\mu_1\mu_2 = \frac{1}{240}$, so $\mu_1^2 + \mu_2^2 = \frac{64}{225} - \frac{1}{120} = \frac{497}{1800}$.
2. The sum of the $\mu_j$ is $\frac12$ and the sum of the products $\mu_i\mu_j$ with $i < j$ is $\frac{1}{24}$. So $\sum_j \mu_j^2 = \frac14 - \frac{1}{12} = \frac16$.
3. The kernel has the Hölder exponent $\frac12$ and no larger one, so part 2 does not apply. The theorem gives the formula for $n \ge 3$.
:::

::: answer chk:fdet-regularized
1. $\det(I - A) = \frac12 \cdot \frac32 = \frac34$. The trace is 0, so $\det_2(I - A) = \frac34$ too. The bound is $\exp\big(\frac12 (\frac14 + 1 + \frac14)\big) = e^{3/4} = 2.117$.
2. By @thm:fdet-regularized $f(\lambda) = \det_2(I - \lambda A)$ is entire of order at most 2, and it has no zeros. So @thm:ent-hadamard gives $f = e^g$ with a polynomial $g$ of degree at most 2, and $g(0) = 0$ since $f(0) = 1$. For finite rank $f'(0) = 0$ by @eq:fdet-det2-matrix. The functions for $A_n \to A$ converge uniformly for bounded $\lambda$, so $f'(0) = 0$ for all $A$. Hence $g'(0) = 0$ and $g(\lambda) = \beta\lambda^2$.
3. By @eq:fdet-det2-product there is the extra factor $e^{-\operatorname{tr} AB}$. For the numbers $A = B = \frac12$ the product is $(\frac12 e^{1/2})^2 = \frac14 e = .6796$. But $(I - A)(I - B) = \frac14 = 1 - \frac34$ has $\det_2 = \frac14 e^{3/4} = .5293$.
:::

::: answer chk:fdet-trace-class
1. We use the rule $\operatorname{tr} AB = \operatorname{tr} BA$ of @prop:fdet-trace twice. We get $\operatorname{tr} CT = \operatorname{tr} (CA)B = \operatorname{tr} B(CA) = \operatorname{tr} (BC)A = \operatorname{tr} A(BC) = \operatorname{tr} TC$.
2. $T$ is the product of the diagonal operators with the entries $|t_n|^{1/2}$ and $t_n |t_n|^{-1/2}$ (0 for $t_n = 0$), and both are Hilbert-Schmidt operators. The finite sections in the standard basis have the determinants $\prod_{i \le n} (1 + t_i)$. By part 1 of @thm:fdet-trace-class-determinant they converge to $\det(I + T)$.
3. $S = -(I + T)^{-1} T$, since $(I + T)^{-1}(I + T - T) = (I + T)^{-1}$. It is a bounded operator times $T$, so it is of the same class. The product rule gives $\det(I + S) = \frac{1}{\det(I + T)}$.
:::

## Exercises

::: solution exr:fdet-rank-one
$c_0 = 1$ and $c_1 = \int_0^1 x^2 \, dx = \frac13$. For $n \ge 2$ the matrix $(x_i x_j)$ has rank at most 1, so $c_n = 0$. Hence $D(\lambda) = 1 - \frac\lambda3$. The only characteristic value is 3, with the solutions $u(x) = cx$.
:::

::: solution exr:fdet-x-plus-y
Take $a_1 = x$, $b_1 = 1$, $a_2 = 1$, $b_2 = y$ in @prop:fdet-degenerate. Then
$$ A = \begin{bmatrix} \frac12 & 1 \\ \frac13 & \frac12 \end{bmatrix} , \qquad D = \det(I - \lambda A) = \Big( 1 - \frac\lambda2 \Big)^2 - \frac{\lambda^2}{3} = 1 - \lambda - \frac{\lambda^2}{12} , \qquad \beta = \Big( \frac12, \frac13 \Big) . $$
For $D \ne 0$ Cramer's rule gives $c_1 = \frac1D \big( \frac12 + \frac{\lambda}{12} \big)$ and $c_2 = \frac{1}{3D}$. So
$$ u(x) = x + \lambda (c_1 x + c_2) = \frac{6(2 - \lambda) \, x + 4\lambda}{12 - 12\lambda - \lambda^2} . $$
$D = 0$ for $\lambda = -6 \pm 4\sqrt3$, about $.9282$ and $-12.9282$. In this case let $M = I - \lambda A$ and let $M'$ be its adjugate, so $M'M = D \cdot I = 0$. A solution of $Mc = \beta$ would give $M'\beta = 0$. But $M'\beta = \big( \frac12 + \frac{\lambda}{12}, \frac13 \big) \ne 0$. So there is no solution for these two $\lambda$.
:::

::: solution exr:fdet-hadamard-four
1. $HH^{\mathsf T} = 4I$, so $|\det H|^2 = 4^4$ and $|\det H| = 16$. The bound is $4^{4/2} = 16$, so there is equality.
2. If the rows are linearly dependent, the determinant is 0 and the bound is not. If they are independent, the proof gives $|\det A| = \prod_i |l_{ii}|$. This is the bound exactly when $l_{ij} = 0$ for all $j < i$, that is, when the row $i$ is a multiple of $q_i$. So equality holds exactly when the rows are orthogonal to each other.
:::

::: solution exr:fdet-volterra-transpose
1. The kernel is $k(x, y)$ for $y \le x$ and 0 for $y > x$. It is continuous for $x \ne y$ and bounded, so it has the exponent 0. The transposed equation is $v(x) = \int_x^1 k(y, x) \, v(y) \, dy$. Let $|k| \le M$ and $|v| \le C$. By induction $|v(x)| \le C \frac{M^n (1 - x)^n}{n!}$: if this holds for $n$, then $|v(x)| \le M \int_x^1 C \frac{M^n (1 - y)^n}{n!} \, dy = C \frac{M^{n+1} (1 - x)^{n+1}}{(n+1)!}$. For $n \to \infty$ we get $v = 0$.
2. The condition of part 2 is empty, so $u - Ku = g$ has a solution for each continuous $g$. By part 1 the solutions of $u = Ku$ form a space of dimension 0, so there is exactly one solution.
:::

::: solution exr:fdet-distance
1. Let $w(x) = \lambda \int_0^1 |x - y| \, u(y) \, dy$. Split the integral at $x$ and take two derivatives:
$$ w'(x) = \lambda \int_0^x u - \lambda \int_x^1 u , \qquad w''(x) = 2\lambda u(x) . $$
So $w'(0) = -\lambda\int_0^1 u$ and $w'(1) = \lambda\int_0^1 u$. Also $w(0) + w(1) = \lambda\int_0^1 (y + 1 - y) \, u(y) \, dy = w'(1)$. If $u = w$, the three equations hold. Conversely, let $u$ satisfy them. Then $q = u - w$ has $q'' = 0$, $q'(0) + q'(1) = 0$ and $q(0) + q(1) = q'(1)$. The first two make $q$ a constant, and the third one makes it 0.
2. $\lambda = 0$ is not a characteristic value. Let $c^2 = 2\lambda$ and $t = x - \frac12$. The solutions of $u'' = c^2u$ are $u = p\cosh ct + q\sinh ct$. The conditions are symmetric under $t \to -t$, so each part satisfies them.

*Odd part.* For $u = \sinh ct$ we have $u(0) + u(1) = 0$ and $u'(0) = u'(1) = c\cosh\frac c2$. Both conditions say $\cosh\frac c2 = 0$, so $c = i(2k + 1)\pi$ and $\lambda = -\frac{(2k+1)^2\pi^2}{2}$ for $k \ge 0$.

*Even part.* For $u = \cosh ct$ the first condition holds. The second one is $2\cosh\frac c2 = c\sinh\frac c2$. The operator is self-adjoint, so $\lambda$ is real, and $c$ is real or purely imaginary. For $c > 0$ the equation is $c\tanh\frac c2 = 2$. The left side increases from 0 to $\infty$, so there is one solution, $c = 2.39936$, and $\lambda = 2.878458$. For $c = i\nu$ with $\nu > 0$ the equation is $\nu\tan\frac\nu2 = -2$. The left side has the derivative $\frac{\nu + \sin\nu}{2\cos^2(\nu/2)} > 0$. It is positive in $(2k\pi, (2k + 1)\pi)$, and it increases from $-\infty$ to 0 in $((2k - 1)\pi, 2k\pi)$. So there is one solution in each interval $((2k - 1)\pi, 2k\pi)$, $k \ge 1$, and $\lambda = -\frac{\nu^2}{2}$.

So one characteristic value is positive. The negative ones begin with $-4.9348$, $-15.662$ and $-44.413$, where the first and the third are $-\frac{\pi^2}{2}$ and $-\frac{9\pi^2}{2}$.
:::

::: solution exr:fdet-min-determinant
Each function $x \mapsto \min(x, x_j)$ is 0 at 0, its slope falls from 1 to 0 at $x_j$, and it is constant after $x_j$. Let $T$ be the matrix of size $n$ with 2 on the diagonal, $-1$ beside it, and with the last diagonal entry 1 in place of 2. Then $T \cdot nK_n = \frac1n I$: in the last row this says that $k(1, x_j) - k(x_{n-1}, x_j)$ is $\frac1n$ for $j = n$ and 0 for $j < n$. So $\det(I - \lambda K_n) = \det(T - \frac{\lambda}{n^2} I) / \det T$.

Let $2 - \frac{\lambda}{n^2} = 2\cos s$, and let $d_m = \frac{\sin(m+1)s}{\sin s}$ be the determinant of size $m$ of @ex:fdet-opening. The last diagonal entry of $T - \frac{\lambda}{n^2}I$ is $2\cos s - 1$. We expand along the last row:
$$ \det \Big( T - \frac{\lambda}{n^2} I \Big) = (2\cos s - 1) \, d_{n-1} - d_{n-2} = d_n - d_{n-1} = \frac{\sin(n+1)s - \sin ns}{\sin s} = \frac{\cos\big((n + \frac12)s\big)}{\cos\frac s2} . $$
For $s = 0$ this is $\det T = 1$. As $n \to \infty$ we have $s \to 0$ and $ns \to \sqrt\lambda$, so the limit is $\cos\sqrt\lambda$. By @thm:fdet-limit it is $D(\lambda)$.
:::

::: solution exr:fdet-square-sum
*Matrices.* By @thm:spec-schur a matrix $B$ is unitarily similar to a triangular matrix with the same sum of squares of all entries and with the eigenvalues $\nu_i$ on the diagonal. So $\sum_i |\nu_i|^2 \le \sum_{i,j} |b_{ij}|^2$.

*Kernels.* Let $B_n = (h \, k(x_i, x_j))$ with $n$ nodes and the step $h = \frac{b-a}{n}$. Then
$$ \sum_i |\nu_i(B_n)|^2 \le h^2 \sum_{i,j} |k(x_i, x_j)|^2 \to \iint |k|^2 \, dx \, dy . $$
Take finitely many distinct zeros $\lambda_1, \dots, \lambda_q$ of $D$ with the orders $m_1, \dots, m_q$, and small disjoint disks around them that contain no other zeros. The functions $\det(I - \lambda B_n)$ converge to $D$ uniformly on bounded sets. By @thm:argp-hurwitz, for large $n$, they have exactly $m_j$ zeros in the disk $j$, counted with their orders. These zeros are numbers $\frac{1}{\nu_i(B_n)}$, repeated by the multiplicity of $\nu_i$. The disks can be as small as we like, so
$$ \sum_{j \le q} m_j \frac{1}{|\lambda_j|^2} \le \iint |k|^2 \, dx \, dy . $$
By @thm:fdet-multiplicity the left side is the sum of $|\mu|^2$ over the eigenvalues $\frac{1}{\lambda_j}$ with multiplicity. This holds for each finite set of zeros, so it holds for the whole sum.
:::

::: solution exr:fdet-exponential-coefficients
The coefficient of $\lambda$ is $-c_1$ with
$$ c_1 = \int_0^1 e^{x^2} dx = \sum_{j=0}^\infty \frac{1}{j! \, (2j + 1)} = 1.462652 . $$
The coefficient of $\lambda^2$ is $\frac12 c_2 = \frac12 \big( c_1^2 - \iint e^{2xy} \, dx \, dy \big)$ with
$$ \iint e^{2xy} \, dx \, dy = \sum_{j=0}^\infty \frac{2^j}{j! \, (j + 1)^2} = 1.841936 . $$
This gives $\frac12 c_2 = .148707$. So $D(\lambda) = 1 - 1.462652\,\lambda + .148707\,\lambda^2 - \cdots$ At $\lambda = \frac12$ the polynomial has the value $.305851$, and $D(\frac12) = .305786$. The difference is about $6.5 \cdot 10^{-5}$.
:::

::: solution exr:fdet-two-intervals
1. Put $u(x) = u_1(x)$ on $[0, 1]$ and $u(x) = u_2(x - 2)$ on $[2, 3]$. Let $k(x, y)$ be $k_{pq}$ at the shifted points if $x$ is in the interval $p$ and $y$ in the interval $q$. This $k$ is continuous on $X \times X$, and the system is $u - \lambda K u = g$. The determinant is the series @eq:fdet-series with integrals over $X$:
$$ D(\lambda) = \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} \sum_{p_1, \dots, p_n = 1}^{2} \int_0^1 \!\! \cdots \! \int_0^1 \det \big( k_{p_i p_j}(x_i, x_j) \big)_{i,j \le n} \, dx_1 \cdots dx_n . $$
The proof of @thm:fdet-limit uses Hadamard's inequality, a rule for the set (take one on each interval), and the approximation by polynomials on the compact set $X^m \subseteq \mathbb{R}^m$. The proofs of @thm:fdet-resolvent and @thm:fdet-zeros use only determinants and integrals. Nothing depends on the shape of $X$.
2. With a rule of $n$ nodes and the weight $h = \frac1n$ on each interval, let $B = (h \, k_{12}(x_i, x_j))$ and $C = (h \, k_{21}(x_i, x_j))$. Then
$$ \begin{bmatrix} I & -\lambda B \\ -\lambda C & I \end{bmatrix} \begin{bmatrix} I & 0 \\ \lambda C & I \end{bmatrix} = \begin{bmatrix} I - \lambda^2 BC & -\lambda B \\ 0 & I \end{bmatrix} , $$
so the matrix of the system has the determinant $\det(I - \lambda^2 BC)$. The entries of $BC$ are $h \, l_n(x_i, x_j)$ with $l_n(x, y) = h \sum_r k_{12}(x, x_r) \, k_{21}(x_r, y)$, and $l_n \to l$ uniformly. By part 2 of @thm:fdet-limit the limit is $D_l(\lambda^2)$.
3. $l(x, y) = \int_0^1 xz \, dz = \frac x2$, so $D_l(\mu) = 1 - \mu\int_0^1 \frac x2 \, dx = 1 - \frac\mu4$. The determinant is $1 - \frac{\lambda^2}{4}$, and the characteristic values are $2$ and $-2$.
:::

::: solution exr:fdet-weak-hs
1. We have $|k|^2 \le M^2|x - y|^{-2\alpha}$. By symmetry and with $t = y - x$
$$ \iint |x - y|^{-2\alpha} \, dx \, dy = 2\int_0^1 (1 - t) \, t^{-2\alpha} \, dt = \frac{2}{(1 - 2\alpha)(2 - 2\alpha)} < \infty . $$
So $k \in L^2$, and $K$ is a Hilbert-Schmidt operator by @thm:cst-hilbert-schmidt-kernel.
2. For $\alpha = \frac12$ the integral is $2\int_0^1 \frac{1 - t}{t} \, dt = \infty$.
3. The square of the norm is $\iint \log^2|x - y| \, dx \, dy = 2\int_0^1 (1 - t)\log^2 t \, dt = 2\big( 2 - \frac14 \big) = \frac72$. So the norm is $\sqrt{7/2} = 1.8708$.
:::

::: solution exr:fdet-ab-ba
Take the nodes with the step $h$, and $A_n = (h \, a(x_i, x_j))$, $B_n = (h \, b(x_i, x_j))$. The entries of $A_nB_n$ are $h \, l_n(x_i, x_j)$ with $l_n(x, y) = h\sum_r a(x, x_r) \, b(x_r, y)$, and $l_n \to l$ uniformly. So $\det(I - \lambda A_nB_n) \to D_l(\lambda)$ by part 2 of @thm:fdet-limit. In the same way $\det(I - \lambda B_nA_n) \to D_m(\lambda)$. By @lem:fdet-sylvester the two matrix determinants are equal, so $D_l = D_m$.

The zeros and their orders are equal. By @thm:fdet-multiplicity $AB$ and $BA$ have the same nonzero eigenvalues with the same multiplicities.
:::

::: solution exr:fdet-fourth-powers
Since $k(x, y) = k(y, x)$, we have
$$ \int_0^1 k_2(x, x) \, dx = \iint k(x, y)^2 \, dx \, dy = 2\int_0^1 (1 - y)^2 \int_0^y x^2 \, dx \, dy = \frac23\int_0^1 y^3(1 - y)^2 \, dy = \frac23 \cdot \frac{1}{60} = \frac{1}{90} . $$
The kernel is Lipschitz, so @eq:fdet-trace-formula holds for $n = 2$. The eigenvalues are $\frac{1}{n^2\pi^2}$, so $\sum_n \frac{1}{n^4\pi^4} = \frac{1}{90}$ and $\sum_n \frac{1}{n^4} = \frac{\pi^4}{90}$.

From $D(\lambda) = 1 - \frac\lambda6 + \frac{\lambda^2}{120} - \cdots = \prod_j (1 - \lambda\mu_j)$ we read $\sum_j \mu_j = \frac16$ and $\sum_{i<j} \mu_i\mu_j = \frac{1}{120}$. So $\sum_j \mu_j^2 = \frac{1}{36} - \frac{1}{60} = \frac{1}{90}$.
:::

::: solution exr:fdet-gauss-kernel
1. The values for 2, 4, 6 and 8 nodes are $.121646$, $.117047689$, $.117043444278$ and $.117043442863$. With more nodes the last one does not change in 12 digits. The errors are about $5 \cdot 10^{-3}$, $4 \cdot 10^{-6}$, $1 \cdot 10^{-9}$ and $2 \cdot 10^{-13}$.
2. The function `Zero` with 8 or 16 nodes gives $1.15628100$ and $7.92276100$.
3. The sums give $.115977$ for $n = 8$ and $.116778$ for $n = 16$. The errors are $1.1 \cdot 10^{-3}$ and $2.7 \cdot 10^{-4}$. If $n$ doubles, the error is only divided by 4. The rule of Gauss with $n$ nodes is exact for polynomials of degree less than $2n$, and the kernel is close to such polynomials already for small $n$.
:::

::: solution exr:fdet-lean
Part 1 multiplies the block matrix with a triangular one in two orders. Part 2 takes $A_{ir} = -\lambda \, a_r(x_i)$ and $B_{rj} = b_r(x_j) \, w_j$. The names $A$ and $B$ in the listing are these matrices, and $z$ is $\lambda$.

```lean
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Analysis.Complex.Basic

open Matrix

theorem det_two_orders {m n : Type*} [Fintype m] [DecidableEq m]
    [Fintype n] [DecidableEq n] (A : Matrix m n ℂ) (B : Matrix n m ℂ) :
    (1 + A * B).det = (1 + B * A).det := by
  have h1 : fromBlocks 1 (-A) B 1 * fromBlocks 1 A 0 1
      = fromBlocks 1 0 B (1 + B * A) := by
    simp [fromBlocks_multiply, add_comm]
  have h2 : fromBlocks 1 A 0 1 * fromBlocks 1 (-A) B 1
      = fromBlocks (1 + A * B) 0 B 1 := by
    simp [fromBlocks_multiply]
  have e1 := congrArg det h1
  have e2 := congrArg det h2
  simp only [det_mul, det_fromBlocks_zero₂₁, det_fromBlocks_zero₁₂,
    det_one, one_mul, mul_one] at e1 e2
  rw [← e2, ← e1]

theorem det_degenerate {n N : ℕ} (a b : Fin N → ℝ → ℂ)
    (x : Fin n → ℝ) (w : Fin n → ℂ) (z : ℂ) :
    (1 - z • (of fun i j => (∑ r, a r (x i) * b r (x j)) * w j)).det =
      (1 - z • (of fun r s => ∑ i, w i * b r (x i) * a s (x i))).det := by
  let A : Matrix (Fin n) (Fin N) ℂ := of fun i r => -z * a r (x i)
  let B : Matrix (Fin N) (Fin n) ℂ := of fun r j => b r (x j) * w j
  have h1 : 1 - z • (of fun i j => (∑ r, a r (x i) * b r (x j)) * w j)
      = 1 + A * B := by
    rw [sub_eq_add_neg]
    refine congrArg _ (Matrix.ext fun i j => ?_)
    simp only [A, B, Matrix.neg_apply, Matrix.smul_apply, Matrix.of_apply,
      Matrix.mul_apply, smul_eq_mul, Finset.sum_mul, Finset.mul_sum,
      ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun r _ => by ring
  have h2 : 1 - z • (of fun r s => ∑ i, w i * b r (x i) * a s (x i))
      = 1 + B * A := by
    rw [sub_eq_add_neg]
    refine congrArg _ (Matrix.ext fun r s => ?_)
    simp only [A, B, Matrix.neg_apply, Matrix.smul_apply, Matrix.of_apply,
      Matrix.mul_apply, smul_eq_mul, Finset.mul_sum,
      ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [h1, h2, det_two_orders]
```
:::

::: solution exr:fdet-real-kernel
1. Let $u = u_1 + iu_2$ with real $u_1, u_2$. Since $k$ is real, $Ku_1$ and $Ku_2$ are the real and the imaginary part of $Ku$. So $u = Ku$ exactly when $u_1 = Ku_1$ and $u_2 = Ku_2$. Take a basis of the space of solutions. The real and imaginary parts of its members are solutions and span the space, so one can choose a basis from them. The same holds for the solutions of $v = K^{\mathsf T}v$. The number $\int gv$ is linear in $v$. So it is 0 for all solutions $v$ if it is 0 for the members of a real basis, and $g$ may be complex.
2. Let $u = u_1 + iu_2$ and $g = g_1 + ig_2$. The real and the imaginary part of $u - \lambda Ku = g$ are
$$ u_1 - \lambda_1 Ku_1 + \lambda_2 Ku_2 = g_1 , \qquad u_2 - \lambda_2 Ku_1 - \lambda_1 Ku_2 = g_2 . $$
With nodes and the step $h$, let $B = (h \, k(x_i, x_j))$. The matrix of the system is $M = \begin{bmatrix} I - \lambda_1 B & \lambda_2 B \\ -\lambda_2 B & I - \lambda_1 B \end{bmatrix}$. With $J = \begin{bmatrix} I & iI \\ I & -iI \end{bmatrix}$ one computes
$$ JM = \begin{bmatrix} I - \lambda B & 0 \\ 0 & I - \bar\lambda B \end{bmatrix} J . $$
$J$ is invertible, so $\det M = \det(I - \lambda B) \det(I - \bar\lambda B)$. In the limit the determinant of the system is $D(\lambda) \, D(\bar\lambda)$. The coefficients $c_n$ of $D$ are real, so $D(\bar\lambda) = \overline{D(\lambda)}$, and the product is $|D(\lambda)|^2$.
:::

::: solution exr:fdet-step
1. Let $M = \max(1, |c|)$. Hadamard's inequality gives $|c_n| \le M^n n^{n/2}$, so the series converges as in @thm:fdet-limit. For $x_1 < \dots < x_n$ the matrix $(k(x_i, x_j))$ is lower triangular with $c$ on the diagonal, so its determinant is $c^n$. Another order of the points gives the same number. Points with $x_i = x_j$ for some $i \ne j$ form a set of measure 0. So $c_n = c^n$ and $D(\lambda) = \sum_n \frac{(-\lambda c)^n}{n!} = e^{-c\lambda}$.
2. An equation $u = \lambda Ku$ is $u(x) = \lambda\int_0^x u$, so $u' = \lambda u$ and $u(0) = 0$, and $u = 0$. The theorem is for continuous kernels, and this kernel has a jump. So nothing says that $c = \int k(x, x) \, dx$ is the sum of the eigenvalues, which is 0. For the basis we get
$$ \langle e_0, Ke_0 \rangle = \int_0^1 x \, dx = \frac12 , \qquad \langle e_n, Ke_n \rangle = \int_0^1 \!\! \int_0^x e^{-2\pi in(x - y)} \, dy \, dx = \frac{1}{2\pi in} \quad (n \ne 0) . $$
The terms $n$ and $-n$ cancel, so the sum is $\frac12$. It does not converge absolutely. By @prop:fdet-trace $K$ is not a product of two Hilbert-Schmidt operators, and Lidskii's theorem does not apply either. The number $\frac12$ is the mean of the two values 0 and 1 beside the diagonal.
3. $K$ has a kernel in $L^2$ and no eigenvalue except possibly 0. So $\det_2(I - \lambda K) = e^{\beta\lambda^2}$ by part 2 of @chk:fdet-regularized. For finite rank the coefficient of $\lambda^2$ is $-\frac12\operatorname{tr} A^2$, by @eq:fdet-det2-matrix and $(1 - z)e^z = 1 - \frac{z^2}{2} - \cdots$. By continuity $\beta = -\frac12\operatorname{tr} K^2$, and by @exr:fdet-det2-product this is $-\frac12\iint k(x, y) \, k(y, x) \, dx \, dy = 0$. So $\det_2(I - \lambda K) = 1$. Also $D(\lambda) \, e^{\lambda c} = 1$ for each $c$. The wrong choice on the diagonal cancels.
:::

::: solution exr:fdet-det2-product
1. For finite rank this is @eq:fdet-det2-product with $C = A + B - AB$. Let $A_n \to A$ and $B_n \to B$ in the Hilbert-Schmidt norm, with finite rank. Then $C_n \to C$, and the three regularized determinants converge by @thm:fdet-regularized. By @prop:fdet-trace
$$ |\operatorname{tr} A_nB_n - \operatorname{tr} AB| \le \lVert A_n - A \rVert_{\mathrm{HS}} \lVert B_n \rVert_{\mathrm{HS}} + \lVert A \rVert_{\mathrm{HS}} \lVert B_n - B \rVert_{\mathrm{HS}} \to 0 . $$
2. By the proof of @prop:fdet-trace $\operatorname{tr} AB = \sum_n \langle A^*e_n, Be_n \rangle$. This is the inner product of $A^*$ and $B$ that belongs to the Hilbert-Schmidt norm. This norm is the norm of the kernel in $L^2$, and a norm determines its inner product. The kernel of $A^*$ is $\overline{a(y, x)}$. So $\operatorname{tr} AB = \iint a(y, x) \, b(x, y) \, dx \, dy$, and the names $x$ and $y$ may be exchanged.
3. Put $B = -A$ in part 1. Then $(I - A)(I + A) = I - A^2$ and $-\operatorname{tr} AB = \operatorname{tr} A^2$. So $\det_2(I - A^2) = \det_2(I - A) \det_2(I + A) \, e^{\operatorname{tr} A^2}$. Now $T = -A^2$ is a product of two Hilbert-Schmidt operators, and @def:fdet-trace-class-determinant gives $\det(I - A^2) = \det_2(I - A^2) \, e^{-\operatorname{tr} A^2}$.
:::

::: solution exr:fdet-derivative
1. By @thm:fdet-multiplicity the space $N$ has dimension 1. It contains $\ker(I - \lambda_0K) \ne 0$, so both are the multiples of $u$. In the proof of @thm:fdet-multiplicity $C[a, b] = N \oplus R$ with $R = \operatorname{ran}(I - \lambda_0K)^p$, so $R$ has the codimension $\dim N = 1$. It lies in $\operatorname{ran}(I - \lambda_0K)$, whose codimension is $\dim\ker(I - \lambda_0K) = 1$ by @prop:fred-solvability. So $R = \operatorname{ran}(I - \lambda_0K)$. Since $u \ne 0$ is in $N$, we have $u \notin R$. By @thm:fdet-alternative the solutions of the transposed equation are the multiples of $v$, and $R$ is the set of all $g$ with $\int gv = 0$. So $\int uv \ne 0$.
2. Let $F(\lambda, t) = D_{k_t}(\lambda)$. Each term of its series is a polynomial in $\lambda$ and $t$, and by Hadamard's inequality the series converges uniformly for bounded $\lambda$ and $t$. So $F$ is continuous, and it is holomorphic in each variable. Choose a circle $\Gamma$ around $\lambda_0$ such that $\lambda_0$ is the only zero of $F(\cdot, 0)$ on and inside $\Gamma$. For small $|t|$ the function $F(\cdot, t)$ has no zero on $\Gamma$. It has exactly one zero $\lambda(t)$ inside by @thm:argp-hurwitz. The residue theorem gives
$$ \lambda(t) = \frac{1}{2\pi i}\oint_\Gamma \lambda \, \frac{\partial_\lambda F(\lambda, t)}{F(\lambda, t)} \, d\lambda . $$
The integrand is continuous in $(\lambda, t)$ and holomorphic in $t$, so $\lambda(t)$ is holomorphic.
3. Write $D_t(x, y; \lambda)$ for the first minor of $k_t$. In the proof of @thm:fdet-zeros $p \le m - 1 = 0$, so $D_0(x, y; \lambda_0)$ is not identically 0 as a function of $x$ and $y$. Fix $y$ such that $u_0(x) = D_0(x, y; \lambda_0)$ is not the zero function, and let $u_t(x) = D_t(x, y; \lambda(t))$. By @eq:fdet-minor and $D_{k_t}(\lambda(t)) = 0$ we have $u_t = \lambda(t)K_tu_t$. The series of the first minor converges uniformly for small $t$, so $u_t \to u_0$ uniformly. The function $u_0$ is a multiple of $u$, and the claim does not change if we multiply $u$ by a constant. So let $u_0 = u$. Multiply $u_t = \lambda(t)(K + tH)u_t$ by $v$ and integrate. Since $\int (Ku_t)v = \int u_t \, K^{\mathsf T}v = \frac{1}{\lambda_0}\int u_tv$, we get
$$ \Big( 1 - \frac{\lambda(t)}{\lambda_0} \Big)\int u_tv = t \, \lambda(t)\int (Hu_t) \, v , \qquad \frac{\lambda(t) - \lambda_0}{t} = - \lambda_0\lambda(t) \, \frac{\int (Hu_t) \, v}{\int u_tv} . $$
Let $t \to 0$.
4. $\lambda_0 = 3$ and $u = v = x$, so $\lambda'(0) = -9 \, \frac{(1/2)^2}{1/3} = -\frac{27}{4}$. Direct: $k_t(x, y) = xy + t$ has the determinant $(1 - \frac\lambda3)(1 - \lambda t) - \frac{\lambda^2t}{4}$. Take the derivative in $t$ at $t = 0$ and $\lambda = 3$: $-\frac13\lambda'(0) - \frac94 = 0$.
:::

::: solution exr:fdet-circle-kernel
1. By induction the degree of $z^{2^j}Q_j$ is $2^{j+1} - 1$, and its lowest power is $z^{2^j}$. So the terms of $P_j$ and $\pm z^{2^j}Q_j$ do not overlap, and all coefficients are $\pm 1$. For $|z| = 1$ we have $|p + q|^2 + |p - q|^2 = 2|p|^2 + 2|q|^2$, so $|P_{j+1}|^2 + |Q_{j+1}|^2 = 2(|P_j|^2 + |Q_j|^2)$, which begins with 2 for $j = 0$.
2. By part 1 $|P_j(e^{it})| \le 2^{(j+1)/2}$. So the term $j$ has size at most $\sqrt2 \, j^{-2}$, and the series converges uniformly. The function $e$ is continuous with period $2\pi$.
3. The term $j$ contains the frequencies $2^j, \dots, 2^{j+1} - 1$, and different $j$ have different frequencies. We may integrate the series term by term. So the Fourier coefficient $\hat e(n) = \frac{1}{2\pi}\int_0^{2\pi} e(t) \, e^{-int} \, dt$ is $\pm j^{-2} \, 2^{-j/2}$ for $2^j \le n < 2^{j+1}$ with $j \ge 1$, and 0 for all other $n$. For $u(y) = e^{iny}$
$$ \int_0^{2\pi} e(x - y) \, e^{iny} \, dy = e^{inx}\int_0^{2\pi} e(t) \, e^{-int} \, dt = 2\pi \, \hat e(n) \, e^{inx} . $$
The functions $e^{inx}$ are a complete orthogonal system, so the nonzero eigenvalues are the nonzero numbers $2\pi\hat e(n)$, and each occurs for as many $n$ as its multiplicity. There are $2^j$ numbers $n$ for each $j$, so
$$ \sum_n |\mu_n| = 2\pi\sum_{j \ge 1} 2^j \, \frac{2^{-j/2}}{j^2} = 2\pi\sum_{j \ge 1} \frac{2^{j/2}}{j^2} = \infty . $$
The sum of the squares is $4\pi^2\sum_j j^{-4}$, and this is finite, as @exr:fdet-square-sum says.
:::
