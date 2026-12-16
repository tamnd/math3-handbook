---
title: Solutions
---

## Check yourself

::: answer chk:frob-ordinary
1. Divided by $t(1 - t)$ the coefficients are $\frac{1 - 2t}{t(1 - t)}$ and $\frac{1}{t(1 - t)}$. They are analytic except at $0$ and $1$, which are the singular points.
2. Here $p = t$ and $q = 1$, so the sum in @eq:frob-recurrence has only the terms $k a_k$ and $a_k$, and $a_{k+2} = -\frac{a_k}{k + 2}$. So $a_2 = -\frac{a_0}{2}$, $a_3 = -\frac{a_1}{3}$ and $a_4 = \frac{a_0}{8}$. With $a_0 = 1$ and $a_1 = 0$ these are the coefficients $1, -\frac12, \frac18$ of $e^{-t^2/2} = 1 - \frac{t^2}{2} + \frac{t^4}{8} - \cdots$, which is a solution.
3. The coefficient $\frac{1}{4 - t^2} = \frac14 \sum_m (t^2/4)^m$ has the radius $2$, so the solutions converge at least for $|t| < 2$.
:::

::: answer chk:frob-legendre
1. With $n = 3$, $a_3 = \frac{(1 - 3)(1 + 4)}{3 \cdot 2} a_1 = -\frac53$, and $a_5 = 0$. So $y = t - \frac53 t^3$ with $y(1) = -\frac23$, and $P_3 = -\frac32 y = \frac12 (5t^3 - 3t)$.
2. $\int_{-1}^1 t \cdot \frac12 (5t^3 - 3t) \, dt = \frac12 \big( 5 \cdot \frac25 - 3 \cdot \frac23 \big) = 0$.
3. $P_2 = \frac32 t^2 - \frac12$ gives $t^2 = \frac13 P_0 + \frac23 P_2$.
:::

::: answer chk:frob-hermite-airy
1. With $\mu = 4$, $a_2 = \frac{2(0 - 4)}{2} a_0 = -4 a_0$ and $a_4 = \frac{2(2 - 4)}{12} a_2 = \frac43 a_0$, and $a_6 = 0$. The polynomial is $a_0 (1 - 4t^2 + \frac43 t^4)$. The leading coefficient $16$ needs $a_0 = 12$, which gives $H_4 = 16 t^4 - 48 t^2 + 12$.
2. $u' = -t u$ and $u'' = (t^2 - 1) u$, so $-u'' + t^2 u = u$. The energy is $1$, the case $n = 0$, $\mu = 0$.
3. The first zero of $\cos(\zeta - \frac{\pi}{4})$ is at $\zeta = \frac{3\pi}{4}$, that is $\frac23 t^{3/2} = \frac{3\pi}{4}$ and $t = (\frac{9\pi}{8})^{2/3} = 2.3203$. This is $0.8$ percent below $2.33811$.
:::

::: answer chk:frob-regular-singular
1. For $t^3 y'' + y = 0$ the only singular point is $0$, and $t^2 q(t) = \frac1t$ is not analytic there, so $0$ is irregular. For the second equation, $p = \frac{1}{t(1 - t)}$ and $q = -\frac{1}{t^2 (1 - t)}$, with the singular points $0$ and $1$. Both are regular: $t p = \frac{1}{1 - t}$ and $t^2 q = -\frac{1}{1 - t}$ are analytic at $0$, and $(t - 1) p = -\frac1t$ and $(t - 1)^2 q = \frac{t - 1}{t^2}$ are analytic at $1$.
2. Here $p_0 = 3$ and $q_0 = 1$, so $F(r) = r(r - 1) + 3r + 1 = (r + 1)^2$. The exponent $-1$ is a double root.
3. At an ordinary point, @eq:frob-second-order times $t^2$ is $t^2 y'' + t \, (t p(t)) \, y' + t^2 q(t) \, y = 0$. The coefficients $t p(t)$ and $t^2 q(t)$ vanish at $0$, so $p_0 = q_0 = 0$ and $F(r) = r(r - 1)$, with the roots $0$ and $1$.
:::

