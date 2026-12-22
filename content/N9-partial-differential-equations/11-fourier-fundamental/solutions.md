---
title: Solutions
---

## Check yourself

::: answer chk:pfs-opening
1. The symbol is $4\pi^2|\xi|^2 + q$. It has no real zero exactly for $q > 0$. For $q = 0$ it vanishes at $0$, and for $q < 0$ on a sphere.
2. $u(x) = \int_0^\pi \sin(x - y) \, dy = \cos(x - \pi) - \cos x = -2\cos x$.
3. $\frac13 E$, and the reflected distribution $E(-x)$.
:::

::: answer chk:pfs-heat
1. $E(x, t) = K_{\kappa t}(x)$ for $t > 0$ and $0$ for $t \le 0$. The transform in $x$ is $e^{-4\pi^2\kappa t|\xi|^2}$.
2. $E(x, -t)$, since the reflection in $t$ changes $\partial_t$ to $-\partial_t$.
3. Only at $(0, 0)$. Near $(x, 0)$ with $x \ne 0$ the values $K_t(x)$ tend to $0$ as $t \to 0$. At $(0, 0)$ we have $K_t(0) \to \infty$.
:::

::: answer chk:pfs-wave
1. Only for $n = 1$. For $n = 2$ the density is not bounded at the edge, and for $n = 3$ there is no density.
2. $\int_{\mathbb{R}^3} \frac{\varphi(x - y)}{4\pi|y|} \, dy = (\Phi * \varphi)(x)$. This is the Newtonian potential, the steady solution of $-\Delta u = \varphi$.
3. $D = F(x - t)$ with $F = \mathbf{1}_{(0, \infty)}$. With the variables $p = x - t$ and $q = x + t$ we have $\Box\varphi = -4\varphi_{pq}$, and the integral of $\varphi_{pq}$ over $q$ is $0$ for each $p$. So $\Box D = 0$. But $D$ is not $0$ on $\{ t < 0 \}$, and the proposition does not apply.
:::

::: answer chk:pfs-helmholtz
1. The sign. The function $\Phi$ belongs to $-\Delta$, so $\Delta\Phi = -\delta$.
2. It is the mean of $E_k$ and $\overline{E_k}$, so $-\Delta u - k^2 u = \delta$. It is not outgoing, since it contains the incoming wave $\overline{E_k}$.
3. For $k = 0$ the integral $J$ no longer bounds $I$. The condition is $r\partial_r u \to 0$. The function $r\partial_r u = x \cdot \nabla u$ is harmonic too, so it is $0$ by the maximum principle, and $u$ is constant. All constants satisfy the condition.
:::

::: answer chk:pfs-malgrange
1. Here $a_0 = 1$ as an empty product, and the quotient is the constant $\bar c/c$ with $T_0 = \frac{\bar c}{c} \delta$. So $E = \frac{1}{\bar c} \cdot \frac{\bar c}{c} \, \delta = \frac1c \delta$.
2. No. The top part is $P_2(z, z_{n+1}) = z_{n+1}^2 - \sum_l z_l^2$, and $P_2(e_1, 1) = 0$. We may take $\eta = (0, 1)$.
3. In the symbol: for coefficients that depend on $x$ the transform does not turn $P$ into a product. Also $\overline P(2\lambda\eta - \partial)\delta$ would have coefficients that depend on $x$.
:::

::: answer chk:pfs-regularity
1. Yes. $H(x) \sin x$ is a fundamental solution that is smooth away from $0$. It is not smooth at $0$, but there the right side $\delta$ is not smooth either.
2. Yes. $E_k$ is a fundamental solution of $-\Delta - k^2$ and smooth away from $0$.
3. No. On an open set that meets $t = 0$ the distribution $u_t - \Delta u$ is not $0$: it is $\varphi \mapsto \int \varphi(x, 0) \, dx$.
:::

