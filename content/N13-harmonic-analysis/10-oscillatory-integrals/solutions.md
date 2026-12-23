---
title: Solutions
---

## Check your understanding

::: answer chk:hos-opening
1. For $|x^2 - 1| \le \frac1\lambda$, so on two intervals of length about $\frac1\lambda$ at $x = \pm 1$. This is much shorter than $\lambda^{-1/2}$, because the phase has the derivative $\pm 2$ there.
2. As $x^2 + 2x = (x + 1)^2 - 1$, the integral is $e^{-i\lambda} \sqrt{\pi/\lambda} \, e^{i\pi/4}$.
3. For $\lambda < 1$ the bound $\frac2\lambda$ is larger than $2$, and $|I(\lambda)| \le 2$ holds always.
:::

::: answer chk:hos-nonstationary
1. Here $v = 1$ and $Da = i a'$. Integration by parts gives $\int e^{i\lambda x} a \, dx = -\frac{1}{i\lambda} \int e^{i\lambda x} a' \, dx = \frac1\lambda \int e^{i\lambda x} \, i a' \, dx$.
2. For all $a \in C_c^\infty(\mathbb{R})$, because $\varphi' \ge 1$ everywhere.
3. The integral is $2 \int_0^1 (1 - x) \cos(\lambda x) \, dx = \frac2\lambda \int_0^1 \sin(\lambda x) \, dx = 2\lambda^{-2} (1 - \cos\lambda)$. The first integration by parts has no boundary term, because the amplitude is continuous. In the second one the jumps of its derivative remain. So a jump in the derivative of order $k$ allows only the decay $\lambda^{-k-1}$.
4. For fixed $\lambda$ the integral tends to $\int a \, dx \ne 0$ for $s \to 0$. With one constant this would give $|\int a \, dx| \le \frac{C_1}{\lambda}$ for all $\lambda$, which is false. The gradient $|\varphi_s'| = s$ has no common lower bound.
:::

