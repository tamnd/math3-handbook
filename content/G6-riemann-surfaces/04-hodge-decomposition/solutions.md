---
title: Solutions
---

## Check yourself

::: answer chk:hodg-examples
1. All corners become one vertex $q$, since a side of length $1$ is cut nowhere else. Each of the $3$ squares has $4$ sides, glued in pairs, so there are $6$ edges. Then $\chi = 1 - 6 + 3 = -2$ and $g = 2$.
2. $2g - 2 = 2$. The form $dz$ has no zero off $q$ and a zero of order $2$ at $q$.
3. $J(\varphi) = \int_{-1}^1 x^2 / 4 \, dx = 1/6$. For $\varepsilon = 0.1$ the bound is $0.1 / (2 \arctan 10) \approx 0.034$.
:::

::: answer chk:hodg-harmonic
1. By @eq:hodg-harmonic-chart: $x \, dx - y \, dy$ is harmonic, since $P_y = Q_x = 0$ and $P_x = 1 = - Q_y$. The form $x \, dy$ is not closed. The form $y \, dx + x \, dy = d(xy)$ is harmonic.
2. $dx = \frac{1}{2} dz + \overline{\frac{1}{2} dz}$, so $\alpha = \beta = \frac{1}{2} dz$.
3. In polar coordinates $\omega = dr/r$ and $\star \omega = d\theta$. So $\omega^{1, 0} = \frac{1}{2} (dr/r + i \, d\theta) = \frac{1}{2} \, dz/z$.
:::

::: answer chk:hodg-l2
1. The norm of $f \, dz$ squared is $2 \int |f|^2 \, dA$. It is infinite for $dx$ and for $dz/z$. For $dz/z^2$ it is $4 \pi \int_1^\infty r^{-3} \, dr = 2 \pi$. For $e^{-|z|^2} dz$ it is finite too.
2. The part in $E$ is $\cos 2 \pi x \, dx = d(\sin(2 \pi x) / 2 \pi)$. The part in $E^\star$ is $\cos 2 \pi y \, dx = \star dg$ with $g = - \sin(2 \pi y) / 2 \pi$. The harmonic part is $dx$.
3. A subspace contains the midpoint $\frac{1}{2} (k_n + k_m)$ and the points $k + c k'$. Closed gives $k \in K$ for the limit.
:::

::: answer chk:hodg-weyl
1. Then only $\partial_u P_\varepsilon + \partial_v Q_\varepsilon = 0$ follows. The averages need not be harmonic, and $\xi$ need not be smooth.
2. The mean value theorem is about circles. The weight must be constant on each circle about $w$ to give @eq:hodg-reproduce.
3. $u(0) = \int_0^\infty s \log s \; \kappa(s) \, ds$. For $0 < s < 1$ the factor $\log s$ is negative, so $u(0) < 0$.
:::

::: answer chk:hodg-decomposition
1. $\cos 2 \pi x \, dx$ is exact, so $h = dx + 2 \, dy$, with the norm $\sqrt{5}$.
2. On $\mathbb{D}$ every closed form is exact, so there is one class. It contains the harmonic differentials $0$ and $dz$. For $\mathbb{P}^1$ all three parts hold with $g = 0$, and all spaces in them are $0$.
3. A cube has $8$ vertices, $12$ edges and $6$ squares, so the dimension is $12 - 7 - 5 = 0$.
:::

::: answer chk:hodg-singularities
1. Near $p$ the form $\theta$ has type $(1, 0)$, so $i \star \theta = \theta$ and $\eta = 0$ there.
2. $d(z^{-2}) = - 2 \, dz/z^3$. The multiple $- \frac{1}{2} \sigma$ has the principal part $dz/z^3$.
3. $\frac{dz}{z} + \frac{dz}{z - 1}$. With $w = 1/z$ it is $- \frac{dw}{w} - \frac{dw}{w (1 - w)}$, with the residue $-2$ at $w = 0$.
:::

