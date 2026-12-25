---
title: Solutions
---

## Check yourself

::: answer chk:uncp-examples
1. Finitely many. The extension $F$ is entire and not $0$, so its zeros have no limit point. Here they are the nonzero integers.
2. $\frac2T = 2 \cdot 10^6$ Hz, that is $2$ MHz.
3. No. The zeros of $\hat f$ would have limit points, so part 2 of @prop:uncp-compact-support gives $f = 0$.
:::

::: answer chk:uncp-heisenberg
1. $\Delta(f)$ is halved and $\Delta(\hat f)$ is doubled. The product stays the same.
2. Both are $\frac{1}{2\sqrt\pi} = 0.2821$, by @prop:uncp-equality with $a = 1$.
3. The product of the two norms would be at most $\frac{1}{20} \lVert f \rVert^2$, and $\frac{1}{20} < \frac{1}{4\pi}$.
:::

::: answer chk:uncp-oscillator
1. $2\pi(2 \cdot 3 + 1) = 14\pi$.
2. $D C h_0 = C D h_0 + \frac1\pi h_0 = \frac1\pi h_0$, since $D h_0 = 0$.
3. For the multiples of $e^{-\pi x^2}$, by part 3 of @prop:uncp-oscillator.
:::

::: answer chk:uncp-hardy
1. No. Here $a = b = \frac4\pi$, so $ab = \frac{16}{\pi^2} > 1$.
2. There $\theta = \pi$, so it applies for $\rho < 1$.
3. We lose $|G| \le K$ on the negative real axis. The proof then fails in the second and the third quadrant.
:::

::: answer chk:uncp-paley-wiener
1. $\cos^2 \pi z = \frac12(1 + \cos 2\pi z)$ has type $2\pi$, and no smaller type because of its growth on the imaginary axis.
2. Its extension $e^{-\pi z^2}$ has the size $e^{\pi y^2}$ at $z = iy$. This grows faster than $e^{\alpha y}$ for every $\alpha$.
3. It is not in $L^2(\mathbb{R})$. Its transform is a sum of two deltas (@prop:tdis-delta-transform), and the version for distributions applies.
:::

::: answer chk:uncp-finite
1. The functions that are nonzero at one point $j_0$ only. Then $\hat f(k) = \frac1N f(j_0) e^{-2\pi i j_0 k/N}$ is never $0$, so the support of $\hat f$ is the whole group.
2. No, since $3 \cdot 3 = 9 < 12$.
3. The condition $2 \cdot 10 \cdot m < 1000$ allows $m \le 49$.
:::

::: answer chk:uncp-gabor
1. $V_g f(x, \xi)$ is the transform of $g(t - x)$ at $\xi - \nu$, so $|V_g f(x, \xi)|^2 = \sqrt2 \, e^{-2\pi (\xi - \nu)^2}$ for every $x$.
2. $|V_g u(x, \xi)| = |V_g f(x - 5, \xi)|$, by the change of variable $t \to t + 5$.
3. They are not an orthonormal basis. For $m = 0$, $\int_0^1 e^{\pi i t} \, dt = \frac{2i}{\pi} \ne 0$, so the functions for $n = 0$ and $n = 1$ are not orthogonal. Also, the frequencies are $\frac n2$, not $n$, so the lattice is not the one of the theorem.
:::

## Solutions

::: solution exr:uncp-moved
The means are $\mu(f) = 3$ and $\mu(\hat f) = 5$, and both spreads are $\frac{1}{2\sqrt\pi}$. So @eq:uncp-heisenberg-spread is an equality. For the other form, $\lVert xf \rVert^2 = (9 + \frac{1}{4\pi}) \lVert f \rVert^2$ and $\lVert \xi \hat f \rVert^2 = (25 + \frac{1}{4\pi}) \lVert f \rVert^2$, because the second moment is the variance plus the square of the mean. The right side of @eq:uncp-heisenberg is $189.6 \, \lVert f \rVert^2$.
:::

::: solution exr:uncp-box
$\hat f(\xi) = \int_{-1}^1 e^{-2\pi i x \xi} \, dx = \frac{\sin 2\pi \xi}{\pi \xi}$, with the value $2$ at $0$. The power series of $\sin$ shows that $\frac{\sin 2\pi z}{\pi z}$ is entire. By @prop:uncp-compact-support with $R = 1$ it has type $2\pi$. No smaller type works, since its value at $iy$ is $\frac{\sinh 2\pi y}{\pi y}$. The zeros are $\frac k2$ with $k \in \mathbb{Z}$, $k \ne 0$.
:::