::: answer chk:frob-method
1. Divided by $2$ the equation has $p = \frac12$ and $q = -\frac12 - \frac{t}{2}$. So $F(r) = r^2 - \frac r2 - \frac12 = (r - 1)(r + \frac12)$, and @eq:frob-frobenius-recurrence is $a_k = \frac{a_{k-1}}{2F(r + k)}$ with $2F(r) = (r - 1)(2r + 1)$. For $r = 1$, $2F(1 + k) = k(2k + 3)$, and $y_1 = t \big( 1 + \frac{t}{5} + \frac{t^2}{70} + \cdots \big)$. For $r = -\frac12$, $2F(k - \frac12) = k(2k - 3)$, and $y_2 = t^{-1/2} \big( 1 - t - \frac{t^2}{2} - \cdots \big)$. The difference $\frac32$ of the roots is not an integer, so there is no logarithm.
2. $F(r) = r^2 - 1$, with the roots $1$ and $-1$. So $N = 2$, the second case.
3. The proof needs $|F(r_2 + k)| \ge \delta k^2$ with $\delta > 0$ for all $k \ge 1$. For $d = r_1 - r_2 = N$ the factor $F(r_2 + k) = k(k - N)$ is $0$ at $k = N$, so no such $\delta$ exists, and the recurrence cannot be solved for $a_N$ in general.
:::

::: answer chk:frob-bessel
1. $J_2(x) = \frac{x^2}{8} - \frac{x^4}{96} + \frac{x^6}{3072} - \cdots$. Then $J_0 + J_2 = 1 - \frac{x^2}{4} + \frac{x^2}{8} + O(x^4) = 1 - \frac{x^2}{8} + O(x^4)$, and $\frac2x J_1 = 1 - \frac{x^2}{8} + O(x^4)$.
2. The first relation of @eq:frob-bessel-derivative with $\nu = 1$ is $(x J_1)' = x J_0$.
3. $J_{1/2}$ vanishes where $\sin x = 0$, at $x = k\pi$, and $J_{-1/2}$ where $\cos x = 0$, at $x = (k - \frac12)\pi$, for $k \ge 1$. In the order $\frac{\pi}{2} < \pi < \frac{3\pi}{2} < 2\pi < \cdots$ they alternate.
:::

::: answer chk:frob-bessel-zeros
1. For $\nu = 1$ the coefficient of @eq:frob-bessel-normal is $1 - \frac{3}{4x^2} < 1$, so by the argument of @sec:frob-bessel-zeros consecutive zeros are at least $\pi$ apart. The table gives the distances $3.18388$, $3.15788$ and $3.15022$, all above $\pi = 3.14159$.
2. $J_0(100) \approx \sqrt{\frac{2}{100\pi}} \cos(100 - \frac{\pi}{4}) = 0.0201$; the true value is $0.0200$. The approximation gives $j_{1,10} \approx 10.25 \pi = 32.201$; the true value is $32.190$.
3. The frequency is proportional to $j_{n,k}$. The mode $(1, 1)$ has $100 \cdot \frac{3.83171}{2.40483} = 159.3$ Hz, and the mode $(0, 2)$ has $100 \cdot \frac{5.52008}{2.40483} = 229.5$ Hz.
:::

## Exercises

::: solution exr:frob-airy-recurrence
1. The recurrence is $a_{k+3} = \frac{a_k}{(k + 2)(k + 3)}$ with $a_2 = 0$. So the coefficients with index $2$ modulo $3$ are $0$. For $y_1$, $a_1 = 0$, and from $a_0 = 1$ each step multiplies by $\frac{1}{(3m - 1)(3m)}$ for $k = 3m - 3$. For $y_2$, $a_0 = 0$, and from $a_1 = 1$ each step multiplies by $\frac{1}{(3m)(3m + 1)}$ for $k = 3m - 2$.
2. The ratio of consecutive nonzero terms is $\frac{|t|^3}{(3m - 1)(3m)}$ or $\frac{|t|^3}{(3m)(3m + 1)}$, which tends to $0$ for each $t$.
3. The partial sums are $y_1 \approx 1 + \frac16 + \frac{1}{180} = 1.172222$ and $y_2 \approx 1 + \frac{1}{12} = 1.083333$. With $c_1 = 0.355028$ and $c_2 = 0.258819$ the sum is $0.135784$, which is $4.9 \cdot 10^{-4}$ above $\mathrm{Ai}(1)$. The first omitted terms are $c_1/12960$ and $c_2/504$.
:::