::: answer chk:hos-van-der-corput
1. The function $g$ has one sign, so $|g(b) - g(a)|$ is the larger of $|g(a)|$ and $|g(b)|$ minus the smaller one. This gives $c_1 = 2$, and with $c_{k+1} = 2c_k + 2$ we get $c_k = 2^{k+1} - 2$.
2. Here $\varphi''' = 6$, so the bound is $18 \, (6\lambda)^{-1/3} < 10 \lambda^{-1/3}$.
3. The lemma does not apply, because $|x|$ has no second derivative at $0$. The integral is still small. It is $2 \int_0^1 e^{i\lambda x} \, dx$, which is at most $\frac4\lambda$.
:::

::: answer chk:hos-stationary-phase
1. The critical point is $0$ with $\varphi(0) = 1$ and $\varphi''(0) = -1$. The main term is $e^{i\lambda} \, e^{-i\pi/4} \, (\frac{2\pi}{\lambda})^{1/2} \, a(0)$.
2. One step gives $\frac{1}{2\lambda} \lVert g' \rVert_1$, which is $O(\lambda^{-1})$ only. The new integral has the same critical point, and we must use that it is $O(\lambda^{-1/2})$.
3. The integral over $\mathbb{R}$ is defined as the limit for $v \to \infty$ with fixed $\lambda$. For fixed $v$ the boundary terms are not $0$. They have the order $\frac1\lambda$, which is larger than the error that we want.
:::

::: answer chk:hos-several-variables
1. They are $(\frac\pi\lambda)^{n/2} \, e^{i\pi n/4} \, a(0)$ and $(\frac\pi\lambda)^{n/2} \, e^{-i\pi n/4} \, a(0)$.
2. We have $B_0 (B_0^{-1} B - 1)^k = (B B_0^{-1} - 1)^k B_0$, and $B B_0^{-1}$ is the transpose of $B_0^{-1} B$. The sum over $k$ gives $B_0 R = R^{\mathsf T} B_0$. So $R^{\mathsf T} B_0 R = B_0 R^2 = B$.
3. The change of variables moves the critical point to $y = 0$ for each $z$. Then the phase is $Q$ for all $z$, and only the amplitude $b_z$ depends on $z$. The functions $b_z$ have common bounds.
:::

::: answer chk:hos-surfaces
1. The normal at $(y, |y|^2)$ is a multiple of $(-2y, 1)$. So all directions with $\omega_n \ne 0$ are normal at one point. For $\omega_n = 0$ and all directions near these, $\hat\mu$ falls faster than each power, because the normals over $\operatorname{supp} \psi$ stay away from $\omega_n = 0$.
2. By scaling the transform is $r^{n-1} \hat\sigma(r\xi)$. So it is at most $C r^{n-1} (1 + r|\xi|)^{-(n-1)/2}$.
3. Let $E$ be the graph $X(y) = (y, h(y))$ over $A \subseteq V$. The cone is the image of $A \times (0, 1]$ under $(y, t) \mapsto t X(y)$. The Jacobian of this map is $t^{n-1} |{\det(DX, X)}|$. As $X$ is a unit vector that is orthogonal to the columns of $DX$, this is $t^{n-1} (\det DX^{\mathsf T} DX)^{1/2} = t^{n-1} (1 + |\nabla h|^2)^{1/2}$. The integral over $t$ gives the factor $\frac1n$.
:::

::: answer chk:hos-lattice
1. With $|\hat\rho(\xi)| \le C(1 + |\xi|)^{-2}$ the error of $N_\delta$ is $C r \delta^{-1}$. It is equal to $R\delta$ for $\delta = 1$. This gives only the bound $O(R)$ of @eq:hos-gauss-bound.
2. The function $\chi_R$ is not continuous, and the series $\sum |k|^{-3/2}$ diverges in the plane. So @thm:psum-lattice does not apply.
3. The number is $(2R + 1)^2 = 4R^2 + 4R + 1$ and the area is $4R^2$. The error has the order $R$, because each flat side contains $2R + 1$ integer points.
:::

::: answer chk:hos-operators
1. For $(x - y)^2$ it is $-2$, and the theorem applies for all $a$. For $(x + y)^3$ it is $6(x + y)$, and the theorem applies if $x + y \ne 0$ on $\operatorname{supp} a$.
2. After the division the gradient is at least $c$ and the derivatives have common bounds, also for $y'$ close to $y$. So one constant holds for all pairs $y, y'$.
3. If $|x - x_0| \le \varepsilon$, then $\varphi(x, y) - \varphi(x_0, y)$ changes on the ball $|y - y_0| \le \frac\varepsilon\lambda$ by at most $C\varepsilon \cdot \frac\varepsilon\lambda$. So for small $\varepsilon$ and large $\lambda$ nothing cancels, and $|T_\lambda f(x)| \ge c \, (\frac\varepsilon\lambda)^n$. As $\lVert f \rVert_2 = C (\frac\varepsilon\lambda)^{n/2}$, the norm of $T_\lambda$ is at least $c_\varepsilon \lambda^{-n/2}$.
:::

::: answer chk:hos-spherical
1. For $p = 2$ we get $\kappa = \frac32 - 2 = -\frac12$, and for $p = \frac32$ we get $\kappa = 0$. So $p = \frac32$ is the end point.
2. In the sum of the $L^2$ bounds $2^{-j(n-2)/2}$. For $n = 2$ they do not become small.
3. The $L^2$ bounds give the theorem for $p \ge 2$ only. For $p < 2$ we need a bound for some exponent below $p$, and for this we have only the maximal function $M$.
:::

## Exercises

::: solution exr:hos-quartic
The change of variables $x = \lambda^{-1/4} y$ reduces this to $\lambda = 1$. For $\operatorname{Re} z > 0$
$$ \int_0^\infty e^{-zx^4} \, dx = \Gamma(\tfrac54) \, z^{-1/4} . $$
For $z > 0$ this is a change of variables, and both sides are holomorphic in $z$. Let $z = \varepsilon - i$ and $\varepsilon \to 0$. Integration by parts with $e^{-zx^4} = -\frac{1}{4zx^3} \frac{d}{dx} e^{-zx^4}$ shows that the integral over $[u, v]$ is at most $Cu^{-3}$, with the same $C$ for all $0 \le \varepsilon \le 1$. So the limit $\varepsilon \to 0$ and the improper integral can be exchanged, and the value is $\Gamma(\frac54) (-i)^{-1/4} = \Gamma(\frac54) \, e^{i\pi/8}$.
:::

::: solution exr:hos-critical-points
The critical points are $\pm 1$ with $\varphi''(\pm 1) = \pm 2$ and $\varphi(\pm 1) = \mp \frac23$. For $J = (-1, 1)$ the support of $a$ has no critical point, so the integral falls faster than each power. For $J = (0, 2)$ the order is $\lambda^{-1/2}$, and the main term is $e^{-2i\lambda/3} \, e^{i\pi/4} \, (\frac\pi\lambda)^{1/2} \, a(1)$. It is $0$ if $a(1) = 0$.
:::

::: solution exr:hos-two-bounds
The derivative $2x + 1$ is monotone and at least $1$, so $k = 1$ gives $\frac3\lambda$. With $\varphi'' = 2$ the case $k = 2$ gives $\frac{8}{\sqrt{2\lambda}}$. The first bound is better for $\lambda > \frac{9}{32}$.
:::

::: solution exr:hos-saddle
The Hessian has the eigenvalues $2$ and $-2$, so the signature is $0$ and $|{\det H}| = 4$. The main term is $\frac{2\pi}{\lambda} \cdot \frac{a(0)}{2} = \frac{\pi}{\lambda} a(0)$.
:::

::: solution exr:hos-monotone
Let $x(s) = \frac{1}{3\lambda} (2s + \sin s)$ for $0 \le s \le 2\pi\lambda$. This function is smooth and increasing with $x(2\pi\lambda) = \frac{4\pi}{3}$. Let $s(x)$ be its inverse and $\varphi_\lambda(x) = \frac{s(x)}{\lambda}$. Then $\varphi_\lambda' = \frac{3}{2 + \cos s} \ge 1$, and
$$ \int_0^{4\pi/3} e^{i\lambda\varphi_\lambda(x)} \, dx = \int_0^{2\pi\lambda} e^{is} \, \frac{2 + \cos s}{3\lambda} \, ds = \frac{\pi\lambda}{3\lambda} = \frac\pi3 . $$
A bound $\frac C\lambda$ with one constant $C$ is false for large $\lambda$. The function $\varphi_\lambda'$ goes up and down about $\lambda$ times.
:::

::: solution exr:hos-amplitude
Let $E(x) = \int_a^x e^{i\lambda\varphi(t)} \, dt$. By @thm:hos-van-der-corput on $[a, x]$ we have $|E(x)| \le B = c_k \lambda^{-1/k}$. As $E$ has the continuous derivative $e^{i\lambda\varphi}$ and $E(a) = 0$, @thm:bv-parts for the real and imaginary parts gives
$$ \int_a^b e^{i\lambda\varphi} \, g \, dx = E(b) \, g(b) - \int_a^b E \, dg . $$
The first term is at most $B |g(b)|$. The sums $\sum_j E(x_j) (g(x_j) - g(x_{j-1}))$ that converge to the last integral are at most $B \, V(g)$. If $g$ has a continuous derivative, then $dg = g' \, dx$ and $V(g) = \int |g'| \, dx$.
:::

::: solution exr:hos-bessel
The phase $\sin\theta$ has the critical points $\frac\pi2$ with $\varphi = 1$, $\varphi'' = -1$ and $\frac{3\pi}{2}$ with $\varphi = -1$, $\varphi'' = 1$. Let $\eta \in C_c^\infty((0, 2\pi))$ be $1$ near both points. By @thm:hos-one-variable and a partition the integral with the amplitude $\eta$ has the main term
$$ \Big( \frac{2\pi}{r} \Big)^{1/2} \big( e^{ir - i\pi/4} + e^{-ir + i\pi/4} \big) = 2 \Big( \frac{2\pi}{r} \Big)^{1/2} \cos\big( r - \tfrac\pi4 \big) $$
with an error $O(r^{-3/2})$. The function $1 - \eta$ extends to a smooth function with period $2\pi$ that is $0$ near the critical points. So we can integrate by parts twice over one period as in @thm:hos-nonstationary. The boundary terms cancel, and this part is $O(r^{-2})$. Division by $2\pi$ gives @eq:hos-bessel.
:::

::: solution exr:hos-dirichlet
As $|\frac{\sin x}{x}| \le 1$, the part with $|x| \le 1$ is at most $2$. Let $1 \le u < v$. The phase $x$ and the amplitude $g(x) = \frac1x$ on $[u, v]$ have $|g(v)| + V(g) = \frac1v + \frac1u - \frac1v = \frac1u \le 1$. So @prop:hos-amplitude with $k = 1$ and $\lambda = 1$ gives the bound $3$ for this part. The function is even, so the part with $x \le -1$ is also at most $3$. The sum is $8$.
:::

::: solution exr:hos-segment
We have $\hat\mu(\xi) = \int e^{-2\pi i t\xi_1} \, \psi(t) \, dt = \hat\psi(\xi_1)$. It does not depend on $\xi_2$, so $\hat\mu(0, \xi_2) = \int \psi \, dt$ has no decay in the two directions $(0, \pm 1)$. The function $\hat\psi$ falls faster than each power of $\frac{1}{|\xi_1|}$, and $|\xi| \le (1 + \frac1c) |\xi_1|$ in the given set.
:::

::: solution exr:hos-morse
*The critical point.* The map $\nabla_x \varphi$ is $0$ at $(x_0, z_0)$, and its derivative in $x$ there is $H$. By @thm:implicit-function there are open balls $V_1 \ni x_0$ and $Z_1 \ni z_0$ and a smooth map $x_c \colon Z_1 \to V_1$ such that $x_c(z)$ is the only critical point of $\varphi(\cdot, z)$ in $V_1$ for $z \in Z_1$.

*Taylor's formula.* For $x \in V_1$ and $z \in Z_1$ the segment from $x_c = x_c(z)$ to $x$ is in $V_1$. As the first derivatives vanish at $x_c$,
$$ \varphi(x, z) = \varphi(x_c, z) + (x - x_c) \cdot B(x, z) (x - x_c) , \quad B(x, z) = \int_0^1 (1 - t) \, D_x^2 \varphi(x_c + t(x - x_c), z) \, dt . $$
The matrix $B$ is symmetric and smooth in $(x, z)$. At $x = x_c(z)$ it is $\frac12 D_x^2 \varphi(x_c(z), z)$. In particular $B_0 = B(x_0, z_0) = \frac12 H$.

*The root.* We make the balls smaller, so that $\lVert B_0^{-1} B - 1 \rVert \le \frac12$. The series $\sum_k \binom{1/2}{k} A^k$ and all its derivatives in the entries of $A$ converge uniformly for $\lVert A \rVert \le \frac12$. So $R(x, z)$ in @eq:hos-root is smooth. The Cauchy product of the series of $(1 + s)^{1/2}$ with itself is $1 + s$, and the powers of one matrix commute. So $R^2 = B_0^{-1} B$. By the second question of @chk:hos-several-variables, $R^{\mathsf T} B_0 R = B_0 R^2 = B$.

*The model.* By @thm:spectral-real there are an orthogonal matrix $O$ and a diagonal matrix $\Lambda$ with $B_0 = O^{\mathsf T} \Lambda O$, and we put the positive eigenvalues first. Let $J$ be the diagonal matrix of their signs and $P = |\Lambda|^{1/2} O$. Then $B_0 = P^{\mathsf T} J P$, and $w \cdot J w = Q(w)$ is the form @eq:hos-model with the signs of $H$. We define
$$ y(x, z) = P \, R(x, z) \, (x - x_c(z)) . $$
Then $Q(y(x, z)) = (x - x_c) \cdot R^{\mathsf T} P^{\mathsf T} J P R (x - x_c) = (x - x_c) \cdot B (x - x_c)$. This is property 3.

*The inverse.* At $x = x_c(z)$ the derivative of the factor $PR$ is multiplied by $x - x_c = 0$. So
$$ D_x y(x_c(z), z) = P \, R(x_c(z), z) , \qquad D_x y(x_0, z_0) = P . $$
The map $\Psi(x, z) = (y(x, z), z)$ has at $(x_0, z_0)$ a block matrix with the invertible diagonal blocks $P$ and $1$ as its derivative. By @thm:inverse-function it is one-to-one on a neighborhood of $(x_0, z_0)$ and its image is open there. Its inverse is smooth (@rem:inv-ck). We choose a ball $V \subseteq V_1$ and then a ball $Z \subseteq Z_1$ such that $V \times Z$ is in this neighborhood and $x_c(Z) \subseteq V$. This is possible because $x_c$ is continuous with $x_c(z_0) = x_0$. Now properties 1 and 2 hold.

*The determinant.* At $x = x_c(z)$ we have $(D_x y)^{\mathsf T} J \, D_x y = R^{\mathsf T} B_0 R = B = \frac12 D_x^2 \varphi$. As $|{\det J}| = 1$, this gives $|{\det D_x y}|^2 = 2^{-n} \, |{\det D_x^2 \varphi}|$, which is property 4.
:::

::: solution exr:hos-cubic
We have $\hat\mu(\xi) = \int e^{i\varphi(t)} \, \psi(t) \, dt$ with $\varphi(t) = -2\pi (\xi_1 t + \xi_2 t^3)$. As $|\hat\mu| \le \lVert \psi \rVert_1$, we may assume that $|\xi| \ge 1$.

*The case $|\xi_2| \ge \frac16 |\xi_1|$.* Then $|\xi| \le 7 |\xi_2|$. As $|\varphi'''| = 12\pi |\xi_2|$, @prop:hos-amplitude with $k = 3$ gives $|\hat\mu(\xi)| \le C |\xi_2|^{-1/3} \le C |\xi|^{-1/3}$.

