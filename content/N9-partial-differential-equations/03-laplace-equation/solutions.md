---
title: Solutions
---

## Check yourself

::: answer chk:plp-opening
1. For each $c$: the Laplacian is $2 - 2 = 0$, and $xy$ and $z$ add nothing.
2. The function is $\frac{A}{r} + B$ with $A + B = 1$ and $\frac{A}{2} + B = 0$. So $A = 2$, $B = -1$, and the value at $r = \frac32$ is $\frac43 - 1 = \frac13$.
3. The first one is harmonic, by @prop:plp-rotation with $R = -I$. The second has the Laplacian $2|\nabla u|^2$. It is harmonic only if $\nabla u = 0$ everywhere, so only for constant $u$.
:::

::: answer chk:plp-mean-values
1. By symmetry the means of $x_1^2, \dots, x_n^2$ are equal, and their sum is $r^2$. So each is $\frac{r^2}{n}$. The mean of $x_2$ is $0$, so the mean of $3x_1^2 - x_2$ is $\frac{3r^2}{n}$.
2. No. The ball contains the point $0$, where $u$ need not be defined. For $u = \log |x|$ the mean over such a circle is $\log r$, and $\log r > \log |x|$. Indeed, let $s = |x|/r < 1$ and let $e$ be a unit vector. By symmetry the mean of $\log|x + r\xi| - \log r$ over the unit circle is the mean of $\log |e + s\xi|$. The function $y \mapsto \log |e + y|$ is harmonic for $|y| < 1$, so this mean is $\log |e| = 0$.
3. In @eq:plp-mollified the factor $\psi_\varepsilon(s)$ is constant on each sphere around $x$. So it comes out of the integral over the sphere, and the mean of $u$ remains.
:::

::: answer chk:plp-maximum
1. No. Then $1$ would be the maximum over $\bar U$, attained in $U$, and $u$ would be constant on $U$ and on $\bar U$. But both $0$ and $1$ are boundary values.
2. By at most $0.01$, by @cor:plp-uniqueness.
3. By @eq:plp-bound with $F = 1$, $R = 1$ and $n = 3$, $|u(x)| \le \frac16 (1 - |x - c|^2) \le \frac16$.
:::

::: answer chk:plp-hopf
1. It is negative. The strong maximum principle for $-u$ gives $u > u(z)$ inside the ball. So Hopf's lemma applies to $-u$ and gives $\partial_\nu(-u)(z) > 0$.
2. The data must satisfy $n\omega_n = \int h \, dS = -\int f \, dx = -f \omega_n$, so $f = -n$. Then $u = \frac12 |x|^2$ is a solution, since $\Delta u = n$ and $\partial_\nu u = |x| = 1$ on the sphere.
3. Near the center $\Delta v < 0$, so the maximum principle does not apply to $u + \eta v$ there. The ring also gives an inner sphere on which $u$ is below $u(z)$ by a fixed amount $m$.
:::

::: answer chk:plp-derivatives
1. For each $r < 1$, $|\nabla u(0)| \le \frac{4}{\pi r}$. So $|\nabla u(0)| \le \frac4\pi \approx 1.27$. For $u = x_1$ the value is $1$.
2. Yes. Since $5 + \sqrt{|x|} \le 6(1 + |x|)$, part 2 of @cor:plp-liouville shows that $u$ is affine. An affine function that is not constant grows like $|x|$ along some line, which is faster than $\sqrt{|x|}$.
3. It is $0$, by the remark after @prop:plp-analytic: $\mathbb{R}^2$ is connected.
:::

::: answer chk:plp-harnack
1. With $\frac{\rho}{R} = \frac13$ the bounds @eq:plp-harnack-r3 are $\frac{2/3}{16/9} = \frac38$ and $\frac{4/3}{4/9} = 3$. So $\frac34 \le u(x) \le 6$.
2. The sequence is not increasing where $x_1 < 0$. The inequality $u_k \le u_{k+1}$ must hold on all of $U$.
3. An affine $u \ge 0$ on $(-1, 1)$ is $a + bx$ with $|b| \le a$. The quotient $\frac{a + |b|/2}{a - |b|/2}$ is largest for $|b| = a$, and then it is $3$. So $C = 3$.
:::

