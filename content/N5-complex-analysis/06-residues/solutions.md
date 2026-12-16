---
title: Solutions
---

## Check yourself

::: answer chk:res-residues
1. Both poles are simple, and @eq:res-simple-pole gives $\frac{z}{2z}$ at $\pm 1$, so both residues are $\frac12$.
2. Here $\frac{e^z}{z^2} = \frac{1}{z^2} + \frac{1}{z} + \frac12 + \dots$, so the residue is $1$.
3. The term $z^3 \cdot \frac{1}{4!} z^{-4}$ gives the residue $\frac{1}{24}$. At $\infty$, $\frac{z^2 + 1}{z^3} = \frac1z + \frac{1}{z^3}$, so the residue is $-1$.
:::

::: answer chk:res-theorem
1. The residues at $\pm i$ are $\frac{1}{2i}$ and $-\frac{1}{2i}$, so the integral is $0$.
2. The zeros of $\sin z$ are the numbers $k\pi$, and only $0$ lies in the disc. The residue is $\frac{1}{\cos 0} = 1$, and the integral is $2\pi i$.
3. For large $|z|$, $\frac{z^2}{z^3 + 1} = \frac1z - \frac{1}{z^4} + \dots$, so the residue at $\infty$ is $-1$. The three finite residues add up to $1$, each being $\frac{a^2}{3a^2} = \frac13$.
:::

::: answer chk:res-trigonometric
1. With @eq:res-circle-substitution the integral is $\oint_{C(0, 1)} \frac{2 \, dz}{z^2 + 6iz - 1}$.
2. The poles are $i(-3 \pm 2\sqrt2)$, and only $i(-3 + 2\sqrt2)$ lies in the disc. Here $F = \frac{2i}{z^2 + 6iz - 1}$ has the residue $\frac{2i}{4\sqrt2 \, i} = \frac{1}{2\sqrt2}$ there, and the integral is $\frac{2\pi}{2\sqrt2} = \frac{\pi}{\sqrt2}$.
3. The integrand is symmetric under $\theta \mapsto 2\pi - \theta$, so the value is half of @ex:res-two-plus-cos, $\frac{\pi}{\sqrt3}$.
:::

::: answer chk:res-rational
1. The residue at $2i$ is $\frac{1}{4i}$, and the integral is $\frac{2\pi i}{4i} = \frac{\pi}{2}$.
2. The degrees of the numerator and the denominator are equal, and the integral diverges, since the integrand tends to $1$.
3. The two pieces give $\ln \varepsilon - \ln 2$ and $-\ln \varepsilon$, so the value is $-\ln 2$.
:::

::: answer chk:res-fourier
1. On $S_R$, $|z + i| \ge R - 1$, so $M(R) \le \frac{1}{R - 1}$, and the bound is $\frac{\pi}{2(R - 1)}$.
2. The function $\frac{\sin z}{z}$ has no pole, so the residue theorem gives no information, and $|\sin z|$ grows like $\frac12 e^{R \sin \theta}$ on $S_R$, so the arc integral does not tend to $0$.
3. Here $\xi = 2$ in @eq:res-gaussian-fourier, and the value is $\sqrt\pi \, e^{-1}$.
:::

::: answer chk:res-branch
1. Here $i = e^{i\pi/2}$, so $i^{1/2} = e^{i\pi/4}$. From below the cut, $\arg z \to 2\pi$, so $z^{1/2} \to 2 e^{i\pi} = -2$.
2. For $a \le 0$ the integral diverges at $0$, and for $a \ge 1$ it diverges at $\infty$. In the proof the two circle integrals tend to $0$ exactly when $0 < a < 1$.
3. The value is $\frac{\pi}{\sin(\pi/3)} = \frac{2\pi}{\sqrt3}$.
:::