::: solution exr:uncp-evens
The even numbers are the subgroup with $d = 2$, so by @prop:uncp-subgroups $\hat f \ne 0$ exactly on the multiples of $4$, that is on $\{0, 4\}$. The product is $4 \cdot 2 = 8$. For $\{0, 1\}$, $\hat f(k) = \frac18 (1 + e^{-2\pi i k/8})$ is $0$ only for $k = 4$. The product is $2 \cdot 7 = 14$.
:::

::: solution exr:uncp-triangle
$\lVert f \rVert^2 = 2 \int_0^1 (1 - x)^2 \, dx = \frac23$ and $\lVert xf \rVert^2 = 2 \int_0^1 x^2 (1 - x)^2 \, dx = \frac{1}{15}$. Here $\hat f(\xi) = \big(\frac{\sin \pi\xi}{\pi\xi}\big)^2$, so $\xi\hat f \in L^2(\mathbb{R})$ and @lem:uncp-derivative applies. The derivative is $\pm 1$ on $(-1, 1)$, so $\lVert f' \rVert^2 = 2$. Both means are $0$, since $f$ is even. So
$$ \Delta(f) \Delta(\hat f) = \frac32 \cdot \frac{1}{\sqrt{15}} \cdot \frac{\sqrt2}{2\pi} = \frac{1}{4\pi} \cdot 3 \sqrt{\frac{2}{15}} = \frac{1}{4\pi} \sqrt{\frac65} . $$
:::

::: solution exr:uncp-hermite-spread
From @eq:uncp-ladder, $x h_n = \frac12 (C + D) h_n$ and $h_n' = \pi (D - C) h_n$. By $\lVert h_n \rVert^2 = 2^{n - 1/2} n!$ we have $\lVert h_{n+1} \rVert^2 = 2(n + 1) \lVert h_n \rVert^2$. So
$$ \lVert C h_n \rVert^2 = \frac{1}{2\pi} \lVert h_{n+1} \rVert^2 = \frac{n + 1}{\pi} \lVert h_n \rVert^2 , \qquad \lVert D h_n \rVert^2 = \frac{4n^2}{2\pi} \lVert h_{n-1} \rVert^2 = \frac n\pi \lVert h_n \rVert^2 . $$
$C h_n$ and $D h_n$ are orthogonal, as multiples of $h_{n+1}$ and $h_{n-1}$. So $\lVert x h_n \rVert^2 = \frac{2n + 1}{4\pi} \lVert h_n \rVert^2$ and $\lVert h_n' \rVert^2 = \pi (2n + 1) \lVert h_n \rVert^2$, which gives $\lVert \xi \hat h_n \rVert^2 = \frac{2n+1}{4\pi} \lVert h_n \rVert^2$. The means are $0$, since $|h_n|$ and $|\hat h_n|$ are even.
:::

::: solution exr:uncp-type
1. Use @eq:uncp-type for $F$ and $G$ with $\frac\varepsilon2$ and multiply. For $F'$, Cauchy's estimate on the circle of radius $1$ around $z$ (@thm:cif-estimates) gives $|F'(z)| \le K_\varepsilon e^{(\sigma + \varepsilon)(|z| + 1)}$.
2. $F(z) = \big( \frac{\sin \pi z}{\pi z} \big)^n$ has type $n\pi$ by part 1, and it is in $L^2(\mathbb{R})$. So $M = \frac n2$ works, by @thm:uncp-paley-wiener. A smaller $M$ would give a type less than $n\pi$. But $F(iy) = \big( \frac{\sinh \pi y}{\pi y} \big)^n$ grows like $e^{n \pi y}$ divided by a power of $y$.
:::

::: solution exr:uncp-dimension
As in @eq:uncp-parts, integration by parts in $x_j$ gives $\lVert f \rVert_2^2 \le 2 \lVert x_j f \rVert_2 \lVert \partial_j f \rVert_2$ for each $j$. Add the $n$ inequalities and use the Cauchy-Schwarz inequality for the sum:
$$ n \lVert f \rVert_2^2 \le 2 \Big( \sum_j \lVert x_j f \rVert_2^2 \Big)^{1/2} \Big( \sum_j \lVert \partial_j f \rVert_2^2 \Big)^{1/2} = 2 \, \lVert |x| f \rVert_2 \cdot 2\pi \, \lVert |\xi| \hat f \rVert_2 . $$
For $f = e^{-\pi |x|^2}$, $\lVert x_j f \rVert_2^2 = \frac{1}{4\pi} \lVert f \rVert_2^2$, so both norms on the right of the claim are $\sqrt{\frac{n}{4\pi}} \, \lVert f \rVert_2$.
:::

