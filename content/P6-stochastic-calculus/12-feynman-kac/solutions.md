---
title: Solutions
---

## Check yourself

::: answer chk:fkac-opening
1. $-B$ is a Brownian motion, and its time above $0$ is $1 - A_1$, since $\mathbb{E} \int_0^1 \mathbf{1}\{B_s = 0\} \, ds = 0$ (@thm:fub-fubini). So $A_1$ and $1 - A_1$ have the same law, and $\mathbb{E} A_1 = \frac12$.
2. By part 1, $\mathbb{P}(A_1 \ge 0.9) = \mathbb{P}(A_1 \le 0.1) = \frac2\pi \arcsin \sqrt{0.1} = 0.2048$. And $\mathbb{P}(A_1 \le 0.5) = \frac2\pi \cdot \frac\pi4 = \frac12$.
:::

::: answer chk:fkac-generator
1. Here $b = 0$ and $a = \operatorname{diag}(1, x^2)$, so $\mathcal{L} f = \frac12 f_{xx} + \frac12 x^2 f_{yy}$. For $f = x^2 y^2$ this is $y^2 + x^4$.
2. $\mathcal{L} f = 0$, so @eq:fkac-dynkin would give $\mathbb{E} B_\tau = 0$, but $B_\tau = 1$. The function $f$ does not have compact support, and $\mathbb{E} \tau = \infty$. Both hypotheses fail.
:::

::: answer chk:fkac-backward
1. $P_t f(x) = x^2 + t$, so $\partial_t P_t f = 1 = P_t \mathcal{L} f$. The function $f$ has no compact support, but the formula holds, since $(x + B_t)^2 - x^2 - t = 2 \int_0^t (x + B_s) \, dB_s$ has mean $0$ (@cor:itoi-isometry).
2. At $s = t$, $v(s, \cdot) = f$ is only continuous, and Itô's formula needs $C^{1,2}$. The limit $\varepsilon \to 0$ uses only the continuity of $u$.
:::

::: answer chk:fkac-feynman-kac
1. If $\partial_t w = \mathcal{L} w$, then $\partial_t (e^{-rt} w) = \mathcal{L}(e^{-rt} w) - r e^{-rt} w$, and $e^{-rt} w(0) = f$. The mean @eq:fkac-fk is $\mathbb{E}_x[e^{-rt} f(X_t)] = e^{-rt} P_t f(x)$.
2. $u(t, x)$ behaves like $\sqrt 2 \, e^{-\kappa t/2} e^{-\kappa x^2/2}$ and tends to $0$. A path is killed at the rate $\lambda (x + B_s)^2$, and a Brownian path cannot stay near $0$ for long, so the chance to survive falls at the rate $\kappa/2$.
:::

::: answer chk:fkac-arcsine
1. $A e^{-\beta x} \to 0$ as $x \to \infty$ and $C e^{\gamma x} \to 0$ as $x \to -\infty$. From far to the right, $A_t \approx t$ for a long time, and the transform is near $1/(\alpha + \lambda)$. From far to the left, $A_t \approx 0$ and it is near $1/\alpha$.
2. $(1 + \lambda)^{-1/2} = 1 - \frac\lambda2 + O(\lambda^2)$. On the left, $(1 - e^{-\lambda A_t})/\lambda \to A_t$ with the bound $t$, so the first order term is $-\lambda \int_0^\infty e^{-t} \, \mathbb{E} A_t \, dt = -\lambda \, \mathbb{E} A_1$, by the scaling $\mathbb{E} A_t = t \, \mathbb{E} A_1$. So $\mathbb{E} A_1 = \frac12$.
:::

::: answer chk:fkac-dirichlet
1. $\varepsilon = 1$, $\beta = 0$, $R = 1$ and $k = 2$ give the bound $e^4 = 54.6$, far above $1$ but finite.
2. $\mathbb{E}_x \tau = (1 - \frac14)/3 = \frac14$ by @prop:fkac-ball-exit, and $\mathbb{E}_x \lvert X_\tau \rvert^2 = 1 = \frac14 + 3 \cdot \frac14$. This is @eq:fkac-dynkin for $\lvert y \rvert^2$, with $\mathcal{L} \lvert y \rvert^2 = 3$.
:::