::: answer chk:plp-weyl
1. Yes. The set of points with rational $x_1$ is a null set, so the integrals are those of $x_2$, which is harmonic. So $v = x_2$.
2. Let $\varphi \in C_c^\infty(U)$ vanish outside the compact set $K$. Then $\int_U u_k \, \Delta\varphi \, dx = 0$, and $\big| \int_U (u - u_k) \Delta\varphi \, dx \big| \le \max |\Delta\varphi| \int_K |u - u_k| \, dx \to 0$. So @eq:plp-weyl holds for $u$, and @thm:plp-weyl gives the claim.
3. The function $u$ need not be integrable on $U$, only on compact subsets. Also, for $x$ near $\partial U$ the ball $B(x, \varepsilon)$ leaves $U$, and then $\psi$ is not in $C_c^\infty(U)$.
:::

::: answer chk:plp-subharmonic
1. The Laplacian is $2 + 2a$. By @prop:plp-subharmonic-rules it is subharmonic exactly for $a \ge -1$.
2. No. The function $\max(x_1, 0)$ is subharmonic on $\mathbb{R}^n$, and it is $0$ on a half space.
3. On the sphere the values are $1$, so $h = 1$. The lift is $1$ on the ball and $|x|^2$ outside.
:::

::: answer chk:plp-discrete
1. There are four unknowns. By symmetry the two upper ones have a value $a$ and the two lower ones a value $b$. Then $4a = 1 + a + b$ and $4b = a + b$. So $a = 3b$ and $9b = 1 + b$. This gives $b = \frac18$ and $a = \frac38$.
2. We need $N^2 \ge \frac{\pi^4}{48} \cdot 10^6$, so $N \ge 1425$. By the table the true error for the function there is smaller.
3. By @eq:plp-energy-step it does not change $J$. The solution is the only minimum point of $J$, so another start has a larger $J$. The values cannot converge to the solution, since $J$ is continuous. They cannot converge to other values either. In a limit all changes $2d$ would be $0$, so all equations would hold, and the limit would be the solution.
:::

::: answer chk:plp-c1-link
1. $\omega_{\mathrm{opt}} = 1.9391$ and $\rho = 0.9391$. The number of sweeps is about $\log 10 / (-\log 0.9391) = 37$.
2. With $|\Delta_h E| \le \tau$ we have $AE = -h^2 \Delta_h E$. So $|E| \le \frac{\tau}{8}$ says that the maximum norm of $A^{-1}$ is at most $\frac{1}{8h^2} = \frac{N^2}{8}$.
:::

## Exercises

::: solution exr:plp-which
1. $6x - 6x = 0$: harmonic.
2. $4e^{2x} \sin y - e^{2x} \sin y = 3e^{2x} \sin y$: not harmonic.
3. $2 + 2 - 4 = 0$: harmonic.
4. Harmonic: this is $|x|^{2 - n}$ with $n = 4$. By @eq:plp-radial-laplacian the Laplacian is $6r^{-4} + \frac3r (-2r^{-3}) = 0$.
5. $2r^{-3} + \frac1r (-r^{-2}) = r^{-3}$: not harmonic.
:::

::: solution exr:plp-constant
The Laplacian is $2 + 2 + 2a$. It is $0$ for $a = -2$. The function is subharmonic if and only if $4 + 2a \ge 0$, so for $a \ge -2$.
:::

::: solution exr:plp-mean
By symmetry the means of $x^2$, $y^2$ and $z^2$ are equal, and their sum is $1$. The mean of $y$ is $0$. So the mean is $\frac13$.

A point of the second sphere is $(1 + 2\xi_1, 2 + 2\xi_2, 2\xi_3)$ with $|\xi| = 1$. The function there is $1 + 4\xi_1 + 4\xi_1^2 + 6 + 6\xi_2$. Its mean is $1 + \frac43 + 6 = \frac{25}{3}$. The value at the center is $7$. The function $x^2$ is not harmonic, so the two numbers differ.
:::

