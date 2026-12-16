---
title: Solutions
---

## Check yourself

::: answer chk:strm-problems
1. Multiply by $e^{2t}$. Since $(e^{2t} y')' = e^{2t} (y'' + 2 y')$, the equation is $(e^{2t} y')' + \lambda e^{2t} y = 0$, with $p = w = e^{2t}$ and $q = 0$.
2. The condition $y'(a) = 0$ is $\cos\alpha \, y(a) - \sin\alpha \, p(a) y'(a) = 0$ with $\alpha = \frac{\pi}{2}$. The condition $y(b) = 0$ has $\beta = \pi$.
3. On $[0, 1]$ it is singular, since $p(t) = t$ vanishes at $0$. On $[1, 2]$ it is regular: $p = t$ is of class $C^1$ and positive, $q = 0$ and $w = 1$.
:::

::: answer chk:strm-self-adjoint
1. $\langle 1, t \rangle_w = \int_{-1}^1 t (1 + t^2) \, dt = 0$, since the integrand is odd.
2. For $y = t$, $L y = -(t^2)' = -2t$, and for $z = 1$, $L z = 0$. So $z L y - y L z = -2t$, and $-\big( p (y' z - y z') \big)' = -(t^2)' = -2t$.
3. No. By @prop:strm-simple all eigenfunctions of one eigenvalue are multiples of one function, and $\sin t$ and $\cos t$ are linearly independent.
:::

::: answer chk:strm-sturm
1. Let $[s, s + \pi]$ be such an interval. The function $\sin(t - s)$ solves $y'' + y = 0$ and has the consecutive zeros $s$ and $s + \pi$. Since $2 + \sin t \ge 1$ and the two coefficients are not equal on the interval, @thm:strm-comparison gives a zero of every solution in $(s, s + \pi)$.
2. No. On $[0, 1]$ the coefficient satisfies $e^t \le e$, so by @ex:strm-spacing consecutive zeros are at least $\pi / \sqrt{e} = 1.91$ apart.
3. Yes. It is the Euler equation of @ex:strm-kneser with $c = 1 > \frac14$, with the solutions $\sqrt{t} \cos\big( \frac{\sqrt3}{2} \ln t - \varphi \big)$.
:::

::: answer chk:strm-pruefer
1. For $y = \sin t$, $p y' = \cos t$, so $\rho = 1$ and $\theta = t$. Then $\theta' = 1 = \cos^2 t + \sin^2 t$, which is @eq:strm-pruefer with $p = 1$ and $Q = 1$.
2. $y'(a) = 0$ means $\cos\theta(a) = 0$, so $\theta(a) = \frac{\pi}{2}$.
3. For $\lambda = 1$, $y = \sin t$ and $\theta = t$, so $\theta(\pi, 1) = \pi$. For $\lambda = 4$, $y = \frac12 \sin 2t$ has the zeros $\frac{\pi}{2}$ and $\pi$, where the angle passes $\pi$ and reaches $2\pi$. So $\theta(\pi, 4) = 2\pi$.
:::

::: answer chk:strm-oscillation
1. Four, by @thm:strm-oscillation.
2. $\ell = \int_0^1 (1 + t) \, dt = \frac32$, and $\lambda_{10} \approx (10 \pi / 1.5)^2 = 438.6$.
3. To $\lambda_3$, since the $k$-th eigenfunction has $k - 1$ zeros.
:::

::: answer chk:strm-expansion
1. The equation $L y + c w y = \mu w y$ is $L y = (\mu - c) w y$. So $y$ is an eigenfunction of the new problem for $\mu$ exactly when it is one of the old problem for $\mu - c$, with the same conditions.
2. $f = \frac{1}{\sqrt2} \varphi_1 + \frac{3}{\sqrt2} \varphi_2$, so $c_1 = \frac{1}{\sqrt2}$, $c_2 = \frac{3}{\sqrt2}$ and $c_k = 0$ for $k \ge 3$.
3. The numbers $1/\lambda_k$, $k \ge 1$, by part 1 of @prop:strm-green-compact. The number $0$ is not an eigenvalue of $K$, since $K f = 0$ only for $f = 0$.
:::

::: answer chk:strm-rayleigh
1. $R[\sin \pi t] = \int_0^1 \pi^2 \cos^2 \pi t \, dt / \int_0^1 \sin^2 \pi t \, dt = \pi^2$.
2. It is continuous, of class $C^1$ on $[0, \frac12]$ and on $[\frac12, 1]$, and vanishes at $0$ and $1$. Its derivative is $\pm 1$, so the numerator is $1$, and the denominator is $2 \int_0^{1/2} t^2 \, dt = \frac{1}{12}$. So $R = 12$.
3. From $1 \le w \le 2$, $\frac12 \int y'^2 / \int y^2 \le R[y] \le \int y'^2 / \int y^2$. Minimizing over $y$ gives $\frac{\pi^2}{2} \le \lambda_1 \le \pi^2$.
:::

## Exercises

::: solution exr:strm-forms
1. $(\sqrt{1 - t^2} \, y')' = \sqrt{1 - t^2} \, y'' - \frac{t}{\sqrt{1 - t^2}} y'$. So division by $\sqrt{1 - t^2}$ gives $(\sqrt{1 - t^2} \, y')' + \frac{\lambda}{\sqrt{1 - t^2}} y = 0$, with $p = \sqrt{1 - t^2}$, $q = 0$ and $w = (1 - t^2)^{-1/2}$.
2. Multiplication by $e^{-t^2}$ gives $(e^{-t^2} y')' + \lambda e^{-t^2} y = 0$, with $p = w = e^{-t^2}$ and $q = 0$.
3. Multiplication by $e^{-t}$ gives $(t e^{-t} y')' + \lambda e^{-t} y = 0$, with $p = t e^{-t}$, $w = e^{-t}$ and $q = 0$.
4. On $[-\frac12, \frac12]$ the problems of Chebyshev and Hermite are regular, and the problem of Laguerre is not, since $p = t e^{-t} \le 0$ for $t \le 0$. On $[1, 2]$ the problems of Hermite and Laguerre are regular, and the coefficient $\sqrt{1 - t^2}$ of Chebyshev is not defined. On the whole intervals all three are singular: Chebyshev has $p(\pm 1) = 0$ and an unbounded $w$, Hermite has an unbounded interval, and Laguerre has $p(0) = 0$ and an unbounded interval.
:::

::: solution exr:strm-mixed
1. $y(0) = 0$ gives $\alpha = 0$, and $y'(1) = 0$ gives $\beta = \frac{\pi}{2}$.
2. For $\lambda = 0$ the solutions with $y(0) = 0$ are $c t$, and $y'(1) = c = 0$. For $\lambda = -\nu^2 < 0$ they are $c \sinh \nu t$ with $y'(1) = c \nu \cosh \nu \ne 0$ for $c \ne 0$. For $\lambda = \mu^2 > 0$ they are $c \sin \mu t$, and $y'(1) = c \mu \cos \mu = 0$ needs $\mu = (k - \frac12)\pi$. So $\lambda_k = \big( (k - \frac12)\pi \big)^2$ with the eigenfunctions $\sin\big( (k - \frac12)\pi t \big)$. Their zeros in $(0, 1)$ are $t = j / (k - \frac12)$ with $1 \le j < k - \frac12$, that is $j = 1, \dots, k - 1$.
3. The solution is $y = \sin(\mu t) / \mu$ with $y' = \cos \mu t$, so $\tan\theta = \tan(\mu t) / \mu$ and $\theta$ passes $j \pi$ at $t = j\pi / \mu$. At $\mu = (k - \frac12)\pi$ we have $y'(1) = 0$ and $y(1) \ne 0$, and the angle has passed the levels $\pi, \dots, (k - 1)\pi$. So $\theta(1) = \frac{\pi}{2} + (k - 1)\pi = \beta + (k - 1)\pi$.
:::

::: solution exr:strm-sine-zeros
1. $\sin 3t$ and $\cos 3t$ are linearly independent solutions of $y'' + 9 y = 0$, so @thm:strm-separation applies.
2. The coefficients $9 \le 10$ are not equal, so the exceptional case of @thm:strm-comparison does not occur, and every solution of $y'' + 10 y = 0$ has a zero between the consecutive zeros $\frac{j\pi}{3}$ and $\frac{(j+1)\pi}{3}$ of $\sin 3t$.
3. The solutions are $A \sin(\sqrt8 \, t - \varphi)$, whose consecutive zeros are $\pi / \sqrt8 = 1.11 > 1$ apart.
:::

::: solution exr:strm-rayleigh-parabola
1. $\int_0^1 (1 - 2t)^2 \, dt = \frac13$ and $\int_0^1 t^2 (1 - t)^2 \, dt = \frac{1}{30}$, so $R = 10$, about $1.3$ percent above $\pi^2 = 9.8696$.
2. $R = 12$, as in the answer to @chk:strm-rayleigh.
3. For $y = t - t^3$, $\int_0^1 (1 - 3t^2)^2 \, dt = \frac45$ and $\int_0^1 (t - t^3)^2 \, dt = \frac{8}{105}$, so $R = 10.5$. By Parseval's identity, as in the proof of part 2 of @thm:strm-rayleigh, $R[y] - \lambda_1$ is the weighted mean of the gaps $\lambda_k - \lambda_1$ with the weights $c_k^2 / \sum_j c_j^2$. The function $t (1 - t)$ is symmetric about $\frac12$, so its coefficients for the even modes $\sin 2j\pi t$ are $0$. The factor $1 + t$ breaks the symmetry and gives a coefficient for $\sin 2\pi t$, whose gap $\lambda_2 - \lambda_1 = 3\pi^2$ is large.
:::

::: solution exr:strm-lagrange
1. $L t = -1 + t^2$ and $L t^2 = -(2t + 2t^2)' + t^3 = -2 - 4t + t^3$. Then $z L y - y L z = t^4 - t^2 + 2t + 4t^2 - t^4 = 3t^2 + 2t$, with the integral $2$. The right side is $\big[ (1 + t)(t \cdot 2t - 1 \cdot t^2) \big]_0^1 = \big[ (1 + t) t^2 \big]_0^1 = 2$.
2. At $0$ both functions vanish. At $1$, $y' = -y$ and $z' = -z$, so $y z' - y' z = -y z + y z = 0$.
3. $y = t$ and $z = 1$ have $y(0) = 0$ and $z'(0) = 0$, and $p (y z' - y' z) = -1$ at $0$. The proposition needs both functions to meet the same condition at each end.
:::

::: solution exr:strm-expansion-one
1. $\langle 1, \varphi_k \rangle = \sqrt2 \int_0^1 \sin\big( (k - \frac12)\pi t \big) \, dt = \frac{\sqrt2}{(k - \frac12)\pi} \big( 1 - \cos (k - \frac12)\pi \big) = \frac{\sqrt2}{(k - \frac12)\pi}$. By part 2 of @thm:strm-expansion the series $\sum_k \langle 1, \varphi_k \rangle \varphi_k$ converges to $1$ in the norm, and $\langle 1, \varphi_k \rangle \varphi_k = \frac{2}{(k - \frac12)\pi} \sin\big( (k - \frac12)\pi t \big)$.
2. Parseval gives $\sum_k \frac{2}{(k - \frac12)^2 \pi^2} = \| 1 \|^2 = 1$, so $\sum_k \frac{8}{(2k - 1)^2} = \pi^2$.
3. Every partial sum vanishes at $0$. Suppose that the series converged uniformly on $[0, 1]$. Then its sum would be continuous with the same coefficients as $1$, hence equal to $1$ by part 1 of the theorem, and its value at $0$ would be $1$. So the convergence is not uniform near $0$.
:::

::: solution exr:strm-airy-zeros
1. On $[0, 10]$ we have $1 \le 1 + t \le 11$, and @ex:strm-spacing gives $\frac{\pi}{\sqrt{11}} = 0.947 \le t_2 - t_1 \le \pi$.
2. Since $1 + t \ge 1$, the comparison with $\sin(t - s)$ in @thm:strm-comparison gives a zero in each open interval $(s, s + \pi)$. The three disjoint intervals $(0, \pi)$, $(\pi, 2\pi)$ and $(2\pi, 3\pi)$ lie in $[0, 10]$, so there are at least $3$ zeros. Twelve zeros would span at least $11 \cdot 0.947 > 10$, so there are at most $11$.
3. On $[0, 5]$ we have $1 \le 1 + t \le 6$. The gaps are at least $\pi / \sqrt6 = 1.28$, so there are at most $4$ zeros, and $(0, \pi)$ gives at least $1$. On $[5, 10]$ we have $6 \le 1 + t \le 11$. Each open interval of length $\pi / \sqrt6 = 1.28$ contains a zero, and three disjoint ones fit into $[5, 10]$, so there are at least $3$ zeros. The gaps are at least $0.947$, so there are at most $6$. Together there are between $4$ and $10$ zeros in $[0, 10]$.
4. $\frac{1}{\pi} \int_0^{10} \sqrt{1 + t} \, dt = \frac{2}{3\pi} \big( 11^{3/2} - 1 \big) = 7.53$. This agrees with the $7$ zeros of $u$ in the figure.
:::

::: solution exr:strm-pruefer-explicit
1. $y = \sin(\mu t)/\mu$ and $y' = \cos \mu t$, so $\tan\theta = y / y' = \tan(\mu t)/\mu$. The angle passes $j\pi$ exactly at the zeros $j\pi / \mu$ of $y$. If $\theta(1) = k\pi$, then $y(1) = 0$, so $\mu = j\pi$ for some $j$, and the angle has passed $\pi, \dots, (j - 1)\pi$ before $t = 1$, so $j = k$.
2. $y = \sinh(\nu t)/\nu$ and $y' = \cosh \nu t > 0$, so $\theta \in (0, \frac{\pi}{2})$ with $\tan\theta = \tanh(\nu t)/\nu$. At $t = 1$ this is at most $1/\nu$, so $\theta(1) \to 0$.
3. $\cot\theta(1) = y'(1)/y(1)$ is $\nu \coth \nu$ for $\lambda = -\nu^2$, $1$ for $\lambda = 0$, and $\mu \cot \mu$ for $\lambda = \mu^2$. The first decreases as $\lambda$ increases to $0$, since $\nu \coth \nu$ increases with $\nu$. The last has the derivative $(\sin \mu \cos \mu - \mu)/\sin^2 \mu < 0$ in $\mu$. Since $\cot$ decreases on each interval $(j\pi, (j + 1)\pi)$ and $\theta(1)$ is continuous, $\theta(1)$ increases between the values $\mu = k\pi$. At $\mu = k\pi$ the value $\mu \cot\mu$ jumps from $-\infty$ to $+\infty$, so $\theta(1)$ passes $k\pi$ from below, and it increases there as well.
:::

::: solution exr:strm-periodic
1. The boundary term is $p (y z' - y' z)$ at $2\pi$ minus its value at $0$. With $p = 1$ and equal values of $y, y', z, z'$ at the two ends, it is $0$. The proof of @thm:strm-real-orthogonal then applies without change.
2. Both are $2\pi$-periodic and solve $-y'' = y$. The proof of @prop:strm-simple uses that both eigenfunctions meet one separated condition at $a$, which forces their Wronskian to vanish there. The periodic conditions give no condition that involves only the end $a$, and the Wronskian of $\cos t$ and $\sin t$ is $1$.
3. The eigenfunctions $A \sin(n t + \varphi)$ have $2n$ zeros in $[0, 2\pi)$: $2n - 1$ in $(0, 2\pi)$ when one zero is at $0$, and $2n$ otherwise. The count is not $k - 1$ for the $k$-th eigenvalue, and it is not even fixed by the eigenvalue.
:::

::: solution exr:strm-lower-bound
1. Let $L y = \lambda w y$ with $y \ne 0$ real. Integration by parts gives $\lambda \int w y^2 = \int (p y'^2 + q y^2) + \cot\alpha \, y(a)^2 - \cot\beta \, y(b)^2$, where a term is left out for $\alpha = 0$ or $\beta = \pi$. For the given angles $\cot\alpha \ge 0$ and $\cot\beta \le 0$, so $\lambda \int w y^2 \ge \int q y^2 \ge \min(q/w) \int w y^2$.
2. If $q \ge 0$, then $\lambda \ge 0$, and $\lambda = 0$ needs $\int p y'^2 = 0$, so $y$ is a constant $c \ne 0$, and then $q = 0$ and both boundary terms vanish, so $\cot\alpha = \cot\beta = 0$: the Neumann problem with $q = 0$.
3. The condition $y'(1) = 2 y(1)$ has $\cot\beta = 2$, so $\beta < \frac{\pi}{2}$. For $\lambda = -\nu^2$ the solution $\sinh \nu t$ meets it when $\nu \cosh\nu = 2 \sinh \nu$, that is $\tanh \nu = \frac{\nu}{2}$. Newton's method gives $\nu = 1.9150$, so $\lambda = -3.6673$ is an eigenvalue.
:::

::: solution exr:strm-compute
1. The first five eigenvalues are $6.637406$, $35.709789$, $93.272832$, $179.570578$ and $294.623875$.
2. The eigenfunctions have $0$, $1$, $2$, $3$ and $4$ zeros in $(0, 1)$, as @thm:strm-oscillation says.
3. The deviations are $-0.3206$, $-0.4242$, $-0.4533$, $-0.4664$ and $-0.4738$, on their way to $-\frac12$ as in @fig:strm-weyl.
4. For $\lambda_5$ the errors with $n = 250, 500, 1000$ steps are $0.368$, $0.0369$ and $0.00235$. The ratios $10.0$ and $15.7$ approach $16 = 2^4$, the factor of a method of order $4$. The first ratio is further from $16$, since for $n = 250$ the error has not yet reached its asymptotic form $C n^{-4}$.
:::

::: solution exr:strm-lean
The derivative of $t \mapsto n \pi t$ is $n\pi$, from `hasDerivAt_id` and `HasDerivAt.const_mul`. The chain rule in the form `HasDerivAt.sin` and `HasDerivAt.cos` gives the two derivatives, and `ring` matches the forms. The values at $0$ and $1$ follow from `Real.sin_zero` and `Real.sin_nat_mul_pi`, which `simp` finds. The file was checked against Mathlib.

```lean
open Real

theorem sin_mode_deriv (n t : ℝ) :
    HasDerivAt (fun t => Real.sin (n * π * t)) (n * π * Real.cos (n * π * t)) t := by
  have h : HasDerivAt (fun t => n * π * t) (n * π) t := by
    simpa using (hasDerivAt_id t).const_mul (n * π)
  convert h.sin using 1
  ring

theorem sin_mode_deriv2 (n t : ℝ) :
    HasDerivAt (fun t => n * π * Real.cos (n * π * t))
      (-(n * π) ^ 2 * Real.sin (n * π * t)) t := by
  have h : HasDerivAt (fun t => n * π * t) (n * π) t := by
    simpa using (hasDerivAt_id t).const_mul (n * π)
  convert h.cos.const_mul (n * π) using 1
  ring

theorem sin_mode_ends (n : ℕ) :
    Real.sin ((n : ℝ) * π * 0) = 0 ∧ Real.sin ((n : ℝ) * π * 1) = 0 := by
  constructor
  · simp
  · simp
```
:::

::: solution exr:strm-picone
1. Let $F = \frac{u}{v} (p_1 u' v - p_2 u v') = p_1 u u' - p_2 u^2 \frac{v'}{v}$. With $(p_1 u')' = -Q_1 u$ and $(p_2 v')' = -Q_2 v$,
$$ F' = -Q_1 u^2 + p_1 u'^2 + Q_2 u^2 - p_2 \Big( \frac{2 u u' v'}{v} - \frac{u^2 v'^2}{v^2} \Big) , $$
and the right side of the identity expands to the same expression.
2. If $v \ne 0$ on $[t_1, t_2]$, then $F$ is of class $C^1$ there and vanishes at $t_1$ and $t_2$, where $u = 0$. So the integral of the right side is $0$. All three terms are not negative, so each vanishes, and $u' v - u v' = 0$ gives $(u/v)' = 0$. Then $u = c v$, and $u(t_1) = 0$ with $v(t_1) \ne 0$ gives $c = 0$, so $u = 0$, which is false.
3. So $v$ has a zero in $[t_1, t_2]$. For $p_1 = p_2$ this is the form of @thm:strm-comparison with the closed interval, stated after its proof, which includes the exceptional case $v = c u$. The identity extends it to $p_1 \ge p_2$.
:::

::: solution exr:strm-liouville
1. Write $' = d/dt$ and use $s' = \sqrt{w/p}$, so $p s' = \sqrt{p w} = m^2$. Then $p y' = p s' (u/m)_s = m u_s - u m_s$, and $(p y')' = s' (m u_{ss} - u m_{ss})$. The equation becomes $-s' (m u_{ss} - u m_{ss}) + q u / m = \lambda w u / m$. Division by $s' m$ and $s' m^2 = w$ give $-u_{ss} + \big( \frac{q}{w} + \frac{m_{ss}}{m} \big) u = \lambda u$. Since $m > 0$, $u$ vanishes exactly where $y$ does.
2. The Prüfer angle of $u$ solves @eq:strm-pruefer with $p = 1$ and $Q = \lambda - \tilde q$, which lies between $\lambda - C$ and $\lambda + C$. By @lem:strm-angle-comparison, $\theta_{\lambda - C} \le \theta \le \theta_{\lambda + C}$, where $\theta_\mu$ is the angle for the constant $\mu$ with the same start $0$. For $\mu > 0$ the angle $\theta_\mu$ is that of $\sin(\sqrt\mu \, s)$, so $\theta_\mu(\ell) \ge k\pi$ exactly when $\sqrt\mu \, \ell \ge k\pi$, and for $\mu \le 0$ it stays below $\pi$. At $\lambda = \lambda_k$ the angle is $k\pi$ at $\ell$, so $\theta_{\lambda_k + C}(\ell) \ge k\pi$ gives $\lambda_k + C \ge (k\pi/\ell)^2$, and $\theta_{\lambda_k - C}(\ell) \le k\pi$ gives $\lambda_k - C \le (k\pi/\ell)^2$.
3. So $\lambda_k = (k\pi/\ell)^2 + O(1)$, which implies @eq:strm-weyl. For @ex:strm-euler, $s = \ln(1 + t)$, $\ell = \ln 2$ and $m = (1 + t)^{-1/2} = e^{-s/2}$, so $\tilde q = m_{ss}/m = \frac14$ and $C = \frac14$. The exact eigenvalues $(k\pi/\ln 2)^2 + \frac14$ meet the upper bound.
:::

::: solution exr:strm-green-sum
1. By @eq:bvp-green-eigen, $\int_0^1 G_0(t, s) \sin(k\pi s) \, ds = \sin(k\pi t)/(k\pi)^2$, which is $K \varphi_k = \varphi_k / \lambda_k$ after multiplication by $\sqrt2$.
2. $\varphi_k(\frac12)^2 = 2 \sin^2 \frac{k\pi}{2}$ is $2$ for odd $k$ and $0$ for even $k$, so the left side is $\frac{2}{\pi^4} \sum_{k \text{ odd}} k^{-4} = \frac{1}{48}$. On the right, $G_0(\frac12, s) = \frac{s}{2}$ for $s \le \frac12$ and $\frac{1 - s}{2}$ for $s \ge \frac12$, so $\int_0^1 G_0(\frac12, s)^2 \, ds = 2 \int_0^{1/2} \frac{s^2}{4} \, ds = \frac{1}{48}$.
3. The coefficients of $g = G_0(\frac12, \cdot)$ are $\langle g, \varphi_k \rangle = K \varphi_k(\frac12) = \varphi_k(\frac12)/\lambda_k$, so the left side is $\sum_k \langle g, \varphi_k \rangle^2$. Parseval's identity in part 2 of @thm:strm-expansion says that this equals $\| g \|^2$, the right side.
:::

::: solution exr:strm-interlace-modes
1. $y_k$ solves $(p y')' + Q_k y = 0$ with $Q_k = \lambda_k w - q$, and $Q_{k+1} - Q_k = (\lambda_{k+1} - \lambda_k) w > 0$. So the exceptional case of @thm:strm-comparison is excluded, and $y_{k+1}$ has a zero strictly between two consecutive zeros of $y_k$. With Dirichlet conditions $a$ and $b$ are zeros of $y_k$.
2. The zeros $a = z_0 < z_1 < \dots < z_k = b$ of $y_k$ form $k$ intervals, and each contains a zero of $y_{k+1}$ in its interior. By @thm:strm-oscillation, $y_{k+1}$ has exactly $k$ zeros in $(a, b)$, so each interval contains exactly one.
3. $y_2$ has the zero $0.4142$, and $y_3$ has the zeros $0.2599$ and $0.5874$, one in each of $(0, 0.4142)$ and $(0.4142, 1)$. $y_4$ has the zeros $0.1892$, $0.4142$ and $0.6818$, one in each of $(0, 0.2599)$, $(0.2599, 0.5874)$ and $(0.5874, 1)$.
:::

::: solution exr:strm-sturm-paper
1. The first part says that $V''$ vanishes and changes its sign between $x$ and $X$ as many times as $V'$ or more. Also, counting from $x$, each zero of $V'$ is larger than the zero of $V''$ of the same rank.
2. With $V = \rho \sin\theta$ and $K \frac{dV}{dx} = \rho \cos\theta$, the ratio $K \frac{dV}{dx} / V$ is $\cot\theta$. The condition says $\cot\theta''(x) \le \cot\theta'(x)$, and since $\cot$ decreases on $(0, \pi)$, this means $\theta''(x) \ge \theta'(x)$.
3. The angles solve $\theta' = f'(x, \theta)$ and $\theta'' = f''(x, \theta)$ with $f = \frac{\cos^2\theta}{K} + G \sin^2\theta$. From $K'' \le K'$ and $G'' \ge G'$ we get $f' \le f''$. By @lem:strm-angle-comparison, $\theta' \le \theta''$ on $[x, X]$. The $j$-th zero of $V'$ after $x$ is the point where $\theta'$ reaches $j\pi$, and at that point $\theta'' \ge j\pi$, so $V''$ has its $j$-th zero there or before. Since $\theta''(X) \ge \theta'(X)$, the angle of $V''$ passes at least as many levels $j\pi$ as that of $V'$.
4. Sturm takes $G(x, m)$ that does not decrease and $K(x, m)$ that does not increase in $m$, from $G', K'$ at $m'$ to $G'', K''$ at $m''$, and an initial ratio that does not increase. He states that the excess of the number of sign changes of $V''$ in $[x, X]$ over that of $V'$ is exactly the number of sign changes of $V(X, m)$ as $m$ increases from $m'$ to $m''$. In the angle, the lemma shows that $\theta(X, m)$ does not decrease in $m$. Each time it passes a multiple of $\pi$, $V(X, m)$ changes its sign, and the solution gains one zero inside the interval. With $G = \lambda w - q$, $K = p$ and the parameter $\lambda$, the strict increase of $\theta(b, \lambda)$ is @prop:strm-pruefer-monotone, and counting the levels $k\pi$ that it passes gives @thm:strm-oscillation.
:::

::: solution exr:strm-liouville-paper
1. His equation is $g \frac{\partial u}{\partial t} = \frac{\partial}{\partial x}\big( k \frac{\partial u}{\partial x} \big) - l u$, with $\frac{\partial u}{\partial x} - h u = 0$ at $x$ and $\frac{\partial u}{\partial x} + H u = 0$ at $X$. The functions $V$ solve his equation (A), $\frac{d}{dx}\big( k \frac{dV}{dx} \big) + (g r - l) V = 0$, with the same conditions (B). So $p = k$, $q = l$, $w = g$ and $\lambda = r$.
2. At $x$ the condition is $k V' = h k \, V$, so $\cot\alpha = h k$, with $\alpha \in (0, \frac{\pi}{2}]$ for $0 \le h < \infty$ and $\alpha = 0$ for $h = \infty$. At $X$, $k V' = -H k \, V$, so $\cot\beta = -H k$, with $\beta \in [\frac{\pi}{2}, \pi)$, and $\beta = \pi$ for $H = \infty$. These are the angles of @exr:strm-lower-bound, and its identity gives $r \int g V^2 \ge \int l V^2$. If $l \ge 0$ is not $0$ everywhere, the right side is positive, since $V$ has only isolated zeros.
3. Unequal roots means that the function in (C) changes its sign at each root. In this chapter this is the strict increase of $\theta(b, \lambda)$ in @prop:strm-pruefer-monotone, by which each level is crossed once, together with @prop:strm-simple, by which each eigenvalue has one eigenfunction.
4. $u(x, t) = \sum_n A_n e^{-r_n t} V_n(x)$ with $A_n = \int_x^X g f V_n \, dx / \int_x^X g V_n^2 \, dx$, the coefficients for the weighted inner product with the weight $g$.
:::
