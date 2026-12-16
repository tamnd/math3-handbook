---
title: Solutions
---

## Check yourself

::: answer chk:gz-continuation
1. The function is holomorphic except at $1$, so the radius is $|1 - \frac{i}{2}| = \frac{\sqrt5}{2}$.
2. No. The centres are $2$ apart and the radii are $1$, so the open discs do not meet, and the definition needs $D \cap E \ne \emptyset$.
3. Here $f(z) = -\operatorname{Log}(1 - z)$, since both have the derivative $\frac{1}{1 - z}$ and the value $0$ at $0$. The function $\log(1 - z)$ continues along every path that avoids $1$, so every continuation stops only at $1$.
:::

::: answer chk:gz-monodromy
1. By @eq:gz-log-path the value is $\int \frac{dz}{z} = 4\pi i$.
2. The value is $\exp(\frac12 (\ln 4 + 2\pi i)) = -2$.
3. Yes. Each of $\sqrt z$ and $\sqrt{z - 1}$ changes sign once along the circle, so the product returns to its first values.
:::

::: answer chk:gz-natural-boundary
1. If $f(z) = \sum \frac{z^n}{n^2}$ had a continuation to a disc about $1$, then $z f'(z) = \sum \frac{z^n}{n} = -\operatorname{Log}(1 - z)$ would stay bounded as $z \to 1^-$. It does not.
2. The points $i$ and $-i$, where the function has poles.
3. No. The ratio $\frac{(k + 1)^2}{k^2}$ tends to $1$, so no fixed $\lambda > 1$ works.
:::

::: answer chk:gz-gamma
1. $\Gamma(-\frac12) = \Gamma(\frac12) / (-\frac12) = -2\sqrt\pi$ and $\Gamma(-\frac32) = \Gamma(-\frac12) / (-\frac32) = \frac{4\sqrt\pi}{3}$.
2. By @prop:gz-gamma-residues it is $\frac{(-1)^3}{3!} = -\frac16$.
3. For $x > 0$ the integrand of @eq:gz-euler-integral is positive. On $(-3, -2)$, @eq:gz-gamma-shift with $n = 2$ gives $\Gamma(x) = \frac{\Gamma(x + 3)}{x (x + 1)(x + 2)}$, with a positive numerator and three negative factors below. So $\Gamma < 0$ there.
:::

::: answer chk:gz-gamma-product
1. At $z = 1$ the fraction is $\frac{n! \, n}{(n + 1)!} = \frac{n}{n + 1}$, which tends to $1$.
2. $\Gamma(\frac14) \Gamma(\frac34) = \frac{\pi}{\sin(\pi/4)} = \pi \sqrt2$.
3. $B(3, 4) = \frac{\Gamma(3) \Gamma(4)}{\Gamma(7)} = \frac{2 \cdot 6}{720} = \frac{1}{60}$.
:::

::: answer chk:gz-zeta
1. The factors are $\frac43$ and $\frac98$, with the product $\frac32$.
2. Each factor $(1 - p^{-\sigma})^{-1}$ is greater than $1$, so the partial products increase, and the limit is at least the first factor $(1 - 2^{-\sigma})^{-1} > 1$.
3. Here $\zeta(s)^2 = \frac{1}{(s - 1)^2} + \frac{2\gamma}{s - 1} + \dots$, so the residue is $2\gamma$.
:::

::: answer chk:gz-functional-equation
1. $\zeta(8) = (-1)^5 \frac{2^7 \pi^8}{8!} \cdot \big( -\frac{1}{30} \big) = \frac{\pi^8}{9450}$.
2. $\zeta(-7) = (-1)^7 \frac{B_8}{8} = \frac{1}{240}$.
3. By @eq:gz-functional-equation, $\Lambda(\frac12 + it) = \Lambda(\frac12 - it)$. The function $\Lambda$ is real on $(1, \infty)$, so $\Lambda(\bar s) = \overline{\Lambda(s)}$ by the identity theorem. So $\Lambda(\frac12 + it)$ equals its conjugate.
:::

::: answer chk:gz-primes
1. Use $\cos 2\phi = 2 \cos^2 \phi - 1$.
2. At $t = 0$ the points $1 + it$ and $1 + 2it$ are the pole of $\zeta$, and $\zeta(1)$ is not defined.
3. The function $Z$ is real and continuous, so a sign change gives a real $t_0$ with $Z(t_0) = 0$ by the intermediate value theorem. Since $|Z(t)| = |\zeta(\frac12 + it)|$, $\zeta(\frac12 + it_0) = 0$. The computed values must be larger than their errors.
:::