*The case $|\xi_2| < \frac16 |\xi_1|$.* Then $|\xi| \le 2 |\xi_1|$ and $|\varphi'| \ge 2\pi (|\xi_1| - 3 |\xi_2|) \ge \pi |\xi_1|$ on $[-1, 1]$. On $[-1, 0]$ and on $[0, 1]$ the function $\varphi'$ is monotone. So the case $k = 1$ gives $|\hat\mu(\xi)| \le \frac{C}{|\xi_1|} \le C |\xi|^{-1/3}$.

*The exponent.* Suppose that $|\hat\mu(0, s)| \le C |s|^{-\beta}$ for all $s \ne 0$ with $\frac13 < \beta < 1$. A larger $\beta$ gives also each smaller one, because $\hat\mu$ is bounded. Let $\kappa(s) = e^{-\pi s^2}$, so $\hat\kappa = \kappa$. By Fubini's theorem
$$ \int \hat\mu(0, s) \, \delta\kappa(\delta s) \, ds = \int \psi(t) \, \kappa(t^3/\delta) \, dt = \delta^{1/3} \int \psi(\delta^{1/3} u) \, \kappa(u^3) \, du . $$
The left side is at most $C\delta^\beta \int |s|^{-\beta} \kappa(s) \, ds$. After division by $\delta^{1/3}$ it tends to $0$ for $\delta \to 0$. But the right side divided by $\delta^{1/3}$ tends to $\psi(0) \int \kappa(u^3) \, du \ne 0$.
:::

