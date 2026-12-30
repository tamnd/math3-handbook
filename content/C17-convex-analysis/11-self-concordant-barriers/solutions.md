---
title: Solutions
---

## Check yourself

::: answer chk:scbr-opening
1. $\lVert h \rVert_3 = \lvert h \rvert/3 < 1$ means $\lvert h \rvert < 3$, so the unit interval is $(0, 6)$.
2. $r = \lvert h \rvert/x = \frac14$. The ratio is $16/25 = 0.64$. Also $(1 + r)^{-2} = 0.64$ and $(1 - r)^{-2} = 16/9 \approx 1.78$. The ratio lies between them and equals the lower end.
3. $r < 1$ means $\lvert h \rvert < x$, so $x + h > x - x = 0$.
:::

::: answer chk:scbr-functions
1. $\phi''(\frac12) = 4 + 4 = 8$, so the interval is $\lvert y - \frac12 \rvert < 1/\sqrt8 \approx 0.354$, that is, about $(0.146, 0.854)$.
2. $r = \lvert 3 - 1 \rvert/1 = 2$ and $\omega(2) = 2 - \log 3 \approx 0.901$. Part 3 gives $\phi(3) \ge 0 + (-1) \cdot 2 + 2 - \log 3 = -\log 3$. Since $\phi(3) = -\log 3$, the bound is an equality here.
3. Its third derivative is $0$, so it is self-concordant, and its domain $\mathbb{R}^n$ has no boundary. A continuous function on $\mathbb{R}^n$ has a closed epigraph. $W(x) = \{ y : \langle A(y - x), y - x \rangle < 1 \}$: an ellipsoid if $A$ is positive definite, a cylinder if $A$ is singular and $A \ne 0$, and $\mathbb{R}^n$ if $A = 0$.
:::

::: answer chk:scbr-newton
1. $\phi'(x) = 1 - 1/x$ and $\phi''(x) = 1/x^2$, so $n(x) = -x^2 (1 - 1/x) = x(1 - x)$ and $\lambda(x) = \lvert 1 - 1/x \rvert \, x = \lvert x - 1 \rvert$. So $\lambda < 1$ exactly on $(0, 2)$.
2. $\big( \frac{1/2}{1/2} \big)^2 = 1$. The bound says nothing useful at $\lambda = \frac12$; it gives a decrease only for $\lambda < (3 - \sqrt5)/2 \approx 0.38$.
3. With $\tilde\phi(u) = \phi(2u)$ the Hessian is multiplied by $4$ and the third derivative by $8$, so the constants $\mu$ and $M$ get the factor $4$ and $L$ gets the factor $8$. Under $x = A u$ the gradient becomes $A^{\mathsf T} \phi'$ and the Hessian $A^{\mathsf T} \phi'' A$, so $\langle \phi', (\phi'')^{-1} \phi' \rangle$ does not change.
:::

::: answer chk:scbr-parameter
1. Three affine preimages of the $1$-barrier $-\log$, so $\nu = 3$ by parts 1 and 2.
2. $\phi'(1) = -1$, so $\langle \phi'(1), 5 - 1 \rangle = -4 < 1$. For $y \in [0, \infty)$ the value is $1 - y \le 1$, with equality only at $y = 0$, a boundary point.
3. $(9 + \sqrt{21})/10 \approx 1.36 > 1$, so $(s, s)$ is not in the square.
:::

::: answer chk:scbr-cones
1. $\phi'(x) = (-1/x_1, \dots, -1/x_n)$, so $\langle \phi'(x), x \rangle = -\sum_i 1 = -n$.
2. No: $t \mapsto t$ is not of the form $-\nu \log t$, and $\phi(sx) - \phi(x)$ depends on $x$. It is closed and self-concordant, since a linear term changes no second or third derivative. It is not a barrier: on the ray $s(0, 1)$ the gradient of the logarithm is $O(1/s)$ and $\lVert e \rVert_{s(0,1)} = O(1/s)$ for $e = (0, 1)$, while the linear term adds $1$ to $\langle \phi', e \rangle$. So $\langle \phi', e \rangle^2 / \lVert e \rVert^2 \to \infty$.
3. $\phi(e + t y) = -\log 1 - \log(1 + t) = -\log(1 + t) \to -\infty$. So $-\langle s, e + ty \rangle - \phi(e + ty) = -1 + \log(1 + t) \to \infty$, and $\phi_*(s) = \infty$ on this boundary point of $K^*$.
:::