::: answer chk:fkac-semigroups
1. For $Z$ normal with mean $0$ and variance $t$, completing the square gives $\lvert \mathbb{E} e^{i(x + Z)^2} \rvert = (1 + 4t^2)^{-1/4} \exp(-2t x^2/(1 + 4t^2))$, which tends to $0$ as $\lvert x \rvert \to \infty$, while $f = 1$ at the points $\sqrt{2\pi k}$. So $\lVert P_t f - f \rVert \ge 1$ for every $t > 0$.
2. $b = \mu y$ and $a = \sigma^2 y^2$, so $\mathcal{L}^* q = -(\mu y q)' + \frac12 (\sigma^2 y^2 q)''$.
:::

::: answer chk:fkac-invariant
1. The Gibbs law is $N(0, I)$. Here $\nabla U(x) = x$, the second derivatives form $I$ and the third vanish, so both parts of @prop:fkac-gibbs apply.
2. For small $m$, $m \tanh(my/v) \approx m^2 y/v$ is small, so the drift $y + 2 \, \partial_y \log p$ is close to $-y$. At first the reversed equation is the Ornstein-Uhlenbeck equation, which keeps $N(0, 1)$ nearly fixed.
:::

## Exercises

::: solution exr:fkac-interval-exit
Here $a = 1$. The function $u(x) = 1 - x^2$ has $\frac12 u'' = -1$ and $u(\pm 1) = 0$. @thm:fkac-dirichlet with $f = 0$ and $g = 1$ gives $\mathbb{E}_x \tau = 1 - x^2$.
:::

::: solution exr:fkac-hit-first
$B_\tau \in \{-1, 1\}$. The function $u(x) = (1 + x)/2$ has $u'' = 0$, $u(1) = 1$ and $u(-1) = 0$. @thm:fkac-dirichlet with $g = 0$ and $f = \mathbf{1}_{\{1\}}$ on $\{-1, 1\}$ gives $\mathbb{P}_x(B_\tau = 1) = u(x)$.
:::

::: solution exr:fkac-gbm-generator
$\mathcal{L} f = \mu x f' + \frac12 \sigma^2 x^2 f''$, so $\mathcal{L} x^p = (\mu p + \frac12 \sigma^2 p (p - 1)) x^p$. This vanishes for $p = 0$ and for $p = 1 - 2\mu/\sigma^2$.
:::

::: solution exr:fkac-ou-moments
$X_t = 1 - \int_0^t X_s \, ds + B_t$. The moments are finite by @prop:ssde-moments, so Fubini's theorem gives $m(t) = 1 - \int_0^t m$, and $m = e^{-t}$. Itô's formula gives $d(X^2) = (1 - 2X^2) \, dt + 2X \, dB$. The $dB$ integral is a martingale by @cor:itoi-isometry, so $s' = 1 - 2s$, $s(0) = 1$, and $s = \frac12 + \frac12 e^{-2t}$. The variance is $s - m^2 = (1 - e^{-2t})/2$. At $t = 1$: $e^{-1} = 0.3679$ and $(1 - e^{-2})/2 = 0.4323$.
:::

::: solution exr:fkac-exit-laplace
Let $\kappa = \sqrt{2\lambda}$ and $v(y) = \cosh(\kappa y)/\cosh \kappa$, so $\frac12 v'' = \lambda v$ and $v(\pm 1) = 1$. As in @ex:fkac-exit-laplace, part 2 of @thm:fkac-dynkin for $e^{-\lambda s} \psi(y) v(y)$ at $\tau \wedge n$ gives $\mathbb{E}_x e^{-\lambda (\tau \wedge n)} v(B_{\tau \wedge n}) = v(x)$. Bounded convergence and $v(B_\tau) = 1$ give $\mathbb{E}_x e^{-\lambda \tau} = v(x)$.
:::