::: solution exr:plp-max-disc
The function is harmonic, so the maximum and the minimum lie on the circle. There $x^2 - y^2 = \cos 2\theta$. The maximum $1$ is attained at $(\pm 1, 0)$ and the minimum $-1$ at $(0, \pm 1)$. The function is not constant and the disc is connected, so there are no further points inside.
:::

::: solution exr:plp-radial
1. For $x \ne 0$, $\frac{\partial r}{\partial x_j} = \frac{x_j}{r}$, so $u_{x_j} = \varphi'(r) \frac{x_j}{r}$. Then
$$ u_{x_j x_j} = \varphi''(r) \frac{x_j^2}{r^2} + \varphi'(r) \Big( \frac1r - \frac{x_j^2}{r^3} \Big) . $$
Add over $j$. Since $\sum x_j^2 = r^2$, the sum is $\varphi'' + \varphi' \big( \frac{n}{r} - \frac1r \big)$.
2. We have $\frac{d}{dr} \big( r^{n-1} \varphi' \big) = r^{n-1} \big( \varphi'' + \frac{n-1}{r} \varphi' \big)$. So $u$ is harmonic if and only if $r^{n-1} \varphi'(r)$ is a constant $c$ on $(a, b)$, which means $\varphi'(r) = c r^{1-n}$. For $n = 2$ this is $\varphi = c \log r + B$. For $n \ge 3$ it is $\varphi = \frac{c}{2 - n} r^{2-n} + B$. With $A = c$ and $A = \frac{c}{2-n}$ we get @eq:plp-radial.
:::

::: solution exr:plp-square-harmonic
We have $\Delta(u^2) = 2|\nabla u|^2 + 2u \Delta u = 2|\nabla u|^2$. So $\nabla u = 0$ on $U$, and $u$ is constant on the connected set $U$. If $U$ is not connected, $u$ is constant on each component, and the constants can differ: then $u$ and $u^2$ are both harmonic.
:::

::: solution exr:plp-ball-source
Part 2 of @prop:plp-bound with $g = 0$, $F = 1$, $c = 0$, $R = 1$ gives $u \le \frac{1 - |x|^2}{2n}$. Part 1 with $0$ and $u$ gives $u \ge 0$. The function $v = \frac{1 - |x|^2}{2n}$ is itself a solution: $-\Delta v = \frac{2n}{2n} = 1$ and $v = 0$ on the sphere. By uniqueness $u = v$, and the upper bound is attained everywhere.
:::

::: solution exr:plp-gradient-subharmonic
Write $u_i$ and $u_{ij}$ for the derivatives. Each $u_i$ is harmonic by @cor:plp-smooth, so $\Delta(u_i^2) = 2|\nabla u_i|^2$. The sum over $i$ gives
$$ \Delta |\nabla u|^2 = 2 \sum_{i,j} u_{ij}^2 \ge 0 . $$
By @prop:plp-subharmonic-rules, $|\nabla u|^2$ is subharmonic. If it has a maximum at a point of the connected set $U$, it is constant. Then all $u_{ij}$ are $0$, all $u_i$ are constant, and $u$ is affine. So for other $u$ the function $|\nabla u|$ has no maximum in $U$. For a field without sources, the largest strength is on the boundary.
:::

::: solution exr:plp-positive
Let $x, y \in \mathbb{R}^n$ and $d = |x - y|$. For $R > 0$ we have $B(x, R) \subseteq B(y, R + d)$. Since $u > 0$, the mean value property over both balls gives
$$ u(x) \le \frac{1}{\omega_n R^n} \int_{B(y, R + d)} u \, d\xi = \Big( \frac{R + d}{R} \Big)^n u(y) . $$
Let $R \to \infty$. Then $u(x) \le u(y)$. The points can change roles, so $u(x) = u(y)$.