::: answer chk:hodg-functions
1. $V$ has the basis $1$, $\wp$, $\wp'$. From a function in $V$ subtract multiples of $\wp'$ and $\wp$ to remove the poles of order $3$ and $2$. The rest has a pole of order at most $1$ at one point, so it is constant. The dimension is $3 = 3 + 1 - 1$, equality in @eq:hodg-riemann-inequality.
2. $x^2$ has a pole of order $4$ and $y$ one of order $5$. So $x^2/y$ has a simple zero at $\infty$.
3. $|\nabla u|^2 = |n z^{n-1}|^2$, so $E(u) = 2 \pi n^2 \int_0^1 r^{2n - 1} \, dr = \pi n$.
:::

## Exercises

::: solution exr:hodg-torus-forms
1. The coefficients are constant, so $d(dx) = d(dy) = 0$. Also $\star dx = dy$ and $\star dy = - dx$ are closed.
2. With $dx = \frac{1}{2} (dz + d\bar z)$ and $dy = \frac{1}{2i} (dz - d\bar z)$ we get $\omega^{1, 0} = \frac{1}{2} (a - ib) \, dz$ and $\omega^{0, 1} = \frac{1}{2} (a + ib) \, d\bar z$. The norm squared is $\int (|a|^2 + |b|^2) \, dA = (|a|^2 + |b|^2) A$.
:::

::: solution exr:hodg-star-harmonic
1. $d(\star \omega) = 0$ holds since $\omega$ is harmonic, and $d \star (\star \omega) = - d\omega = 0$.
2. By @eq:hodg-parts-star, $\star \omega = - i \omega$ means $\omega^{0, 1} = \frac{1}{2} (\omega - i \star \omega) = 0$, that is, $\bar\beta = 0$ in @prop:hodg-harmonic-split.
:::

::: solution exr:hodg-exact-coexact
1. As in @eq:hodg-by-parts, $df \wedge \star \overline{\star dg} = - df \wedge d\bar g = - d(f \, d\bar g)$. Its integral over the compact surface is $0$ by Stokes's theorem.
2. $\star dy = - dx$, so the inner product is $- \| dx \|^2 = - \pi$. The functions $x$ and $y$ do not have compact support in $\mathbb{D}$, so $dx$ and $\star dy$ need not lie in $E$ and $E^\star$.
:::

::: solution exr:hodg-l-cover
1. For $dz = dx + i \, dy$ the integrand is $1 + 1 = 2$, so $\| dz \|^2$ is twice the area, $2 (1 + a + b)$.
2. All gluing translations are by $1$, $1 + a$, $i$ or $i (1 + b)$, which lie in the lattice. So the map is well defined, and it is holomorphic in the charts $z$. At $q$ it is $w \mapsto w^3$. A general point of the torus has one preimage in each of the $1 + a + b$ unit squares of $P$, so the degree is $1 + a + b$. The only ramification point is $q$ with $e_q = 3$, since $z$ is a chart elsewhere. The formula reads $2 = (1 + a + b) \cdot 0 + 2$.
3. The function $\wp \circ f$ for the lattice $\mathbb{Z} + i \mathbb{Z}$.
:::

::: solution exr:hodg-split
1. $\alpha = 2 \omega^{1, 0}$ is holomorphic by @prop:hodg-harmonic-split. Since $\omega$ and $\star \omega$ are real, $\operatorname{Re} \alpha = \omega$. If $\operatorname{Re} \alpha' = \omega$ too, then $\gamma = \alpha - \alpha'$ has $\gamma = - \bar\gamma$, a form of both types, so $\gamma = 0$.
2. $\alpha = du + i \star du = f \, dz$ with $f$ holomorphic. On the disc $f$ has a primitive $F$. Then $d \operatorname{Re} F = \operatorname{Re} \alpha = du$, and $F$ plus a real constant has the real part $u$.
:::

::: solution exr:hodg-parallelogram
1. $\| u \pm v \|^2 = \| u \|^2 \pm 2 \operatorname{Re} \langle u, v \rangle + \| v \|^2$. Add the two.
2. For $u = (1, 0)$ and $v = (0, 1)$ the left side is $1 + 1 = 2$, and the right side is $4$. The distance from $(0, 1)$ to $(t, 0)$ is $\max(|t|, 1)$. It is $1$ for all $|t| \le 1$.
:::

