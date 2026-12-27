---
title: The second solution
---

## Complex order and complex argument

N4 defines $J_\nu(x)$ for real $\nu$ and $x > 0$. For the integrals of this chapter we need complex $\nu$ and complex $z$. Let
$$ G_\nu(w) = \sum_{m=0}^{\infty} \frac{(-1)^m}{m! \, \Gamma(\nu + m + 1)} \Big( \frac w4 \Big)^m , \qquad J_\nu(z) = \Big( \frac z2 \Big)^\nu G_\nu(z^2) , $$ {#eq:bsfn-series}
where $1/\Gamma$ is the entire function with the zeros $0, -1, -2, \dots$, and $z$ is in the slit plane. The power is $(z/2)^\nu = e^{\nu \operatorname{Log}(z/2)}$. For real $\nu$ and $z > 0$ this is the function of @def:frob-bessel.

*The series converges fast.* Let $|\nu| \le R$. For $j \ge 2R$ we have $|\nu + j| \ge j - R \ge \frac j2$. With $\Gamma(\nu + m + 1) = (\nu + m)(\nu + m - 1) \cdots \Gamma(\nu + N + 1)$ for a fixed $N \ge 2R$ we get a constant $C$, which depends only on $R$, with
$$ \Big| \frac{1}{\Gamma(\nu + m + 1)} \Big| \le C \, \frac{2^m}{m!} \qquad (|\nu| \le R , \; m \ge 0) . $$ {#eq:bsfn-gamma-bound}
So the terms of $G_\nu(w)$ are at most $C (|w|/2)^m/(m!)^2$ in modulus. The series converges uniformly for $|\nu| \le R$ and $|w| \le R$. By @cor:cif-series $G_\nu(w)$ is an entire function of $w$ for fixed $\nu$, and an entire function of $\nu$ for fixed $w$. It is also continuous in the pair $(\nu, w)$.

*The formulas of N4 hold for complex $\nu$ and $z$.* Take one of the formulas
$$ \big( z^\nu J_\nu \big)' = z^\nu J_{\nu - 1} , \qquad \big( z^{-\nu} J_\nu \big)' = - z^{-\nu} J_{\nu + 1} , $$ {#eq:bsfn-derivative}
$$ J_{\nu - 1} + J_{\nu + 1} = \frac{2\nu}{z} J_\nu , \qquad J_{\nu - 1} - J_{\nu + 1} = 2 J_\nu' , $$ {#eq:bsfn-three-term}
$$ z^2 J_\nu'' + z J_\nu' + (z^2 - \nu^2) J_\nu = 0 . $$ {#eq:bsfn-equation}
N4 proves it for real $\nu$ and $z = x > 0$ (@prop:frob-bessel-recurrence, @thm:frob-bessel-series). For fixed $x$ both sides are entire functions of $\nu$: the derivative in $z$ may be taken term by term, and the new series converges in the same way. By the [[identity-theorem]] (@thm:cif-identity) the formula holds for all complex $\nu$. For fixed $\nu$ both sides are now holomorphic in $z$ on the slit plane and equal for $z > 0$, so they are equal on the slit plane.

For an integer $n$ the function $J_n(z) = (z/2)^n G_n(z^2)$ is entire. It is even for even $n$ and odd for odd $n$. The first $n$ terms of the series of $J_{-n}$ are 0, and as in N4
$$ J_{-n} = (-1)^n J_n , \qquad J_n(-z) = (-1)^n J_n(z) \qquad (n \in \mathbb{Z}) . $$ {#eq:bsfn-minus-n}

## The Wronskian

For two functions let $W(f, g) = f g' - f' g$. Suppose that $f$ and $g$ solve @eq:bsfn-equation with the same $\nu^2$. We multiply the equation of $g$ by $f$ and the equation of $f$ by $g$ and subtract. The result is $z^2 (f g'' - f'' g) + z (f g' - f' g) = 0$, which says $(z \, W(f, g))' = 0$. The slit plane is connected, so
$$ W(f, g) = \frac cz \qquad \text{with a constant } c . $$ {#eq:bsfn-abel}
If $c \ne 0$, then $f$ and $g$ give all solutions. For a third solution $w$ the identity
$$ w \, W(f, g) = W(w, g) \, f + W(f, w) \, g $$
holds for all functions, and each of the three Wronskians is a constant divided by $z$. So $w = \alpha f + \beta g$ with constants $\alpha$ and $\beta$.

::: proposition prop:bsfn-wronskian (The Wronskian of $J_\nu$ and $J_{-\nu}$) {lean="none: Mathlib has the function as Complex.besselJ but no differential equation for it; the tie comes with the Lean file of the volume"}
For each $\nu \in \mathbb{C}$ and $z$ in the slit plane,
$$ W(J_\nu, J_{-\nu})(z) = - \frac{2 \sin \nu\pi}{\pi z} . $$ {#eq:bsfn-wronskian}
:::

::: proof
For an integer $\nu$ both sides are 0, by @eq:bsfn-minus-n. Let $\nu$ be no integer. Both functions solve @eq:bsfn-equation, so $z W = c$ is constant, and we compute it from the limit as $z \to 0$ along $z > 0$. By @eq:bsfn-series and its derivative,
$$ J_{\pm\nu}(z) = \frac{(z/2)^{\pm\nu}}{\Gamma(1 \pm \nu)} \big( 1 + O(z^2) \big) , \qquad z \, J_{\pm\nu}'(z) = \frac{\pm\nu \, (z/2)^{\pm\nu}}{\Gamma(1 \pm \nu)} \big( 1 + O(z^2) \big) . $$
In $z W = J_\nu \cdot z J_{-\nu}' - z J_\nu' \cdot J_{-\nu}$ the powers $(z/2)^\nu$ and $(z/2)^{-\nu}$ cancel, and
$$ c = \frac{-\nu - \nu}{\Gamma(1 + \nu) \, \Gamma(1 - \nu)} = - \frac{2 \nu}{\Gamma(1 + \nu) \, \Gamma(1 - \nu)} . $$
By the reflection formula (@thm:gz-reflection), $\Gamma(1 + \nu) \Gamma(1 - \nu) = \nu \, \Gamma(\nu) \Gamma(1 - \nu) = \frac{\nu\pi}{\sin \nu\pi}$. This gives $c = -\frac{2 \sin \nu\pi}{\pi}$.
:::

So $J_\nu$ and $J_{-\nu}$ give all solutions if $\nu$ is no integer. For an integer they are multiples of each other, and one solution is missing. A combination of the two with a factor $1/\sin \nu\pi$ repairs this.

## Bessel functions of the second kind

::: definition def:bsfn-second (Bessel function of the second kind) {lean="none: Mathlib has no Bessel function of the second kind"}
Let $z$ be in the slit plane. If $\nu$ is no integer, then
$$ Y_\nu(z) = \frac{J_\nu(z) \cos \nu\pi - J_{-\nu}(z)}{\sin \nu\pi} . $$ {#eq:bsfn-second}
For an integer $n$ we put $Y_n(z) = \lim_{\nu \to n} Y_\nu(z)$. The function $Y_\nu$ is the Bessel function of the second kind of order $\nu$.
:::

::: theorem thm:bsfn-second-solution (The second solution) {lean="none: Mathlib has no Bessel function of the second kind"}

1. The limit in @def:bsfn-second exists, and for each $z$ in the slit plane $\nu \mapsto Y_\nu(z)$ is entire.
2. For each $\nu \in \mathbb{C}$ the function $Y_\nu$ is holomorphic on the slit plane and solves @eq:bsfn-equation, and
$$ W(J_\nu, Y_\nu)(z) = \frac{2}{\pi z} . $$ {#eq:bsfn-second-wronskian}
3. For $\nu = 0$ and $z = x > 0$ the function $Y_0$ is the function of @eq:frob-y0.
:::

::: proof
*Part 1.* Fix $z$. The numerator of @eq:bsfn-second is an entire function of $\nu$. At $\nu = n$ it is $(-1)^n J_n(z) - J_{-n}(z) = 0$ by @eq:bsfn-minus-n. The function $\sin \nu\pi$ has simple zeros at the integers and no others. So the quotient has only removable singularities (@prop:cif-factor), and with the limits as values it is entire.

*Part 2.* Let $\nu$ be no integer. Then $Y_\nu$ is a combination of two solutions, so it is a solution. By @prop:bsfn-wronskian
$$ W(J_\nu, Y_\nu) = - \frac{W(J_\nu, J_{-\nu})}{\sin \nu\pi} = \frac{2}{\pi z} . $$
Now let $\nu = n$ be an integer. By part 1 and Cauchy's integral formula in the variable $\nu$ (@thm:cif-integral-formula), for $|\nu - n| < \frac12$
$$ Y_\nu(z) = \frac{1}{2\pi i} \oint_{|\mu - n| = 1/2} \frac{Y_\mu(z)}{\mu - \nu} \, d\mu . $$
On the circle $\sin \mu\pi$ has no zero, so the integrand is continuous in $(\mu, \nu, z)$. Hence $Y_\nu(z)$ is continuous in $(\nu, z)$, also at $\nu = n$. If $\nu_k \to n$ is a sequence of numbers that are not integers, then $Y_{\nu_k} \to Y_n$ uniformly on each compact subset of the slit plane. By @thm:cif-weierstrass $Y_n$ is holomorphic, and the first two derivatives converge too. So the equation @eq:bsfn-equation and the formula @eq:bsfn-second-wronskian pass to the limit.

*Part 3.* We use l'Hospital's rule in the variable $\nu$ at $\nu = 0$. The derivative of the numerator of @eq:bsfn-second is there
$$ \partial_\nu J_\nu \big|_{\nu = 0} - \partial_\nu ( J_{-\nu} ) \big|_{\nu = 0} = 2 \, \partial_\nu J_\nu \big|_{\nu = 0} , $$
and the derivative of $\sin \nu\pi$ is $\pi$. So $Y_0 = \frac2\pi \, \partial_\nu J_\nu |_{\nu = 0}$. The derivative may be taken term by term (@cor:cif-series). With the [[digamma-function]] $\psi = \Gamma'/\Gamma$ and its values $\psi(m + 1) = H_m - \gamma$ (@sec:gmfn-digamma),
$$ \partial_\nu \, \frac{(z/2)^{\nu + 2m}}{\Gamma(\nu + m + 1)} \bigg|_{\nu = 0} = \frac{(z/2)^{2m}}{m!} \Big( \operatorname{Log} \frac z2 + \gamma - H_m \Big) . $$
We multiply by $(-1)^m/m!$ and sum:
$$ Y_0(z) = \frac2\pi \bigg[ \Big( \operatorname{Log} \frac z2 + \gamma \Big) J_0(z) - \sum_{m=1}^{\infty} \frac{(-1)^m H_m}{(m!)^2} \Big( \frac z2 \Big)^{2m} \bigg] . $$ {#eq:bsfn-y0}
For $z = x > 0$ this is @eq:frob-y0 term by term.
:::

@fig:bsfn-first shows the first functions of both kinds. For $x \to 0$ the $Y_n$ go to $-\infty$, and the drum cannot use them.

::: figure fig:bsfn-first {fig=n23-bsfn-first width=1}
Left: $J_0$ (thick) and $J_1$ on $0 \le x \le 15$. Right: $Y_0$ (thick) and $Y_1$ on $0 < x \le 15$, cut off at $-1.2$. The function $Y_0$ goes to $-\infty$ at 0 like $\frac2\pi \ln x$, and $Y_1$ like $-\frac{2}{\pi x}$.
:::

::: remark rem:bsfn-second (Formulas for $Y_\nu$)
1. $Y_\nu$ satisfies @eq:bsfn-derivative and @eq:bsfn-three-term, with $Y$ in place of $J$ everywhere. For the proof take $\nu$ that is no integer. Then $\sin (\nu \pm 1)\pi = -\sin \nu\pi$ and $\cos (\nu \pm 1)\pi = -\cos \nu\pi$. The definition gives
$$ Y_{\nu \pm 1} = \frac{J_{\nu \pm 1} \cos \nu\pi + J_{-\nu \mp 1}}{\sin \nu\pi} . $$
Now @eq:bsfn-three-term for $J_\nu$ and for $J_{-\nu}$ gives both relations for $Y_\nu$. The sum and the difference of the two relations give @eq:bsfn-derivative. For an integer take the limit.
2. For $\nu > 0$ we have $Y_\nu(x) \sim -\frac{\Gamma(\nu)}{\pi} \big( \frac2x \big)^\nu$ as $x \to 0+$. If $\nu$ is no integer, this comes from the term $-J_{-\nu}/\sin \nu\pi$ of @eq:bsfn-second and the reflection formula. For $\nu = 1$ it comes from $Y_1 = -Y_0'$ and @eq:bsfn-y0. For $\nu = n + 1$ it follows by induction from $Y_{n+1} = \frac{2n}{x} Y_n - Y_{n-1}$, because $Y_{n-1}$ is small compared with the first term on the right as $x \to 0+$.
3. For $\nu = \frac12$ the cosine in @eq:bsfn-second is 0, so $Y_{1/2} = -J_{-1/2}$. With @prop:frob-bessel-half
$$ J_{1/2}(z) = \sqrt{\frac{2}{\pi z}} \, \sin z , \qquad Y_{1/2}(z) = - \sqrt{\frac{2}{\pi z}} \, \cos z . $$ {#eq:bsfn-half}
:::

::: example ex:bsfn-wronskian (A test of a table)
The Wronskian is a good test of computed values. By @eq:bsfn-derivative with $\nu = 0$ we have $J_0' = -J_1$ and $Y_0' = -Y_1$. So @eq:bsfn-second-wronskian is
$$ J_1(x) \, Y_0(x) - J_0(x) \, Y_1(x) = \frac{2}{\pi x} . $$
For $x = 1$ a table has $J_0 = 0.765198$, $J_1 = 0.440051$, $Y_0 = 0.088257$ and $Y_1 = -0.781213$. The left side is $0.038838 + 0.597782 = 0.636620$, and $\frac2\pi = 0.636620$.
:::

::: check chk:bsfn-second-solution
1. Find $W(J_\nu, Y_\nu)$ for $\nu = \frac12$ from @eq:bsfn-half, and compare it with @eq:bsfn-second-wronskian.
2. Which solutions of Bessel's equation of order $\nu \ge 0$ are bounded near 0?
3. Show that $J_\nu$ and $Y_\nu$ have no common zero in the slit plane.
:::