If $u \le M$, then $M + 1 - u$ is harmonic and positive, so it is constant.
:::

::: solution exr:plp-gradient
1. Let $B = B(x, r)$. The function $e \cdot \nabla u = \operatorname{div}(ue)$ is harmonic by @cor:plp-smooth. By the mean value property and @eq:plp-divergence with $F = ue$,
$$ e \cdot \nabla u(x) = \frac{1}{\omega_n r^n} \int_B \operatorname{div}(ue) \, dy = \frac{1}{\omega_n r^n} \int_{\partial B} u \, (e \cdot \nu) \, dS . $$
Here $|e \cdot \nu| \le 1$, and the area of $\partial B$ is $n \omega_n r^{n-1}$. So $|e \cdot \nabla u(x)| \le \frac{n}{r} \max_{\partial B} |u|$. If $\nabla u(x) \ne 0$, take $e = \nabla u(x)/|\nabla u(x)|$.
2. The same formula gives $|e \cdot \nabla u(x)| \le \frac{n}{r} \max_{\partial B} |u| \cdot \mu$, where $\mu$ is the mean of $|e \cdot \nu|$ over the sphere. For $n = 3$, with $t = e \cdot \nu$ as in @ex:plp-shell, $\mu = \frac12 \int_{-1}^1 |t| \, dt = \frac12$. The bound is $\frac{3}{2r} \max_{\partial B} |u|$.
:::

::: solution exr:plp-polynomial
Let $|\alpha| = m = k + 1$, $x \in \mathbb{R}^n$ and $r > 0$. On $\bar B(x, r)$ we have $|u| \le C(1 + |x| + r)^k$. By @eq:plp-derivative-bound
$$ |D^\alpha u(x)| \le \Big( \frac{nm}{r} \Big)^{k+1} C (1 + |x| + r)^k . $$
As $r \to \infty$ the right side tends to $0$. So all derivatives of order $k + 1$ are $0$ on $\mathbb{R}^n$. Taylor's formula at $0$ (part 1 of @thm:taylor-higher-order-rn) has the remainder $0$, so $u$ is its Taylor polynomial of degree at most $k$.
:::

::: solution exr:plp-removable
1. Let $w = u - h$ for $0 < |x| < \rho$. Both functions are bounded, so $|w| \le K$, and $w$ is continuous up to $|x| = \rho$ with the value $0$ there. Let $G(x) = \log \frac{\rho}{|x|}$ for $n = 2$ and $G(x) = |x|^{2-n} - \rho^{2-n}$ for $n \ge 3$. By @prop:plp-radial, $G$ is harmonic. It is positive for $0 < |x| < \rho$, it is $0$ for $|x| = \rho$, and $G \to \infty$ as $x \to 0$.
   Let $\varepsilon > 0$. For small $\delta > 0$ we have $\varepsilon G \ge K$ on the sphere $|x| = \delta$. So $\pm w - \varepsilon G \le 0$ on both boundary spheres of the ring $\delta < |x| < \rho$. By the maximum principle $|w| \le \varepsilon G$ in the ring. Since $\delta$ can be as small as we like, this holds for $0 < |x| < \rho$. Let $\varepsilon \to 0$. Then $w = 0$, so $u = h$ for $0 < |x| < \rho$. The function $h$ is harmonic at $0$ too, and it extends $u$.
2. The bound is used only for $\varepsilon G \ge |w|$ on the small sphere. For $n \ge 3$ it is enough that $|x|^{n-2} u(x) \to 0$ as $x \to 0$. The function $|x|^{2-n}$ shows that one cannot ask for less than this limit.
:::