::: solution exr:hodg-sphere
$\mathbb{P}^1$ is simply connected, so the closed form $\omega$ has only zero periods and $\omega = df$. Then $d \star df = 0$, so $f$ is harmonic and constant by @lem:hodg-harmonic-constant, and $\omega = 0$. Each $\alpha \in \Omega(\mathbb{P}^1)$ is harmonic by @prop:hodg-harmonic-split, so it is $0$.
:::

::: solution exr:hodg-zero-periods
Part 2 contains part 1. The form $\omega = \operatorname{Re} \alpha$ is harmonic, and its periods are the real parts of the periods of $\alpha$. So $\omega = dF$ with $F$ smooth, $F$ is harmonic, and $F$ is constant by @lem:hodg-harmonic-constant. So $\operatorname{Re} \alpha = 0$. By the uniqueness in @exr:hodg-split, $\alpha = 0$.
:::

::: solution exr:hodg-torus-parts
Let $\theta = 2 \pi (x + y)$, $f = \frac{1}{4 \pi} \sin \theta$ and $g = - f$. Then $df = \frac{1}{2} \cos \theta \, (dx + dy)$, and $\star dg = - \frac{1}{2} \cos \theta \, (dy - dx) = \frac{1}{2} \cos \theta \, (dx - dy)$. The sum is $\cos \theta \, dx = \omega$, so $h = 0$. The mean of $\cos^2 \theta$ is $\frac{1}{2}$, so $\| \omega \|^2 = \frac{1}{2}$ and $\| df \|^2 = \| \star dg \|^2 = \frac{1}{4} \cdot 2 \cdot \frac{1}{2} = \frac{1}{4}$.
:::

::: solution exr:hodg-disc
1. $\langle z^n \, dz, z^m \, dz \rangle = 2 \int_{\mathbb{D}} z^n \bar z^m \, dA = 2 \int_0^1 r^{n + m + 1} \, dr \int_0^{2 \pi} e^{i (n - m) \theta} \, d\theta$. This is $0$ for $n \ne m$ and $4 \pi / (2n + 2)$ for $n = m$. Orthogonal nonzero elements are independent.
2. Let $\omega = f \, dz + \overline{h \, dz} \in \mathcal{H}(\mathbb{C})$. The two types are orthogonal at each point, so $2 \int |f|^2 \, dA \le \| \omega \|^2$. The value $f(w)$ is the mean of $f$ over the disc $D$ of radius $R$ about $w$. By Cauchy-Schwarz $|f(w)|^2 \le \frac{1}{\pi R^2} \int_D |f|^2 \, dA \le \| \omega \|^2 / (2 \pi R^2)$. Let $R \to \infty$. So $f = 0$, and in the same way $h = 0$.
:::

