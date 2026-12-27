---
title: Solutions
---

## Check yourself

::: answer chk:hske-opening
1. We need $(n - \frac12)^2 \pi^2 > 1000$, so $n - \frac12 > 10.07$. The first such $n$ is 11.
2. The error in $f$ is $10^{-6} / s_4 = 10^{-6} / (3.69 \cdot 10^{-4}) = 0.0027$.
3. $(K f)(x) = x \int_0^1 y f(y) \, dy$, so all functions $K f$ are multiples of $x$. For $f = x$ the integral is $\frac13$. So $\frac13$ is the only nonzero eigenvalue.
:::

::: answer chk:hske-expansion
1. The kernel is $1 \cdot 1$, and the constant 1 has the norm 1. So there is one singular value $s_1 = 1$, with $e_1 = \tilde e_1 = 1$.
2. $s = 2$, $e_n = e$ and $\tilde e_n = -e$, since $K e = -2 e = 2 \cdot (-e)$.
3. Both, since $\min q = \max q = c$. So $\lambda_n = n^2 \pi^2 + c$.
:::

::: answer chk:hske-schmidt
1. In $L^2$ the error is $\big( \sum_{n \ge 2} s_n^2 \big)^{1/2} = 0.0491$. The sum of all $s_n^2$ is $\lVert k \rVert^2 = \frac16$, so it is also $\big( \frac16 - \frac{16}{\pi^4} \big)^{1/2}$. In the operator norm the error is $s_2 = \frac{4}{9 \pi^2} = 0.0450$.
2. Use part 3 with $A = B = T$ and $m = n$.
3. Part 2 with $A = K_1$, $B = K_2$, $m = 3$ and $n - 1$ for $n$ gives $s_{n+3}(K) \le s_4(K_1) + s_n(K_2) = s_n(K_2)$.
:::

::: answer chk:hske-smooth
1. For fixed $y$ the function $\min(x, y)$ is absolutely continuous in $x$, with the derivative 1 for $x < y$ and 0 for $x > y$. So $r = 1$ is possible and $n^{3/2} s_n \to 0$. This derivative jumps, so $r = 2$ is not possible. The exact values $\frac{1}{(n - \frac12)^2 \pi^2}$ fall faster, like $n^{-2}$.
2. Each derivative in $x$ of the order $r$ is at most $|b(y)|$ in modulus, and so it is in $L^2$. So $n^r s_n \to 0$ for every $r$. It does not matter that $b$ is not smooth.
3. The rank of $P$ is at most $r$, so $s_{r+1}(P) = 0$. Then part 2 of @lem:hske-approximation-numbers gives $s_{r+j}(K) \le s_j(V^r D)$.
:::

::: answer chk:hske-analytic
1. The half axes are $\frac12 (2 + \frac12) = 1.25$ and $\frac12 (2 - \frac12) = 0.75$. So $1.2$ lies in $E_2$, and $1.3$ and $0.8 i$ do not.
2. The pole in $x$ is at $y + 2 \in [2, 3]$. If the half axis $\frac12 (\rho + \frac1\rho)$ is less than 2, that is $\rho < 2 + \sqrt3 = 3.73$, then the kernel is bounded on $E_\rho$ by one constant for all $y$, and the theorem applies. For $\rho = 2 + \sqrt3$ the point 2 is on the edge of $E_\rho$. So $M(y) \ge \frac1y$, and $M$ is not in $L^2[0, 1]$. For larger $\rho$ the pole is in $E_\rho$ for small $y$. So the answer is $\rho < 2 + \sqrt3$.
3. The kernel is a sum of 6 products $x^j b_j(y)$. So its rank is at most 6, and $s_n = 0$ for $n \ge 7$.
:::

::: answer chk:hske-weyl
1. If there is an eigenvalue $\mu \ne 0$, then $|\mu_1|$ is the spectral radius, since all nonzero points of the spectrum are eigenvalues. And $s_1 = \lVert T \rVert$.
2. By @thm:hske-smooth with $r = 2$ we have $n^{5/2} s_n \to 0$. So $s_n \le C n^{-5/2}$, and @cor:hske-weyl-sums gives $|\mu_n| \le C e^{5/2} n^{-5/2}$.
3. $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ has $\mu_1 = \mu_2 = 1$ and $s_1 s_2 = |\det A| = 1$. Since $s_1^2 + s_2^2 = 3$, the two singular values are different. So $s_1 > 1 > s_2$.
:::

::: answer chk:hske-picard
1. $(K f)(x) = x \int_0^1 y f(y) \, dy$. So there is a solution exactly for $g = c x$. The space $N(K)^\perp$ consists of the multiples of $y$, and $f^\dagger(y) = 3 c y$, since $\int_0^1 y \cdot 3 c y \, dy = c$.
2. The error is $\sum_{n \le 5} \frac{\delta_n}{s_n} e_n$ with $\sum |\delta_n|^2 \le 10^{-6}$. Its norm is at most $\frac{10^{-3}}{s_5} = 0.032$, and an error in the direction $\tilde e_5$ reaches this.
3. Both are false. The sum in @eq:hske-picard is finite, so there is a solution for each $g \perp N(K^*)$. If $s_N$ is the last singular value, then $\lVert f \rVert \le \frac{1}{s_N} \lVert K f \rVert$ for all $f \in N(K)^\perp$.
:::