## Solutions

::: solution exr:gz-series-continuation
1. $\frac{1}{1 - z} = \frac{2/3}{1 - \frac23 (z + \frac12)} = \sum_{n \ge 0} (\frac23)^{n + 1} (z + \frac12)^n$, with the radius $\frac32$. The new disc $D(-\frac12, \frac32)$ contains the points of $[-2, -1]$, outside $D(0, 1)$.
2. $g(z) = \frac{1}{1 + z^2}$, with poles at $\pm i$. These are the singular points on the circle. By @thm:cif-analytic the radius about $1$ is the distance $|1 - i| = \sqrt2$.
3. Both functions have the derivative $\frac{1}{1 - z}$ and the value $0$ at $0$. The function $-\operatorname{Log}(1 - z)$ is holomorphic off $[1, \infty)$, so $(-\operatorname{Log}(1 - z), D(-1, 2))$ is a function element. Its disc meets $D(0, 1)$, and it contains $-2$.
:::

::: solution exr:gz-half-integers
1. By induction: $\Gamma(n + \frac32) = (n + \frac12) \Gamma(n + \frac12)$, and $\frac{(2n + 2)!}{4^{n + 1} (n + 1)!} = \frac{(2n)!}{4^n n!} \cdot \frac{(2n + 1)(2n + 2)}{4(n + 1)}$, where the last factor is $n + \frac12$.
2. $\Gamma(\frac52) = \frac{3\sqrt\pi}{4}$ and $\Gamma(-\frac52) = \frac{\Gamma(\frac12)}{(-\frac52)(-\frac32)(-\frac12)} = -\frac{8\sqrt\pi}{15}$.
3. At $z = n + \frac12$, $\Gamma(n + \frac12) \, n! = 2^{-2n} \sqrt\pi \, (2n)!$.
:::