::: answer chk:pfs-dispersion
1. $(-i\omega)^2 + (ik)^4 = 0$, so $\omega = \pm k^2$. The phase speed is $\pm k$ and the group velocity $\pm 2k$.
2. For $1 - 3k^2 < 0$, that is $|k| > \frac{1}{\sqrt3}$.
3. $\frac{k}{\omega} \to 0$ as $k \to 0$, and $\big| \frac k\omega \big| \to 1$ as $|k| \to \infty$. Short waves move almost like light.
:::

::: answer chk:pfs-computing
1. $\alpha = e^{-ickt}$ and $\beta = 0$. The factor is a complex number, and the program has real factors.
2. $\ell \ge 20 + 1 + 3 = 24$.
3. It makes no step in $t$. Each coefficient is multiplied by the exact factor for the time $t$, so nothing can add up.
:::

## Exercises

::: solution exr:pfs-symbols
$\frac{d}{dx} + 2$ has the symbol $2\pi i\xi + 2$ without a real zero. $\Delta^2$ has $16\pi^4|\xi|^4$ with the zero $0$. $\partial_x\partial_y$ has $-4\pi^2\xi_1\xi_2$, which vanishes on the two axes. $\partial_x + i\partial_y$ has $2\pi i(\xi_1 + i\xi_2)$ with the zero $0$. $i\partial_t + \Delta$ has $-2\pi\tau - 4\pi^2|\xi|^2$, which vanishes on the paraboloid $\tau = -2\pi|\xi|^2$. $\partial_t^2 - \Delta + \mu^2$ has $-4\pi^2\tau^2 + 4\pi^2|\xi|^2 + \mu^2$, which vanishes on the hyperboloid $\tau^2 = |\xi|^2 + \frac{\mu^2}{4\pi^2}$.
:::

::: solution exr:pfs-first-order
Let $E = H(x)e^{-ax}$. Then $E' = \delta - aE$, since $e^0 = 1$. The other one is $E - e^{-ax} = -H(-x)e^{-ax}$. The first is tempered exactly for $a \ge 0$ and the second exactly for $a \le 0$.
:::

::: solution exr:pfs-third-order
$-i\omega + (ik)^3 = 0$ gives $\omega = -k^3$. The phase speed is $-k^2$ and the group velocity $-3k^2$. All packets move to the left, and short waves move faster.
:::

::: solution exr:pfs-heat-semigroup
By @thm:ftr-gaussian $\hat K_t(\xi) = e^{-4\pi^2 t|\xi|^2}$. At $\xi = 0$ this is $\int K_t \, dx = 1$. The transform of $K_s * K_t$ is $\hat K_s \hat K_t = e^{-4\pi^2(s + t)|\xi|^2} = \hat K_{s+t}$ (@thm:ftr-convolution). Both functions are integrable and continuous, so they are equal by inversion.
:::

::: solution exr:pfs-exponential
For $E = -\frac{1}{2a} e^{-a|x|}$ we have $E' = \frac12 e^{-a|x|}$ for $x > 0$ and $E' = -\frac12 e^{-a|x|}$ for $x < 0$. The jump of $E'$ at $0$ is $1$, so $E'' = \delta - \frac a2 e^{-a|x|} = \delta + a^2 E$. The other one is $H(x) \frac{\sinh ax}{a}$, with the value $0$ and the slope $1$ at $0+$. The second minus the first is $\frac{e^{ax}}{2a}$ on both sides of $0$. It solves $u'' = a^2 u$.

There is no other solution that tends to $0$ at both ends, because $c_1 e^{ax} + c_2 e^{-ax}$ does so only for $c_1 = c_2 = 0$.
:::