::: answer chk:res-sums
1. By @eq:res-simple-pole and $\cot(2\pi i) = -i \coth 2\pi$, the residue is $\frac{\pi \cot 2\pi i}{4i} = -\frac{\pi \coth 2\pi}{4}$.
2. The term $\frac{1}{n^2}$ is not defined at $n = 0$, where $f$ has its pole. That pole contributes the residue $-\frac{\pi^2}{3}$ instead.
3. The coefficient $-\frac{\pi^4}{45}$ of $z^3$. It is the residue of $\frac{\pi \cot \pi z}{z^4}$ at $0$.
:::

::: answer chk:res-fresnel
1. On the ray of angle $\frac{\pi}{4}$, $z^2 = i t^2$, so $e^{-z^2}$ becomes the Fresnel integrand $e^{-it^2}$.
2. The function $\cos 2\theta$ has the second derivative $-4 \cos 2\theta \le 0$ there, so it is concave and lies above its chord from $(0, 1)$ to $(\frac{\pi}{4}, 0)$.
3. On the ray $z = it$ we get $e^{-z^2} = e^{t^2}$, and near $\theta = \frac{\pi}{2}$ the arc integrand has the modulus $e^{-R^2 \cos 2\theta}$, close to $e^{R^2}$. Nothing converges.
:::

## Solutions

::: solution exr:res-compute-residues
1. The poles are $-1$ and $-2$. @eq:res-simple-pole gives $\frac{-1}{-1 + 2} = -1$ at $-1$ and $\frac{-2}{-2 + 1} = 2$ at $-2$.
2. The pole has the order $2$, and @eq:res-higher-pole gives the derivative of $e^z$ at $1$, which is $e$.
3. The function is even, so its Laurent series at $0$ has only even powers, and the residue is $0$.
4. Here $\frac{z^2 + 1}{z^3} = \frac1z + \frac{1}{z^3}$, so $c_{-1} = 1$ and the residue at $\infty$ is $-1$.
:::

::: solution exr:res-trig-a
1. Here $F(z) = \frac{2}{z^2 + 2az + 1}$, with the roots $-a \pm \sqrt{a^2 - 1}$. The root $\alpha = -a + \sqrt{a^2 - 1}$ lies in the disc, and the residue is $\frac{2}{2\alpha + 2a} = \frac{1}{\sqrt{a^2 - 1}}$. So the integral is $\frac{2\pi}{\sqrt{a^2 - 1}}$.
2. The product of the two real roots is $1$, and they are different, so one has modulus less than $1$ and the other more than $1$.
3. Differentiation under the integral sign gives $-\int_0^{2\pi} \frac{d\theta}{(a + \cos \theta)^2} = \frac{d}{da} \frac{2\pi}{\sqrt{a^2 - 1}}$, so the integral is $\frac{2\pi a}{(a^2 - 1)^{3/2}}$.
:::

::: solution exr:res-rational-integrals
1. The residue at $i$ is $-\frac{i}{4}$ by @sec:res-residues, and $2\pi i \cdot (-\frac{i}{4}) = \frac{\pi}{2}$.
2. The residue of $\frac{z^2}{1 + z^4}$ at $a_k$ is $\frac{a_k^2}{4a_k^3} = \frac{1}{4a_k}$. With $\frac{1}{a_0} + \frac{1}{a_1} = e^{-i\pi/4} + e^{-3i\pi/4} = -i\sqrt2$, the integral is $2\pi i \cdot \frac{-i\sqrt2}{4} = \frac{\pi}{\sqrt2}$.
3. The poles in the upper half plane are $b_k = e^{i\pi(2k+1)/6}$, $k = 0, 1, 2$, with the residues $-\frac{b_k}{6}$ as in @ex:res-quartic. Their sum is $-\frac{2i}{6}$, since $b_0 + b_1 + b_2 = 2i$. So the integral over $\mathbb{R}$ is $\frac{2\pi}{3}$, and over $(0, \infty)$ it is $\frac{\pi}{3}$.
:::

