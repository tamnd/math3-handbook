---
title: Exercises
---

::: exercise exr:res-compute-residues {level=1}
1. Find the residues of $\frac{z}{z^2 + 3z + 2}$ at its two poles.
2. Find the residue of $\frac{e^z}{(z - 1)^2}$ at $1$.
3. Find the residue of $\frac{1}{z \sin z}$ at $0$.
4. Find the residue of $\frac{z^2 + 1}{z^3}$ at $\infty$.
:::

::: exercise exr:res-trig-a {level=1}
Let $a > 1$.

1. Show that $\int_0^{2\pi} \frac{d\theta}{a + \cos \theta} = \frac{2\pi}{\sqrt{a^2 - 1}}$.
2. Explain why exactly one pole of the function $F$ of @prop:res-trigonometric lies in the unit disc.
3. Differentiate in $a$ to find $\int_0^{2\pi} \frac{d\theta}{(a + \cos \theta)^2}$.
:::

::: exercise exr:res-rational-integrals {level=1}
Use @prop:res-rational.

1. Show that $\int_{-\infty}^{\infty} \frac{dx}{(1 + x^2)^2} = \frac{\pi}{2}$.
2. Show that $\int_{-\infty}^{\infty} \frac{x^2 \, dx}{1 + x^4} = \frac{\pi}{\sqrt2}$.
3. Show that $\int_0^{\infty} \frac{dx}{1 + x^6} = \frac{\pi}{3}$.
:::

::: exercise exr:res-principal-values {level=1}
1. Show that $\operatorname{PV} \int_{-\infty}^{\infty} \frac{x^3 \, dx}{1 + x^4} = 0$, and that the improper integral diverges.
2. Compute $\operatorname{PV} \int_{-1}^{2} \frac{dx}{x}$.
3. Compute $\operatorname{PV} \int_{0}^{3} \frac{dx}{x - 1}$.
:::

::: exercise exr:res-x-sin-x {level=2}
1. Show that $\int_{-\infty}^{\infty} \frac{x \sin x}{x^2 + 1} \, dx = \frac{\pi}{e}$.
2. Explain why the arc estimate of @prop:res-arc-estimate is not enough here, and Jordan's lemma is.
3. Compute $\int_{-\infty}^{\infty} \frac{\cos x}{x^2 + 4} \, dx$.
:::

::: exercise exr:res-cube-root {level=2}
1. Reduce $\int_0^\infty \frac{x^{1/3}}{1 + x^2} \, dx$ to @prop:res-keyhole by the substitution $t = x^2$, and show that its value is $\frac{\pi}{\sqrt3}$.
2. Compute the same integral with a keyhole contour and the function $\frac{z^{1/3}}{1 + z^2}$, with the branch of @eq:res-two-edges.
:::

::: exercise exr:res-sum-n2-plus-1 {level=2}
1. Show that $\sum_{n=1}^{\infty} \frac{1}{n^2 + 1} = \frac{\pi \coth \pi - 1}{2} \approx 1.0767$.
2. Let $b \to 0$ in @eq:res-sum-b, with the terms $n = 0$ removed, and recover @prop:res-basel.
3. Use @thm:res-series-sum to show that $\sum_{n=1}^{\infty} \frac{1}{4n^2 - 1} = \frac12$, and check the value by partial fractions.
:::

::: exercise exr:res-rational-sum-zero {level=2}
Let $P$ be a polynomial of degree $n \ge 2$ with the leading coefficient $c$ and the simple zeros $z_1, \dots, z_n$.