::: answer chk:scbr-lower-bounds
1. At the vertex $0$ take $p_1 = e_1$, $p_2 = e_2$ and $\delta = \frac13$: a corner of order $2$, so $\nu \ge 2$. The logarithmic barrier of the three rows is a $3$-barrier.
2. $-\log x_1$, an affine preimage of $-\log$. Condition (b) at $\bar x$ with $\bar x_1 = 0$ needs $(p_1)_1 \le 0$ and $(p_2)_1 \le 0$, and then (a) fails. So there is no corner of order $2$, and $\nu = 1$ is best by part 1.
3. With $t = \varepsilon$ the term $\varepsilon/(\varepsilon + t)$ equals $\frac12$, and we would get only $\nu \ge k/2$. We need $t/\varepsilon \to \infty$ and $t \to 0$, so that $\varepsilon/(\varepsilon + t) \to 0$ and $\varepsilon\nu/(S - t) \to 0$.
:::

::: answer chk:scbr-entropic
1. $F(x) = \int_0^\infty e^{-xy} \, dy = 1/x$ and $F(x) = 1/(x_1 x_2)$.
2. This density has mean $1$, so we apply the proof to $X = Z - 1$. Then $p = q$. We get $\psi = 0$ on $[-1, \infty)$, so $I = \emptyset$, $b = c = -1$ and $d = 0$.
3. $K = \{ (w, t) : w \ge 0 , \ t \ge 0 \} = \mathbb{R}^2_+$, and $\phi_K(w, t) = -\log w - \log t$. So $\phi_K(x, 1) = -\log x$.
:::

## Exercises

::: solution exr:scbr-dikin-interval
$\phi''(\frac14) = 16 + \frac{16}{9} = \frac{160}{9}$, so the radius is $3/\sqrt{160} = 3/(4\sqrt{10}) \approx 0.237$. The interval is about $(0.013, 0.487)$. It lies in $(0, 1)$, as @thm:scbr-dikin says. It nearly reaches $0$, the near wall, and stays short of $\frac12$.
:::

::: solution exr:scbr-decrement
$\phi' = c - 1/x$ and $\phi'' = 1/x^2$, so $\lambda = \lvert c - 1/x \rvert \, x = \lvert c x - 1 \rvert$. If $c > 0$, the minimizer is $1/c$, and $\lambda < 1$ on $(0, 2/c)$. If $c \le 0$, then $\phi' < 0$, there is no minimizer, and $\lambda = 1 - c x \ge 1$ everywhere. Both cases agree with @prop:scbr-minimum.
:::

