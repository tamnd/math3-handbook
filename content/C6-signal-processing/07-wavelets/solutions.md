---
title: Solutions
---

## Check yourself

::: answer chk:wvlt-opening
1. $8 \cdot 7 = 56$.
2. $J$, at most one at each step.
3. Those with $j < 0$ and $k = 0$. Then $\mathbf{1}_{[0, 1)}$ lies in the left half of the interval of $\psi_{j, 0}$, and the coefficient is $2^{j/2}$. The sum of the squares is $\frac12 + \frac14 + \dots = 1 = \lVert f \rVert^2$.
:::

::: answer chk:wvlt-mra
1. For $j \ge 2$.
2. $m_0(\omega) = 1$ for $|\omega| < \frac\pi2$ and $0$ for $\frac\pi2 < |\omega| \le \pi$. So $h[n] = \sqrt2 \cdot \frac{1}{2\pi} \int_{-\pi/2}^{\pi/2} e^{in\omega} \, d\omega = \frac{1}{\sqrt2} \operatorname{sinc} \frac n2$.
3. Yes: the sum of the squares is $1$, and $h[0] h[2] + h[1] h[3] = \frac14 - \frac14 = 0$. But the sum of the taps is $1$, so no scaling function with $\hat\varphi(0) \ne 0$ belongs to it.
:::

::: answer chk:wvlt-basis
1. $g[n]$ for $-2 \le n \le 1$. The functions $\varphi(2x - n)$ live on $[\frac n2, \frac{n + 3}{2}]$, so $\psi$ lives on $[-1, 2]$.
2. $\int \psi = \hat\psi(0) = m_1(0) \, \hat\varphi(0)$, and $m_1(0) = -\overline{m_0(\pi)} = 0$ by @eq:wvlt-sum.
3. $4 < |\xi| \le 8$.
:::

::: answer chk:wvlt-fast
1. Less than $4LN = 4 \cdot 8 \cdot 1024 = 32768$.
2. $a[k] = h[-2k]$, so $a[0] = h[0] = 0.4830$ and $a[-1] = h[2] = 0.2241$. $d[k] = g[-2k]$, so $d[0] = g[0] = 0.8365$ and $d[1] = g[-2] = -0.1294$. All others are $0$.
3. $\tilde h$ has the single tap $\tilde h[0] = 1$ and $\tilde g$ the single tap $\tilde g[1] = 1$. The way back uses the same filters: $h[0] = 1$ and $g[1] = 1$.
:::

::: answer chk:wvlt-cascade
1. The box satisfies the refinement equation, and its transform is continuous with the value $1$ at $0$. So by @eq:wvlt-iterate the product is $\hat{\mathbf{1}}_{[0, 1)}(\xi) = \frac{1 - e^{-2\pi i\xi}}{2\pi i\xi}$.
2. $\varphi$ on $[0, 5]$. The taps $g[n]$ belong to $-4 \le n \le 1$, so $\psi$ lives on $[-2, 3]$.
3. The list $(1, 0, 0, 1)$, that is the value $1$ on $[0, \frac12)$ and on $[\frac32, 2)$.
:::

::: answer chk:wvlt-moments
1. Two. The factor $r$ of $m_0$ in @eq:wvlt-factor is not $0$ at $\pi$, so the order of the zero is exactly $2$.
2. Here $\alpha = 2$, because of the two moments. The factor is $2^{-5/2} = 0.177$.
3. At most $7$, since $\psi$ lives on an interval of length $7$.
:::

::: answer chk:wvlt-daubechies
1. $B_3(y) = 1 + 3y + 6y^2$. At $y = \frac12$ it is $4$, and $\frac18 \cdot 4 + \frac18 \cdot 4 = 1$.
2. $10$ taps, and then $\psi$ lives on an interval of length $9$.
3. Its $m_0$ has a zero of order $1$ at $\pi$. Part 2 says that a good filter with $2p$ taps exists. It does not say that every filter is good.
:::

