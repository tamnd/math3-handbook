---
title: Branch cuts
---

Integrals such as $\int_0^\infty \frac{x^{a-1}}{1 + x} \, dx$ with a non-integer $a$ lead to the power $z^{a-1}$, which is holomorphic only on a cut plane. The cut is where the integral lives, and the values of the power on its two edges differ by a constant factor.

## Powers on the cut plane

Let $\log$ be the branch of the logarithm on $\mathbb{C} \setminus [0, \infty)$ with $0 < \arg z < 2\pi$ (@def:cps-branch-log), so that $\log z = \ln |z| + i \arg z$. Let $z^{a-1} = e^{(a-1) \log z}$ on the same set (@def:cps-power). For $x > 0$ the limits from the two sides of the cut are
$$ \lim_{y \to 0^+} (x + iy)^{a-1} = x^{a-1} , \qquad \lim_{y \to 0^-} (x + iy)^{a-1} = x^{a-1} e^{2\pi i (a - 1)} = x^{a-1} e^{2\pi i a} , $$ {#eq:res-two-edges}
since $\arg z \to 0$ from above and $\arg z \to 2\pi$ from below.

The **keyhole contour** runs along the upper edge of the cut from $\varepsilon$ to $R$, once counterclockwise around $C(0, R)$, back along the lower edge from $R$ to $\varepsilon$, and once clockwise around $C(0, \varepsilon)$. @fig:res-keyhole shows it with a small gap of width $2\delta$ between the edges. For $\delta > 0$ it is a closed curve in the cut plane. The power is continuous up to each edge from its own side, so as $\delta \to 0$ the integrals along the two edges tend to integrals over $[\varepsilon, R]$ with the two limits of @eq:res-two-edges. The curve has the index $1$ about each point with $\varepsilon < |z| < R$ off the cut.

::: figure fig:res-keyhole {fig=n5-res-keyhole width=0.5}
The keyhole contour with $\varepsilon = 0.35$, $R = 2$ and a gap of width $2\delta = 0.16$ around the cut $[0, \infty)$, and the pole $-1$ of $\frac{z^{a-1}}{1 + z}$. On the upper edge $z^{a-1}$ is close to $x^{a-1}$, and on the lower edge it is close to $x^{a-1} e^{2\pi i a}$.
:::

::: proposition prop:res-keyhole (A beta integral) {lean="none: needs a change of variables in an improper integral from the beta function of Mathlib; the proof is long"}
For $0 < a < 1$,
$$ \int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{\pi}{\sin \pi a} . $$ {#eq:res-keyhole}
:::

::: proof
The integral converges, since the integrand behaves like $x^{a-1}$ at $0$ and like $x^{a-2}$ at $\infty$. Let $f(z) = \frac{z^{a-1}}{1 + z}$ and $0 < \varepsilon < 1 < R$. The only pole is $-1 = e^{i\pi}$, with the residue $e^{i\pi(a-1)} = -e^{i\pi a}$ by @prop:res-simple-pole. The residue theorem and the limit $\delta \to 0$ give
$$ \big( 1 - e^{2\pi i a} \big) \int_\varepsilon^R \frac{x^{a-1}}{1 + x} \, dx + \oint_{C(0, R)} f \, dz - \oint_{C(0, \varepsilon)} f \, dz = -2\pi i \, e^{i\pi a} . $$
On $C(0, R)$, $|f| \le \frac{R^{a-1}}{R - 1}$, so the integral is at most $\frac{2\pi R^a}{R - 1} \to 0$, since $a < 1$. On $C(0, \varepsilon)$, $|f| \le \frac{\varepsilon^{a-1}}{1 - \varepsilon}$, so the integral is at most $\frac{2\pi \varepsilon^a}{1 - \varepsilon} \to 0$, since $a > 0$. Hence
$$ \int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{-2\pi i \, e^{i\pi a}}{1 - e^{2\pi i a}} = \frac{-2\pi i}{e^{-i\pi a} - e^{i\pi a}} = \frac{-2\pi i}{-2i \sin \pi a} = \frac{\pi}{\sin \pi a} . $$
:::

For $a = \frac12$ the value is $\pi$, which the substitution $x = t^2$ confirms: $\int_0^\infty \frac{2 \, dt}{1 + t^2} = \pi$. The same integral is $\Gamma(a) \Gamma(1 - a)$ for the [[gamma-function]] of N1 (@def:gamma-function), which gives the reflection formula $\Gamma(a) \Gamma(1 - a) = \frac{\pi}{\sin \pi a}$ of Chapter 12. @exr:res-gamma-reflection proves this.

The same method works for $\int_0^\infty x^{a-1} R(x) \, dx$ with a rational $R$ that has no poles on $[0, \infty)$, when the integral converges. The answer is $\frac{2\pi i}{1 - e^{2\pi i a}}$ times the sum of the residues of $z^{a-1} R(z)$ (@exr:res-prove-keyhole).

## Logarithms

A logarithm in the integrand gives a different jump, and a second unknown integral often appears with it. One contour then gives two integrals.

::: example ex:res-log-integral (The integral of $\ln x/(1 + x^2)$)
We compute $I = \int_0^\infty \frac{\ln x}{1 + x^2} \, dx$. Let $\log$ be the branch on $\mathbb{C}$ minus the negative imaginary axis, with $-\frac{\pi}{2} < \arg z < \frac{3\pi}{2}$. For $x > 0$ it gives $\log x = \ln x$ and $\log(-x) = \ln x + i\pi$. Integrate $f(z) = \frac{\log z}{1 + z^2}$ along the indented contour of @fig:res-indented. The only pole inside is $i$, with the residue $\frac{\log i}{2i} = \frac{i\pi/2}{2i} = \frac{\pi}{4}$. The two segments together give
$$ \int_\varepsilon^R \frac{\ln x}{1 + x^2} \, dx + \int_\varepsilon^R \frac{\ln x + i\pi}{1 + x^2} \, dx = \int_\varepsilon^R \frac{2\ln x + i\pi}{1 + x^2} \, dx . $$
On $S_R$, $|f| \le \frac{\ln R + 3\pi/2}{R^2 - 1}$, and the arc of length $\pi R$ gives a term that tends to $0$. On the small half circle, $|f| \le \frac{|\ln \varepsilon| + 3\pi/2}{1 - \varepsilon^2}$, and the length $\pi \varepsilon$ makes this term tend to $0$ too. So
$$ \int_0^\infty \frac{2 \ln x + i\pi}{1 + x^2} \, dx = 2\pi i \cdot \frac{\pi}{4} = \frac{i\pi^2}{2} . $$
The real parts give $2I = 0$. The imaginary parts give $\pi \int_0^\infty \frac{dx}{1 + x^2} = \frac{\pi^2}{2}$, the known value $\frac{\pi}{2}$ of the second integral.
:::

The value $I = 0$ also follows from the substitution $x \mapsto \frac1x$, which maps $I$ to $-I$. The contour method extends to cases where no such symmetry exists, such as $\int_0^\infty \frac{\ln x}{(x + 1)(x + 2)} \, dx$ in @exr:res-mitrinovic.

::: check chk:res-branch
1. With the branch of @eq:res-two-edges, compute $i^{1/2}$, and the limit of $z^{1/2}$ at $4$ from below the cut.
2. Why does @prop:res-keyhole need $0 < a < 1$?
3. Give the value of @eq:res-keyhole for $a = \frac13$.
:::