::: solution exr:scbr-inverse
$\phi'' = 2/x^3$ and $\phi''' = -6/x^4$, so the ratio is $6 x^{-4}/(2^{3/2} x^{-9/2}) = (3/\sqrt2) \sqrt x$. It is unbounded, so $\phi$ is not self-concordant. For $a\phi$ the ratio is $a^{-1/2} (3/\sqrt2) \sqrt x$, still unbounded.
:::

::: solution exr:scbr-box
1. Each term $-\log(x_i - a_i)$ and $-\log(b_i - x_i)$ is an affine preimage of the $1$-barrier $-\log$. Parts 1 and 2 give $2n$.
2. Let $u_i = 1/(x_i - a_i)$ and $v_i = 1/(b_i - x_i)$. Then $\phi''(x)$ is diagonal with $d_i = u_i^2 + v_i^2$, and $g_i = \partial_i \phi = v_i - u_i$. By Cauchy-Schwarz,
$$ \langle \phi'(x), h \rangle^2 = \Big( \sum_i \frac{g_i}{\sqrt{d_i}} \sqrt{d_i} h_i \Big)^2 \le \Big( \sum_i \frac{g_i^2}{d_i} \Big) \lVert h \rVert_x^2 , \qquad \frac{g_i^2}{d_i} = 1 - \frac{2 u_i v_i}{u_i^2 + v_i^2} < 1 . $$
So $\phi$ is an $n$-barrier. For $h = \phi''(x)^{-1} \phi'(x)$ equality holds in Cauchy-Schwarz, so the least $\nu$ is at least $\sum_i g_i^2/d_i$. As $x \to (a_1, \dots, a_n)$, each $u_i \to \infty$ while $v_i$ stays bounded, so this sum tends to $n$. The parameter is $n$.
:::

::: solution exr:scbr-psd-identity
$\det X = 1$ and $X^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$. So $\phi'(X) = -X^{-1}$ and $\phi''(X)[X] = X^{-1} X X^{-1} = X^{-1} = -\phi'(X)$. Also $\langle \phi'(X), X \rangle = -\operatorname{tr}(X^{-1} X) = -2$, and $\lVert X \rVert_X^2 = \operatorname{tr}(X^{-1} X X^{-1} X) = 2$.
:::

::: solution exr:scbr-sum-rule
1. Along a line let $s_i = \psi_i'' \ge 0$, so $\lvert \psi_i''' \rvert \le 2 s_i^{3/2}$. If $s_1 + s_2 > 0$, put $w_i = s_i/(s_1 + s_2) \in [0, 1]$; then $w_1^{3/2} + w_2^{3/2} \le w_1 + w_2 = 1$. So $\lvert \psi_1''' + \psi_2''' \rvert \le 2(s_1^{3/2} + s_2^{3/2}) \le 2(s_1 + s_2)^{3/2}$.
2. $\lvert a \psi''' \rvert \le 2 a s^{3/2} = 2 a^{-1/2} (a s)^{3/2} \le 2 (a s)^{3/2}$.
3. For $-a \log x$ the ratio $\lvert \phi''' \rvert/(\phi'')^{3/2}$ is $2a x^{-3}/(a x^{-2})^{3/2} = 2/\sqrt a > 2$.
:::

::: solution exr:scbr-epi-log
With $s = -t$ the set is $\{ (u, s) : u > 0 , \ s < \log u \}$, the hypograph of $f = \log$. Take $\psi = -\log u$, a $1$-barrier with $\lVert h \rVert_u = \lvert h \rvert/u$. Then $f'' = -1/u^2$ and $f''' = 2/u^3$, so
$$ \lvert f''' h^3 \rvert = \frac{2 \lvert h \rvert^3}{u^3} \le 3 \cdot \frac{h^2}{u^2} \cdot \frac{\lvert h \rvert}{u} . $$
@lem:scbr-hypograph gives the $2$-barrier $-\log(\log u - s) - \log u$. The linear map $(u, t) \mapsto (u, -t)$ and part 2 of @prop:scbr-barrier-rules give the claim.
:::

::: solution exr:scbr-epi-entropy
With $s = -t$ the set is the hypograph of $f(x) = -x \log x$. Take $\psi = -\log x$. Then $f'' = -1/x$ and $f''' = 1/x^2$, so $\lvert f''' h^3 \rvert = \lvert h \rvert^3/x^2 \le 3 (h^2/x)(\lvert h \rvert/x)$. @lem:scbr-hypograph gives the $2$-barrier $-\log(-x \log x - s) - \log x$, and $-x \log x - s = t - x \log x$.
:::

::: solution exr:scbr-twice
The barrier is $-\log x_1 - 2\log(1 - x_1) - \log x_2 - \log(1 - x_2)$, a $5$-barrier. Its gradient vanishes where $-1/x_1 + 2/(1 - x_1) = 0$ and $-1/x_2 + 1/(1 - x_2) = 0$, so the centre is $(\frac13, \frac12)$. The set is the same as with four rows, but the centre moved away from the doubled side.
:::