::: solution exr:fkac-constant-potential
$u = a(t) \cos(kx)$ gives $a' = -(c + \frac12 k^2) a$, $a(0) = 1$, so $u = e^{-(c + k^2/2) t} \cos(kx)$. It is smooth and bounded, so @thm:fkac-feynman-kac applies. Directly, $e^{-ct} \, \mathbb{E} \cos(k(x + B_t)) = e^{-ct} \operatorname{Re}(e^{ikx} \, \mathbb{E} e^{ikB_t}) = e^{-ct} e^{-k^2 t/2} \cos(kx)$.
:::

::: solution exr:fkac-quadratic-lambda
With $u = \exp(-\frac12 \alpha x^2 - \gamma)$ the equations of @ex:fkac-quadratic hold, now with $\alpha(0) = 2\beta$ and $\gamma(0) = 0$. Let $D(t) = \cosh \kappa t + (2\beta/\kappa) \sinh \kappa t$ and $\alpha = D'/D$. Then $D'' = \kappa^2 D$ gives $\alpha' = \kappa^2 - \alpha^2 = 2\lambda - \alpha^2$, and $\alpha(0) = 2\beta$. Then $\gamma = \frac12 \log D$. Since $D > 0$ and $D' \ge 0$, $u$ is smooth with $0 < u \le 1$, and @thm:fkac-feynman-kac gives the mean $u(1, 0) = D(1)^{-1/2}$.
:::

::: solution exr:fkac-gibbs-1d
Here $b = -U'$ and $a = 2$, so $\mathcal{L}^* q = (U' q)' + q''$. If this is $0$, then $q' + U' q = c$ for a constant $c$, and $(e^U q)' = c e^U$. By the Cauchy-Schwarz inequality, $n^2 \le \int_{-n}^0 e^U \int_{-n}^0 e^{-U} \le Z \int_{-n}^0 e^U$, so $\int_{-\infty}^0 e^U = \infty$, and in the same way $\int_0^\infty e^U = \infty$. If $c > 0$, then $e^{U(x)} q(x) = e^{U(0)} q(0) - c \int_x^0 e^U$ is negative for $x$ near $-\infty$. If $c < 0$, the same happens for large $x$. So $c = 0$ and $q$ is a multiple of $e^{-U}$. The only probability density among these is $e^{-U}/Z$.
:::

::: solution exr:fkac-ou-fokker-planck
Let $z = y - m$, so $\log p = -\frac12 \log(2\pi v) - z^2/(2v)$. With $m' = -m$ and $v' = 1 - 2v$,
$$ \begin{aligned} \frac{\partial_t p}{p} &= -\frac{v'}{2v} + \frac{z m'}{v} + \frac{z^2 v'}{2 v^2} \\ &= 1 - \frac{1}{2v} - \frac{m z}{v} + \frac{z^2}{2v^2} - \frac{z^2}{v} . \end{aligned} $$
Also $\partial_y p = -(z/v) p$ and $\partial_{yy} p = (z^2/v^2 - 1/v) p$. So $\partial_y (y p) = (1 - yz/v) p$ with $yz = z^2 + mz$. The sum $\partial_y(yp) + \frac12 \partial_{yy} p$ is $p$ times the same expression.
:::

::: solution exr:fkac-ou-feller
Here $P_t f(x) = \mathbb{E} f(e^{-t} x + \sqrt{v} N)$ with $v = (1 - e^{-2t})/2$ and $N$ standard normal. Let $f \in C_0$. Dominated convergence makes $P_t f$ continuous, and $P_t f(x) \to 0$ as $\lvert x \rvert \to \infty$. For strong continuity let $\varepsilon > 0$, $t \le 1$, and $\lvert f \rvert \le \varepsilon$ outside $[-R, R]$. For $\lvert x \rvert \ge R'$ with $R'$ large, $\mathbb{P}(\lvert e^{-t} x + \sqrt v N \rvert < R) \le \varepsilon$, so $\lvert P_t f(x) - f(x) \rvert \le (2 + \lVert f \rVert) \varepsilon$. For $\lvert x \rvert < R'$, $\lvert P_t f(x) - f(x) \rvert \le \mathbb{E} \, \omega(t R' + \sqrt{v} \lvert N \rvert)$ with the modulus of continuity $\omega \le 2 \lVert f \rVert$ of $f$, and this tends to $0$ by dominated convergence.
:::

