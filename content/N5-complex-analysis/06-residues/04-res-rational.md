---
title: Rational functions on the line
---

An integral over the whole real line is the limit of integrals over $[-R, R]$. The segment is not closed, so we close it with the upper half of the circle $C(0, R)$,
$$ S_R(t) = R e^{it} , \qquad 0 \le t \le \pi . $$
The closed curve $\Gamma_R = [-R, R] + S_R$ runs once counterclockwise around the half disc $\{|z| < R, \operatorname{Im} z > 0\}$, as in @fig:res-opening. Its index is $1$ about each point of the half disc and $0$ about each point outside the closed half disc. If the integral over $S_R$ tends to $0$, the residues in the upper half plane give the integral over the line.

## The arc estimate

::: proposition prop:res-arc-estimate (The integral over a large half circle)
Let $f$ be continuous on $S_R$ for all large $R$, and let $M(R) = \max_{S_R} |f|$. If $R M(R) \to 0$ as $R \to \infty$, then $\int_{S_R} f(z) \, dz \to 0$.
:::

::: proof
The length of $S_R$ is $\pi R$. By the [[length-estimate]] (@thm:cint-estimate), $\big| \int_{S_R} f \, dz \big| \le \pi R M(R)$.
:::

::: lean prop:res-arc-estimate
:::

@fig:res-half-circle compares this bound with the true size of the integral for $f(z) = \frac{1}{1 + z^4}$. On $S_R$ with $R > 1$ we have $|1 + z^4| \ge R^4 - 1$, so $M(R) \le \frac{1}{R^4 - 1}$, and the bound $\frac{\pi R}{R^4 - 1}$ falls like $R^{-3}$.

::: figure fig:res-half-circle {fig=n5-res-half-circle width=0.6}
For $f(z) = \frac{1}{1 + z^4}$, the bound $\frac{\pi R}{R^4 - 1}$ of @prop:res-arc-estimate (upper curve) and the modulus of $\int_{S_R} f \, dz$ (lower curve), for $1.5 \le R \le 6$, on a logarithmic scale. At $R = 2$ the bound is $0.419$ and the integral has the modulus $0.081$. Both fall like $R^{-3}$.
:::

## Rational functions

::: proposition prop:res-rational (Integrals of rational functions) {lean="none: rests on thm:res-residue-theorem"}
Let $P$ and $Q$ be polynomials with $\deg Q \ge \deg P + 2$, and let $Q$ have no real zeros. Then
$$ \int_{-\infty}^{\infty} \frac{P(x)}{Q(x)} \, dx = 2\pi i \sum_{\operatorname{Im} a > 0} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) , $$ {#eq:res-rational}
where the sum runs over the zeros of $Q$ in the upper half plane.
:::

::: proof
For large $|x|$ the integrand is bounded by $K/x^2$, so the [[improper-integral]] converges absolutely (@prop:improper-comparison), and it is the limit of $\int_{-R}^{R}$. Take $R$ larger than the moduli of all zeros of $Q$. By @eq:res-inside,
$$ \int_{-R}^{R} \frac{P(x)}{Q(x)} \, dx + \int_{S_R} \frac{P(z)}{Q(z)} \, dz = 2\pi i \sum_{\operatorname{Im} a > 0} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) . $$
On $S_R$, $|P/Q| \le K/R^2$ for large $R$, so $R M(R) \to 0$, and the second integral tends to $0$ by @prop:res-arc-estimate. Let $R \to \infty$.
:::

::: example ex:res-quartic-integral (The integral of $1/(1 + x^4)$)
The zeros of $1 + z^4$ in the upper half plane are $a_0 = e^{i\pi/4}$ and $a_1 = e^{3i\pi/4}$, with the residues $-\frac{a_0}{4}$ and $-\frac{a_1}{4}$ (@ex:res-quartic). Here $a_0 + a_1 = i\sqrt2$, and so
$$ \int_{-\infty}^{\infty} \frac{dx}{1 + x^4} = 2\pi i \Big( -\frac{i\sqrt2}{4} \Big) = \frac{\pi}{\sqrt2} \approx 2.2214 . $$
The integrand is even, so $\int_0^\infty \frac{dx}{1 + x^4} = \frac{\pi}{2\sqrt2}$. In N1 this integral needs a decomposition into partial fractions with two quadratic factors.
:::

::: example ex:res-two-quadratics (Two quadratic factors)
Let $f(z) = \frac{1}{(z^2 + 1)(z^2 + 4)}$. The poles in the upper half plane are $i$ and $2i$, and both are simple. By @eq:res-simple-pole,
$$ \operatorname{Res}(f, i) = \frac{1}{2i \cdot 3} = \frac{1}{6i} , \qquad \operatorname{Res}(f, 2i) = \frac{1}{(-3) \cdot 4i} = -\frac{1}{12i} . $$
The sum is $\frac{1}{12i}$, and @eq:res-rational gives $\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)(x^2 + 4)} = \frac{2\pi i}{12i} = \frac{\pi}{6}$. As a check, $\frac{1}{(x^2 + 1)(x^2 + 4)} = \frac13 \big( \frac{1}{x^2 + 1} - \frac{1}{x^2 + 4} \big)$, and the two integrals are $\pi$ and $\frac{\pi}{2}$, so the value is $\frac13 \cdot \frac{\pi}{2} = \frac{\pi}{6}$.
:::