::: solution exr:scbr-random-polygon
1. Each sector $[2\pi i/m, 2\pi(i+1)/m)$ holds one $a_i$. A unit vector $d$ lies in some sector, so some $a_i$ has an angle less than $30°$ with $d$, and $\langle a_i, d \rangle > \cos 30° = \sqrt3/2$. For $x = \tau d \in Q$ this gives $\tau < 2/\sqrt3$. And $\langle a_i, 0 \rangle = 0 < 1$.
2. The function `RandomPolygon` and the test `TestRandomPolygon` in `examples/C17/barriers` do this, with a linear congruential generator and the seed $2026$. The damped step $x + n/(1 + \lambda)$ is used while $\lambda > \frac14$, and the full step after. The output is $\lambda = 0.1428$, $3.7 \cdot 10^{-4}$, $2.6 \cdot 10^{-9}$, with the centre $(-0.056096, -0.017419)$. The next value is $1.8 \cdot 10^{-19}$. In float64 the computed decrement has rounding noise far above this value, and the program prints $2.4 \cdot 10^{-16}$.
3. The quotients $\lambda_{k+1}/\lambda_k^2$ are both about $0.018$. @thm:scbr-newton bounds them by $(1 - \lambda_k)^{-2} \le 1.4$. Another seed gives other numbers with the same pattern.
:::

::: solution exr:scbr-logdet-conjugate
The function $X \mapsto -\operatorname{tr}(S X) + \log \det X$ is concave on $\operatorname{int} \mathbb{S}^n_+$, with the gradient $-S + X^{-1}$. For $S \succ 0$ it vanishes at $X = S^{-1}$, which is the maximizer. The value is $-\operatorname{tr}(I) + \log \det S^{-1} = -\log \det S - n$. So $-\phi'(X) = X^{-1}$, and $-\phi_*'(S) = S^{-1}$ is its inverse map. Also $\phi_*''(S)[H] = S^{-1} H S^{-1}$, the inverse of $H \mapsto S H S$, which is $\phi''(X)^{-1}$ at $X = S^{-1}$.
:::

::: solution exr:scbr-geomean
1. Along $(y + \tau b, z + \tau c)$ we have $f = f(y, z) e^{g(\tau)}$ with $g = \alpha \log(1 + \tau p) + (1 - \alpha) \log(1 + \tau q)$. At $\tau = 0$, with $\beta = 1 - \alpha$: $g' = \alpha p + \beta q$, $g'' = -(\alpha p^2 + \beta q^2)$ and $g''' = 2(\alpha p^3 + \beta q^3)$. Then $f''/f = g'' + g'^2 = -\alpha\beta (p - q)^2$. Next $f'''/f = g''' + 3 g' g'' + g'^3$ is a cubic form in $(p, q)$. At $(1, 0)$, $(0, 1)$, $(1, 1)$ and $(1, -1)$ it takes the values $\alpha\beta(2 - \alpha)$, $\alpha\beta(1 + \alpha)$, $0$ and $4\alpha\beta(1 - 2\alpha)$. The claimed cubic takes the same values, and four such values fix a cubic form in two variables.
2. With $\lVert h \rVert_u^2 = p^2 + q^2$ for $\psi = -\log y - \log z$, Cauchy-Schwarz gives $\lvert (2 - \alpha) p + (1 + \alpha) q \rvert \le \sqrt{5 - 2\alpha\beta} \, \lVert h \rVert_u \le \sqrt5 \, \lVert h \rVert_u$. So $\lvert D^3 f \rvert \le \sqrt5 (-D^2 f) \lVert h \rVert_u$, and $\sqrt5 < 3$. @lem:scbr-hypograph gives a $3$-barrier. The function satisfies $\phi(s \cdot) = \phi - 3 \log s$, and the set is the interior of a proper cone, so @prop:scbr-homogeneous gives $\lambda = \sqrt3$ and the parameter $3$.
:::

::: solution exr:scbr-ball
Along a line let $f(t)$ be the concave quadratic, $u = f'/f$ and $w = -f''/f \ge 0$. For $\phi = -\log f$ we get $\phi' = -u$, $\phi'' = u^2 + w$ and $\phi''' = -2u^3 - 3uw$, since $f''' = 0$. With $s = u^2$,
$$ s (2s + 3w)^2 = 4s^3 + 12 s^2 w + 9 s w^2 \le 4 (s + w)^3 , $$
so $\lvert \phi''' \rvert \le 2 (\phi'')^{3/2}$. Also $\phi'^2 = u^2 \le \phi''$, so $\nu = 1$. As $x$ tends to the boundary, $f \to 0$ and $\phi \to \infty$, so $\phi$ is closed. For the ball take $f = 1 - \lVert x \rVert^2$. The parameter is exactly $1$ by @prop:scbr-lower-bound.
:::