::: solution exr:fkac-arcsine-transform
By @thm:fub-fubini, the left side is $\mathbb{E} \int_0^\infty e^{-(\alpha + \lambda A) t} \, dt = \mathbb{E} (\alpha + \lambda A)^{-1}$. With $a = \sin^2 \theta$ and then $w = \tan \theta$,
$$ \begin{aligned} &\int_0^1 \frac{da}{\pi \sqrt{a(1 - a)} \, (\alpha + \lambda a)} \\ &\qquad = \frac2\pi \int_0^{\pi/2} \frac{d\theta}{\alpha + \lambda \sin^2 \theta} \\ &\qquad = \frac2\pi \int_0^\infty \frac{dw}{\alpha + (\alpha + \lambda) w^2} , \end{aligned} $$
and the last integral is $\frac{\pi}{2} (\alpha (\alpha + \lambda))^{-1/2}$.
:::

::: solution exr:fkac-ou-reversal
By @prop:ssde-ou with $\theta = 1$ and $\sigma = \sqrt 2$, the law $N(0, 1)$ is kept, so $p_t$ is the standard normal density $\varphi$ for all $t$. The hypotheses of @thm:fkac-time-reversal hold, since $\varphi$ and $\varphi'$ are bounded and integrable. With $a = 2$, @eq:fkac-reversed-drift is $x + 2 \varphi'(x)/\varphi(x) = -x$. So $dY = -Y \, ds + \sqrt 2 \, dW$. For $s \le t$, @eq:ssde-ou gives $\mathbb{E} X_s X_t = e^{-(t - s)} \mathbb{E} X_s^2 = e^{-\lvert t - s \rvert}$. This is unchanged by $s \mapsto T - s$, and a Gaussian process is determined by its mean and covariance.
:::

::: solution exr:fkac-source
@eq:fkac-source with $Z_s = e^{-rs}$ gives
$$ \begin{aligned} v(t, x) &= \int_0^t e^{-rs} (x^2 + s) \, ds \\ &= \frac{x^2 (1 - e^{-rt})}{r} + \frac{1 - (1 + rt) e^{-rt}}{r^2} . \end{aligned} $$
Then $\partial_t v = (x^2 + t) e^{-rt}$, $\frac12 \partial_{xx} v = (1 - e^{-rt})/r$, and $\frac12 \partial_{xx} v - r v + x^2$ is the same. So $v$ solves the equation with quadratic growth, and @cor:fkac-source shows that it is the only such solution. As $t \to \infty$, $v \to x^2/r + 1/r^2$.
:::

::: solution exr:fkac-drift-exit
Here $\mathcal{L} u = \frac12 u'' + \mu u'$. The solution of $\mathcal{L} u = -1$ with $u(0) = u(a) = 0$ is
$$ u(x) = \frac{a}{\mu} \cdot \frac{1 - e^{-2\mu x}}{1 - e^{-2\mu a}} - \frac{x}{\mu} , $$
since $-x/\mu$ solves the equation and $1$ and $e^{-2\mu x}$ solve $\mathcal{L} u = 0$. @thm:fkac-dirichlet gives $\mathbb{E}_x \tau = u(x)$. As $\mu \to 0$, $(1 - e^{-2\mu x})/(1 - e^{-2\mu a}) = (x/a)(1 + \mu (a - x) + O(\mu^2))$, so $u(x) \to x(a - x)$.
:::