::: solution exr:hos-ball
We follow the proof of @thm:hos-lattice. In $\mathbb{R}^3$ @thm:gauss-general and @thm:hos-surface-decay give $|\hat\chi_1(\xi)| \le C |\xi|^{-1} |\xi|^{-1}$. We use $|\hat\rho(\xi)| \le C (1 + |\xi|)^{-2}$. So
$$ \big| N_\delta(r) - \tfrac{4\pi}{3} r^3 \big| \le C r^3 \sum_{k \ne 0} (r|k|)^{-2} (1 + \delta|k|)^{-2} . $$
There are at most $C 8^j$ points with $2^j \le |k| < 2^{j+1}$. They contribute at most $C r 2^j$ and at most $C r 2^{-j} \delta^{-2}$. The sum over $j$ is at most $C r \delta^{-1}$. With @eq:hos-sandwich the error is at most $C (R^2 \delta + R \delta^{-1})$, and $\delta = R^{-1/2}$ gives $O(R^{3/2})$.
:::

::: solution exr:hos-schrodinger
The function $\bar u(x, -t)$ solves the equation for $\bar f$, so let $t \ge 0$. Let $\chi \in C_c^\infty(\mathbb{R}^n)$ be $1$ for $|\xi| \le 1$ and $0$ for $|\xi| \ge 2$. As $\hat u(\xi, t) = e^{-4\pi^2 it|\xi|^2} \hat f(\xi)$, we have $u(\cdot, t) = K_t * f$ with
$$ K_t(x) = \int e^{2\pi i x \cdot \xi - 4\pi^2 it|\xi|^2} \, \chi(\xi) \, d\xi = \int e^{i\lambda\varphi(\xi, v)} \, \chi(\xi) \, d\xi , \quad \lambda = 4\pi^2 t , \quad v = \frac{x}{2\pi t} , \quad \varphi(\xi, v) = v \cdot \xi - |\xi|^2 . $$
We must show $|K_t(x)| \le C (1 + t)^{-n/2}$ for all $x$. For $t \le 1$ we use $|K_t| \le \lVert \chi \rVert_1$. Let $t \ge 1$.