::: solution exr:gz-residues
1. The poles are at $-\frac n2$, $n \ge 0$. Near $-\frac n2$, $\Gamma(2z) = \frac{(-1)^n / n!}{2z + n} + \dots$, so the residue is $\frac{(-1)^n}{2 \cdot n!}$.
2. The partial products converge locally uniformly, so their logarithmic derivatives converge too, by @thm:cif-weierstrass. This gives $-\frac{\Gamma'(z)}{\Gamma(z)} = \frac1z + \gamma + \sum_{k \ge 1} \big( \frac{1}{k + z} - \frac1k \big)$. At $z = 1$ the sum telescopes to $-1$, so $-\Gamma'(1) = \gamma$.
3. $\Gamma(z)^2 = \frac{\Gamma(z + 1)^2}{z^2}$, so the residue is the derivative of $\Gamma(z + 1)^2$ at $0$, that is $2 \Gamma'(1) = -2\gamma$.
:::

::: solution exr:gz-zeta-four
1. By @eq:laur-cot, $\pi \cot \pi z = \frac1z - \frac{\pi^2 z}{3} - \frac{\pi^4 z^3}{45} - \frac{2 \pi^6 z^5}{945} - \cdots$. The residue of $\frac{\pi \cot \pi z}{z^4}$ at $0$ is $-\frac{\pi^4}{45}$. So $\sum_{n \ne 0} \frac{1}{n^4} = \frac{\pi^4}{45}$ and $\zeta(4) = \frac{\pi^4}{90}$.
2. The residue is $-\frac{2\pi^6}{945}$, so $\zeta(6) = \frac{\pi^6}{945}$. @eq:gz-zeta-even gives $\frac{2^5 \pi^6}{6!} \cdot \frac{1}{42} = \frac{\pi^6}{945}$.
:::

::: solution exr:gz-zeta-values
1. $\zeta(6) = \frac{\pi^6}{945}$, $\zeta(-5) = -\frac{B_6}{6} = -\frac{1}{252}$, and $\zeta(-6) = 0$, a trivial zero.
2. $\zeta(-1) = 2 (2\pi)^{-2} \cos(\pi) \, \Gamma(2) \, \frac{\pi^2}{6} = -\frac{1}{12}$.
3. $\zeta(-2k - 1) = -\frac{B_{2k + 2}}{2k + 2}$, and $B_{2k + 2}$ has the sign $(-1)^k$. So $\zeta(-2k - 1)$ has the sign $(-1)^{k + 1}$: negative at $-1, -5, -9$ and positive at $-3, -7$.
:::

::: solution exr:gz-log-paths
1. $\pi i$.
2. The closed polygon adds $2\pi i$, and the last side adds $\frac{\pi i}{2}$, so the value is $\frac{5\pi i}{2}$.
3. $1 - 4\pi i$.
4. $\exp(\frac{5\pi i}{4}) = -\frac{1 + i}{\sqrt2}$ for the path of part 2, and $\exp(\frac12 - 2\pi i) = \sqrt e$ for the path of part 3.
:::

::: solution exr:gz-beta
1. For real $a, b > 0$ the integrands are positive, so Fubini's theorem applies to $\Gamma(a) \Gamma(b) = \iint s^{a - 1} t^{b - 1} e^{-s - t} \, ds \, dt$. The map $(u, v) \mapsto (uv, u(1 - v))$ is a bijection of $(0, \infty) \times (0, 1)$ onto $(0, \infty)^2$, with the inverse $u = s + t$, $v = \frac{s}{s + t}$, and the Jacobian determinant $-u$. The integrand becomes $u^{a + b - 1} e^{-u} \, v^{a - 1} (1 - v)^{b - 1}$, and the integral splits.
2. For fixed real $b > 0$, both sides are holomorphic in $a$ on $\operatorname{Re} a > 0$, by @prop:cif-integral-holomorphic and @cor:gz-gamma-no-zeros. They agree for real $a$, so they agree for all $a$. Then fix $a$ and do the same in $b$.
3. Put $t = \sin^2 \theta$, with $dt = 2 \sin \theta \cos \theta \, d\theta$. For $\sin^4$, $a = \frac52$ and $b = \frac12$, and the integral is $\frac12 \cdot \frac{\Gamma(\frac52) \Gamma(\frac12)}{\Gamma(3)} = \frac{3\pi}{16}$.
:::

::: solution exr:gz-gamma-critical
1. By $\Gamma(\bar z) = \overline{\Gamma(z)}$, $|\Gamma(\frac12 + it)|^2 = \Gamma(\frac12 + it) \Gamma(\frac12 - it)$. By @eq:gz-reflection at $z = \frac12 + it$ this is $\frac{\pi}{\sin(\frac\pi2 + i\pi t)} = \frac{\pi}{\cos(i\pi t)} = \frac{\pi}{\cosh \pi t}$.
2. $\Gamma(-it) = \frac{\Gamma(1 - it)}{-it}$, so $|\Gamma(it)|^2 = \frac{\pi}{-it \sin(i\pi t)} = \frac{\pi}{t \sinh \pi t}$.
3. $\cosh \pi t \sim \frac12 e^{\pi |t|}$.
:::

::: solution exr:gz-eta
1. Since $\frac{d}{dx} x^{-s} = -s x^{-s - 1}$, the identity is the fundamental theorem of calculus. The pair has modulus at most $|s| (2m - 1)^{-\sigma - 1}$. On a compact set in $\operatorname{Re} s > 0$, $\sigma \ge \sigma_0 > 0$ and $|s| \le R$, and the M-test applies.
2. The terms tend to $0$ uniformly on the compact set, since $|n^{-s}| \le n^{-\sigma_0}$. So the partial sums of odd length also converge uniformly. The sum is holomorphic by @thm:cif-weierstrass.
3. Both sides of @eq:gz-eta are holomorphic on $\operatorname{Re} s > 0$ minus $1$, by @thm:gz-zeta-continuation. They agree for $\operatorname{Re} s > 1$, so they agree there by the identity theorem. At $s_k \ne 1$ the factor vanishes and $\zeta$ is finite.
:::

::: solution exr:gz-prime-sums
1. Expand each factor in a geometric series and multiply, as in the proof of @thm:gz-euler-product. The product is the sum of $\frac1n$ over the $n$ with all prime factors at most $N$, which include all $n \le N$. Also $\sum_{n \le N} \frac1n > \int_1^{N + 1} \frac{dx}{x} > \ln N$.
2. Take logarithms: $\sum_{p \le N} -\ln(1 - \frac1p) > \ln \ln N$. The left side is at most $\sum_{p \le N} \frac1p + \sum_p \frac{1}{p^2}$, and the last sum is less than $1$.
3. By the text, $\sum_p p^{-\sigma} = \ln \zeta(\sigma) + O(1)$. By @thm:gz-zeta-continuation, $\zeta(\sigma) = \frac{1}{\sigma - 1} (1 + O(\sigma - 1))$.
:::

::: solution exr:gz-hardy-zeros
1. With $n = 60$ and the step $0.05$ the zeros are $40.9187$, $43.3271$, $48.0052$ and $49.7738$.
2. The moduli are about $0.031$, $1.5 \cdot 10^{-7}$ and $2 \cdot 10^{-15}$. The error falls by a factor of more than $10^5$ for ten more terms, until it reaches the rounding error.
3. The difference is about $1.1 \cdot 10^{-3}$. The error bound contains $\frac{1}{|\Gamma(s)|} = \sqrt{\cosh(\pi t)/\pi}$, which is about $10^{9}$ at $t = 14$ and $10^{27}$ at $t = 40$. So $n$ must grow in proportion to $t$.
:::

::: solution exr:gz-lean
1. and 2. The two proofs below rewrite the instance of the lemma.
3. For $s = -n$, $\Gamma(-n) = 0$ in Mathlib and $\sin(-\pi n) = 0$, so both sides are $0$. For $s = n \ge 1$, $\Gamma(1 - n) = 0$ in the same way. The third example below shows the first case.

```lean
import Mathlib

open Real

example : Complex.Gamma (1 / 2) * Complex.Gamma (1 / 2) = π := by
  have h := Complex.Gamma_mul_Gamma_one_sub (1 / 2)
  rw [show (1 : ℂ) - 1 / 2 = 1 / 2 by norm_num, show (π : ℂ) * (1 / 2) = π / 2 by ring,
    Complex.sin_pi_div_two, div_one] at h
  exact h

example : Real.Gamma (1 / 4) * Real.Gamma (3 / 4) = π * √2 := by
  have h := Real.Gamma_mul_Gamma_one_sub (1 / 4)
  rw [show (1 : ℝ) - 1 / 4 = 3 / 4 by norm_num, show π * (1 / 4) = π / 4 by ring,
    Real.sin_pi_div_four] at h
  rw [h]
  have h2 : √2 ≠ 0 := by positivity
  field_simp
  rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]

example (n : ℕ) : Complex.Gamma (-n) * Complex.Gamma (1 - (-n)) = 0 := by
  rw [Complex.Gamma_neg_nat_eq_zero, zero_mul]
```
:::

::: solution exr:gz-monodromy-proof
1. Each piece $\gamma_t([s_j, s_{j+1}])$ is compact and lies in the open disc $D_j$, so its distance to the complement of $D_j$ is positive. There are finitely many pieces, and $\gamma_t(1) \in D_n$; take $\varepsilon$ below the least of these distances.
2. If $|\sigma(s) - \gamma_t(s)| < \varepsilon$ for all $s$, then $\sigma([s_j, s_{j+1}]) \subseteq D_j$ and $\sigma(1) \in D_n$. The other condition of @def:gz-continuation-path concerns only the elements. So the same elements form a continuation along $\sigma$, and it ends with $(f_n, D_n)$.
3. The homotopy $H$ is uniformly continuous, so there is $\delta > 0$ with $|\gamma_u(s) - \gamma_t(s)| < \varepsilon$ for $|u - t| < \delta$. By part 2 and @thm:gz-uniqueness, $g_u = g_t$ near $b$ for these $u$. So both the set and its complement are open. The interval is connected, so the set is $[0, 1]$.
4. On $\mathbb{C} \setminus \{0\}$ the element $(\operatorname{Log}, D(1, 1))$ continues along every path, but along the unit circle it returns as $\operatorname{Log} + 2\pi i$. No holomorphic function on $\mathbb{C} \setminus \{0\}$ extends it.
:::

::: solution exr:gz-factorial-series
1. The coefficients are $0$ and $1$, and infinitely many are $1$, so the radius is $1$ by @thm:cps-cauchy-hadamard.
2. For $n \ge q$, $q$ divides $n!$, so $w^{n!} = 1$. As in the proof of @prop:gz-lacunary, $|f(rw)| \ge \sum_{n = q}^{N} r^{n!} - q$, which tends to $N - q + 1 - q$ as $r \to 1$, for every $N$.
3. The points $w$ are dense in the circle, none of them is regular, and the singular points form a closed set. The gap theorem also applies, with $\lambda = 2$, since $\frac{(k + 1)!}{k!} = k + 1 \ge 2$.
:::

::: solution exr:gz-reflection-product
1. Multiply @eq:gz-weierstrass at $z$ and at $-z$. The factors $e^{\pm \gamma z}$ and $e^{\pm z/k}$ cancel, and $(1 + \frac zk)(1 - \frac zk) = 1 - \frac{z^2}{k^2}$.
2. By part 1 and the product, $\Gamma(z) \Gamma(-z) = -\frac{\pi}{z \sin \pi z}$. Multiply by $-z$.
3. At $z = \frac12$, $1 = \frac\pi2 \prod_{k \ge 1} \frac{4k^2 - 1}{4k^2}$, so $\frac\pi2 = \prod_{k \ge 1} \frac{2k \cdot 2k}{(2k - 1)(2k + 1)}$.
:::

::: solution exr:gz-no-zeros
1. The double sum converges absolutely, since it is at most $\sum_n n^{-\sigma}$. For each $p$, $\exp \sum_k \frac{p^{-ks}}{k} = \frac{1}{1 - p^{-s}}$, since $\sum_k \frac{w^k}{k} = -\operatorname{Log}(1 - w)$ for $|w| < 1$. So the exponential of the sum over $p \le N$ is the partial product, and @thm:gz-euler-product gives the limit.
2. Use $\cos 2\phi = 2\cos^2 \phi - 1$.
3. A zero at $1 + it$ makes $|\zeta(\sigma + it)| \le C(\sigma - 1)$, and $\zeta(\sigma) \le \frac{2}{\sigma - 1}$. The product stays bounded, with no contradiction. The proof needs a cosine sum $a_0 + a_1 \cos \phi + a_2 \cos 2\phi \ge 0$ with $a_1 > a_0$.
:::

::: solution exr:gz-bohr-mollerup
1. For $0 < \lambda < 1$, write $t^{\lambda x + (1 - \lambda) y - 1} e^{-t} = (t^{x - 1} e^{-t})^\lambda (t^{y - 1} e^{-t})^{1 - \lambda}$, and use Hölder's inequality with $p = \frac1\lambda$. This gives $\Gamma(\lambda x + (1 - \lambda) y) \le \Gamma(x)^\lambda \Gamma(y)^{1 - \lambda}$.
2. From $f(1) = 1$, $f(n) = (n - 1)!$. The slopes of a convex function increase, so $\ln(n - 1) \le \frac{\ln f(n + x) - \ln f(n)}{x} \le \ln n$. Hence $(n - 1)^x (n - 1)! \le f(n + x) \le n^x (n - 1)!$, and $f(n + x) = x (x + 1) \cdots (x + n - 1) f(x)$.
3. The upper bound is $G_n(x) \cdot \frac{x + n}{n}$, with $G_n$ the fraction of @eq:gz-gauss. The lower bound with $n + 1$ in place of $n$ is $G_n(x)$. Both tend to $\Gamma(x)$, so $f = \Gamma$ on $(0, 1]$, and the recursion gives $f = \Gamma$ on $(0, \infty)$.
:::

::: solution exr:gz-theta-proof
1. The integral of the entire function $e^{-\pi t z^2}$ around the rectangle is $0$. On the vertical sides $|e^{-\pi t z^2}| \le e^{-\pi t R^2 + \pi a^2/t}$, which tends to $0$. So the integral over the line $\operatorname{Im} z = \frac at$ equals $\int e^{-\pi t x^2} \, dx = t^{-1/2}$. Expand $-\pi t (x + \frac{ia}{t})^2 = -\pi t x^2 - 2\pi i a x + \frac{\pi a^2}{t}$.
2. The shift $x \mapsto x + 1$ moves $n$ to $n + 1$. The series and its derivative converge uniformly on $[0, 1]$ by the M-test. Since $e^{-2\pi i m n} = 1$, the coefficient is $\sum_n \int_n^{n + 1} e^{-\pi t u^2} e^{-2\pi i m u} \, du$, which is the integral of part 1 with $a = m$.
3. At $x = 0$, $\theta(t) = g(0) = \sum_m t^{-1/2} e^{-\pi m^2/t} = t^{-1/2} \theta(\frac1t)$.
:::