::: solution exr:pfs-heat-proof
Let $\varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ and let $\hat\varphi(\xi, t)$ be its transform in $x$. It falls faster than each power of $|\xi|$, uniformly in $t$, together with its derivative in $t$. We write $\varphi$ by the inversion formula and use $\hat K_t(-\xi) = \hat K_t(\xi)$. This gives $\int K_t(x) \varphi(x, t) \, dx = \int e^{-4\pi^2 t|\xi|^2} \hat\varphi(\xi, t) \, d\xi$ for $t > 0$. The function $-\varphi_t - \Delta\varphi$ has the transform $-\hat\varphi_t + 4\pi^2|\xi|^2 \hat\varphi$. By Fubini's theorem
$$ \langle E, -\varphi_t - \Delta\varphi \rangle = \int_{\mathbb{R}^n} \int_0^\infty e^{-4\pi^2 t|\xi|^2} \big( -\hat\varphi_t + 4\pi^2|\xi|^2 \hat\varphi \big) \, dt \, d\xi . $$
The inner integrand is $-\frac{\partial}{\partial t} \big( e^{-4\pi^2 t|\xi|^2} \hat\varphi \big)$, and $\hat\varphi = 0$ for large $t$. So the inner integral is $\hat\varphi(\xi, 0)$, and the result is $\int \hat\varphi(\xi, 0) \, d\xi = \varphi(0, 0)$.
:::

::: solution exr:pfs-complex
$E$ is locally integrable, since $|E| = \frac{1}{2\pi r}$. Let $\varphi$ be a test function. The transpose of $L = \partial_x + i\partial_y$ is $-L$. In polar coordinates $x + iy = re^{i\theta}$ and $L = e^{i\theta} \big( \partial_r + \frac ir \partial_\theta \big)$. So
$$ \langle LE, \varphi \rangle = -\lim_{\varepsilon \to 0} \int_\varepsilon^\infty \int_0^{2\pi} \frac{e^{-i\theta}}{2\pi r} \, e^{i\theta} \Big( \varphi_r + \frac ir \varphi_\theta \Big) r \, d\theta \, dr . $$
The integral of $\varphi_\theta$ over a circle is $0$. The integral of $\varphi_r$ over $r > \varepsilon$ is $-\varphi$ at the radius $\varepsilon$. So we get the mean of $\varphi$ over the circle of radius $\varepsilon$, which tends to $\varphi(0)$.
:::

::: solution exr:pfs-difference
1. $P(\partial)(E_1 - E_2) = \delta - \delta = 0$, and $P(\partial)(E + u) = \delta$ if $P(\partial)u = 0$. The function $xH(x)$ is a fundamental solution of $\frac{d^2}{dx^2}$, since its derivative is $H$. A distribution with $u'' = 0$ is $a + bx$. So all of them are $xH(x) + a + bx$, and $\frac12|x|$ is the one with $a = 0$, $b = -\frac12$.
2. Let $D$ be the difference of two tempered forward ones. Then $(2\pi i\tau + 4\pi^2|\xi|^2)\hat D = 0$. The factor is smooth and vanishes at $(0, 0)$ only. A test function $\chi$ with support away from $(0, 0)$ is this factor times another test function, so $\hat D(\chi) = 0$. So the support of $\hat D$ is empty or the origin. By @prop:lcvx-point-support $\hat D$ is a finite sum of derivatives of $\delta$, and $D$ is a polynomial. As $D = 0$ for $t < 0$, it is the zero polynomial.
:::

::: solution exr:pfs-tensor
$E_1(x)E_2(y)$ is locally integrable. For a test function $\varphi(x, y)$ and fixed $x$ the function $y \mapsto P_1(-\partial_x)\varphi(x, y)$ is a test function. So
$$ \int E_1(x) \int E_2(y) \, P_2(-\partial_y) P_1(-\partial_x) \varphi(x, y) \, dy \, dx = \int E_1(x) \, (P_1(-\partial_x)\varphi)(x, 0) \, dx = \varphi(0, 0) . $$
For $\partial_x\partial_y$ we get $H(x)H(y)$, the indicator of a quadrant.
:::