*Large $v$.* For $|v| \ge 8$ and $|\xi| \le 2$ we have $|\nabla_\xi \varphi| = |v - 2\xi| \ge \frac{|v|}{2}$. The phase $\frac{\varphi}{|v|}$ has a gradient of at least $\frac12$ and derivatives with common bounds. So @thm:hos-nonstationary with the parameter $\lambda |v| \ge \lambda$ gives $C_N \lambda^{-N}$ for all these $v$.

*Bounded $v$.* The set of all $(\xi, v)$ with $|\xi| \le 2$ and $|v| \le 8$ is compact. Near a point with $v \ne 2\xi$ we use @thm:hos-nonstationary. Near a point with $v = 2\xi$ the Hessian is $-2$, and part 2 of @thm:hos-stationary-phase gives $C\lambda^{-n/2}$ with one constant for all $v$ near this point. The two finite covers in the proof of @thm:hos-surface-decay give one constant for $|v| \le 8$.
:::

::: solution exr:hos-spherical-needed
Let $|x| \ge 2$. The sphere with the center $x$ and the radius $|x|$ goes through $0$. Its part in the unit ball has an area of at least $c > 0$. So $M_S f(x) \ge c |x|^{1-n}$. As $(n - 1)p = n$, the integral of $|x|^{-(n-1)p} = |x|^{-n}$ over $|x| \ge 2$ is infinite.