::: answer chk:hske-tikhonov
1. Here $s_1 = 1$ and $e_1 = \tilde e_1 = 1$. So $f_\alpha = \frac{1}{1 + \alpha}$, and this tends to 1.
2. Yes: $\delta^{1/2} \to 0$ and $\delta^2 / \alpha = \delta^{3/2} \to 0$. The bound is $\frac12 \delta^{3/4} + \frac12 \lVert w \rVert \, \delta^{1/4}$. So the rate is $\delta^{1/4}$, slower than $\delta^{1/2}$ for $\alpha = \delta$.
3. No. The function $(V^* w)(y) = \int_y^1 w(x) \, dx$ is continuous and is 0 at $y = 1$.
:::

::: answer chk:hske-jentzsch
1. For $f = 1$ we have $1 \le (K 1)(x) \le 2$. So part 1 of @prop:hske-iteration gives $1 \le \rho \le 2$.
2. The operator is self-adjoint, so $\mu$ is real, and the real and the imaginary part of an eigenfunction satisfy the same equation. Let $w \ne 0$ be a real eigenfunction. If $w \ge 0$ or $-w \ge 0$, then $\mu = \rho$ by part 3 of @thm:hske-jentzsch. So $w$ has positive and negative values.
3. In two places. A continuous function that is not negative and has the integral 0 is 0 everywhere. This gives $K |w| = \rho |w|$. And two continuous functions that are equal almost everywhere are equal everywhere. This gives $w = \zeta |w|$ at each point.
:::

## Exercises

::: solution exr:hske-sum
1. $(K f)(x) = x \int f + \int y f(y) \, dy$, so an eigenfunction for $\mu \ne 0$ has the form $u = a + bx$. Then $\int u = a + \frac b2$ and $\int y u = \frac a2 + \frac b3$, and $K u = \mu u$ says
$$ \mu a = \frac a2 + \frac b3 , \qquad \mu b = a + \frac b2 . $$
A solution other than 0 exists if $(\mu - \frac12)^2 = \frac13$. So $\mu = \frac12 \pm \frac{1}{\sqrt3}$, that is $1.0774$ and $-0.0774$. The kernel is symmetric, so the singular values are the moduli $s_1 = \frac{1}{\sqrt3} + \frac12 = 1.0774$ and $s_2 = \frac{1}{\sqrt3} - \frac12 = 0.0774$.
2. $s_1^2 + s_2^2 = 2 \big( \frac14 + \frac13 \big) = \frac76$, and $\int_0^1 \int_0^1 (x^2 + 2xy + y^2) \, dx \, dy = \frac13 + \frac12 + \frac13 = \frac76$.
:::

::: solution exr:hske-bridge
1. By step 2 of the proof of @prop:hske-potential, the operator $G$ with this kernel is the inverse of $u \mapsto -u''$ with $u(0) = u(1) = 0$. So its eigenfunctions are $e_n = \sqrt2 \sin n \pi x$, with the eigenvalues $\frac{1}{n^2 \pi^2}$, and
$$ \min(x, y) - xy = \sum_{n=1}^\infty \frac{2}{n^2 \pi^2} \sin n\pi x \, \sin n\pi y . $$
This holds in $L^2([0, 1]^2)$ by @eq:hske-hermitian. The terms are at most $\frac{2}{n^2 \pi^2}$ in absolute value, so the series converges uniformly, and its sum is continuous. Two continuous functions that are equal almost everywhere are equal at each point.
2. The left side is $\frac12 - \frac14 = \frac14$. On the right $\sin^2 \frac{n\pi}{2}$ is 1 for odd $n$ and 0 for even $n$. So $\frac14 = \frac{2}{\pi^2} \sum_{n \text{ odd}} \frac{1}{n^2}$, and $\sum_{m \ge 1} \frac{1}{(2m - 1)^2} = \frac{\pi^2}{8}$.
:::

::: solution exr:hske-cosine
1. $\cos(x - y) = \cos x \cos y + \sin x \sin y$. The functions $\cos$ and $\sin$ are linearly independent on each interval of positive length, so the rank is 2.
2. On $[0, 2\pi]$ the functions $\frac{\cos x}{\sqrt\pi}$ and $\frac{\sin x}{\sqrt\pi}$ are orthonormal. So the formula in part 1 is a singular value expansion with $s_1 = s_2 = \pi$ (part 2 of @prop:hske-kernel-expansion).
3. For each $\theta \in [0, \pi)$
$$ \cos(x - y) = \cos(x - \theta) \cos(y - \theta) + \sin(x - \theta) \sin(y - \theta) , $$
and the two products have the norm $\pi$. So the first product is a kernel of rank 1 with the error $\pi = s_2$, and by @thm:hske-schmidt no kernel of rank 1 is better. Different $\theta$ give different kernels. This does not contradict the uniqueness in the theorem, since $s_1 = s_2$.
:::