::: solution exr:pfs-laplace-proof
Let $n \ge 3$ and let $\varphi$ be a test function. For $t > 0$ let $m(t) = \int K_t\varphi \, dx$, the value of $K_t * \varphi$ at $0$ (with $K_t$ even). By @thm:pht-cauchy $m(t) \to \varphi(0)$ as $t \to 0$. Since $K_t \le (4\pi t)^{-n/2}$, also $m(t) \to 0$ as $t \to \infty$. As $\partial_t K_t = \Delta K_t$, two integrations by parts give $m'(t) = \int K_t \, \Delta\varphi \, dx$.

By part 1 and Tonelli's theorem $\int_0^\infty \int K_t|\Delta\varphi| \, dx \, dt = \int \Phi|\Delta\varphi| \, dx$. This is finite, since $\Phi$ is locally integrable. So by Fubini's theorem
$$ \langle -\Delta\Phi, \varphi \rangle = -\int \Phi \, \Delta\varphi \, dx = -\int_0^\infty m'(t) \, dt = \varphi(0) . $$
:::

::: solution exr:pfs-bilaplacian
For $r = |x| > 0$ in $\mathbb{R}^n$ we have $\Delta r^p = p(p + n - 2) r^{p - 2}$. For $n = 3$ this gives $\Delta r = \frac2r$. It also holds in the sense of distributions. For a test function $\varphi$ we apply Green's formula to $\int_{|x| > \varepsilon} r\Delta\varphi \, dx$. The terms on the sphere $|x| = \varepsilon$ contain $r$ and $\partial_r r = 1$, and the area is $4\pi\varepsilon^2$, so they tend to $0$. So $\Delta^2\big( -\frac{r}{8\pi} \big) = -\Delta \frac{1}{4\pi r} = -\Delta\Phi = \delta$.

For $n = 5$ we have $\Delta r^{-1} = -2r^{-3}$, again without a term at $0$, since the terms on the sphere are of the size $\varepsilon^4 \cdot \varepsilon^{-2}$. By @eq:pfs-laplace $\Phi = \frac{\Gamma(3/2)}{4\pi^{5/2}} r^{-3} = \frac{1}{8\pi^2} r^{-3}$. So $\Delta^2(cr^{-1}) = -2c\Delta r^{-3} = 16\pi^2 c \, \delta$ and $c = \frac{1}{16\pi^2}$.
:::

::: solution exr:pfs-three-weights
1. Let $D = (\lambda_0 - \lambda_1)(\lambda_0 - \lambda_2)(\lambda_1 - \lambda_2)$. Then $a_0 = \frac{\lambda_1 - \lambda_2}{D}$, $a_1 = -\frac{\lambda_0 - \lambda_2}{D}$ and $a_2 = \frac{\lambda_0 - \lambda_1}{D}$. The numerators have the sum $0$. With the factors $\lambda_j$ the sum is $\lambda_0\lambda_1 - \lambda_0\lambda_2 - \lambda_1\lambda_0 + \lambda_1\lambda_2 + \lambda_2\lambda_0 - \lambda_2\lambda_1 = 0$. With the factors $\lambda_j^2$ it is $\lambda_0^2(\lambda_1 - \lambda_2) - \lambda_1^2(\lambda_0 - \lambda_2) + \lambda_2^2(\lambda_0 - \lambda_1)$, which is $D$ when we expand $D$. Each $\lambda_j$ is a root of $\lambda^3 = \sigma_1\lambda^2 - \sigma_2\lambda + \sigma_3$ with $\sigma_1 = \lambda_0 + \lambda_1 + \lambda_2$ and the other symmetric sums $\sigma_2$, $\sigma_3$. We multiply by $a_j$ and add. The first three sums give $\sigma_1$.
2. For $s = 2\pi i\xi + \lambda$ the quotient is $\frac{(2\lambda - s)^2}{s^2} = 1 - \frac{4\lambda}{s} + \frac{4\lambda^2}{s^2}$. The functions $\frac1s$ and $\frac{1}{s^2}$ are the transforms of $H(x)e^{-\lambda x}$ and $xH(x)e^{-\lambda x}$. So $e^{\lambda x}T = \delta - 4\lambda H(x) + 4\lambda^2 xH(x)$. The weights keep $4xH(x)$, and $P_2(2) = 4$. So $E = xH(x)$.
:::