A weak bound is false too. The function $f$ of @ex:hos-spherical is in $L^p$ for $p = \frac{n}{n-1}$, and $M_S f = \infty$ everywhere. So $|\{M_S f > \alpha\}| = \infty$ for each $\alpha$.
:::

::: solution exr:hos-huxley
We use cancellation in the sum over $k$, which the proof of @thm:hos-lattice ignores. As for @eq:hos-sphere, @thm:hos-stationary-phase gives $\hat\chi_1(\xi) = |\xi|^{-3/2} \operatorname{Re}(c \, e^{2\pi i|\xi|}) + O(|\xi|^{-5/2})$ with a number $c$. The error term contributes at most $C r^{-1/2} \sum |k|^{-5/2}$ to $N_\delta(r)$, and this is bounded. So we need a bound for the sums of $e^{2\pi i r|k|}$ over $k = (t, m)$ with $M \le m < 2M$ and $|t| \le m$. The other parts follow by symmetry.

*What we cite.* Let $g$ be real with $\Lambda \le |g^{(5)}| \le h\Lambda$ on an interval of length $L \ge 1$. Then $|\sum_t e^{2\pi i g(t)}| \le C (h^{1/8} \Lambda^{1/30} L + \Lambda^{-1/30} L^{7/8})$. This is van der Corput's method for sums with five derivatives [@titchmarsh1986, Theorem 5.13].

*One shell.* Let $g(t) = r \sqrt{t^2 + m^2}$. Its fifth derivative is $r m^{-4} q(\frac tm)$ with $q(s) = 15 s (3 - 4s^2) (1 + s^2)^{-9/2}$. We leave out the $t$ with $|q(\frac tm)| \le R^{-\varepsilon}$. These are at most $C(M R^{-\varepsilon} + 1)$ for each $m$. For the others we take $\Lambda = c R^{1-\varepsilon} M^{-4}$ and $h = CR^\varepsilon$. If $R^{1/3 - \varepsilon} \le M \le R^{1/3 + \varepsilon}$ and $\varepsilon$ is small, then $\Lambda$ is close to $R^{-1/3}$. The first term gains almost $R^{-1/90}$ over $M$, and the second gains almost $R^{-1/24 + 1/90}$. So there is $\tau > 0$ such that the sum over the shell is at most $C M^2 R^{-\tau}$ for all these $M$. Summation by parts in $t$ keeps this bound for the sums with the smooth factor $|k|^{-3/2} \hat\rho(\delta k)$, which is then at most $C M^{1/2} R^{-\tau} (1 + \delta M)^{-2}$.