::: solution exr:fkac-poisson-kernel
By @prop:ctm-hitting-times, $B_\tau = e^{i\Theta}$ lies on the circle. With $z = x_1 + i x_2$, for $n \ge 1$ the polynomials $\operatorname{Re} z^n$ and $\operatorname{Im} z^n$ are harmonic and equal $\cos nt$ and $\sin nt$ at $e^{it}$. @thm:fkac-dirichlet gives $\mathbb{E}_x \cos n\Theta = r^n \cos n\theta$ and $\mathbb{E}_x \sin n\Theta = r^n \sin n\theta$. The geometric series give
$$ \begin{aligned} &\sum_{n \in \mathbb{Z}} r^{\lvert n \rvert} e^{ins} \\ &\qquad = \frac{1}{1 - r e^{is}} + \frac{r e^{-is}}{1 - r e^{-is}} \\ &\qquad = \frac{1 - r^2}{1 - 2r \cos s + r^2} , \end{aligned} $$
with uniform convergence in $s$. So the stated density gives the same means to $1$, $\cos nt$ and $\sin nt$, hence to every trigonometric polynomial, and by @cor:sw-trigonometric to every continuous function on the circle. Continuous functions decrease to the indicator of the angles in $[a, b]$, $0 \le a \le b < 2\pi$, so the two laws agree on these intervals, a $\pi$-system, and @thm:salg-pi-lambda gives equality.
:::

::: solution exr:fkac-reversal-score
Write $p_t = (2\pi v)^{-1/2} e^{-(y^2 + m^2)/(2v)} \cosh(m y/v)$. Then $\partial_y \log p_t = -y/v + (m/v) \tanh(my/v)$. On $[t_0, T]$, $p_t$ and $\partial_y p_t$ are bounded, so @thm:fkac-time-reversal applies. The law of $Y_s$ is that of $X_{T - s}$, which tends to the law of $X_0$ as $s \uparrow T$. For $y > 0$, as $t \downarrow 0$, $m \to 1$ and $my/v \to \infty$, so $v \, \partial_y \log p_t(y) \to 1 - y$. As $v \sim 2t$, the reversed drift at $t = T - s$ is close to $(1 - y)/(T - s)$ for $y > 0$ and to $(-1 - y)/(T - s)$ for $y < 0$. This is the drift of a Brownian bridge to $\pm 1$: it pins each particle to the point on its side.
:::

::: solution exr:fkac-compute
`FeynmanKacMC` gives $0.6728$, $0.6826$ and $0.6799$ for $250$, $1000$ and $4000$ steps, each with the standard error $0.0024$. The errors $-0.0048$, $0.0051$ and $0.0023$ are within about two standard errors, so they are mostly noise: the path is exact at the grid points, and only the trapezoid rule adds a bias. `Implicit` gives $0.677696$, $0.677603$ and $0.677580$ for $500$, $2000$ and $8000$ steps. The errors $1.3 \cdot 10^{-4}$, $3.5 \cdot 10^{-5}$ and $1.2 \cdot 10^{-5}$ are bias. They fall by a factor of $3$ or $4$ when the steps grow by $4$, as an error of order $\Delta t$ does, until the error of the grid in $x$ takes over.
:::

::: solution exr:fkac-lean
The lemmas give the derivatives $-(x/t) \, p$ and $(x^2/t^2 - 1/t) \, p$ in $x$ and $(x^2/(2t^2) - 1/(2t)) \, p$ in $t$. In `heat_dt`, $t$ is written through $S = \sqrt{2\pi t}$ so that `field_simp` can clear the square root.