::: solution exr:hske-gram
1. $V$ has the kernel $v(x, y) = 1$ for $y < x$ and 0 for $y > x$. So $V^* V$ has the kernel
$$ \int_0^1 v(x, y) v(x, z) \, dx = \int_{\max(y, z)}^1 dx = 1 - \max(y, z) , $$
and $V V^*$ has the kernel $\int_0^1 v(x, y) v(z, y) \, dy = \min(x, z)$.
2. $\int_0^1 (1 - x) \, dx = \frac12$ and $\int_0^1 x \, dx = \frac12$. Both numbers are $\int_0^1 \int_0^1 |v(x, y)|^2 \, dx \, dy = \sum s_n^2$. For $V^* V$ we integrate first over $x$, for $V V^*$ first over $y$.
:::

::: solution exr:hske-min-error
1. By @thm:hske-schmidt $E_N^2 = \frac{1}{\pi^4} \sum_{n > N} (n - \frac12)^{-4}$. The function $x^{-4}$ is convex, so its value at the middle of an interval is at most its mean over the interval. Hence
$$ \sum_{n > N} \Big( n - \frac12 \Big)^{-4} \le \int_N^\infty x^{-4} \, dx = \frac{1}{3 N^3} . $$
The function falls, so $(n - \frac12)^{-4} \ge \int_{n - 1/2}^{n + 1/2} x^{-4} \, dx$, and the sum is at least $\int_{N + 1/2}^\infty x^{-4} \, dx = \frac{1}{3 (N + \frac12)^3}$.
2. For $N = 1507$ the upper bound is $0.99993 \cdot 10^{-6}$. For $N = 1506$ the lower bound is $1.000428 \cdot 10^{-6}$. The error $E_N$ falls with $N$.
:::

::: solution exr:hske-circle
1. Let $\varphi_n(x) = e^{2\pi i n x}$. These functions are a complete orthonormal system of $L^2[0, 1]$, and $k \in L^2([0, 1]^2)$ since $\int_0^1 \int_0^1 |c(x - y)|^2 \, dx \, dy = \lVert c \rVert^2$. With $t = x - y$ and the period 1,
$$ (K \varphi_n)(x) = \int_0^1 c(t) e^{2\pi i n (x - t)} \, dt = \hat c(n) \varphi_n(x) . $$
If $K f = \mu f$ with $\mu \ne 0$ and $f \ne 0$, then $(\hat c(n) - \mu) \langle \varphi_n, f \rangle = 0$ for all $n$, and some $\langle \varphi_n, f \rangle$ is not 0. So $\mu$ is one of the $\hat c(n)$. Write $\hat c(n) = |\hat c(n)| \zeta_n$ with $|\zeta_n| = 1$. Then
$$ k(x, y) = \sum_{\hat c(n) \ne 0} |\hat c(n)| \cdot \zeta_n \varphi_n(x) \cdot \overline{\varphi_n(y)} $$
in $L^2$, because both sides belong to the same operator. The functions $\zeta_n \varphi_n$ are orthonormal. So part 2 of @prop:hske-kernel-expansion gives the singular values.
2. $K$ is diagonal in the system $(\varphi_n)$. So it is self-adjoint if and only if all $\hat c(n)$ are real. This means $c(-t) = \overline{c(t)}$ for almost every $t$.
3. Partial integration gives $\hat c(n) = \frac{i}{2\pi n}$ for $n \ne 0$, and $\hat c(0) = 0$. So $s_{2m-1} = s_{2m} = \frac{1}{2\pi m}$, and $n s_n \to \frac1\pi$. On the square $k(x, y) = x - y + \frac12$ for $y > x$ and $x - y - \frac12$ for $y < x$. So the jump is $-1$, and @eq:hske-jump with $r = 0$, $a = -1$ and $b = 1$ also gives $\frac1\pi$.
:::