::: solution exr:uncp-recovery
1. Here $2nm = 2 \cdot 2 \cdot 2 = 8 < 12$, so the argument of Section 11.6 applies.
2. Take $f_1 = \mathbf{1}_{\{0, 3\}}$ and $f_2 = -\mathbf{1}_{\{6, 9\}}$. The difference is the indicator of the subgroup $\{0, 3, 6, 9\}$, and its transform has the support $\{0, 4, 8\}$. So with $m = 3$ lost values, where $2nm = 12$, the signal is not determined.
:::

::: solution exr:uncp-window
As in @ex:uncp-chirp, now with $z = a - ic$. Here $|z| = \sqrt{a^2 + c^2}$ and $\operatorname{Re} \frac1z = \frac{a}{a^2 + c^2}$, so
$$ |V_g f(x, \xi)|^2 = \sqrt{\frac{2a}{a^2 + c^2}} \; \exp\!\Big( {-\frac{2\pi a (\xi - cx)^2}{a^2 + c^2}} \Big) . $$
The square of the width of the band is proportional to $\frac{a^2 + c^2}{a} = a + \frac{c^2}{a}$. This is least for $a = c$. A fast chirp needs a short window.
:::

::: solution exr:uncp-heisenberg-hermite
Let $\lambda_n = 2\pi(2n + 1)$. Since $\langle e_n, A f \rangle = \langle A e_n, f \rangle = \lambda_n \langle e_n, f \rangle$, Parseval's identity for the basis $(e_n)$ gives
$$ \langle f, A f \rangle = \sum_{n \ge m} \lambda_n |\langle e_n, f \rangle|^2 \ge \lambda_m \sum_{n \ge m} |\langle e_n, f \rangle|^2 = \lambda_m \lVert f \rVert^2 . $$
Divide by $4\pi^2$ and use @eq:uncp-energy. Equality holds exactly when all coefficients with $n > m$ are $0$, that is for the multiples of $h_m$. For $m = 0$ and the scaling of Section 11.3 this is @thm:uncp-heisenberg for Schwartz functions.
:::

::: solution exr:uncp-donoho-equality
Let $S = \operatorname{supp} f$ and $T = \operatorname{supp} \hat f$. Translate and modulate $f$ so that $0 \in S$ and $0 \in T$. Equality in @eq:uncp-donoho-stark forces equality in both bounds of the proof, so
$$ \max |f| = |T| \max |\hat f| , \qquad \max |\hat f| = \tfrac1N |S| \max |f| . $$
The second equality holds at some $k$, so all terms $|f(j)|$, $j \in S$, equal $\max |f|$. For each $j \in S$ we then have $|\sum_{k \in T} \hat f(k) e^{2\pi i jk/N}| = |T| \max |\hat f|$. So all terms of this sum are equal, for each $j \in S$. For $j = 0$ this says that $\hat f$ is a constant $c$ on $T$. For $j \in S$, comparison with $k = 0$ gives $e^{2\pi i jk/N} = 1$ for all $k \in T$. So $f(j) = c|T|$ for $j \in S$, and $f$ is a multiple of $\mathbf{1}_S$.

Let $H = \{0, d, \dots, N - d\}$ be the subgroup generated by $S$. Then $dk$ is divisible by $N$ for each $k \in T$, so $|T| \le d$. With $|S| \le |H| = \frac Nd$ and $|S| |T| = N$ we get $S = H$.
:::

::: solution exr:uncp-benedicks
Let $P = \{f \ne 0\}$ and $Q = \{\hat f \ne 0\}$. For part 1 replace $f(x)$ by $f(sx)$ with a large $s$. The measure of $P$ is divided by $s$, and that of $Q$ stays finite.

For part 2, $\int_0^1 \sum_k \mathbf{1}_Q(\xi + k) \, d\xi = m(Q) < \infty$. So for almost every $\xi$ only finitely many $k$ have $\hat f(\xi + k) \ne 0$. Fix such a $\xi$. The function $f(x) e^{-2\pi i x \xi}$ has the transform $\hat f(\cdot + \xi)$. By @prop:psum-periodization-coefficients its periodization $p$ is integrable on $[0, 1]$ and has the Fourier coefficients $\hat f(\xi + k)$. So $p$ is almost everywhere a trigonometric polynomial, by the uniqueness of Fourier coefficients. The set of the $x \in [0, 1)$ with $x + k \in P$ for some $k$ has a measure of at most $m(P) < 1$, and $p = 0$ outside it. A trigonometric polynomial that is not $0$ has finitely many zeros in $[0, 1)$. So $p = 0$, and $\hat f(\xi + k) = 0$ for all $k$. This holds for almost every $\xi$, so $\hat f = 0$ and $f = 0$ almost everywhere (@cor:ftr-injective).
:::