::: solution exr:pfs-plane-wave
The density of $W_t$ depends on $|x|$ only, so we may take $\xi = (|\xi|, 0)$. Let $|x_1| < t$ and $b = \sqrt{t^2 - x_1^2}$. Then
$$ \int_{-b}^b \frac{dx_2}{2\pi\sqrt{b^2 - x_2^2}} = \frac{1}{2\pi} \Big[ \arcsin\frac{x_2}{b} \Big]_{-b}^b = \frac12 . $$
So the transform is $\frac12 \int_{-t}^t e^{-2\pi i x_1|\xi|} \, dx_1 = S_t(\xi)$ by Step 1 of the proof, and the mass is $S_t(0) = t$.

The solution has $\hat u = \partial_t S_t \, \hat g + S_t \, \hat h$ (@thm:fpde-wave). So
$$ u(x, t) = \frac{\partial}{\partial t} \int_{|y| < t} \frac{g(x - y)}{2\pi\sqrt{t^2 - |y|^2}} \, dy + \int_{|y| < t} \frac{h(x - y)}{2\pi\sqrt{t^2 - |y|^2}} \, dy , $$
which is Poisson's formula @eq:pwv-poisson.
:::

::: solution exr:pfs-liouville
1. We have $P(2\pi i\xi)\hat u = 0$. If $\chi \in C_c^\infty(\mathbb{R}^n \setminus \{ 0 \})$, then $\chi/P(2\pi i\xi)$ is a test function too, so $\hat u(\chi) = 0$. So the support of $\hat u$ is empty or $\{ 0 \}$, and $\hat u$ is a finite sum of derivatives of $\delta$ (@prop:lcvx-point-support). The inverse transform of such a sum is a polynomial.
2. $u$ is tempered by its bound, and the symbol $-4\pi^2|\xi|^2$ vanishes at $0$ only. So $u$ is a polynomial, $u = \sum_j u_j$ with $u_j$ homogeneous of degree $j$. For a fixed $x$ the polynomial $u(rx) = \sum_j r^j u_j(x)$ in $r$ is at most $C(1 + r|x|)^N$. So $u_j(x) = 0$ for $j > N$.

Part 1 applies to the heat operator too. A tempered solution of $u_t = \Delta u$ on all of $\mathbb{R}^n \times \mathbb{R}$ is a polynomial, for example $|x|^2 + 2nt$.
:::

::: solution exr:pfs-malgrange1956
1. Let $p(z) = \sum_q c_q z^q$ with $c_m = a$, and $p^*(z) = z^m \, \overline{p(1/\bar z)} = \sum_q \overline{c_q} z^{m - q}$. This is a polynomial with $p^*(0) = \bar a$, and $|p^*| = |p|$ for $|z| = 1$. By the mean value property $\bar aF(0) = \frac{1}{2\pi} \int p^*(e^{i\theta})F(e^{i\theta}) \, d\theta$. Take the modulus.
2. The coefficient of $z^m$ in $p$ is $P_m(\eta)$, and $F(0) = \hat\varphi(\xi)$. The product $p(z)F(z)$ is the transform of $e^{-z\eta \cdot x} P(\partial)\varphi$ at $\xi$, by an integration by parts. So $|P_m(\eta)\hat\varphi(\xi)|$ is at most the mean over $\theta$ of the moduli of these transforms with $z = e^{i\theta}$. We take the norm in $L^2$ over $\xi$, use Minkowski's inequality for integrals and Plancherel's theorem, and note that $|e^{-z\eta \cdot x}| \le e^{|\eta|R}$ for $|x| \le R$ and $|z| = 1$.
3. $P(-\partial)$ has the top part $(-1)^m P_m$. So $\lVert\varphi\rVert \le C\lVert P(-\partial)\varphi \rVert$ for all $\varphi \in C_c^\infty(U)$. On the subspace of all $P(-\partial)\varphi$ in $L^2(U)$ the map $P(-\partial)\varphi \mapsto \int f\varphi \, dx$ is well defined, linear, and bounded by $C\lVert f \rVert$. By the Hahn-Banach theorem and Riesz's theorem there is a $u \in L^2(U)$ with $\int u \, P(-\partial)\varphi \, dx = \int f\varphi \, dx$ for all $\varphi$. This is $P(\partial)u = f$.
:::