1. Show that $\sum_{k=1}^{n} \frac{1}{P'(z_k)} = 0$, with @thm:res-sphere-sum.
2. Show that $\sum_{k=1}^{n} \frac{z_k^{n-1}}{P'(z_k)} = \frac{1}{c}$.
3. Check both identities for $P(z) = z^2 - 1$ and for $P(z) = z^3 - 1$.
:::

::: exercise exr:res-sector-cubic {level=2}
1. Integrate $\frac{1}{1 + z^3}$ around the sector with the sides $[0, R]$ and $[0, R e^{2\pi i/3}]$, and show that the arc integral tends to $0$.
2. Deduce that $\int_0^\infty \frac{dx}{1 + x^3} = \frac{2\pi}{3\sqrt3}$.
3. Find the value of $\int_{-\infty}^{\infty} \frac{dx}{1 + |x|^3}$.
:::

::: exercise exr:res-prove-residue-theorem {level=3}
This exercise gives a second proof of @thm:res-residue-theorem with small circles. Keep its notation.

1. Choose $r > 0$ such that the closed discs $\bar D(a_j, r)$ lie in $U$, do not meet $\Gamma^*$ and do not meet each other. Let $\Gamma_0 = \Gamma - \sum_j n(\Gamma, a_j) \, C(a_j, r)$. Show that $n(\Gamma_0, w) = 0$ for each $w \notin U \setminus S$.
2. Apply @thm:cint-general to $f$ on $U \setminus S$ and the cycle $\Gamma_0$.
3. Deduce @eq:res-residue-theorem from @eq:res-residue-integral.
:::

::: exercise exr:res-prove-jordan {level=3}
1. Prove @eq:res-sine-chord from the concavity of the sine on $[0, \frac{\pi}{2}]$.
2. Prove that $\int_0^\pi e^{-R \sin \theta} \, d\theta < \frac{\pi}{R}$ for $R > 0$.
3. State and prove the form of @thm:res-jordan-lemma for $a < 0$, with the lower half of $C(0, R)$.
:::

::: exercise exr:res-prove-keyhole {level=3}
Let $0 < a < 1$, and let $R$ be a rational function with no poles on $[0, \infty)$ and $|R(z)| \le K/|z|$ for large $|z|$.

1. Prove that
$$ \int_0^\infty x^{a-1} R(x) \, dx = \frac{2\pi i}{1 - e^{2\pi i a}} \sum_{b} \operatorname{Res}\big( z^{a-1} R(z), b \big) , $$
where $b$ runs over the poles of $R$ and $z^{a-1}$ is the branch of @eq:res-two-edges.
2. Explain the limit $\delta \to 0$ of @fig:res-keyhole: why do the integrals along the two edges converge?
3. Apply part 1 to $R(z) = \frac{1}{(1 + z)^2}$, and show that the value is $\frac{(1 - a)\pi}{\sin \pi a}$.
:::

::: exercise exr:res-zeta-four {level=3}
1. Derive @eq:res-cot-series from the series of $\sin$ and $\cos$.
2. Find the residue of $\frac{\pi \cot \pi z}{z^4}$ at $0$.
3. Deduce that $\sum_{n=1}^{\infty} \frac{1}{n^4} = \frac{\pi^4}{90}$.
:::

::: exercise exr:res-small-arc {level=3}
1. Let $f$ have a simple pole at $c$ with the residue $b$, and let $A_\varepsilon(t) = c + \varepsilon e^{it}$ for $\theta_0 \le t \le \theta_0 + \alpha$. Show that $\int_{A_\varepsilon} f \, dz \to i \alpha b$ as $\varepsilon \to 0$.
2. Let $P/Q$ have $\deg Q \ge \deg P + 2$, and let the real zeros of $Q$ be simple. Show that
$$ \operatorname{PV} \int_{-\infty}^{\infty} \frac{P(x)}{Q(x)} \, dx = 2\pi i \sum_{\operatorname{Im} a > 0} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) + \pi i \sum_{a \in \mathbb{R}} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) , $$
with the principal value taken at each real zero.
3. Show that $\operatorname{PV} \int_{-\infty}^{\infty} \frac{dx}{(x - 1)(x^2 + 1)} = -\frac{\pi}{2}$, and check the value by partial fractions.
:::

::: exercise exr:res-gamma-reflection {level=4 source=steinshakarchi2003}
Let $0 < a < 1$, and let $\Gamma$ be the [[gamma-function]].

1. Write $\Gamma(a) \Gamma(1 - a)$ as a double integral over $(0, \infty)^2$, and substitute $s = tx$ in the inner integral.
2. Show that $\Gamma(a) \Gamma(1 - a) = \int_0^\infty \frac{x^{a-1}}{1 + x} \, dx$, and deduce $\Gamma(a) \Gamma(1 - a) = \frac{\pi}{\sin \pi a}$ from @prop:res-keyhole.
3. Deduce $\Gamma(\frac12) = \sqrt\pi$, and compare with @thm:gaussian-integral.
:::

::: exercise exr:res-mitrinovic {level=4 source=mitrinovic1984}
This exercise follows two methods of [@mitrinovic1984].

1. Show that $|\frac{1}{\sin \pi z}| \le 1$ on the squares $C_N$ of @sec:res-sums. Prove that $\sum_{n \in \mathbb{Z}} (-1)^n f(n) = -\sum_j \operatorname{Res}\big( \frac{\pi f(z)}{\sin \pi z}, a_j \big)$ for $f$ as in @thm:res-series-sum with no poles at the integers.
2. Deduce that $\sum_{n \in \mathbb{Z}} \frac{(-1)^n}{n^2 + 1} = \frac{\pi}{\sinh \pi}$.
3. Integrate $\frac{(\log z)^2}{(z + 1)(z + 2)}$ along a keyhole contour, with $0 < \arg z < 2\pi$. Show that $\int_0^\infty \frac{dx}{(x + 1)(x + 2)} = \ln 2$ and $\int_0^\infty \frac{\ln x \, dx}{(x + 1)(x + 2)} = \frac{(\ln 2)^2}{2}$.
:::

::: exercise exr:res-quadrature-compute {level=2 compute=true}
Use the program of @alg:res-numeric.

1. Compute the residue of $\frac{1}{1 + z^4}$ at $e^{i\pi/4}$ with $\rho = \frac12$ and $N = 4, 8, 16, 32$, and record the errors.
2. Compute $\int_{-L}^{L} \frac{\cos x}{1 + x^2} \, dx$ by Simpson's rule for $L = 10, 100, 1000$, and compare with $\frac{\pi}{e}$. Explain the size of the error from $\int_L^\infty \frac{\cos x}{x^2} \, dx$.
3. Check @eq:res-sum-b for $b = \frac12, 1, 2$ with partial sums of the series, and estimate the error of a partial sum.
:::

::: exercise exr:res-lean {level=2 lean=true}
Mathlib states @prop:res-basel as `hasSum_zeta_two : HasSum (fun n : ℕ => 1 / (n : ℝ) ^ 2) (π ^ 2 / 6)`.

1. Why does the term $n = 0$ not change the sum in this statement?
2. Use the lemma to prove that `∑' n : ℕ, 1 / (n : ℝ) ^ 2 = π ^ 2 / 6`.
3. Prove the form with $n + 1$ in place of $n$, which starts the sum at $1$.
:::

::: lean exr:res-lean
:::