::: solution exr:res-principal-values
1. The integrand is odd, so $\int_{-R}^{R} = 0$. But $\int_0^R \frac{x^3 \, dx}{1 + x^4} = \frac14 \ln(1 + R^4) \to \infty$.
2. The pieces give $\ln \varepsilon - \ln 1$ and $\ln 2 - \ln \varepsilon$, so the value is $\ln 2$.
3. With $u = x - 1$ it is $\operatorname{PV} \int_{-1}^{2} \frac{du}{u} = \ln 2$.
:::

::: solution exr:res-x-sin-x
1. Integrate $\frac{z e^{iz}}{z^2 + 1}$. The residue at $i$ is $\frac{i e^{-1}}{2i} = \frac{1}{2e}$, so $\int_{-\infty}^{\infty} \frac{x e^{ix}}{x^2 + 1} \, dx = \frac{\pi i}{e}$, and the imaginary part is $\frac{\pi}{e}$. The arc integral tends to $0$ by Jordan's lemma, since $\frac{|z|}{|z^2 + 1|} \le \frac{R}{R^2 - 1} \to 0$.
2. Here $M(R)$ is about $\frac1R$, so $R M(R)$ does not tend to $0$. Jordan's lemma needs only $M(R) \to 0$.
3. The residue of $\frac{e^{iz}}{z^2 + 4}$ at $2i$ is $\frac{e^{-2}}{4i}$, so the value is $\frac{\pi}{2e^2}$.
:::

::: solution exr:res-cube-root
1. With $x = t^{1/2}$ and $dx = \frac12 t^{-1/2} dt$ the integral is $\frac12 \int_0^\infty \frac{t^{-1/3}}{1 + t} \, dt$, which is @eq:res-keyhole with $a = \frac23$. The value is $\frac12 \cdot \frac{\pi}{\sin(2\pi/3)} = \frac{\pi}{\sqrt3}$.
2. The jump factor is $e^{2\pi i/3}$. The residues are $\frac{e^{i\pi/6}}{2i}$ at $i = e^{i\pi/2}$ and $\frac{e^{i\pi/2}}{-2i} = -\frac12$ at $-i = e^{3i\pi/2}$. The circle integrals tend to $0$ as in @prop:res-keyhole. So $(1 - e^{2\pi i/3}) I = \pi e^{i\pi/6} - \pi i = \pi (\frac{\sqrt3}{2} - \frac{i}{2})$. Since $1 - e^{2\pi i/3} = \frac32 - \frac{\sqrt3}{2} i = \sqrt3 (\frac{\sqrt3}{2} - \frac{i}{2})$, we get $I = \frac{\pi}{\sqrt3}$.
:::

::: solution exr:res-sum-n2-plus-1
1. By @eq:res-sum-b with $b = 1$, $1 + 2 \sum_{n \ge 1} \frac{1}{n^2 + 1} = \pi \coth \pi$.
2. In the same way $\sum_{n \ge 1} \frac{1}{n^2 + b^2} = \frac{\pi b \coth \pi b - 1}{2b^2}$. With $w = \pi b$, $w \coth w = 1 + \frac{w^2}{3} + O(w^4)$, so the right side tends to $\frac{\pi^2}{6}$. The left side tends to $\sum \frac{1}{n^2}$ by the M-test with $\frac{1}{n^2}$.
3. The poles $\pm \frac12$ are not integers. The residue of $\frac{\pi \cot \pi z}{4z^2 - 1}$ at $\frac12$ is $\frac{\pi \cot(\pi/2)}{4} = 0$, and the same at $-\frac12$. So $\sum_{n \in \mathbb{Z}} \frac{1}{4n^2 - 1} = 0$, that is $-1 + 2\sum_{n \ge 1} \frac{1}{4n^2 - 1} = 0$. By partial fractions $\frac{1}{4n^2 - 1} = \frac12 \big( \frac{1}{2n - 1} - \frac{1}{2n + 1} \big)$, and the sum telescopes to $\frac12$.
:::