::: solution exr:plp-exterior
1. By @prop:plp-radial take $\log |x|$ for $n = 2$ and $1 - |x|^{2-n}$ for $n \ge 3$. With $u = 0$ this gives two solutions with the same boundary values.
2. Let $w$ be the difference of two solutions. It is harmonic on $E$, $0$ for $|x| = 1$, and it tends to $0$ at infinity. Let $\varepsilon > 0$, and take $S$ with $|w| \le \varepsilon$ for $|x| \ge S$. By the maximum principle on $1 < |x| < S$, $|w| \le \varepsilon$ there. So $|w| \le \varepsilon$ on $E$ for each $\varepsilon$, and $w = 0$.
3. Let $|w| \le K$ be the difference of two bounded solutions, and let $\varepsilon > 0$. For $S > 1$ with $\varepsilon \log S \ge K$ we have $\pm w \le \varepsilon \log |x|$ for $|x| = 1$ and for $|x| = S$. So this holds for $1 < |x| < S$. Since $S$ can be as large as we like, $|w| \le \varepsilon \log |x|$ on $E$. Let $\varepsilon \to 0$.
:::

::: solution exr:plp-corner
1. $\Delta(xy) = 0$. In $Q$ both coordinates are positive, so $u < 0 = u(0)$, and $u \le 0$ on $\bar Q$. The gradient $(-y, -x)$ is $0$ at the origin.
2. Let $B(c, \rho) \subseteq Q$ with $0$ on its boundary. Then $|c| = \rho$. The ball lies in $x > 0$, so $c_1 \ge \rho$, and in the same way $c_2 \ge \rho$. Then $|c| \ge \sqrt2 \, \rho > \rho$, which is a contradiction. So @thm:plp-hopf does not apply at $0$.
3. Let $u = -r^{\pi/\alpha} \sin \frac{\pi\theta}{\alpha}$, minus the imaginary part of $z^{\pi/\alpha}$. It is harmonic on $S$, it is negative there, and it is $0$ on the two straight sides. Since $\frac{\pi}{\alpha} > 1$, $\frac{u}{r} \to 0$ as $r \to 0$. So the derivative at $0$ is $0$ in each direction. For $\alpha = \frac\pi2$ this is $-2xy$.
:::

::: solution exr:plp-harnack-1887
1. Let $r < S < R$. The Poisson formula in the disc of radius $S$ is
$$ u(re^{i\theta}) = \frac{1}{2\pi} \int_0^{2\pi} \frac{S^2 - r^2}{S^2 - 2Sr \cos(\theta - t) + r^2} \, u(Se^{it}) \, dt . $$
The denominator lies between $(S - r)^2$ and $(S + r)^2$. So the kernel lies between $\frac{S - r}{S + r}$ and $\frac{S + r}{S - r}$. Since $u \ge 0$, and since the mean of $u(Se^{it})$ is $u(0)$, we get the bounds with $S$ in place of $R$. Let $S \to R$.
2. Write $q = q(r)$. The function $M - u$ is at least $0$, and $q(|z|) \le q$ for $|z| \le r$. So $M - u(z) \ge \frac1q (M - u(0))$. In the same way $u(z) - m \ge \frac1q (u(0) - m)$. Hence
$$ \max_{|z| \le r} u \le M - \frac{M - u(0)}{q} , \qquad \min_{|z| \le r} u \ge m + \frac{u(0) - m}{q} . $$
The difference is at most $(M - m) \big( 1 - \frac1q \big)$, and $1 - \frac{R - r}{R + r} = \frac{2r}{R + r}$.
3. By part 2, $\omega(r) \le \frac{2r}{R + r} \, \omega(R) \le 2r \, \frac{\omega(R)}{R}$ for each $R > r$. If $\frac{\omega(R)}{R}$ does not stay above a positive number, it is as small as we like for some large $R$. So $\omega(r) = 0$ for each $r$, and $u$ is constant. The function $x$ with $\omega(R) = 2R$ shows that the condition is sharp.
:::