::: answer chk:wvlt-lifting
1. For $M = 1$. No: the two places have the sum $M$, and by the proof their distance is odd, so $M$ is odd.
2. $d = o - e$ and $s = \frac12 (e + o)$. This is the Haar transform with other factors.
3. The corrections are $\lfloor \frac64 \rfloor = 1$ and $\lfloor \frac44 \rfloor = 1$, so the even samples are $3$ and $4$. The predictions are $\lfloor \frac72 \rfloor = 3$ and $4$, so $x = (3, 5, 4, 4)$.
:::

::: answer chk:wvlt-image
1. The second and the third, since both have the factor $\psi_{j, k}(x)$.
2. $\frac{N}{64}$.
:::

## Solutions

::: solution exr:wvlt-haar-four
The first step gives $a = \frac{1}{\sqrt2} (8, 6)$ and $d = \frac{1}{\sqrt2} (-4, 4) = (-2\sqrt2, 2\sqrt2)$. The second gives the average $\frac{8 + 6}{2} = 7$ and the difference $\frac{8 - 6}{2} = 1$. The energies are $49 + 1 + 8 + 8 = 66 = 4 + 36 + 25 + 1$.
:::

::: solution exr:wvlt-rebuild
The averages of the first step are $\frac{6 - 2}{\sqrt2} = 2\sqrt2$ and $\frac{6 + 2}{\sqrt2} = 4\sqrt2$. With the differences $\sqrt2$ and $0$ the record is $(2 + 1, 2 - 1, 4, 4) = (3, 1, 4, 4)$. Its energy is $42 = 36 + 4 + 2$.
:::

::: solution exr:wvlt-count
Since $\int \psi = 0$, a coefficient is $0$ if the jump $x_0$ is not inside the support of $\psi_{j, k}$. The support of $\psi$ has the length $L - 1$, so $2^j x_0 - k$ must lie in an open interval of length $L - 1$. This holds for at most $L - 1$ integers $k$. So there are at most $10(L - 1)$ coefficients, that is $10$, $30$ and $70$.
:::

::: solution exr:wvlt-haar-step
For one pair, $\frac{(u + v)^2}{2} + \frac{(u - v)^2}{2} = u^2 + v^2$, and with $|\cdot|^2$ the same holds for complex numbers. The sum over all pairs gives the energy. The sum and the difference of the two formulas @eq:wvlt-haar-step give @eq:wvlt-haar-back. So the linear map keeps the norm and is one to one. It is onto: for given $a, d \in \ell^2(\mathbb{Z})$ define $x$ by @eq:wvlt-haar-back. Then $x \in \ell^2(\mathbb{Z})$ by the same identity, and @eq:wvlt-haar-step sends it to $(a, d)$.
:::

::: solution exr:wvlt-haar-error
On an interval $I$ of length $\delta = 2^{-j}$ with the mean value $m$ of $f$,
$$ \int_I |f - m|^2 = \frac{1}{2\delta} \int_I \int_I |f(x) - f(y)|^2 \, dx \, dy \le \frac{K^2}{2\delta} \int_I \int_I |x - y|^2 \, dx \, dy = \frac{K^2}{2\delta} \cdot \frac{\delta^4}{6} = \frac{K^2 \delta^3}{12} . $$
There are $\frac1\delta$ intervals, so the sum is at most $\frac{K^2 \delta^2}{12}$. For $f(x) = Kx$ the inequality is an equality. For the jump at $\frac13$ the square of the error is the sum of the squares at the scales $i \ge j$, which is $\frac19 \cdot 2 \cdot 2^{-j}$. So the error is $\frac{\sqrt2}{3} \, 2^{-j/2}$. One jump makes the error fall like the root of $2^{-j}$ only.
:::