```lean
import Mathlib

open Real

/-- The heat kernel `p(t, x) = exp(-x^2/(2t)) / sqrt(2 π t)`. -/
noncomputable def heat (t x : ℝ) : ℝ := exp (-x ^ 2 / (2 * t)) / sqrt (2 * π * t)

lemma heat_dx (t y : ℝ) (ht : 0 < t) :
    HasDerivAt (fun z => heat t z) (-(y / t) * heat t y) y := by
  have h1 : HasDerivAt (fun z : ℝ => -z ^ 2 / (2 * t)) (-(2 * y) / (2 * t)) y := by
    have h := ((hasDerivAt_pow 2 y).neg).div_const (2 * t)
    convert h using 1
    simp
  have h2 := h1.exp.div_const (sqrt (2 * π * t))
  unfold heat
  convert h2 using 1
  field_simp

lemma heat_deriv_x (t : ℝ) (ht : 0 < t) :
    deriv (fun z => heat t z) = fun y => -(y / t) * heat t y := by
  funext y
  exact (heat_dx t y ht).deriv

lemma heat_dxx (t x : ℝ) (ht : 0 < t) :
    HasDerivAt (deriv (fun z => heat t z)) ((x ^ 2 / t ^ 2 - 1 / t) * heat t x) x := by
  rw [heat_deriv_x t ht]
  have h1 : HasDerivAt (fun y : ℝ => -(y / t)) (-(1 / t)) x :=
    ((hasDerivAt_id' x).div_const t).neg
  have h : HasDerivAt (fun y : ℝ => -(y / t) * heat t y)
      (-(1 / t) * heat t x + -(x / t) * (-(x / t) * heat t x)) x :=
    h1.mul (heat_dx t x ht)
  convert h using 1
  ring

lemma heat_dt (t x : ℝ) (ht : 0 < t) :
    HasDerivAt (fun s => heat s x) ((x ^ 2 / (2 * t ^ 2) - 1 / (2 * t)) * heat t x) t := by
  have hpos : 0 < 2 * π * t := by positivity
  have hne : sqrt (2 * π * t) ≠ 0 := (sqrt_pos.mpr hpos).ne'
  have h2t : (2 : ℝ) * t ≠ 0 := mul_ne_zero two_ne_zero ht.ne'
  have hs : HasDerivAt (fun s : ℝ => 2 * π * s) (2 * π * 1) t :=
    (hasDerivAt_id' t).const_mul (2 * π)
  have hsq : HasDerivAt (fun s : ℝ => sqrt (2 * π * s))
      (2 * π * 1 / (2 * sqrt (2 * π * t))) t := hs.sqrt hpos.ne'
  have hq : HasDerivAt (fun s : ℝ => -x ^ 2 / (2 * s))
      ((0 * (2 * t) - -x ^ 2 * (2 * 1)) / (2 * t) ^ 2) t :=
    (hasDerivAt_const t (-x ^ 2)).div ((hasDerivAt_id' t).const_mul 2) h2t
  have key : HasDerivAt (fun s => heat s x)
      ((exp (-x ^ 2 / (2 * t)) * ((0 * (2 * t) - -x ^ 2 * (2 * 1)) / (2 * t) ^ 2)
          * sqrt (2 * π * t)
        - exp (-x ^ 2 / (2 * t)) * (2 * π * 1 / (2 * sqrt (2 * π * t))))
        / sqrt (2 * π * t) ^ 2) t :=
    hq.exp.div hsq hne
  convert key using 1
  have hS : sqrt (2 * π * t) ^ 2 = 2 * π * t := sq_sqrt hpos.le
  unfold heat
  generalize exp (-x ^ 2 / (2 * t)) = E
  generalize sqrt (2 * π * t) = S at hS hne ⊢
  have hπ : π ≠ 0 := pi_ne_zero
  have ht' : t = S ^ 2 / (2 * π) := by
    rw [eq_div_iff (mul_ne_zero two_ne_zero hπ)]
    linear_combination (-1 : ℝ) * hS
  subst ht'
  field_simp
  ring

/-- The heat kernel solves `∂_t p = (1/2) ∂_xx p` for `t > 0`. -/
theorem heat_equation (t x : ℝ) (ht : 0 < t) :
    deriv (fun s => heat s x) t = (1 / 2) * deriv (deriv (fun z => heat t z)) x := by
  rw [(heat_dt t x ht).deriv, (heat_dxx t x ht).deriv]
  ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