*The sum over the shells.* Let $\delta = R^{-1/3 - \nu}$ with $0 < \nu < \min(\varepsilon, \tau)$ and $r = R \pm \delta$. The shells with $M \le R^{1/3 - \varepsilon}$ give at most $C R^{1/2} R^{1/6 - \varepsilon/2}$. Those with $M$ up to $R^{1/3 + \varepsilon}$ give at most $C R^{1/2 - \tau} \delta^{-1/2} = C R^{2/3 + \nu/2 - \tau}$. For larger $M$ the factor $(1 + \delta M)^{-N}$ with a large $N$ makes the rest smaller than each power. The error $R\delta$ is $R^{2/3 - \nu}$. All exponents are less than $\frac23$. The exponent of Huxley needs much more.
:::

::: solution exr:hos-stein-wainger
*Part 1.* The imaginary part gives the integral of $\frac{\sin P(x)}{x}$. We use induction on $d$. For $d = 0$ the integral is $0$, because $\frac1x$ is odd. Let $d \ge 1$, and let $P$ have the leading coefficient $\gamma \ne 0$ at $x^d$. The substitution $x = |\gamma|^{-1/d} y$ does not change $\frac{dx}{x}$, so we may assume that $|\gamma| = 1$. On an interval $[u, v]$ with $u \ge 1$ we have $|P^{(d)}| = d! \ge 1$, and for $d = 1$ the derivative $P'$ is constant. The amplitude $\frac1x$ has $\frac1v + V(\frac1x) = \frac1u \le 1$. So @prop:hos-amplitude with $\lambda = 1$ bounds the integral over $[u, v]$ by $c_d$, and the same holds on $[-v, -u]$. For $|x| \le 1$ we compare $P$ with $P_1 = P - \gamma x^d$. As $|e^{iP} - e^{iP_1}| \le |x|^d$, the change costs at most $2 \int_0^1 x^{d-1} \, dx = \frac2d$. The integral with $P_1$ is at most $C_{d-1}$. So $C_d \le 2c_d + \frac2d + C_{d-1}$.

*Part 2.* By Fubini's theorem $\widehat{H_{a,b} f}(\xi) = m(\xi) \hat f(\xi)$ with
$$ m(\xi) = \int_{a < |t| < b} e^{-2\pi i(\xi_1 t + \xi_2 t^2)} \, \frac{dt}{t} . $$
Part 1 for polynomials of degree at most $2$ gives $|m(\xi)| \le C_2$ for all $\xi$, $a$ and $b$. Plancherel's theorem gives the bound. The source treats all $1 < p < \infty$.
:::

::: solution exr:hos-best-constant
Let $\varphi'' = \pm 2\gamma$ with $\gamma \ge \frac12$. We complete the square and put $t = \sqrt{\lambda\gamma} \, (x - x_0)$. Up to a factor of modulus $1$ and a complex conjugation the integral is $(\lambda\gamma)^{-1/2} (F(v) - F(u))$, where $u < v$ are arbitrary. The worst case is $\gamma = \frac12$, and $C = \sqrt2 \sup |F(v) - F(u)|$.

This is the largest distance of two points of the spiral in @fig:hos-opening. We compute $F$ on a grid, from its power series and for large $u$ from its expansion at infinity. This search is not a proof. The largest distance on the grid is $2.379$, for $v = -u = 1.516$. This gives $C = 3.364$, less than half of $c_2 = 8$. The test of the package `examples/N13/oscillatory` contains this search.
:::

::: solution exr:hos-lean
All points of the disc lie in the square $|x|, |y| \le 10$. So the set is a finite set that Lean can count.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Set.Card
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Linarith

/-- The number of integer points in the closed disc of radius 10 is 317. -/
theorem disc_ten : {p : ℤ × ℤ | p.1 ^ 2 + p.2 ^ 2 ≤ 100}.ncard = 317 := by
  have h : {p : ℤ × ℤ | p.1 ^ 2 + p.2 ^ 2 ≤ 100} =
      ↑((Finset.Icc (-10 : ℤ) 10 ×ˢ Finset.Icc (-10 : ℤ) 10).filter
        (fun p => p.1 ^ 2 + p.2 ^ 2 ≤ 100)) := by
    ext ⟨x, y⟩
    simp only [Set.mem_ofPred_eq, Finset.coe_filter, Finset.mem_product, Finset.mem_Icc]
    constructor
    · intro hxy
      refine ⟨⟨⟨?_, ?_⟩, ?_, ?_⟩, hxy⟩ <;> nlinarith [sq_nonneg x, sq_nonneg y]
    · exact fun hxy => hxy.2
  rw [h, Set.ncard_coe_finset]
  decide +kernel
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