::: solution exr:pfs-lewy1957
1. By Green's theorem $\int_{|z| = r} u \, dz = i \int_{|z| < r} (u_x + iu_y) \, dx \, dy$. The derivative in $r$ is $i \int_0^{2\pi} (u_x + iu_y) \, r \, d\theta = i \int_0^{2\pi} (\psi' + 2izu_t) \, r \, d\theta = 2\pi ir\psi' - 2r \int_0^{2\pi} zu_t \, d\theta$. On the circle $dz = iz \, d\theta$, so the last integral is $-iV_t$. The derivative in $r$ is $2\pi ir\psi' + 2irV_t$. We divide by $\frac{ds}{dr} = 2r$.
2. Let $U = V + \pi\psi$. By part 1 $U_s = i(\pi\psi' + V_t) = iU_t$, that is $U_t + iU_s = 0$. This is the Cauchy-Riemann equation for $t + is$. As $s \to 0$, $V \to 0$ and $U \to \pi\psi$, which is real. By Schwarz's reflection $U$ extends to a holomorphic function near $0$, and $\pi\psi$ is its restriction to the real axis.
3. Take $f = \psi'(t)$ with $\psi'(t) = e^{-1/t}$ for $t > 0$ and $0$ for $t \le 0$. This is smooth and real. All derivatives at $0$ are $0$, but $\psi'$ is not $0$ near $0$. So $\psi$ is not analytic near $0$, and there is no solution $u$.
:::

::: solution exr:pfs-period
1. The largest errors are at the ends of the period.

   | $\ell$ | $8$ | $12$ | $16$ | $20$ |
   | --- | --- | --- | --- | --- |
   | error | $1.8 \cdot 10^{-2}$ | $3.3 \cdot 10^{-4}$ | $1.2 \cdot 10^{-6}$ | $9.2 \cdot 10^{-10}$ |

   The formula @eq:pfs-period-error gives the same digits.
2. The error is $2.5 \cdot 10^{-6}$. It comes from the two nearest copies, with the centers $\pm 8$, and $\frac{2}{\sqrt5} e^{-64/5}$ is this number.
3. We need $\frac{1}{\sqrt{17}} e^{-\ell^2/68} < 10^{-6}$, that is $\ell > 29.04$. With $\ell = 30$ the program gives $4.3 \cdot 10^{-7}$.
:::

::: solution exr:pfs-lean
The differences are not $0$ by `sub_ne_zero`, and then the sum is an identity of polynomials.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

example (x y z : ℝ) (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z) :
    1 / ((x - y) * (x - z)) + 1 / ((y - x) * (y - z))
      + 1 / ((z - x) * (z - y)) = 0 := by
  have h1 := sub_ne_zero.mpr hxy
  have h2 := sub_ne_zero.mpr hxz
  have h3 := sub_ne_zero.mpr hyz
  have h4 := sub_ne_zero.mpr hxy.symm
  have h5 := sub_ne_zero.mpr hxz.symm
  have h6 := sub_ne_zero.mpr hyz.symm
  field_simp
  ring
```
:::