::: solution exr:frob-rodrigues-small
1. $\frac{1}{8} \frac{d^2}{dt^2} (t^4 - 2t^2 + 1) = \frac18 (12 t^2 - 4) = \frac12 (3t^2 - 1)$. And $\frac{1}{48} \frac{d^3}{dt^3} (t^6 - 3t^4 + 3t^2 - 1) = \frac{1}{48} (120 t^3 - 72 t) = \frac12 (5t^3 - 3t)$.
2. The function $(t^2 - 1)^n$ is even, and its $n$-th derivative has the parity of $n$: if $g(-t) = g(t)$, then $g^{(n)}(-t) = (-1)^n g^{(n)}(t)$. The leading term $t^{2n}$ of $(t^2 - 1)^n$ has the $n$-th derivative $\frac{(2n)!}{n!} t^n$, so the leading coefficient of $P_n$ is $\frac{(2n)!}{2^n n! \, n!}$.
:::

::: solution exr:frob-indicial-three
1. The singular points are $0$ and $1$. At $0$, $t p = \frac{c - (a + b + 1) t}{1 - t}$ and $t^2 q = -\frac{ab \, t}{1 - t}$ are analytic, with $p_0 = c$ and $q_0 = 0$. So $F(r) = r(r - 1 + c)$, and the exponents are $0$ and $1 - c$. At $1$, $(t - 1) p = \frac{(a + b + 1) t - c}{t}$ and $(t - 1)^2 q = \frac{ab (t - 1)}{t}$ are analytic, with $p_0 = a + b + 1 - c$ and $q_0 = 0$. So $F(r) = r(r + a + b - c)$, and the exponents are $0$ and $c - a - b$.
2. The only singular point is $0$. Times $t$ the equation is $t^2 y'' + t (1 - t) y' + \lambda t \, y = 0$, with $p_0 = 1$ and $q_0 = 0$. So $F(r) = r^2$, and $0$ is a double exponent.
:::

::: solution exr:frob-radius
1. At $0$: $\frac{t}{4 - t^2} = \frac{t}{4} \sum_m (t^2/4)^m$ has the radius $2$. At $1$, with $s = t - 1$, $4 - t^2 = (1 - s)(3 + s)$, and by partial fractions $\frac{1}{4 - t^2} = \frac14 \big( \frac{1}{1 - s} + \frac{1}{3 + s} \big)$. The series of the two terms have the radii $1$ and $3$, so the bound is $1$.
2. $\frac{1}{1 + t^3} = \sum_m (-1)^m t^{3m}$ has the radius $1$.
3. $e^{-t}$ has the radius $\infty$, so the series converge for all $t$.
:::

::: solution exr:frob-bessel-half
1. For $\nu = -\frac12$, $\Gamma(m + \frac12) = \frac{(2m)!}{4^m m!} \sqrt{\pi}$, by the same product as in the proof. So $m! \, \Gamma(m + \frac12) = \frac{(2m)!}{4^m} \sqrt{\pi}$, and the term $m$ of @eq:frob-bessel-series is
$$ \frac{(-1)^m \, 4^m}{(2m)! \sqrt{\pi}} \cdot \frac{x^{2m - 1/2}}{2^{2m - 1/2}} = \sqrt{\frac{2}{\pi x}} \cdot \frac{(-1)^m x^{2m}}{(2m)!} . $$
The sum is $\sqrt{2/(\pi x)} \cos x$.
2. With $\nu = \frac12$ the first relation of @eq:frob-bessel-three-term is $J_{-1/2} + J_{3/2} = \frac1x J_{1/2}$, so $J_{3/2} = \frac1x J_{1/2} - J_{-1/2} = \sqrt{\frac{2}{\pi x}} \big( \frac{\sin x}{x} - \cos x \big)$.
3. For $x > 0$, $J_{3/2}(x) = 0$ means $\sin x = x \cos x$. At a zero $\cos x \ne 0$, since otherwise $\sin x = 0$ too. So the condition is $\tan x = x$.
:::