::: solution exr:scbr-kernel
1. Let $x_t = x + t(y - x)$ and $g(t) = \lVert v \rVert_{x_t}^2$ on $[0, 1]$. By @eq:scbr-three, $\lvert g'(t) \rvert = \lvert D^3 \phi(x_t)[y - x, v, v] \rvert \le 2 \lVert y - x \rVert_{x_t} g(t) \le 2 M g(t)$, where $M$ bounds the continuous function $t \mapsto \lVert y - x \rVert_{x_t}$. So $(g e^{-2Mt})' \le 0$, and $0 \le g(t) \le g(0) e^{2Mt} = 0$. Hence $\langle \phi''(y) v, v \rangle = 0$, and $\phi''(y) v = 0$ since $\phi''(y) \succeq 0$.
2. The second derivative of $t \mapsto \phi(y + tv)$ is $\lVert v \rVert_{y + tv}^2 = 0$ by part 1. If the interval of $t$ with $y + tv \in Q$ had a finite end, $\phi$ would stay bounded near that boundary point, which closedness forbids.
3. $\phi''(x) = \operatorname{diag}(1/x_1^2, 0)$, so $v = e_2$ is in the kernel, and $\phi(x + t e_2) = \phi(x) + t$.
:::

::: solution exr:scbr-symmetric
1. Each $-\log(1 - \langle a_i, x \rangle) - \log(1 + \langle a_i, x \rangle)$ is a $2$-barrier by parts 1 and 2 of @prop:scbr-barrier-rules, so $\phi$ is a $2m$-barrier. Since $\phi(-x) = \phi(x)$ and $\phi$ is convex, $\phi'(0) = 0$. $\phi''(0) = 2 \sum_i a_i a_i^{\mathsf T}$ is positive definite, since the $a_i$ span $\mathbb{R}^n$, so $0$ is the unique minimizer.
2. For $x \in Q$, $\lVert x \rVert_0^2 = 2 \sum_i \langle a_i, x \rangle^2 < 2m$. For the cube $(-1, 1)^n$ the points $\tau(1, \dots, 1)$ with $\tau \to 1$ have $\lVert x \rVert_0^2 = 2n\tau^2 \to 2m$.
3. Let $r = 1/(1 - t^2) \ge 1$. Then $\psi' = 2t(r + 100)$ and $\psi'' = 2(1 + t^2) r^2 + 200$. Since $t^2 < 1$,
$$ \psi'^2 < 4(r + 100)^2 = 4r^2 + 800 r + 40000 \le 404 r^2 + 40400 \le 202 \psi'' , $$
because $400 r^2 - 800 r + 400 = 400 (r - 1)^2 \ge 0$. The quotient $\psi'^2/\psi''$ is continuous and tends to $1$ at both ends, so its maximum $\nu$ is less than $202$. The program finds $\nu \approx 126.94$ (`TestSymmetricRadius`). Now $\lVert t \rVert_0 = t\sqrt{202} > \sqrt\nu$ for $t$ near $1$, so $(-1, 1) \not\subseteq W(0, \sqrt\nu)$.
:::

::: solution exr:scbr-products
1. $(K_1 \times K_2)^* = K_1^* \times K_2^*$, and $e^{-\langle x_1, y_1 \rangle - \langle x_2, y_2 \rangle}$ is a product. Tonelli's theorem (@thm:fub-tonelli) gives $F_{K_1 \times K_2} = F_{K_1} F_{K_2}$.
2. $\langle A z, s \rangle \ge 0$ for all $z \in K$ means $A^{\mathsf T} s \in K^*$, so $(AK)^* = A^{-\mathsf T} K^*$. With $y = A^{-\mathsf T} w$ (@thm:cvar-change-of-variables), $\langle A x, y \rangle = \langle x, w \rangle$ and $dy = \lvert \det A \rvert^{-1} dw$. So $F_{AK}(Ax) = \lvert \det A \rvert^{-1} F_K(x)$.
3. $\phi_{\mathbb{R}_+}(x) = -\log x$, and part 1 gives $-\sum_i \log x_i$. If $AK = K$, part 2 reads $\phi_K(Ax) = \phi_K(x) - \log \lvert \det A \rvert$.
:::

