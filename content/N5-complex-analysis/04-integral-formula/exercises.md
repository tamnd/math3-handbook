---
title: Exercises
---

::: exercise exr:cif-integrals {level=1}
Compute each integral, with the circles run counterclockwise.

1. $\oint_{|\zeta| = 2} \frac{\zeta e^\zeta}{\zeta - 1} \, d\zeta$.
2. $\oint_{|\zeta| = 1} \frac{\sin \zeta}{\zeta^4} \, d\zeta$.
3. $\oint_{|\zeta| = 3} \frac{d\zeta}{(\zeta - 1)(\zeta - 2)}$ and $\oint_{|\zeta| = 3/2} \frac{d\zeta}{(\zeta - 1)(\zeta - 2)}$.
:::

::: exercise exr:cif-radii {level=1}
Find the radius of convergence of the Taylor series of each function about the given point, without computing the coefficients.

1. $\tan z$ about $0$.
2. $1/(1 + z + z^2)$ about $1$.
3. $1/(z^2 + 4)$ about $1 + i$.
:::

::: exercise exr:cif-estimates-examples {level=1}
1. Let $f$ be entire with $|f(z)| \le 10$ on the circle $|z| = 2$. Bound $|f'''(0)|$.
2. Let $f$ be entire with $|f(z)| \le e^{|z|}$ for all $z$. Show that $|f^{(n)}(0)| \le n! \, e^n / n^n$ for each $n \ge 1$.
:::

::: exercise exr:cif-growth {level=2}
Let $f$ be entire with $|f(z)| \le 1 + |z|^{3/2}$ for all $z$. Show that $f(z) = a + bz$ for some constants $a$ and $b$, and that $|a| \le 1$.
:::

::: exercise exr:cif-uniqueness {level=2}
Decide whether there is a function $f$ holomorphic on $\mathbb{D}$ with the given property, and find all such functions.

1. $f(1/n) = 1/n^2$ for all $n \ge 2$.
2. $f(1/(2n)) = f(1/(2n - 1)) = 1/n$ for all $n \ge 2$.
3. $|f(1/n)| \le e^{-n}$ for all $n \ge 2$.
:::

::: exercise exr:cif-max-disc {level=2}
Find the maximum and the minimum of $|f|$ on the closed unit disc, and the points where they occur, for $f(z) = z^2 - 1$ and for $f(z) = e^{z^2}$.
:::

::: exercise exr:cif-series {level=2}
Let $S = \{ z : |\operatorname{Im} z| < \ln 2 \}$. Show that $F(z) = \sum_{n = 1}^{\infty} 2^{-n} \sin(nz)$ is holomorphic on $S$, and write $F'$ as a series. Hint: $|\sin(x + iy)| \le \cosh y \le e^{|y|}$.
:::

::: exercise exr:cif-zeta-series {level=2}
For $n \ge 1$ and $z \in \mathbb{C}$ let $n^{-z} = e^{-z \ln n}$. Show that $\zeta(z) = \sum_{n \ge 1} n^{-z}$ is holomorphic on the half plane $\operatorname{Re} z > 1$, and that $\zeta'(z) = -\sum_{n \ge 2} (\ln n) \, n^{-z}$ there.
:::

::: exercise exr:cif-real-part-bounded {level=2}
1. Let $f$ be entire with $\operatorname{Re} f(z) \le 0$ for all $z$. Show that $f$ is constant.
2. Let $f$ be entire, and suppose that some disc $D(w, \delta)$ contains no value of $f$. Show that $f$ is constant.
:::

::: exercise exr:cif-periodic {level=2}
Let $f$ be entire with $f(z + 1) = f(z)$ and $f(z + i) = f(z)$ for all $z$. Show that $f$ is constant. Chapter 13 studies functions with two periods that are allowed to have poles.
:::

::: exercise exr:cif-coefficients-compute {level=2 compute=true}
The function $f(z) = 1/(1 - z - z^2)$ has the Taylor coefficients $a_n = F_{n + 1}$, the Fibonacci numbers $1, 1, 2, 3, 5, \dots$, and its poles are $(-1 \pm \sqrt 5)/2$.

1. Use the Go function of @alg:cif-coefficients with $a = 0$ to compute $a_{10}$ and $a_{20}$ for $r = 0.3$, $0.5$ and $0.6$ and $N = 32$, $64$ and $128$. Compare with $F_{11} = 89$ and $F_{21} = 10946$.
2. Explain from @eq:cif-aliasing why the relative error is almost the same for $a_{10}$ and $a_{20}$, and why it is about $(r \varphi)^N$ with $\varphi = (1 + \sqrt 5)/2$.
:::

::: exercise exr:cif-lean {level=2 lean=true}
Prove Liouville's theorem in Lean with Mathlib: an entire function $f \colon \mathbb{C} \to \mathbb{C}$ with $\|f(z)\| \le M$ for all $z$ is constant. Then state the fundamental theorem of algebra for a complex polynomial of positive degree and prove it with the Mathlib lemma `Complex.exists_root`.
:::

::: lean exr:cif-lean
:::

::: exercise exr:cif-mean-square {level=3}
Let $f(z) = \sum_n a_n z^n$ be holomorphic on $D(0, R)$, and let $0 < r < R$.

1. Prove Gutzmer's formula $\frac{1}{2\pi} \int_0^{2\pi} |f(r e^{it})|^2 \, dt = \sum_{n = 0}^{\infty} |a_n|^2 r^{2n}$.
2. Deduce that $|a_n| r^n \le \max_{C(0, r)} |f|$, a second proof of @thm:cif-estimates.
3. Deduce the maximum modulus principle: if $|f(0)| \ge |f(z)|$ for all $|z| < R$, then $f$ is constant.
:::

::: exercise exr:cif-poisson {level=3}
Let $f$ be holomorphic on a neighbourhood of the closed unit disc, and let $|z| < 1$. Show that
$$ f(z) = \frac{1}{2\pi} \int_0^{2\pi} f(e^{it}) \, \frac{1 - |z|^2}{|e^{it} - z|^2} \, dt . $$
Hint: add to Cauchy's formula the integral of $f(\zeta) \bar z/(1 - \bar z \zeta)$, which is $0$. Chapter 8 uses this formula for harmonic functions.
:::

::: exercise exr:cif-real-on-real {level=3}
Let $f$ be entire and real on the real axis. Show that $f(\bar z) = \overline{f(z)}$ for all $z$, and that the Taylor coefficients of $f$ at each real point are real.
:::

::: exercise exr:cif-polynomial-bound {level=3}
Let $p$ be a polynomial of degree $n$ with $|p(z)| \le M$ on the circle $|z| = 1$. Show that $|p(z)| \le M |z|^n$ for $|z| \ge 1$. Hint: apply the maximum modulus principle to $z^n p(1/z)$.
:::

::: exercise exr:cif-general-derivatives {level=3}
Let $U$ and $\Gamma$ be as in @thm:cif-general-formula, and let $f$ be holomorphic on $U$. Show that for $z \in U \setminus \Gamma^*$ and $k \ge 0$,
$$ n(\Gamma, z) f^{(k)}(z) = \frac{k!}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{(\zeta - z)^{k + 1}} \, d\zeta . $$
:::

::: exercise exr:cif-dixon-lemma {level=4 source=dixon1971}
Let $U$, $\Gamma$, $f$ and $g$ be as in the proof of @thm:cif-general-formula, and let $h(z) = \frac{1}{2\pi i} \oint_\Gamma g(\zeta, z) \, d\zeta$.

1. Show that $g$ is uniformly continuous on $\Gamma^* \times K$ for each compact $K \subseteq U$, and deduce that $h$ is continuous.
2. Change the order of the integrals over $\Gamma$ and over the boundary of a triangle in $U$, and deduce that $h$ is holomorphic without @prop:cif-integral-holomorphic.
3. Show the converse of @thm:cif-general-formula: if $\oint_\Gamma f = 0$ for every $f$ holomorphic on $U$, then $n(\Gamma, a) = 0$ for each $a \notin U$.
:::