::: solution exr:frob-bessel-recurrence
1. $J_0' = -J_1$, and by @eq:frob-bessel-three-term with $\nu = 1$, $J_1' = J_0 - \frac1x J_1$. So $J_0'' = -J_0 + \frac1x J_1$. Further $J_2 = \frac2x J_1 - J_0$ and $J_3 = \frac4x J_2 - J_1 = \big( \frac{8}{x^2} - 1 \big) J_1 - \frac4x J_0$.
2. By @eq:frob-bessel-derivative, $x J_0 = (x J_1)'$ and $x^2 J_1 = (x^2 J_2)'$. Integration by parts gives $\int x^2 \cdot x J_0 \, dx = x^3 J_1 - \int 2x \cdot x J_1 \, dx = x^3 J_1 - 2x^2 J_2 + C$.
:::

::: solution exr:frob-hermite-recurrence
Let $E = e^{-t^2}$, so that $E^{(n)} = (-1)^n e^{-t^2} H_n$.

1. Differentiate: $E^{(n+1)} = (-1)^n e^{-t^2} (H_n' - 2t H_n)$, so $H_{n+1} = (-1)^{n+1} e^{t^2} E^{(n+1)} = 2t H_n - H_n'$. Since $H_0 = 1$, induction shows that $H_n$ is a polynomial of degree $n$ with the leading coefficient $2^n$: the term $2t H_n$ raises the degree and doubles the leading coefficient, and $H_n'$ has a lower degree.
2. By Leibniz's rule, $E^{(n+1)} = \frac{d^n}{dt^n} (-2t E) = -2t E^{(n)} - 2n E^{(n-1)}$. Multiplied by $(-1)^{n+1} e^{t^2}$ this is $H_{n+1} = 2t H_n - 2n H_{n-1}$. Comparing with part 1 gives $H_n' = 2n H_{n-1}$.
3. Differentiate part 1: $H_{n+1}' = 2 H_n + 2t H_n' - H_n''$. By part 2, $H_{n+1}' = 2(n + 1) H_n$. So $H_n'' - 2t H_n' + 2n H_n = 0$. The polynomial solution of @eq:frob-hermite with $\mu = n$ is unique up to a factor, and the leading coefficients agree.
:::

::: solution exr:frob-irregular
1. $\ln y_1 = -\ln t - \frac1t$, so $y_1' = y_1 \frac{1 - t}{t^2}$ and $y_1'' = y_1 \frac{1 - 4t + 2t^2}{t^4}$. Then
$$ t^2 y_1'' + (3t - 1) y_1' + y_1 = \frac{y_1}{t^2} \big( (1 - 4t + 2t^2) + (3t - 1)(1 - t) + t^2 \big) = 0 . $$
With $s = 1/t$, $y_1/t^r = s^{r+1} e^{-s} \to 0$ as $s \to \infty$, for every $r$.
2. In the form $y'' + p y' + q y = 0$, $p = \frac{3}{t} - \frac{1}{t^2}$. So $w(t) = \exp\big( -\int_1^t p \big) = e \, t^{-3} e^{-1/t}$ and $w / y_1^2 = e \cdot \frac{e^{1/t}}{t}$. Without the constant factor,
$$ y_2(t) = \frac{e^{-1/t}}{t} \int_1^t \frac{e^{1/s}}{s} \, ds . $$
3. For $0 < t < 1$ put $X = 1/t$ and $u = 1/s$. Then $\int_1^t \frac{e^{1/s}}{s} \, ds = -\int_1^X \frac{e^u}{u} \, du$ and $\frac{e^{-1/t}}{t} = X e^{-X}$, so
$$ y_2 = -\frac{\int_1^X e^u u^{-1} \, du}{e^X / X} . $$
As $X \to \infty$ both numerator and denominator tend to $\infty$. The quotient of their derivatives is $\frac{e^X / X}{e^X (X - 1) / X^2} = \frac{X}{X - 1} \to 1$, so by l'Hôpital's rule $y_2(t) \to -1$ as $t \to 0^+$. The divergent series $-\sum_k k! \, t^k$ of @sec:frob-regular-singular describes this solution near $0$ as an asymptotic expansion, which N23 explains.
:::

::: solution exr:frob-legendre-second
With $\lambda = 2$ the recurrence is $a_{k+2} = \frac{k(k + 1) - 2}{(k + 2)(k + 1)} a_k = \frac{k - 1}{k + 1} a_k$. From $a_0 = 1$ we get $a_2 = -1$, $a_4 = -\frac13$, $a_6 = -\frac15$, and in general $a_{2m} = -\frac{1}{2m - 1}$ for $m \ge 1$, by induction. So for $|t| < 1$
$$ y = 1 - t \Big( t + \frac{t^3}{3} + \frac{t^5}{5} + \cdots \Big) = 1 - \frac{t}{2} \ln \frac{1 + t}{1 - t} , $$
with the series of @ex:frob-legendre-zero. This is $-Q_1$. It tends to $-\infty$ at both ends, while $P_1 = t$ is bounded.
:::

::: solution exr:frob-analytic-direct
1. For constant $A$, $A_0 = A$ and $A_m = 0$ for $m \ge 1$, so @eq:frob-system-recurrence is $(k + 1) \mathbf{x}_{k+1} = A \mathbf{x}_k$. By induction $\mathbf{x}_k = A^k \mathbf{x}_0 / k!$, and the series is $e^{tA} \mathbf{x}_0$.
2. The condition $\lVert A_m \rVert \le M r^{-m}$ holds with $M = \lVert A \rVert$ for $m = 0$, and for $m \ge 1$ since $A_m = 0$, for every $r$. The proof gives $\lVert e^{tA} \mathbf{x}_0 \rVert \le \lVert \mathbf{x}_0 \rVert (1 - |t|/r)^{-\lVert A \rVert r}$ for $|t| < r$. As $r \to \infty$, $-r \ln(1 - |t|/r) \to |t|$, so the bound tends to $\lVert \mathbf{x}_0 \rVert e^{\lVert A \rVert |t|}$.
:::

::: solution exr:frob-j0-compute
1. To $16$ digits, $J_0(1) = 0.7651976865579666$, $J_0(5) = -0.1775967713143383$, $J_0(10) = -0.2459357644513483$ and $J_0(20) = 0.1670246643405832$. `BesselJ` agrees with these to $10^{-16}$ at all four points. The series in floating point agrees to $2 \cdot 10^{-16}$ at $x = 1$ and $x = 5$, but its error is $2.6 \cdot 10^{-14}$ at $x = 10$ and $2.6 \cdot 10^{-10}$ at $x = 20$, a loss of about seven digits. The largest term at $x = 20$ is $7.6 \cdot 10^6$, and its rounding error is about $10^{-9}$.
2. Bisection on $[2, 3]$, $[5, 6]$ and $[8, 9]$ gives $j_{0,1} = 2.404825558$, $j_{0,2} = 5.520078110$ and $j_{0,3} = 8.653727913$, which agree with the table. The approximation $(k - \frac14)\pi$ gives $2.356$, $5.498$ and $8.639$, with the errors $0.049$, $0.022$ and $0.014$.
:::

::: solution exr:frob-lean
The lemma `hasDerivAt_pow` with `HasDerivAt.const_mul`, `HasDerivAt.sub_const` and `HasDerivAt.div_const` gives the first derivative $3s$ at every point, and `HasDerivAt.deriv` turns it into a statement about `deriv`. The second derivative $3$ follows by `simp`, and `ring` checks the identity $(1 - t^2) \cdot 3 - 2t \cdot 3t + 3(3t^2 - 1) = 0$. The file was checked against Mathlib.

```lean
open Real

theorem frob_legendre_p2 (t : ℝ) :
    (1 - t ^ 2) * deriv (deriv fun s : ℝ => (3 * s ^ 2 - 1) / 2) t
      - 2 * t * deriv (fun s : ℝ => (3 * s ^ 2 - 1) / 2) t
      + 6 * ((3 * t ^ 2 - 1) / 2) = 0 := by
  have h1 : deriv (fun s : ℝ => (3 * s ^ 2 - 1) / 2) = fun s => 3 * s := by
    funext s
    have h : HasDerivAt (fun s : ℝ => (3 * s ^ 2 - 1) / 2) (3 * s) s := by
      have h0 := (((hasDerivAt_pow 2 s).const_mul 3).sub_const 1).div_const 2
      convert h0 using 1
      ring
    exact h.deriv
  have h2 : deriv (fun s : ℝ => 3 * s) t = 3 := by
    simp
  rw [h1, h2]
  ring
```
:::

::: solution exr:frob-legendre-norm
1. $u = (t - 1)^n (t + 1)^n$ has a zero of order $n$ at $1$ and at $-1$. By Leibniz's rule each term of $u^{(k)}$ with $k < n$ contains a factor $(t - 1)^{n - i}$ with $i \le k < n$, so $u^{(k)}(1) = 0$, and in the same way $u^{(k)}(-1) = 0$.
2. Integrate by parts, moving one derivative from the first factor to the second:
$$ \int_{-1}^1 u^{(n)} u^{(n)} \, dt = \Big[ u^{(n-1)} u^{(n)} \Big]_{-1}^1 - \int_{-1}^1 u^{(n-1)} u^{(n+1)} \, dt . $$
The boundary term is $0$ by part 1. After $n$ steps the integral is $(-1)^n \int_{-1}^1 u \, u^{(2n)} \, dt$. The polynomial $u$ has degree $2n$ and the leading coefficient $1$, so $u^{(2n)} = (2n)!$. Since $(-1)^n u = (1 - t^2)^n$, the result is $(2n)! \, I_n$.
3. $I_n = \int (1 - t^2)(1 - t^2)^{n-1} \, dt = I_{n-1} - \int t \cdot t (1 - t^2)^{n-1} \, dt$. In the last integral, $t (1 - t^2)^{n-1}$ is the derivative of $-\frac{(1 - t^2)^n}{2n}$, and integration by parts gives $\frac{1}{2n} I_n$. So $I_n (1 + \frac{1}{2n}) = I_{n-1}$, that is $I_n = \frac{2n}{2n + 1} I_{n-1}$. From $I_0 = 2$,
$$ I_n = 2 \cdot \frac{2n \cdot (2n - 2) \cdots 2}{(2n + 1)(2n - 1) \cdots 3} = \frac{2 \, (2^n n!)^2}{(2n + 1)!} . $$
By Rodrigues' formula $P_n = u^{(n)} / (2^n n!)$, so $\int_{-1}^1 P_n^2 \, dt = \frac{(2n)! \, I_n}{(2^n n!)^2} = \frac{2 \, (2n)!}{(2n + 1)!} = \frac{2}{2n + 1}$. For $n = 0$ the formula holds directly.
:::

::: solution exr:frob-generating
1. Let $G = \exp\big( \frac{x}{2} (z - \frac1z) \big)$. Then $\partial G / \partial z = \frac{x}{2} (1 + z^{-2}) G$. A Laurent series that converges for all $z \ne 0$ may be differentiated term by term, so
$$ \sum_n n J_n z^{n-1} = \frac{x}{2} \sum_n J_n (z^n + z^{n-2}) . $$
The coefficients of $z^{n-1}$ give $n J_n = \frac{x}{2} (J_{n-1} + J_{n+1})$.
2. With $z = e^{i\theta}$, $z - 1/z = 2i \sin\theta$, so $e^{ix \sin\theta} = \sum_n J_n(x) e^{in\theta}$. Each term of @eq:frob-bessel-series is at most $\frac{(x/2)^n}{n!} \frac{(x/2)^{2m}}{m!}$ in absolute value, which gives the bound. So $\sum_n |J_n(x)|$ converges, and the series converges uniformly in $\theta$. Multiply by $e^{-in\theta}$ and integrate term by term over $[-\pi, \pi]$. Only the term $n$ survives:
$$ J_n(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i(x \sin\theta - n\theta)} \, d\theta = \frac{1}{\pi} \int_0^{\pi} \cos(n\theta - x \sin\theta) \, d\theta , $$
since the imaginary part is odd in $\theta$ and the real part is even.
3. The integrand has absolute value at most $1$, so $|J_n(x)| \le 1$ for $n \ge 0$, and $J_{-n} = \pm J_n$ covers the negative $n$.
:::

::: solution exr:frob-bessel-y0
1. Let $L y = x^2 y'' + x y' + x^2 y$. With $(J_0 \ln x)'' = J_0'' \ln x + \frac{2}{x} J_0' - \frac{1}{x^2} J_0$ we get $L(J_0 \ln x) = \ln x \, L J_0 + 2x J_0' = 2x J_0'$. Also $L x^k = k^2 x^k + x^{k+2}$. So $L y_2 = 0$ means
$$ \sum_{k \ge 1} (k^2 b_k + b_{k-2}) x^k = -2x J_0'(x) = \sum_{m \ge 1} \frac{(-1)^{m+1} \, 4m}{4^m (m!)^2} x^{2m} , $$
with $b_0 = b_{-1} = 0$. The right side has only even powers. For $k = 1$ we get $b_1 = 0$, and then all odd $b_k$ vanish. For $k = 2$, $4 b_2 = 1$; for $k = 4$, $16 b_4 + \frac14 = -\frac18$, so $b_4 = -\frac{3}{128}$. For the general formula, induction on $m$: with $b_{2m-2}$ as claimed,
$$ (2m)^2 b_{2m} = \frac{(-1)^{m+1} 4m}{4^m (m!)^2} - b_{2m-2} = \frac{(-1)^{m+1}}{4^m (m!)^2} \big( 4m + 4m^2 H_{m-1} \big) = \frac{(-1)^{m+1} \, 4m^2 H_m}{4^m (m!)^2} , $$
since $4m + 4m^2 H_{m-1} = 4m^2 (H_{m-1} + \frac1m)$.
2. By part 1, $\sum_{m \ge 1} \frac{(-1)^{m+1} H_m}{(m!)^2} (\frac{x}{2})^{2m} = y_2 - J_0 \ln x$. So the bracket of @eq:frob-y0 is $(\ln x - \ln 2 + \gamma) J_0 + y_2 - J_0 \ln x = y_2 + (\gamma - \ln 2) J_0$.
:::

::: solution exr:frob-hermite-orthogonal
1. $(e^{-t^2} y')' = e^{-t^2} (y'' - 2t y')$, so the equation is $(e^{-t^2} H_n')' + 2n e^{-t^2} H_n = 0$. As in the proof of @thm:frob-legendre-orthogonal,
$$ \big( e^{-t^2} (H_n' H_m - H_m' H_n) \big)' = 2(m - n) e^{-t^2} H_m H_n . $$
Integrate over $[-T, T]$ and let $T \to \infty$. The left side gives $e^{-T^2}$ times a polynomial in $T$, which tends to $0$. So $\int H_m H_n e^{-t^2} \, dt = 0$ for $m \ne n$.
2. $\int H_n^2 e^{-t^2} \, dt = (-1)^n \int H_n \, \frac{d^n}{dt^n} e^{-t^2} \, dt$. Integrate by parts $n$ times. The boundary terms are polynomials times $e^{-t^2}$ and vanish at $\pm\infty$, and each step changes the sign. The result is $\int H_n^{(n)} e^{-t^2} \, dt = 2^n n! \int e^{-t^2} \, dt = 2^n n! \sqrt{\pi}$, since $H_n^{(n)} = 2^n n!$ by the leading coefficient.
:::

::: solution exr:frob-frobenius-paper
1. For Bessel's equation of order $0$, $F(r) = r^2$, and the recurrence is $(r + k)^2 a_k = -a_{k-2}$ with $a_{-1} = 0$. So $a_k = 0$ for odd $k$ and $a_{2m}(r) = (-1)^m \prod_{j=1}^m (r + 2j)^{-2}$. Its logarithmic derivative is $-\sum_{j=1}^m \frac{2}{r + 2j}$, which is $-H_m$ at $r = 0$. With $a_{2m}(0) = \frac{(-1)^m}{4^m (m!)^2}$,
$$ a_{2m}'(0) = \frac{(-1)^{m+1} H_m}{4^m (m!)^2} = b_{2m} . $$
So $\partial Y / \partial r$ at $r = 0$ is the solution $y_2$ of @exr:frob-bessel-y0.
2. Here $F(r) = r(r - 1)$ and $F(r + k) a_k = a_{k-1}$, so $a_k(r) = \prod_{j=1}^k \frac{1}{(r + j)(r + j - 1)}$. As in @sec:frob-method, $t^2 Y_{tt} - t Y = F(r) t^r$, and multiplication by $r$ gives $t^2 Z_{tt} - t Z = r^2 (r - 1) t^r$. The factor $r$ cancels the pole of $a_k$ at $r = 0$:
$$ Z(t, r) = r t^r + \sum_{k \ge 1} c_k(r) t^{r+k} , \qquad c_k(r) = \frac{1}{(r + 1)} \prod_{j=2}^k \frac{1}{(r + j)(r + j - 1)} . $$
At $r = 0$, $c_k(0) = \frac{1}{k! \, (k - 1)!}$, and $Z(t, 0) = \sum_{k \ge 1} \frac{t^k}{k! (k - 1)!} = y_1(t)$. The derivative of $r^2 (r - 1) t^r$ with respect to $r$ vanishes at $r = 0$, so $\partial Z / \partial r$ at $r = 0$ is a solution:
$$ \frac{\partial Z}{\partial r}(t, 0) = 1 + y_1(t) \ln t + \sum_{k \ge 1} c_k'(0) t^k . $$
From $c_1 = \frac{1}{r + 1}$ and $c_2 = \frac{1}{(r + 1)^2 (r + 2)}$ we get $c_1'(0) = -1$ and $c_2'(0) = \frac12 \big( -2 - \frac12 \big) = -\frac54$. The solution has the form of @prop:frob-log-case with $b_0 = 1$ and $c = 1$, as in @ex:frob-log-needed.
:::

::: solution exr:frob-watson-paper
1. $\frac{dM}{dE} = 1 - e \cos E \ge 1 - e > 0$, so $M$ is an increasing function of $E$ that maps $\mathbb{R}$ onto $\mathbb{R}$, and it has an increasing inverse $E(M)$. The identities hold for $M(E)$: $M(E + 2\pi) = M(E) + 2\pi$, $M(-E) = -M(E)$, $M(0) = 0$ and $M(\pi) = \pi$. So they hold for the inverse.
2. The coefficients are $A_n = \frac{2}{\pi} \int_0^{\pi} (E - M) \sin(nM) \, dM$. Integrate by parts with $-\frac{\cos(nM)}{n}$ as the antiderivative of $\sin(nM)$. The boundary term vanishes, since $E - M = 0$ at $M = 0$ and at $M = \pi$. So
$$ A_n = \frac{2}{n\pi} \int_0^{\pi} \cos(nM) \, \frac{d(E - M)}{dM} \, dM = \frac{2}{n\pi} \int_0^{\pi} \cos(nM) \, dE - \frac{2}{n\pi} \int_0^{\pi} \cos(nM) \, dM . $$
The last integral is $0$. In the first one, take $E$ as the variable: $nM = nE - ne \sin E$, so by Bessel's integral it is $\pi J_n(ne)$. Hence $A_n = \frac{2}{n} J_n(ne)$. The function $E - M$ is continuous and piecewise smooth, so its Fourier series converges to it.
3. Iteration of $E = M + e \sin E$ from $E = M$ gives $E = 1.498701$. The sum of the first $60$ terms of the series with `BesselJ` agrees with it to $10^{-14}$.
:::