::: solution exr:uncp-bernstein
If $\hat f = 0$ outside $[-M, M]$, then $|\xi^k \hat f| \le M^k |\hat f|$ almost everywhere, and the bound follows. Conversely, for $\delta > 0$,
$$ \int_{|\xi| \ge M + \delta} |\hat f(\xi)|^2 \, d\xi \le \frac{\lVert \xi^k \hat f \rVert^2}{(M + \delta)^{2k}} \le \Big( \frac{M}{M + \delta} \Big)^{2k} \lVert f \rVert^2 \to 0 \qquad (k \to \infty) . $$
So $\hat f = 0$ almost everywhere for $|\xi| \ge M + \delta$, for every $\delta > 0$. Applying @lem:uncp-derivative again and again, we see that the condition says that $f$ has derivatives of all orders in $L^2(\mathbb{R})$, with $\lVert f^{(k)} \rVert \le (2\pi M)^k \lVert f \rVert$.
:::

::: solution exr:uncp-half-plane
Let $\varepsilon > 0$ and $G(z) = F(z) e^{i(\tau + \varepsilon) z}$ in the upper half plane. On $\mathbb{R}$, $|G| \le 1$. At $iy$, $y \ge 0$, @eq:uncp-type gives $|G(iy)| \le K_\varepsilon e^{(\tau + \varepsilon) y} e^{-(\tau + \varepsilon) y} = K_\varepsilon$. Also $|G(z)| \le K_\varepsilon e^{(\tau + \varepsilon)|z|}$, and $1 < 2$. So @prop:uncp-phragmen-lindelof with $\theta = \frac\pi2$ shows that $G$ is bounded in the first quadrant, and in the same way in the second. Now apply it in the half plane, with $\theta = \pi$ and $\rho = 0$. It gives $|G| \le 1$, so $|F(x + iy)| \le e^{(\tau + \varepsilon) y}$ for $y \ge 0$. Let $\varepsilon \to 0$. For $y < 0$ use $\overline{F(\bar z)}$.
:::

::: hint exr:uncp-hardy-polynomial
As in @eq:uncp-hardy-entire, $|F(\xi + i\eta)| \le K' (1 + |\eta|)^m e^{\pi \eta^2}$. In the first quadrant $|z + i| \ge \frac{1 + |z|}{\sqrt2}$. Apply the argument of @thm:uncp-hardy to $e^{\pi z^2} F(z) (z + i)^{-m}$ there, and to similar quotients in the other quadrants. So $e^{\pi z^2} F(z)$ is an entire function of polynomial growth, that is a polynomial of degree at most $m$ (@prop:cif-polynomial-growth). Then invert the transform.
:::

::: hint exr:uncp-half-line
If $\hat f = 0$ on $(-\infty, 0)$, take $F(z) = \int_0^\infty \hat f(\xi) e^{2\pi i z \xi} \, d\xi$ and use Plancherel's theorem on each line $\operatorname{Im} z = y$. Conversely let $F_y(x) = F(x + iy)$. Integrate $F(z) e^{-2\pi i z \xi}$ around a rectangle with the sides $y$ and $y'$. Since $|F|^2$ is integrable over the strip between them, the vertical sides tend to $0$ along a sequence of rectangles. This gives $\hat F_{y'}(\xi) = e^{-2\pi (y' - y)\xi} \hat F_y(\xi)$ for almost every $\xi$. Let $y \to 0$, and then $y' \to \infty$. What does the bound on $\lVert F_{y'} \rVert$ say about $\hat f$ on $(-\infty, 0)$?
:::

::: solution exr:uncp-compute
With $R = 20$ and $N = 10^5$ the products are $0.0795775$, $0.1125395$, $0.087173$ and $0.238732$. The ratios to the bound are $1$, $\sqrt2$, $\sqrt{6/5} = 1.0954$ and $3$. The last one is the case $n = 1$ of @exr:uncp-hermite-spread.
:::

::: solution exr:uncp-lean
Mathlib has this as `fourier_gaussian_pi`. The condition `0 < b.re` makes the function integrable, and $b^{1/2}$ is the principal root.

```lean
import Mathlib.Analysis.SpecialFunctions.Gaussian.FourierTransform

open Complex Real FourierTransform

example {b : ℂ} (hb : 0 < b.re) :
    (𝓕 fun x : ℝ => cexp (-π * b * x ^ 2)) =
      fun ξ : ℝ => 1 / b ^ (1 / 2 : ℂ) * cexp (-π / b * ξ ^ 2) :=
  fourier_gaussian_pi hb
```
:::