::: solution exr:hodg-convex
1. In the proof of @thm:hodg-projection, part 1 uses only that $C$ is not empty and closed and contains the midpoint $\frac{1}{2} (k_n + k_m)$.
2. For $c \in C$ and $0 < t \le 1$ the point $k + t (c - k)$ is in $C$. So $\| x - k \|^2 \le \| x - k \|^2 - 2t \operatorname{Re} \langle x - k, c - k \rangle + t^2 \| c - k \|^2$. Divide by $t$ and let $t \to 0$. Conversely, if $k$ has the property, then $\| x - c \|^2 = \| x - k \|^2 - 2 \operatorname{Re} \langle x - k, c - k \rangle + \| c - k \|^2 \ge \| x - k \|^2$. So $k$ is the nearest point.
3. A subspace $K$ is convex and not empty. For $k' \in K$ take $c = k + s k'$ with any scalar $s$. Then $\operatorname{Re} (\bar s \langle x - k, k' \rangle) \le 0$ for all $s$. With $s = \langle x - k, k' \rangle$ this gives $\langle x - k, k' \rangle = 0$. Conversely $x - k \in K^\perp$ gives the property of part 2.
:::

::: solution exr:hodg-weyl-functions
Let $u_\varepsilon(w) = \langle \xi, \rho_\varepsilon(z - w) \rangle$ for $w$ in a disc $|w| < R - \varepsilon$, where the closed disc $|w| \le R$ lies in $U$. Uniform convergence with supports in one compact set gives convergence in the norm, so the two rules of Section 4.4 hold. Two derivatives in $w$ equal two derivatives in $z$, so $\Delta u_\varepsilon(w) = \langle \xi, \Delta \rho_\varepsilon(z - w) \rangle = 0$. So $u_\varepsilon$ is harmonic. As in Step 2 of @thm:hodg-weyl, $u_\varepsilon = u_\delta$ where both are defined, which gives a harmonic $u$ on $|w| < R$. As in Step 3, $\int u \bar\varphi \, dA = \langle \xi, \varphi_\varepsilon \rangle \to \langle \xi, \varphi \rangle$ for $\varphi$ with support in the disc. If $u$ and $u'$ come from two discs, then $\int (u - u') \bar\varphi \, dA = 0$ for all $\varphi$ with support in the overlap, so $u = u'$ there. A partition of unity gives the statement for all $\varphi \in C^\infty_c(U)$.
:::

::: solution exr:hodg-real-dimension
1. Let $\omega$ be a real closed form with the harmonic differential $h$ in its class. Then $\omega - \bar h$ is exact and $\bar h$ is harmonic, so $\bar h = h$. So the real harmonic differentials are isomorphic to $H^1(X)$, of real dimension $2g$. By @exr:hodg-split the real linear map $\omega \mapsto \omega + i \star \omega$ from them to $\Omega(X)$ is injective, with the inverse $\operatorname{Re}$. The real part of $\alpha \in \Omega(X)$ is harmonic, so the map is onto. So $\dim_{\mathbb{R}} \Omega(X) = 2g$.
2. The map $\Omega(X) \to \mathbb{R}^{2g}$ that takes $\alpha$ to the numbers $\operatorname{Re} \int_{c_j} \alpha$ is linear over $\mathbb{R}$. It is injective by @exr:hodg-zero-periods. Both sides have the dimension $2g$, so it is bijective.
:::

::: solution exr:hodg-genus-zero
1. Let $\sigma$ be the differential of @thm:hodg-singularities for $p$ and $n = 1$, and let $\sigma - d(1/z) = dG$ with $G$ holomorphic on a disc about $p$. Take a cutoff function $\chi$ with support in the disc and $\chi = 1$ near $p$. The form $\tilde\sigma = \sigma - d(\chi \cdot (1/z + G))$ is $0$ near $p$, so it is smooth and closed on $X$. Since $H^1(X; \mathbb{C}) = 0$, $\tilde\sigma = dS$. Then $f = S + \chi \cdot (1/z + G)$ has $df = \sigma$ off $p$. So $f$ is holomorphic there, and near $p$ it is $1/z$ plus a holomorphic function.
2. This is @cor:brc-simple-pole.
:::

::: solution exr:hodg-weyl1940
1. The identity $\nabla \cdot (v \times \nabla f) = \nabla f \cdot (\nabla \times v)$ and the divergence theorem give $\langle \nabla f, \nabla \times v \rangle = 0$. So $E \perp S$, the sum $E \oplus S$ is closed as in Section 4.3, and $H = (E \oplus S)^\perp$ exists by @thm:hodg-projection.
2. Let $\xi \in H$, let $\rho_\varepsilon$ be a radial weight on $\mathbb{R}^3$ as in Section 4.4, and let $e_1, e_2, e_3$ be the standard basis. Put $F_j(w) = \langle \xi, \rho_\varepsilon(z - w) \, e_j \rangle$ and $F = (F_1, F_2, F_3)$. With $f = \rho_\varepsilon(z - w)$ we get $0 = \langle \xi, \nabla f \rangle = - (\nabla \cdot F)(w)$. The fields $v = f e_j$ have the curl $\nabla f \times e_j$, and $\langle \xi, \nabla f \times e_j \rangle = 0$ for $j = 1, 2, 3$ gives $\nabla \times F = 0$. So $\Delta F = \nabla (\nabla \cdot F) - \nabla \times (\nabla \times F) = 0$, and each $F_j$ is harmonic. By the mean value theorem on spheres, Steps 2 to 4 of the proof of @thm:hodg-weyl go through with balls in place of discs.
3. The components $h_j$ of a field $h \in H$ are harmonic on $\mathbb{R}^3$, and $\int |h_j|^2 \le \| h \|^2$. The mean over a ball $B$ of radius $R$ and Cauchy-Schwarz give $|h_j(w)|^2 \le \| h \|^2 / \operatorname{vol}(B) \to 0$.
:::