::: solution exr:scbr-homogeneous-cone
Let $AK = K$. By @exr:scbr-products, $\phi_K(A x) = \phi_K(x) - \log \lvert \det A \rvert$. Differentiate twice: $A^{\mathsf T} \phi_K''(A x) A = \phi_K''(x)$, so $\frac12 \log \det \phi_K''(A x) = \frac12 \log \det \phi_K''(x) - \log \lvert \det A \rvert$. Hence $D(x) = \phi_K(x) - \frac12 \log \det \phi_K''(x)$ has $D(Ax) = D(x)$. Since such maps carry each interior point to each other one, $D$ is constant. For $\mathbb{R}^n_+$, $\phi'' = \operatorname{diag}(x_i^{-2})$ and $\frac12 \log \det \phi'' = -\sum_i \log x_i = \phi$.
:::

::: solution exr:scbr-lean-hessian
The function $u = (\sqrt\psi)^{-1}$ has the derivative $-\frac{\psi'}{2\sqrt\psi} / \psi$ by the chain rule, and its absolute value is at most $1$ by the hypothesis. The mean value inequality on $[0, t]$ gives $\lvert u(t) - u(0) \rvert \le t$.

```lean
import Mathlib

theorem scbr_hessian_compare (ψ ψ' : ℝ → ℝ) (hpos : ∀ t, 0 < ψ t)
    (hd : ∀ t, HasDerivAt ψ (ψ' t) t)
    (hb : ∀ t, |ψ' t| ≤ 2 * ψ t * Real.sqrt (ψ t)) (t : ℝ) (ht : 0 ≤ t) :
    1 / Real.sqrt (ψ t) ≤ 1 / Real.sqrt (ψ 0) + t ∧
      1 / Real.sqrt (ψ 0) - t ≤ 1 / Real.sqrt (ψ t) := by
  let u : ℝ → ℝ := fun s => (Real.sqrt (ψ s))⁻¹
  let u' : ℝ → ℝ := fun s => -(ψ' s / (2 * Real.sqrt (ψ s))) / Real.sqrt (ψ s) ^ 2
  have hderiv : ∀ s, HasDerivAt u (u' s) s := fun s =>
    ((hd s).sqrt (hpos s).ne').inv (Real.sqrt_pos.mpr (hpos s)).ne'
  have hbound : ∀ s, ‖u' s‖ ≤ 1 := by
    intro s
    have hp := hpos s
    have hq : 0 < Real.sqrt (ψ s) := Real.sqrt_pos.mpr hp
    have h1 : u' s = -(ψ' s / (2 * Real.sqrt (ψ s) * ψ s)) := by
      show -(ψ' s / (2 * Real.sqrt (ψ s))) / Real.sqrt (ψ s) ^ 2 = _
      rw [Real.sq_sqrt hp.le, neg_div, div_div]
    have h2 : (0 : ℝ) < 2 * Real.sqrt (ψ s) * ψ s := by positivity
    rw [h1, Real.norm_eq_abs, abs_neg, abs_div, abs_of_pos h2, div_le_one h2]
    calc |ψ' s| ≤ 2 * ψ s * Real.sqrt (ψ s) := hb s
      _ = 2 * Real.sqrt (ψ s) * ψ s := by ring
  have key := norm_image_sub_le_of_norm_deriv_le_segment' (a := 0) (b := t) (f := u)
    (f' := u') (C := 1) (fun x _ => (hderiv x).hasDerivWithinAt) (fun x _ => hbound x) t
    ⟨ht, le_rfl⟩
  rw [Real.norm_eq_abs, one_mul, sub_zero, abs_le] at key
  simp only [u, one_div] at key ⊢
  constructor <;> linarith [key.1, key.2]
```
:::