::: solution exr:hske-abs
1. Put $x = 2x' - 1$ and $y = 2y' - 1$. The map $f \mapsto \sqrt2 f(2x' - 1)$ from $L^2[-1, 1]$ to $L^2[0, 1]$ is unitary, and it takes $K$ to the operator with the kernel $2 |2x' - 2y'| = 4 |x' - y'|$ on $[0, 1]^2$. This has the same singular values. For each $y'$ the function $x' \mapsto 4|x' - y'|$ is absolutely continuous, and its derivative is $4$ or $-4$. So the theorem with $r = 1$ applies.
2. $W^2$ has the kernel $(x - y)_+$. So $K = 2 W^2 - R$, where $R$ has the kernel $x - y$ and the rank 2. The map of part 1 takes $W$ to $2V$, so $s_n(W) = \frac{2}{(n - \frac12) \pi}$. Now $2n + 1 = 2 + (2n - 2) + 1$, and part 2 of @lem:hske-approximation-numbers with $s_3(R) = 0$, and then part 3 with $n - 1$ for both numbers, give
$$ s_{2n+1}(K) \le s_{2n-1}(2 W^2) \le 2 s_n(W)^2 = \frac{8}{(n - \frac12)^2 \pi^2} . $$
:::

::: solution exr:hske-equality
1. A normal matrix has the form $A = U D U^*$ with a unitary $U$ and a diagonal $D$. So $A^* A = U |D|^2 U^*$, and the singular values are $|\mu_1| \ge |\mu_2| \ge \cdots$. The products are equal.
2. The singular values of the block $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ satisfy $s^2 + s'^2 = 3$ and $s s' = 1$, so $s = \frac{\sqrt5 + 1}{2} = 1.618$ and $s' = \frac{\sqrt5 - 1}{2} = 0.618$. The matrix $A$ has the singular values $s$, $s'$ and $c$, and the eigenvalues 1, 1 and $c$. For $n = 2$ the left side of @eq:hske-weyl is 1, and the right side is $s \cdot \max(s', c)$. This is 1 exactly for $c \le \frac{\sqrt5 - 1}{2}$. The matrix is not normal: the first entry of $A A^*$ is 2, and the first entry of $A^* A$ is 1. So equality for one $n$ does not make a matrix normal.
:::

::: solution exr:hske-picard-volterra
1. $(V^* h)(y) = \int_y^1 h(x) \, dx$. If this is 0 for all $y$, then $h = 0$ almost everywhere. So $N(V^*) = \{0\}$, and @thm:hske-picard says that the sum is finite if and only if $V f = g$ has a solution $f \in L^2[0, 1]$. By the fundamental theorem for absolutely continuous functions (@thm:ldiff-ftc) this means that $g$ is equal almost everywhere to an absolutely continuous function with $g(0) = 0$ and $g' = f \in L^2[0, 1]$. Also $N(V) = \{0\}$. So the solution is $f^\dagger = g'$, and the sum is $\lVert f^\dagger \rVert^2 = \int_0^1 |g'|^2$.
2. For $g = 1$ we have $\langle \tilde e_n, g \rangle = \sqrt2 \, \frac{1 - \cos \omega_n}{\omega_n} = \frac{\sqrt2}{\omega_n}$. So each term of the sum is 2, and the sum is infinite: $g(0) \ne 0$. For $g = x$ partial integration gives $\langle \tilde e_n, g \rangle = \sqrt2 \, \frac{\sin \omega_n}{\omega_n^2} = \pm \frac{\sqrt2}{\omega_n^2}$. The terms are $\frac{2}{\omega_n^2}$, and their sum is $\frac{8}{\pi^2} \sum \frac{1}{(2n - 1)^2} = 1 = \int_0^1 |g'|^2$.
:::

::: solution exr:hske-tikhonov-unique
1. In a Hilbert space the parallelogram law gives $\frac12 \lVert a \rVert^2 + \frac12 \lVert b \rVert^2 - \lVert \frac{a + b}{2} \rVert^2 = \frac14 \lVert a - b \rVert^2$. Use it for $a = Kf - g$, $b = Kh - g$, and for $a = \sqrt\alpha f$, $b = \sqrt\alpha h$. Add the two equations.
2. Let $m = \inf_C \Phi_\alpha \ge 0$, and let $f_j \in C$ with $\Phi_\alpha(f_j) \to m$. The middle $\frac12 (f_i + f_j)$ is in $C$, so $\Phi_\alpha$ is at least $m$ there. By part 1
$$ \frac\alpha4 \lVert f_i - f_j \rVert^2 \le \frac12 \Phi_\alpha(f_i) + \frac12 \Phi_\alpha(f_j) - m \to 0 \qquad (i, j \to \infty) . $$
So $(f_j)$ is a Cauchy sequence. Its limit $f$ is in the closed set $C$, and $\Phi_\alpha(f) = m$, since $\Phi_\alpha$ is continuous. If $h \in C$ is a second minimum point, the same inequality for $f$ and $h$ gives $\frac\alpha4 \lVert f - h \rVert^2 \le m - m = 0$.
3. Let $c = \int_0^1 f$. Then $\Phi_\alpha(f) = |c + 1|^2 + \alpha \lVert f \rVert^2$. On $L^2[0, 1]$ the formula @eq:hske-tikhonov with $s_1 = 1$ gives the constant $f = -\frac{1}{1 + \alpha}$. For $f \ge 0$ we have $c \ge 0$, so $\Phi_\alpha(f) \ge 1$, with equality only for $f = 0$. So the minimum point on this set is 0. Here one also gets it from the first solution by replacing negative values by 0. For other kernels this is not true in general.
:::

::: solution exr:hske-landweber
1. The range of $K^*$ is in the closed span of the $e_n$, so all $f_m$ are in this span. Let $x_m = \langle e_n, f_m \rangle$, $s = s_n$ and $c = \langle \tilde e_n, g \rangle$. Then $x_0 = 0$ and $x_{m+1} = (1 - s^2) x_m + s c$. By induction $x_m = \frac{1 - (1 - s^2)^m}{s} \, c$.
2. By the proof of @thm:hske-picard $\langle \tilde e_n, g \rangle = s_n \langle e_n, f^\dagger \rangle$. So
$$ f^\dagger - f_m = \sum_n (1 - s_n^2)^m \langle e_n, f^\dagger \rangle \, e_n . $$
Since $0 < s_n \le \lVert K \rVert < 1$, each factor is in $[0, 1)$ and tends to 0. By dominated convergence for sums $\lVert f^\dagger - f_m \rVert \to 0$.
3. The function $f_m^\delta - f_m$ has the coefficients $\varphi(s_n) \langle \tilde e_n, g^\delta - g \rangle$ with $\varphi(s) = \frac{1 - (1 - s^2)^m}{s}$. By Bernoulli's inequality $(1 - s^2)^m \ge 1 - m s^2$. So $\varphi(s) \le \min(\frac1s, ms) \le \sqrt m$, and Bessel's inequality gives the bound. The total error is at most $\sqrt m \, \delta + \lVert f_m - f^\dagger \rVert$. It tends to 0 if $m(\delta) \to \infty$ and $m(\delta) \, \delta^2 \to 0$, for example for $m$ near $\frac1\delta$. The number of steps does the work of $\frac1\alpha$.
:::

::: solution exr:hske-one-plus-xy
1. $K u = \int u + x \int y u$, so $u = a + bx$ and $\mu a = a + \frac b2$, $\mu b = \frac a2 + \frac b3$. This gives $(\mu - 1)(\mu - \frac13) = \frac14$, so $\mu = \frac{4 \pm \sqrt{13}}{6}$, that is $1.26759$ and $0.06574$. For $a = 1$ we have $b = 2 (\mu - 1)$. The eigenfunctions are $1 + 0.5352 x$ and $1 - 1.8685 x$. The first is positive on $[0, 1]$. The second changes its sign at $x = 0.5352$.
2. For $f_0 = 1$ we get $f_1 = K 1 = 1 + \frac x2$, and the quotient is between $m_0 = 1$ and $M_0 = \frac32$. Next
$$ (K f_1)(x) = \int_0^1 \Big( 1 + \frac y2 \Big) dy + x \int_0^1 \Big( y + \frac{y^2}{2} \Big) dy = \frac54 + \frac23 x . $$
The quotient $\big( \frac54 + \frac23 x \big) / \big( 1 + \frac x2 \big)$ is monotone in $x$. So $m_1 = \frac54 = 1.25$ and $M_1 = \frac{23}{18} = 1.2778$.
:::

::: solution exr:hske-hoelder
1. Let $d_N(x, y) = N \int_Z d(x', y) \, dx'$ for $x$ in the interval $Z$ of the division. This is a sum of $N$ products of the indicator function of an interval $Z$ and a function of $y$. The functions of $y$ are in $L^2(I)$, by the Cauchy-Schwarz inequality and Fubini's theorem. So the operator $D_N$ has rank at most $N$. Two points of $Z$ have a distance of at most $\frac1N$, so $|d(x, y) - d_N(x, y)| \le L(y) N^{-\alpha}$, and $\lVert d - d_N \rVert \le \lVert L \rVert N^{-\alpha}$. By part 2 of @lem:hske-approximation-numbers with $s_{N+1}(D_N) = 0$
$$ s_{2N}(D) \le s_N(D - D_N) \le \frac{\lVert d - d_N \rVert}{\sqrt N} \le \lVert L \rVert \, N^{-1/2 - \alpha} , $$
since $N s_N(T)^2 \le \sum_j s_j(T)^2$.
2. We take $K = P + V^r D$ from the proof of @thm:hske-smooth, and use part 3 of the lemma $r$ times. Since $(r + 2) n = r + r (n - 1) + 2n$,
$$ s_{(r + 2) n}(K) \le s_{r(n - 1) + 2n}(V^r D) \le s_n(V)^r \, s_{2n}(D) \le \Big( \frac{2}{\pi n} \Big)^r \lVert L \rVert \, n^{-1/2 - \alpha} . $$
For $m \ge r + 2$ take $n$ with $(r + 2) n \le m < (r + 2)(n + 1) \le 2 (r + 2) n$. Then $s_m(K) \le s_{(r+2)n}(K) \le C n^{-r - 1/2 - \alpha} \le C' m^{-r - 1/2 - \alpha}$.
:::

::: solution exr:hske-tikhonov-order
Suppose that $f^\dagger \ne 0$.

1. From $\alpha f_\alpha + K^* K f_\alpha = K^* g = K^* K f^\dagger$ we get $(\alpha I + K^* K)(f^\dagger - f_\alpha) = \alpha f^\dagger$. So $\alpha \lVert f^\dagger \rVert \le (\alpha + \lVert K \rVert^2) \lVert f_\alpha - f^\dagger \rVert$. The choice $g^\delta = g$ is permitted, so $\lVert f_{\alpha(\delta)} - f^\dagger \rVert = o(\delta^{2/3})$. Hence $\frac{\alpha(\delta)}{\alpha(\delta) + \lVert K \rVert^2} = o(\delta^{2/3})$. So $\alpha(\delta) \to 0$, and then $\alpha(\delta) = o(\delta^{2/3})$.
2. There are infinitely many singular values, so $\delta = s_j^3 \to 0$ for $j \to \infty$. For $g^\delta = g + \delta \tilde e_j$ @eq:hske-tikhonov gives
$$ f_\alpha^\delta - f_\alpha = \frac{s_j \delta}{s_j^2 + \alpha} \, e_j . $$
Here $\alpha = o(\delta^{2/3}) = o(s_j^2)$. So $\alpha \le s_j^2$ for all large $j$, and the norm is at least $\frac{\delta}{2 s_j} = \frac12 s_j^2 = \frac12 \delta^{2/3}$. But by the hypothesis both $f_\alpha^\delta$ and $f_\alpha$ have a distance $o(\delta^{2/3})$ from $f^\dagger$. This is a contradiction.

So $f^\dagger = 0$. For every other solution no rule for $\alpha$ gives a rate better than $\delta^{2/3}$. The bound of part 2 of @prop:hske-rates is the best that this method can do.
:::

::: solution exr:hske-schur
1. We arrange the list so that equal eigenvalues stand side by side. Each space $E(\nu)$ has finite dimension and is invariant. By @thm:spec-schur it has a basis in which $T$ is upper triangular with $\nu$ on the diagonal. We put these bases one after the other, in the order of the list. The result is a sequence $x_1, x_2, \dots$ of linearly independent vectors (@thm:jor-decomposition) such that $T x_n - \mu_n x_n$ is in the span $M_{n-1}$ of $x_1, \dots, x_{n-1}$. The Gram-Schmidt process gives orthonormal $\varphi_n$ with the same spans $M_n$, and $\varphi_n - c_n x_n \in M_{n-1}$ for a number $c_n$. The spans are invariant. So $T \varphi_n - \mu_n \varphi_n \in M_{n-1}$, and $\langle \varphi_n, T \varphi_n \rangle = \mu_n$.
2. Complete $(\varphi_n)$ by an orthonormal system $(z_m)$ to a complete one. Then
$$ \lVert T \rVert_{\mathrm{HS}}^2 = \sum_n \lVert T \varphi_n \rVert^2 + \sum_m \lVert T z_m \rVert^2 \ge \sum_n |\langle \varphi_n, T \varphi_n \rangle|^2 = \sum_n |\mu_n|^2 . $$
3. Suppose that there is equality. Then $T z_m = 0$ for all $m$. Also $\lVert T \varphi_n \rVert = |\mu_n|$. The vector $T \varphi_n - \mu_n \varphi_n$ is orthogonal to $\varphi_n$, so $\lVert T \varphi_n \rVert^2 = |\mu_n|^2 + \lVert T \varphi_n - \mu_n \varphi_n \rVert^2$, and $T \varphi_n = \mu_n \varphi_n$. So $T$ is diagonal in a complete orthonormal system, and $T T^* = T^* T$.

Now let $T$ be normal. Then $T - \mu$ is normal, and $\lVert (T - \mu) x \rVert = \lVert (T^* - \bar\mu) x \rVert$ for all $x$. So $T x = \mu x$ implies $T^* x = \bar\mu x$. We show by induction that $T \varphi_n = \mu_n \varphi_n$. For $j < n$ we know $T^* \varphi_j = \bar\mu_j \varphi_j$, so $\langle \varphi_j, T \varphi_n \rangle = \langle T^* \varphi_j, \varphi_n \rangle = \mu_j \langle \varphi_j, \varphi_n \rangle = 0$. But $T \varphi_n - \mu_n \varphi_n$ is in the span of these $\varphi_j$, so it is 0.

It remains to show that $T = 0$ on the space $Z$ of all vectors that are orthogonal to all $\varphi_n$. In the same way as before, $T$ and $T^*$ map $Z$ into $Z$. Let $S$ be the restriction of $T$ to $Z$. It is compact, and it has no eigenvalue $\nu \ne 0$, since $E(\nu)$ is in the span of the $\varphi_n$. If $S \ne 0$, then $S^* S$ has an eigenvalue $s^2 > 0$, and its eigenspace $F$ has finite dimension. Since $S$ commutes with $S^* S$, it maps $F$ into $F$. So $S$ has an eigenvector in $F$, with an eigenvalue $\nu$. Because $\lVert S z \rVert = s \lVert z \rVert$ on $F$, we have $|\nu| = s \ne 0$, a contradiction. So $S = 0$, and there is equality.
:::

::: solution exr:hske-heat
1. $g = K f$ with the kernel $k(x, y) = \frac2\pi \sum_{n \ge 1} e^{-n^2 T} \sin nx \, \sin ny$. The $e_n$ are orthonormal, so this is the singular value expansion, with $s_n = e^{-n^2 T}$ and $\tilde e_n = e_n$.
2. The $e_n$ are a complete orthonormal system of $L^2(0, \pi)$, so $N(K^*) = \{0\}$. By Picard's criterion there is an $f$ exactly for the $g$ with $\sum_n e^{2 n^2 T} |\langle e_n, g \rangle|^2 < \infty$. This is a strong condition on $g$: it gives $n^m \langle e_n, g \rangle \to 0$ for every $m$.
3. The factor is $\frac{1}{s_{10}} = e^{100 \cdot 0.1} = e^{10} = 22026$. In the direction $e_n$ the error is at most $10^{-3} e^{n^2 T}$. This is at most $0.1$ if $0.1 \, n^2 \le \ln 100$, so $n \le 6.79$. We can take 6 terms. The sixth gives an error of at most $0.0366$, and the seventh could give $0.134$.
4. $K$ is self-adjoint. The condition $f = K^* w = K w$ says that $f$ is itself the temperature after the time $T$, for a start $w \in L^2$. In coefficients, $\sum e^{2 n^2 T} |\langle e_n, f \rangle|^2 < \infty$. The condition $f = K^* K w$ says that $f$ is the temperature after the time $2T$. So the rod must have been cooling already for a time $T$ or $2T$ before the time 0. A start $f$ with a jump satisfies neither condition.
:::

::: solution exr:hske-power
1. The kernel $k_p$ is continuous, and the kernel of $(K^{\mathsf T})^p$ is the transposed kernel of $k_p$. So @thm:hske-jentzsch holds for $K^p$. It gives $\rho_p > 0$, $u > 0$ and $v > 0$ with $K^p u = \rho_p u$ and $(K^{\mathsf T})^p v = \rho_p v$.

*Existence.* $K^p (K u) = K (K^p u) = \rho_p K u$. Since $\rho_p$ is a simple eigenvalue of $K^p$, we have $K u = \rho u$ with some $\rho \in \mathbb{C}$. From $k \ge 0$ and $u > 0$ we get $\rho \ge 0$, and $\rho^p = \rho_p > 0$. So $\rho > 0$. In the same way $K^{\mathsf T} v = \rho' v$ with $\rho' > 0$, and $\rho'^p = \rho_p$. So $\rho' = \rho$.

*Statement 1.* If $(\rho - K)^m w = 0$, then $(\rho^p - K^p)^m w = 0$, since $\rho^p - K^p$ is the product of $\rho - K$ and a polynomial in $K$. So $w$ is a multiple of $u$.

*Statement 2.* Let $K w = \mu w$ with $w \ne 0$. Then $K^p w = \mu^p w$, and $|\mu|^p \le \rho^p$. If $|\mu| = \rho$, then $\mu^p$ is an eigenvalue of $K^p$ with the modulus $\rho_p$. So $\mu^p = \rho_p$, and $w$ is a multiple of $u$. Then $\mu = \rho$.

*Statement 3.* If $w \ge 0$ and $w \ne 0$, then $K^p w = \mu^p w$ gives $\mu^p = \rho_p$ and $w = tu$. So $\mu = \rho$.

2. $k_2(x, y) = \int_{-1}^1 |x - z| \, |z - y| \, dz > 0$, because the function under the integral is continuous, not negative, and 0 for at most two values of $z$. So part 1 applies with $p = 2$.

If $\rho u = \int_{-1}^1 |x - y| u(y) \, dy$, then $\rho u'' = 2u$. So we try $u(x) = \cosh \kappa x$ with $\kappa^2 = \frac2\rho$. Let $w = K u$. This function is even, and $w'' = 2 \cosh \kappa x$. So $w = \frac{2}{\kappa^2} \cosh \kappa x + C$, and $K u = \rho u$ holds exactly for $C = 0$. At $x = 1$ we have $w(1) = \int_{-1}^1 (1 - y) \cosh \kappa y \, dy = \frac{2 \sinh \kappa}{\kappa}$. So $C = 0$ means $\kappa \tanh \kappa = 1$. The left side grows from 0 to $\infty$, so there is one solution $\kappa = 1.19968$, and $\rho = \frac{2}{\kappa^2} = 1.3896$. The function $u = \cosh \kappa x$ is positive. By statement 3 its eigenvalue is the largest one.
:::

::: solution exr:hske-blur
`Midpoint(100, 0, 1)` gives the rule and `Singular` the singular values and functions. `System.Tikhonov` computes $f_\alpha^\delta$. The tests `TestBlur` and `TestBestAlpha` contain the program.

1. The singular values are $s_1 = 0.989$, $s_5 = 0.760$, $s_{10} = 0.335$, $s_{15} = 0.0866$, $s_{20} = 0.0135$, $s_{25} = 0.0013$ and $s_{30} = 0.000078$. The norm of $g$ is $0.494$. For the three values of $\varepsilon$ the relative error $\delta / \lVert g \rVert$ is $0.11$, $0.011$ and $0.0011$. There are 14, 20 and 25 singular values above it.
2. The random numbers in the package give these errors $\lVert f_\alpha^\delta - f \rVert$. The norm of $f$ is $0.548$.

| $\varepsilon$ | $\delta$ | $\alpha = \delta$ | $\alpha = \delta^2$ | $\alpha = 10^{-8}$ | smallest error, with its $\alpha$ |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 0.0550 | 0.142 | 0.169 | 22.8 | 0.137, 0.032 |
| 0.01 | 0.00550 | 0.116 | 0.112 | 2.30 | 0.104, 0.00018 |
| 0.001 | 0.000550 | 0.103 | 0.129 | 0.257 | 0.096, 0.00001 |

3. The singular values fall fast. So data that are 100 times better give only 11 more singular functions. But $f$ has two jumps, and its coefficients fall slowly. The part of $f$ that belongs to $s_n$ with $n > 25$ still has the norm $0.089$. The error is near the two jumps, where a smooth sum cannot follow $f$. A source condition does not hold here, since every function $K^* w$ is smooth.
:::

::: solution exr:hske-lean-diagonal
The proof of part 1 is the one of @lem:hske-approximation-numbers. The linear map $P$ takes $x$ to its entries $x_i$ with $i > N$. The map $x \mapsto (F x, P x)$ goes from a space of dimension $n$ to one of dimension at most $N + (n - 1 - N) < n$. So there is an $x \ne 0$ with $F x = 0$ and $x_i = 0$ for $i > N$. For the other entries $d_N |x_i| \le |d_i x_i|$. The index starts at 0, so $d_N$ is $s_{N+1}$. The first lemma compares two norms entry by entry, and both parts use it.

```lean
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

abbrev E (n : ℕ) := EuclideanSpace ℝ (Fin n)

/-- The operator `x ↦ (d i * x i)`. -/
def diag {n : ℕ} (d : Fin n → ℝ) (x : E n) : E n :=
  WithLp.toLp 2 fun i => d i * x i

theorem norm_le_of_abs_le {n : ℕ} {a b : E n} (h : ∀ i, |a i| ≤ |b i|) : ‖a‖ ≤ ‖b‖ := by
  rw [EuclideanSpace.norm_eq, EuclideanSpace.norm_eq]
  refine Real.sqrt_le_sqrt (Finset.sum_le_sum fun i _ => ?_)
  simpa [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) (h i) 2

/-- Part 1: no map of rank at most `N` is closer to `diag d` than `d N`. -/
theorem le_norm_diag_sub {n N : ℕ} (d : Fin n → ℝ) (hd : Antitone d) (h0 : ∀ i, 0 ≤ d i)
    (hN : N < n) (F : E n →ₗ[ℝ] E n) (hF : finrank ℝ (LinearMap.range F) ≤ N) :
    ∃ x : E n, x ≠ 0 ∧ d ⟨N, hN⟩ * ‖x‖ ≤ ‖diag d x - F x‖ := by
  -- the coordinates with an index larger than `N`
  let P : E n →ₗ[ℝ] (Set.Ioi (⟨N, hN⟩ : Fin n) → ℝ) :=
    { toFun := fun x i => x i
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have hlt : finrank ℝ (LinearMap.range F × (Set.Ioi (⟨N, hN⟩ : Fin n) → ℝ))
      < finrank ℝ (E n) := by
    rw [finrank_prod, finrank_fintype_fun_eq_card, finrank_euclideanSpace_fin,
      Fintype.card_ofFinset, Fin.card_Ioi]
    simp only
    omega
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (LinearMap.ker_ne_bot_of_finrank_lt (f := F.rangeRestrict.prod P) hlt)
  have hpair := LinearMap.mem_ker.mp hx
  have hFx : F x = 0 := congrArg Subtype.val (congrArg Prod.fst hpair)
  have hPx : ∀ i, (⟨N, hN⟩ : Fin n) < i → x i = 0 := fun i hi =>
    congrFun (congrArg Prod.snd hpair) ⟨i, hi⟩
  refine ⟨x, hx0, ?_⟩
  rw [hFx, sub_zero, ← abs_of_nonneg (h0 ⟨N, hN⟩), ← Real.norm_eq_abs, ← norm_smul]
  refine norm_le_of_abs_le fun i => ?_
  rcases lt_or_ge (⟨N, hN⟩ : Fin n) i with hi | hi
  · simp [diag, hPx i hi]
  · simp only [diag, PiLp.smul_apply, smul_eq_mul, abs_mul]
    exact mul_le_mul_of_nonneg_right (abs_le_abs_of_nonneg (h0 _) (hd hi)) (abs_nonneg _)

/-- Part 2: the first `N` entries of `diag d` reach this distance. -/
theorem norm_diag_sub_le {n N : ℕ} (d : Fin n → ℝ) (hd : Antitone d) (h0 : ∀ i, 0 ≤ d i)
    (hN : N < n) (x : E n) :
    ‖diag d x - diag (fun i => if i.1 < N then d i else 0) x‖ ≤ d ⟨N, hN⟩ * ‖x‖ := by
  rw [← abs_of_nonneg (h0 ⟨N, hN⟩), ← Real.norm_eq_abs, ← norm_smul]
  refine norm_le_of_abs_le fun i => ?_
  by_cases hi : i.1 < N
  · simp only [diag, hi, ite_true, PiLp.sub_apply, sub_self, abs_zero]
    exact abs_nonneg _
  · have hle : (⟨N, hN⟩ : Fin n) ≤ i := not_lt.mp hi
    simp only [diag, hi, ite_false, zero_mul, PiLp.sub_apply, sub_zero, PiLp.smul_apply,
      smul_eq_mul, abs_mul]
    exact mul_le_mul_of_nonneg_right (abs_le_abs_of_nonneg (h0 _) (hd hle)) (abs_nonneg _)
```
:::