::: solution exr:hodg-hilbert1900
1. Let $\delta^2$ be the infimum, and write $\| f' \|^2$ for the energy. The function $\frac{1}{2} (f_n + f_m)$ is admissible, so $\| f_n' + f_m' \|^2 \ge 4 \delta^2$, and @eq:hodg-parallelogram gives $\| f_n' - f_m' \|^2 \le 2 \| f_n' \|^2 + 2 \| f_m' \|^2 - 4 \delta^2 \to 0$. Since $f_n - f_m$ is $0$ at $0$, Cauchy-Schwarz gives $|f_n(x) - f_m(x)| \le \int_0^1 |f_n' - f_m'| \le \| f_n' - f_m' \|$. So the sequence converges uniformly. For $\ell(x) = a + (b - a) x$ and an admissible $f$, $\int_0^1 \ell' (f' - \ell') \, dx = 0$, so $\| f' \|^2 = \| \ell' \|^2 + \| f' - \ell' \|^2$. The infimum is $(b - a)^2$, and $f_n \to \ell$.
2. For $x > 0$, $\varphi_\varepsilon(x) \to 1$, for $x < 0$ it tends to $0$, and $\varphi_\varepsilon(0) = \frac{1}{2}$. The limit is not continuous, so the convergence is not uniform.
3. For $\varepsilon < |z| < 1$, $|\nabla u_\varepsilon| = 1 / (r \log(1/\varepsilon))$, and $u_\varepsilon = 1$ for $|z| \le \varepsilon$. The energy is $\frac{2 \pi}{\log(1/\varepsilon)^2} \int_\varepsilon^1 \frac{dr}{r} = \frac{2 \pi}{\log(1/\varepsilon)} \to 0$. A function with the energy $0$ is constant, which contradicts $u = 0$ on the circle and $u(0) = 1$.
:::

::: solution exr:hodg-compute-dirichlet
1. The errors are $1.06 \cdot 10^{-3}$, $2.76 \cdot 10^{-4}$, $7.07 \cdot 10^{-5}$ and $1.77 \cdot 10^{-5}$, after about $45$, $184$, $712$ and $2711$ sweeps.
2. The error falls by a factor near $4$. The step is halved, and the equation of the mean has an error of the fourth order in the step, which adds up to an error of the second order. The number of sweeps grows by a factor near $4$.
3. With the step $s$, the mean of $x^2 - y^2$ over the four neighbours is $\frac{1}{4} (4x^2 + 2s^2 - 4y^2 - 2s^2) = x^2 - y^2$. So this function solves the discrete problem. The solution is unique, since the largest and the least value of the difference of two solutions occur at the boundary.
:::

::: solution exr:hodg-lean-projection
A closed subspace of a complete space is complete, and then Mathlib finds the orthogonal projection onto $K$.

```lean
import Mathlib.Analysis.InnerProductSpace.Projection.Submodule

example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [CompleteSpace V]
    (K : Submodule ℝ V) (hK : IsClosed (K : Set V)) : K ⊔ Kᗮ = ⊤ := by
  have : CompleteSpace K := hK.completeSpace_coe
  exact Submodule.sup_orthogonal_of_hasOrthogonalProjection
```
:::