::: solution exr:res-rational-sum-zero
1. The function $\frac{1}{P}$ has the residue $\frac{1}{P'(z_k)}$ at $z_k$, and its residue at $\infty$ is $0$, since $n \ge 2$.
2. The function $\frac{z^{n-1}}{P(z)}$ has the residues $\frac{z_k^{n-1}}{P'(z_k)}$. For large $|z|$ it is $\frac{1}{cz} + O(z^{-2})$, so its residue at $\infty$ is $-\frac1c$, and @eq:res-sphere-sum gives the claim.
3. For $z^2 - 1$: $\frac12 - \frac12 = 0$ and $\frac12 + \frac12 = 1$. For $z^3 - 1$ with the roots $\omega^k$: $\sum \frac{1}{3\omega^{2k}} = 0$ and $\sum \frac{\omega^{2k}}{3\omega^{2k}} = 1$.
:::

::: solution exr:res-sector-cubic
1. The only pole inside is $e^{i\pi/3}$, with the residue $\frac{1}{3 e^{2i\pi/3}}$. On the arc $|f| \le \frac{1}{R^3 - 1}$ and the length is $\frac{2\pi R}{3}$, so the arc integral tends to $0$.
2. On the second side $z^3 = t^3$, so it gives $-e^{2\pi i/3} I$. Hence $(1 - e^{2\pi i/3}) I = \frac{2\pi i}{3 e^{2\pi i/3}}$, and $I = \frac{2\pi i}{3 (e^{2\pi i/3} - e^{4\pi i/3})} = \frac{2\pi i}{3 i\sqrt3} = \frac{2\pi}{3\sqrt3}$.
3. The integrand is even, so the value is $\frac{4\pi}{3\sqrt3}$.
:::

::: solution exr:res-prove-residue-theorem
1. For $w \notin U$, $n(\Gamma, w) = 0$ and $n(C(a_j, r), w) = 0$, since $w$ lies outside each disc. For $w = a_i$, $n(\Gamma_0, a_i) = n(\Gamma, a_i) - n(\Gamma, a_i) = 0$, since the circle about $a_i$ has the index $1$ about $a_i$ and the other circles have the index $0$ there.
2. The function $f$ is holomorphic on the open set $U \setminus S$, and $\Gamma_0$ is a cycle there. By part 1 and @thm:cint-general, $\oint_{\Gamma_0} f \, dz = 0$.
3. So $\oint_\Gamma f \, dz = \sum_j n(\Gamma, a_j) \oint_{C(a_j, r)} f \, dz = 2\pi i \sum_j n(\Gamma, a_j) \operatorname{Res}(f, a_j)$.
:::

::: solution exr:res-prove-jordan
1. The function $h(\theta) = \sin \theta - \frac{2\theta}{\pi}$ is concave, since $h'' = -\sin \theta \le 0$, and $h(0) = h(\frac{\pi}{2}) = 0$. A concave function lies above its chord, so $h \ge 0$.
2. By symmetry and part 1, $\int_0^\pi e^{-R \sin \theta} \, d\theta \le 2\int_0^{\pi/2} e^{-2R\theta/\pi} \, d\theta = \frac{\pi}{R} (1 - e^{-R}) < \frac{\pi}{R}$.
3. For $a < 0$ and the lower half circle $z = R e^{-i\theta}$, $0 \le \theta \le \pi$, we have $|e^{iaz}| = e^{a R \sin \theta} = e^{-|a| R \sin \theta}$. The proof of @thm:res-jordan-lemma gives $|\int f(z) e^{iaz} \, dz| \le \frac{\pi}{|a|} M(R)$.
:::

::: solution exr:res-prove-keyhole
1. Take $\varepsilon$ smaller and $R$ larger than the moduli of all poles. The keyhole has the index $1$ about each pole, and the two edges give $(1 - e^{2\pi i a}) \int_\varepsilon^R x^{a-1} R(x) \, dx$. On $C(0, R)$ the integrand is at most $K R^{a-2}$, and the integral is at most $2\pi K R^{a-1} \to 0$. On $C(0, \varepsilon)$, $R$ is bounded by $K'$, and the integral is at most $2\pi K' \varepsilon^a \to 0$.
2. On the upper edge $z = x + i\delta$ and on the lower edge $z = x - i\delta$. The power is continuous on the closed upper half plane minus $0$, with the boundary values $x^{a-1}$, and the analogous statement holds below. On $[\varepsilon, R]$ the convergence is uniform, so the integrals converge. The short arcs of $C(0, R)$ and $C(0, \varepsilon)$ near the cut have lengths that tend to $0$.
3. The pole $-1 = e^{i\pi}$ has the order $2$. By @eq:res-higher-pole the residue is the derivative of $z^{a-1}$ at $-1$, which is $(a - 1) e^{i\pi(a-2)} = (a - 1) e^{i\pi a}$. So the integral is $\frac{2\pi i (a - 1) e^{i\pi a}}{1 - e^{2\pi i a}} = \frac{2\pi i (a - 1)}{-2i \sin \pi a} = \frac{(1 - a)\pi}{\sin \pi a}$.
:::

::: solution exr:res-zeta-four
1. Here $\frac{\sin w}{w} = 1 - \frac{w^2}{6} + \frac{w^4}{120} - \dots$, and its reciprocal is $1 + \frac{w^2}{6} + \frac{7w^4}{360} + \dots$. Multiply by $\cos w = 1 - \frac{w^2}{2} + \frac{w^4}{24} - \dots$ to get $w \cot w = 1 - \frac{w^2}{3} - \frac{w^4}{45} - \dots$. Put $w = \pi z$ and divide by $z$.
2. The residue is the coefficient of $z^3$ in $\pi \cot \pi z$, which is $-\frac{\pi^4}{45}$.
3. By @thm:res-series-sum, $\sum_{n \ne 0} \frac{1}{n^4} = \frac{\pi^4}{45}$, and half of it is $\frac{\pi^4}{90}$.
:::

::: solution exr:res-small-arc
1. Write $f = \frac{b}{z - c} + g$ with $|g| \le K$ near $c$. The first term gives $\int_{\theta_0}^{\theta_0 + \alpha} i b \, dt = i\alpha b$, and the second gives at most $\alpha \varepsilon K$.
2. Use $[-R, R]$ indented by small upper half circles at the real poles, closed by $S_R$. The half circles run clockwise, and each gives $-\pi i \operatorname{Res}$ in the limit, by part 1 with $\alpha = \pi$. The residue theorem and the arc estimate give the formula.
3. The residue at $i$ is $-\frac{1 - i}{4}$, and the residue at $1$ is $\frac12$. The formula gives $2\pi i \cdot (-\frac{1 - i}{4}) + \frac{\pi i}{2} = -\frac{\pi}{2}$. With $\frac{1}{(x - 1)(x^2 + 1)} = \frac{1}{2(x - 1)} - \frac{x + 1}{2(x^2 + 1)}$, the first term has the principal value $0$, the odd part $\frac{x}{x^2 + 1}$ gives $0$, and $\frac{1}{x^2 + 1}$ gives $\pi$. So the value is $-\frac{\pi}{2}$.
:::

::: solution exr:res-gamma-reflection
1. $\Gamma(a) \Gamma(1 - a) = \int_0^\infty \int_0^\infty s^{a-1} t^{-a} e^{-s - t} \, ds \, dt$. With $s = tx$, $ds = t \, dx$, the inner integral becomes $\int_0^\infty t^{a-1} x^{a-1} t^{-a} e^{-t(1 + x)} t \, dx$.
2. The powers of $t$ cancel, and Fubini's theorem for nonnegative functions lets us integrate in $t$ first: $\int_0^\infty e^{-t(1 + x)} \, dt = \frac{1}{1 + x}$. So the product is $\int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{\pi}{\sin \pi a}$.
3. With $a = \frac12$, $\Gamma(\frac12)^2 = \pi$, and $\Gamma(\frac12) > 0$. The substitution $s = x^2$ gives $\Gamma(\frac12) = \int_0^\infty s^{-1/2} e^{-s} \, ds = 2 \int_0^\infty e^{-x^2} \, dx = \sqrt\pi$, which agrees with the Gaussian integral.
:::

::: solution exr:res-mitrinovic
1. On the vertical sides, $|\sin \pi z| = \cosh \pi y \ge 1$. On the horizontal sides, $|\sin \pi z| \ge \sinh(\pi |y|) \ge \sinh \frac{\pi}{2} > 1$. The function $\frac{\pi}{\sin \pi z}$ has the residue $(-1)^n$ at $n$ (@ex:res-cot), and the proof of @thm:res-series-sum goes through.
2. With $f = \frac{1}{z^2 + 1}$, the residue of $\frac{\pi}{(z^2 + 1) \sin \pi z}$ at $i$ is $\frac{\pi}{2i \sin(i\pi)} = \frac{\pi}{2i \cdot i \sinh \pi} = -\frac{\pi}{2\sinh \pi}$, and the same at $-i$. So the sum is $\frac{\pi}{\sinh \pi} \approx 0.2720$.
3. Let $R(z) = \frac{1}{(z + 1)(z + 2)}$. On the lower edge $(\log z)^2 = (\ln x + 2\pi i)^2$, so the edges give $\int_0^\infty (4\pi^2 - 4\pi i \ln x) R(x) \, dx$, and the circles give $0$ in the limit. The residues of $(\log z)^2 R$ are $(i\pi)^2 = -\pi^2$ at $-1$ and $-(\ln 2 + i\pi)^2$ at $-2$, with the sum $-(\ln 2)^2 - 2\pi i \ln 2$. Times $2\pi i$ this is $4\pi^2 \ln 2 - 2\pi i (\ln 2)^2$. The real parts give $\int R = \ln 2$, and the imaginary parts give $4\pi \int R \ln x = 2\pi (\ln 2)^2$.
:::

::: solution exr:res-quadrature-compute
1. The error falls geometrically in $N$. The nearest other poles are at the distance $\sqrt2$ from $e^{i\pi/4}$, and the error is about $(\frac{1/2}{\sqrt2})^N$, so $N = 32$ gives an error below $10^{-12}$.
2. The tails are $2 \int_L^\infty \frac{\cos x}{1 + x^2} \, dx \approx -\frac{2\sin L}{L^2}$, by an integration by parts. So the errors are of the order $10^{-2}$, $10^{-4}$ and $10^{-6}$, with a sign that follows $\sin L$, while Simpson's rule with a fine grid adds much less.
3. The tail of the series after $N$ terms is about $\frac{2}{N}$, so the partial sums converge slowly, and $N = 10^4$ gives about four digits. The values are $2\pi \coth \frac{\pi}{2} \approx 6.851$, $\pi \coth \pi \approx 3.153$ and $\frac{\pi}{2} \coth 2\pi \approx 1.571$.
:::

::: solution exr:res-lean
1. In Lean, $1/0 = 0$, so the term $n = 0$ is $0$ and does not change the sum.
2. and 3. The lemma gives both statements.

```lean
import Mathlib

open Real

example : ∑' n : ℕ, 1 / (n : ℝ) ^ 2 = π ^ 2 / 6 := hasSum_zeta_two.tsum_eq

example : HasSum (fun n : ℕ => 1 / ((n : ℝ) + 1) ^ 2) (π ^ 2 / 6) := by
  have h := hasSum_zeta_two
  rw [← hasSum_nat_add_iff' 1] at h
  simpa using h
```

The lemma `hasSum_nat_add_iff'` moves the start of a sum and subtracts the first terms. Here the first term is $0$, and `simpa` removes it.
:::