::: solution exr:wvlt-spline
The transform is the third power of that of the box, so $\hat\varphi(\xi) = \big( \frac{1 + e^{-i\pi\xi}}{2} \big)^3 \hat\varphi(\frac\xi2)$ and $m_0(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^3$. The zero at $\pi$ has order $3$. The filter is $h = \frac{\sqrt2}{8} (1, 3, 3, 1)$, and
$$ \varphi(x) = \tfrac14 \big( \varphi(2x) + 3 \varphi(2x - 1) + 3 \varphi(2x - 2) + \varphi(2x - 3) \big) . $$
The translates are not orthonormal, since $\cos^6 \frac\omega2 + \sin^6 \frac\omega2 = 1 - \frac34 \sin^2 \omega$ is not $1$ for all $\omega$.
:::

::: solution exr:wvlt-orthogonal-hat
Here $F(\xi) = \frac13 (2 + \cos 2\pi\xi)$ is positive with the period $1$. So
$$ \hat\varphi_\perp(\xi) = \frac{m_0(\pi\xi) \, \hat\varphi(\xi/2)}{\sqrt{F(\xi)}} = m_0(\pi\xi) \, \sqrt{\frac{F(\xi/2)}{F(\xi)}} \, \hat\varphi_\perp\big( \tfrac\xi2 \big) . $$
With $\omega = \pi\xi$ the new function is $m_\perp(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^2 \sqrt{\frac{2 + \cos \omega}{2 + \cos 2\omega}}$. It is smooth with the period $2\pi$, so its Fourier coefficients give a filter in $\ell^2(\mathbb{Z})$. With $c = \cos \omega$ and $2 + \cos 2\omega = 1 + 2c^2$,
$$ |m_\perp(\omega)|^2 + |m_\perp(\omega + \pi)|^2 = \frac{(1 + c)^2 (2 + c) + (1 - c)^2 (2 - c)}{4 (1 + 2c^2)} = \frac{4 + 8c^2}{4 + 8c^2} = 1 . $$
:::

::: solution exr:wvlt-check-four
The sum of the taps is $\frac{8}{4\sqrt2} = \sqrt2$. The squares of the four brackets are $4 + 2\sqrt3$, $12 + 6\sqrt3$, $12 - 6\sqrt3$ and $4 - 2\sqrt3$, with the sum $32$, and $(4\sqrt2)^2 = 32$. For $k = 1$ the brackets give $(1 + \sqrt3)(3 - \sqrt3) + (3 + \sqrt3)(1 - \sqrt3) = 2\sqrt3 - 2\sqrt3 = 0$. For larger $k$ the filter and its copy do not meet. Further, $4\sqrt2 \, g$ has at $n = -2, -1, 0, 1$ the values $1 - \sqrt3$, $-3 + \sqrt3$, $3 + \sqrt3$, $-1 - \sqrt3$. Their sum is $0$, and
$$ -2 (1 - \sqrt3) - (-3 + \sqrt3) + (-1 - \sqrt3) = 0 . $$
On a ramp $x[n] = \alpha n + \beta$ we get $d[k] = \sum_n g[n] \, (\alpha n + 2\alpha k + \beta) = 0$.
:::

::: solution exr:wvlt-lifting
Let $x$ be given, with the halves $e$ and $o$, and let $d = o - P(e)$ and $s = e + U(d)$. Then $s - U(d) = e$ and $d + P(e) = o$. So @eq:wvlt-lifting-back returns $x$, and the map is one to one. For any pair $(s, d)$ define $e = s - U(d)$, then $o = d + P(e)$, and let $x$ be the sequence with these halves. Then $o - P(e) = d$ and $e + U(d) = s$, so the map is onto. Nothing in this uses more of $P$ and $U$ than that they are maps. If they send integers to integers, all sequences in both directions stay integers.
:::

::: solution exr:wvlt-lifting-filters
The taps of the details are $v[0] = -\frac12$, $v[1] = 1$, $v[2] = -\frac12$. In $s[k]$ the sample $x[2k]$ has the factor $1 - \frac18 - \frac18 = \frac34$, the samples $x[2k \pm 1]$ have $\frac14$, and $x[2k \pm 2]$ have $-\frac18$. So $u = (-\frac18, \frac14, \frac34, \frac14, -\frac18)$ for $-2 \le n \le 2$. For $x[n] = \alpha n + \beta$ the mean of the two neighbors of $x[2k + 1]$ is $x[2k + 1]$, so $d = 0$. Then @eq:wvlt-lifting-five-three gives $s[k] = x[2k]$.
:::

::: solution exr:wvlt-symmetric
1. Let $h[N_1]$ and $h[N_2]$ be the first and the last nonzero tap. By symmetry $N_1 + N_2 = M$ and $h[N_1] = h[N_2]$. If $N_1 = N_2$, the only tap is $\sqrt2$, which contradicts $\sum_n h[n]^2 = 1$. If $N_2 - N_1 = 2k > 0$, the sum @eq:wvlt-cmf-taps for this $k$ has the single term $h[N_1] h[N_2] = h[N_1]^2 \ne 0$, a contradiction. So $N_2 - N_1$ is odd, and so is $M$.
2. Let $M = 2K + 1$. Then $o[k] = h[2k + 1] = h[2(K - k)] = e[K - k]$. Since $e$ is real, $\hat o(\omega) = e^{-iK\omega} \, \overline{\hat e(\omega)}$, so $|\hat o| = |\hat e|$. Now $\hat h(\omega) = \hat e(2\omega) + e^{-i\omega} \hat o(2\omega)$, and at $\omega + \pi$ the second term changes its sign. So
$$ 2 = |\hat h(\omega)|^2 + |\hat h(\omega + \pi)|^2 = 2 |\hat e(2\omega)|^2 + 2 |\hat o(2\omega)|^2 = 4 |\hat e(2\omega)|^2 . $$
3. If $e$ had a first and a last nonzero tap at different places, their product would be a nonzero Fourier coefficient of the constant function $|\hat e|^2$. So $e$ has one nonzero tap, and it is $\pm\frac{1}{\sqrt2}$. By part 2 $o$ has one nonzero tap with the same value. Since the sum of $h$ is $\sqrt2$, both are $\frac{1}{\sqrt2}$.
:::

::: solution exr:wvlt-six-taps
With $y = \frac12 (1 - \cos \omega)$ we get $B_3(y) = 1 + 3y + 6y^2 = \frac{19}{4} - \frac92 \cos \omega + \frac34 \cos 2\omega$. Compare with $|r(\omega)|^2$ and use $r(0) = 1$:
$$ \alpha^2 + \beta^2 + \gamma^2 = \tfrac{19}{4} , \quad \beta (\alpha + \gamma) = -\tfrac94 , \quad \alpha\gamma = \tfrac38 , \quad \alpha + \beta + \gamma = 1 . $$
For $\sigma = \alpha + \gamma$ the second and the last equation give $\sigma (1 - \sigma) = -\frac94$, so $\sigma = \frac{1 + \sqrt{10}}{2}$ or $\frac{1 - \sqrt{10}}{2}$. Only the first has real $\alpha$, $\gamma$ with the product $\frac38$. Since $\sigma^2 = \sigma + \frac94$,
$$ \alpha, \gamma = \frac{\sigma \pm \sqrt{\sigma^2 - 3/2}}{2} = \frac{1 + \sqrt{10} \pm \sqrt{5 + 2\sqrt{10}}}{4} , \qquad \beta = \frac{1 - \sqrt{10}}{2} . $$
The first equation follows, since $\sigma^2 - \frac34 + (1 - \sigma)^2 = 2\sigma^2 - 2\sigma + \frac14 = \frac{19}{4}$. The filter is $h = \frac{\sqrt2}{8} \, (1, 3, 3, 1) * (\alpha, \beta, \gamma)$, for example $h[0] = \frac{\sqrt2}{8} \alpha = 0.332671$. The other taps are those in @eq:wvlt-longer.
:::

::: solution exr:wvlt-partition
The equations $m_0(0) = 1$ and $m_0(\pi) = 0$ say that $\sqrt2 \sum_k h[2k] = \sqrt2 \sum_k h[2k + 1] = 1$. So
$$ S(x) = \sqrt2 \sum_k \sum_n h[n] \, \varphi(2x - 2k - n) = \sum_m \Big( \sqrt2 \sum_k h[m - 2k] \Big) \varphi(2x - m) = \sum_m \varphi(2x - m) = S(2x) . $$
All sums are finite at each $x$. The function $S$ has the period $1$ and is integrable on $[0, 1]$. Let $c_l$ be its Fourier coefficients. The function $S(2x)$ has the coefficient $c_{l/2}$ at even $l$ and $0$ at odd $l$. So $c_l = 0$ for odd $l$, and $c_{2l} = c_l$ for all $l$. Every $l \ne 0$ is a power of $2$ times an odd number, so $c_l = 0$. Hence $S$ is the constant $c_0 = \int_0^1 S = \int_{\mathbb{R}} \varphi = 1$.
:::

::: solution exr:wvlt-two-dimensions
For $u, v \in L^2(\mathbb{R})$ let $(u \otimes v)(x, y) = u(x) v(y)$. By Fubini's theorem $\langle u \otimes v, u' \otimes v' \rangle = \langle u, u' \rangle \langle v, v' \rangle$. So products of orthonormal systems are orthonormal. Let $U_j$ be the closed span of all $u \otimes v$ with $u, v \in V_j$. If $B$ is an orthonormal basis of $V_j$, the products of its elements are an orthonormal basis of $U_j$, because $u \otimes v$ is a limit of finite sums of them.

For $U_{j + 1}$ we take $B = \{\varphi_{j, k}\} \cup \{\psi_{j, k}\}$. The products $\varphi_{j, k} \otimes \varphi_{j, l}$ are a basis of $U_j$, and the three other kinds are the functions @eq:wvlt-plane at the scale $j$. So these are an orthonormal basis of the part of $U_{j + 1}$ orthogonal to $U_j$. In particular all functions @eq:wvlt-plane are orthonormal.

Let $Q_j$ be the orthogonal projection on $U_j$. Then $Q_j (u \otimes v) = P_j u \otimes P_j v$. This tends to $u \otimes v$ as $j \to \infty$ and to $0$ as $j \to -\infty$, since $P_j u \to u$ and $P_j u \to 0$. The finite sums of products are dense in $L^2(\mathbb{R}^2)$ and $\lVert Q_j \rVert \le 1$, so the same limits hold for every $f \in L^2(\mathbb{R}^2)$. So $f = \lim_J (Q_J f - Q_{-J} f)$, and each difference is a sum over the functions @eq:wvlt-plane with $-J \le j < J$.
:::

::: hint exr:wvlt-cohen
1. Put $K' = \frac{1}{2\pi} K$ and $\Phi_n(\xi) = \prod_{j=1}^n m_0(2\pi\xi/2^j)$ on $2^n K'$, and $0$ elsewhere. The product and $e^{-2\pi i k\xi}$ have the period $2^n$, and $2^n K'$ is made of pieces of $[-2^{n - 1}, 2^{n - 1}]$, moved by multiples of $2^n$. So the integrals are those of @eq:wvlt-finite-products. On the compact set $K'$ the continuous function $\Phi$ has no zero, so $|\Phi| \ge c > 0$ there, and @eq:wvlt-domination follows. For the limit $\Phi_n \to \Phi$ use that $K$ contains a neighborhood of $0$.
2. The numbers $\hat\varphi(\xi + k)$ are the Fourier coefficients of $\sum_l \varphi(x + l) \, e^{-2\pi i(x + l)\xi}$ on $[0, 1]$. By Parseval's identity the sum of their squares is continuous in $\xi$, so it is $1$ for every $\xi$. So for each $\xi \in [-\frac12, \frac12]$ there is a $k$ with $\hat\varphi(\xi + k) \ne 0$, and this $k$ serves a closed interval around $\xi$ as well. At $\xi = 0$ take $k = 0$. Finitely many of these intervals cover $[-\frac12, \frac12]$. Cut them so that they overlap only at end points and $0$ stays inside the piece with $k = 0$, and move each by its $k$. If $\hat\varphi(\xi) \ne 0$, then no factor of the product is $0$.
3. Let $\omega = \frac{2\pi}{3} (1 + 3k)$ be any point congruent to $\frac{2\pi}{3}$. Write $1 + 3k = 2^a l$ with $l$ odd. Then $2^{-(a + 1)} \omega = \frac{\pi l}{3}$ is a zero of $m_0$. So $K$ contains no point congruent to $\frac{2\pi}{3}$.
:::

::: hint exr:wvlt-symmetric-pairs
1. The left side of @eq:wvlt-two-filters is $(1 - y)^p B_p(y) + y^p B_p(1 - y)$. A polynomial of degree $D$ in $y$ gives $2D + 1$ taps, so there are $2q + 1$ and $4p - 2q - 1$ taps. Since $1 - y = \cos^2 \frac\omega2$ has a zero of order $2$ at $\pi$, $\psi$ has $2(p - q)$ vanishing moments, by its filter $g$ from $\tilde h$, and $\tilde\psi$ has $2q$.
2. Use $\sin x = 2^n \sin \frac{x}{2^n} \prod_{j=1}^n \cos \frac{x}{2^j}$ with $x = \pi\xi$.
3. The largest value of $(1 + 2y)(1 + 8y - 8y^2)$ on $[0, 1]$ is $6.4862$, at $y = 0.6526$. If $y$ belongs to the angle $\omega$, then $4y(1 - y)$ belongs to $2\omega$. So for $2^{n - 1} \le |\xi| < 2^n$ we take the first $n$ factors $B_2$ in pairs. Their product is at most $C \cdot 6.5^{n/2} \le C' |\xi|^{1.351}$, and the other factors have a bounded product. The factors $1 - y$ give $(\operatorname{sinc} \xi)^2 \le |\xi|^{-2}$.
4. Cut both products at $|\xi| \le 2^{n - 1}$. The induction of @eq:wvlt-finite-products works for $\Phi_n \overline{\tilde\Phi_n}$ with @eq:wvlt-two-filters. For $|\eta| \le \frac12$ both limits are at least $(\operatorname{sinc} \eta)^2 \ge \frac{4}{\pi^2}$, so $|\Phi_n \tilde\Phi_n| \le \frac{\pi^4}{16} |\Phi \tilde\Phi|$, which is integrable.
:::

::: solution exr:wvlt-compute
The package `wavelet` finds the zeros of $B_p$ by an iteration. From each zero $y$ it takes the solution of $z + \frac1z = 2 - 4y$ with $|z| \le 1$. The errors in double precision are

| $p$ | $2$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- | --- |
| @eq:wvlt-cmf-taps | $2 \cdot 10^{-16}$ | $4 \cdot 10^{-16}$ | $1 \cdot 10^{-15}$ | $4 \cdot 10^{-15}$ | $9 \cdot 10^{-15}$ |
| moments | $6 \cdot 10^{-17}$ | $9 \cdot 10^{-16}$ | $7 \cdot 10^{-14}$ | $1 \cdot 10^{-11}$ | $3 \cdot 10^{-9}$ |

In the last row the numbers $n^m$ grow fast with $p$. For $p = 10$ the largest term $|n^9 g[n]|$ is about $6 \cdot 10^7$, although the sum is $0$. Each term has a relative rounding error near $10^{-16}$, so an error of some $10^{-9}$ remains.
:::

::: solution exr:wvlt-lean
The square of $\sqrt2$ is $2$, and the rest is a polynomial identity.

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Ring

example (a b : ℝ) :
    ((a + b) / √2) ^ 2 + ((a - b) / √2) ^ 2 = a ^ 2 + b ^ 2 := by
  have h : √2 ^ 2 = (2 : ℝ) := Real.sq_sqrt (by norm_num)
  rw [div_pow, div_pow, h]
  ring
```
:::