::: solution exr:plp-hopf-1952
1. Let $w$ have a local maximum at $x$. Then $\nabla w(x) = 0$, and the matrix $H$ of second derivatives has $e^{\mathsf T} H e \le 0$ for each $e$. Let $e_1, \dots, e_n$ be orthonormal eigenvectors of the matrix $(a_{ij}(x))$ with the eigenvalues $\mu_k \ge \lambda > 0$. Then $Lw(x) = \sum_{i,j} a_{ij} H_{ij} = \sum_k \mu_k \, e_k^{\mathsf T} H e_k \le 0$.
2. The derivatives of $e^{-\alpha|x|^2}$ are $-2\alpha x_i e^{-\alpha|x|^2}$ and $(4\alpha^2 x_i x_j - 2\alpha \delta_{ij}) e^{-\alpha|x|^2}$, where $\delta_{ij}$ is $1$ for $i = j$ and $0$ otherwise. Each $a_{ii}$ is at most $\Lambda$. So for $\frac R2 < |x| < R$
$$ Lv \ge 2\alpha e^{-\alpha|x|^2} \big( 2\alpha\lambda|x|^2 - n\Lambda - \beta|x| \big) \ge 2\alpha e^{-\alpha|x|^2} \Big( \frac{\alpha\lambda R^2}{2} - n\Lambda - \beta R \Big) . $$
   This is positive for $\alpha > \frac{2(n\Lambda + \beta R)}{\lambda R^2}$. In the proof of @thm:plp-hopf the function $w = u - u(z) + \eta v$ now has $Lw > 0$ in the ring. By part 1 it has no maximum in the ring, so its maximum over the closed ring lies on one of the two spheres. There $w \le 0$. The rest of the proof does not change.
3. Let $M$ be the maximum and $W = \{ x \in U : u(x) = M \}$. Suppose that $W \ne U$. Since $U$ is connected and $W$ is closed in $U$ and not empty, $W$ is not open. So there is a $y \in W$ such that each ball around $y$ contains points of $U \setminus W$. Take $d > 0$ with $B(y, 2d) \subseteq U$ and a point $p \in B(y, d)$ with $u(p) < M$. The distance $\rho$ from $p$ to $W$ satisfies $0 < \rho \le |p - y| < d$. The ball $\bar B(p, d)$ lies in $U$. So the distance is attained at a point $z \in W$, and $u < M$ on $B(p, \rho)$.
   By part 2 the derivative of $u$ at $z$ in the direction $z - p$ is positive. But $z$ is a point of $U$ at which $u$ has a maximum, so $\nabla u(z) = 0$. This is a contradiction, and $W = U$.
:::

::: solution exr:plp-best-factor
The function `BestFactor` of the package gives these numbers.

| $N$ | Best $\omega$ | Sweeps | Sweeps for $\omega = 1$ | $\frac{2}{\omega} - 1$ | $\sin\frac{\pi}{N}$ |
| --- | --- | --- | --- | --- | --- |
| $8$ | $1.45$ | $33$ | $131$ | $0.379$ | $0.383$ |
| $16$ | $1.68$ | $67$ | $491$ | $0.190$ | $0.195$ |
| $32$ | $1.83$ | $135$ | $1820$ | $0.093$ | $0.098$ |

The best factor moves toward $2$ as $N$ grows. Each time $N$ doubles, the number of sweeps doubles for the best factor, and it grows by a factor near $4$ for $\omega = 1$. The last two columns are close, which suggests $\omega = \frac{2}{1 + \sin(\pi/N)}$. This is Young's formula [@young1954]. The factor with the fewest sweeps is a little larger than the formula, because the stopping rule sees only a finite number of sweeps.
:::

::: solution exr:plp-lean-add
In Mathlib `HarmonicOnNhd f s` says that `f` is harmonic at each point of `s`: it is twice continuously differentiable there, and its Laplacian is $0$ near the point. For an open set this is our definition.

```lean
import Mathlib.Analysis.InnerProductSpace.Harmonic.Basic

open InnerProductSpace

theorem harmonic_sum {U : Set (EuclideanSpace ℝ (Fin 3))}
    {u v : EuclideanSpace ℝ (Fin 3) → ℝ}
    (hu : HarmonicOnNhd u U) (hv : HarmonicOnNhd v U) :
    HarmonicOnNhd (u + v) U :=
  hu.add hv
```

On paper the proof is $\Delta(u + v) = \Delta u + \Delta v = 0$.
:::