The answer is real, as it must be. The poles of a real rational function come in conjugate pairs, and the residues at $a$ and $\bar a$ are conjugate. So the lower half plane would give the same value, with the curve closed below and run clockwise.

## Principal values

::: definition def:res-principal-value (Cauchy principal value)
1. Let $f$ be continuous on $\mathbb{R}$. Its principal value on $\mathbb{R}$ is
$$ \operatorname{PV} \int_{-\infty}^{\infty} f(x) \, dx = \lim_{R \to \infty} \int_{-R}^{R} f(x) \, dx , $$
if the limit exists.
2. Let $f$ be continuous on $[a, b]$ except at a point $c \in (a, b)$. Its principal value on $[a, b]$ is
$$ \operatorname{PV} \int_a^b f(x) \, dx = \lim_{\varepsilon \to 0^+} \Big( \int_a^{c - \varepsilon} f(x) \, dx + \int_{c + \varepsilon}^{b} f(x) \, dx \Big) , $$
if the limit exists.
:::

::: lean def:res-principal-value
:::

Both are a **Cauchy principal value**. An improper integral in the sense of N1 (@def:improper-integral) lets the two ends move independently. If it converges, the principal value exists and has the same value. The converse is false. The function $\frac{x}{1 + x^2}$ is odd, so $\int_{-R}^{R} = 0$ and the principal value is $0$, but $\int_0^R \frac{x \, dx}{1 + x^2} = \frac12 \ln(1 + R^2) \to \infty$. In the same way, $\operatorname{PV} \int_{-1}^{1} \frac{dx}{x} = 0$, while $\int_0^1 \frac{dx}{x}$ diverges.

Contour integrals over $\Gamma_R$ use symmetric intervals $[-R, R]$, so they compute principal values. When the integrand decays only like $\frac1x$, the half circle no longer gives $0$.

::: example ex:res-pv-arc (An arc that does not vanish)
Let $f(z) = \frac{z}{1 + z^2}$. Its residue at $i$ is $\frac{i}{2i} = \frac12$, so $\int_{-R}^{R} f \, dx + \int_{S_R} f \, dz = \pi i$ for $R > 1$. On $S_R$ we write $f(z) = \frac1z - \frac{1}{z(1 + z^2)}$. The first term gives $\int_0^\pi i \, dt = \pi i$, and the second term gives at most $\frac{\pi R}{R(R^2 - 1)} \to 0$. So $\operatorname{PV} \int_{-\infty}^{\infty} \frac{x \, dx}{1 + x^2} = \pi i - \pi i = 0$, as above.
:::

## Checking a value

A value computed with residues can be checked by direct quadrature, and a residue can itself be computed numerically. By @eq:res-residue-integral, the residue is an integral over a small circle, which the trapezoid rule of @alg:cint-trapezoid computes with an error that falls geometrically in the number of points. The radius $\rho$ must be smaller than the distance from the pole to the other singularities.

::: algorithm alg:res-numeric (Real integrals by residues and by quadrature)
1. given $f$, its poles $a_1, \dots, a_k$ in the upper half plane, a radius $\rho$ and a number $N$ of points
2. for $j = 1, \dots, k$
3. | set $r_j = \frac{1}{N} \sum_{m=0}^{N-1} f(a_j + w_m) \, w_m$ with $w_m = \rho e^{2\pi i m/N}$
4. set $I_{\mathrm{res}} = 2\pi i \, (r_1 + \dots + r_k)$
5. given $L$ and a number $n$ of steps, set $I_{\mathrm{quad}}$ to the Simpson sum for $\int_{-L}^{L} f$
6. return $I_{\mathrm{res}}$ and $I_{\mathrm{quad}}$
:::

Step 3 is the residue by the trapezoid rule.

```go file=examples/N5/residues/residues.go region=residue
var s complex128
for k := 0; k < n; k++ {
    w := cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(n))
    s += f(a+w) * w
}
return s / complex(float64(n), 0)
```

For $\frac{1}{1 + z^4}$ with $\rho = \frac12$ and $N = 32$, the two residues are correct to more than $10^{-9}$, and $I_{\mathrm{res}}$ agrees with $\frac{\pi}{\sqrt2}$. The Simpson sum on $[-100, 100]$ misses the two tails, which together are about $\frac{2}{3L^3} \approx 6.7 \cdot 10^{-7}$. The tests of the package check both numbers, and @exr:res-quadrature-compute asks for such runs.

::: check chk:res-rational
1. Compute $\int_{-\infty}^{\infty} \frac{dx}{x^2 + 4}$ with @prop:res-rational.
2. Why does @prop:res-rational not apply to $\frac{x^2}{1 + x^2}$?
3. Compute $\operatorname{PV} \int_{-2}^{1} \frac{dx}{x}$.
:::
