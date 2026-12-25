---
title: Holomorphic functions are analytic
---

Chapter 2 showed that a power series is holomorphic in its disc of convergence (@thm:cps-holomorphic). Cauchy's formula gives the converse. A holomorphic function is a power series near each point, and the series converges on the largest disc about the point that lies in the domain.

## The Taylor series

The idea is to expand the weight $1/(\zeta - z)$ of @eq:cif-formula as a geometric series in $z - a$. For $|z - a| < |\zeta - a|$,
$$ \frac{1}{\zeta - z} = \frac{1}{(\zeta - a) - (z - a)} = \frac{1}{\zeta - a} \cdot \frac{1}{1 - \frac{z - a}{\zeta - a}} = \sum_{n = 0}^{\infty} \frac{(z - a)^n}{(\zeta - a)^{n + 1}} . $$ {#eq:cif-geometric}

::: theorem thm:cif-analytic (Holomorphic functions are analytic)
Let $f$ be holomorphic on an open set $U$, and let $D(a, R) \subseteq U$ with $0 < R \le \infty$. Then
$$ f(z) = \sum_{n = 0}^{\infty} a_n (z - a)^n \quad \text{for } |z - a| < R, \qquad a_n = \frac{1}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{(\zeta - a)^{n + 1}} \, d\zeta , $$ {#eq:cif-coefficients}
where $r$ is any radius with $0 < r < R$. The coefficients do not depend on $r$, and $a_n = f^{(n)}(a)/n!$.
:::

::: proof
Fix $z$ with $|z - a| < R$ and choose $r$ with $|z - a| < r < R$. The closed disc $\bar D(a, r)$ lies in $U$, so @eq:cif-formula holds. For $\zeta$ on $C(a, r)$ put $q = |z - a|/r < 1$. The $n$-th term of @eq:cif-geometric times $f(\zeta)$ has modulus at most $M q^n / r$, where $M$ is the largest value of $|f|$ on the circle. By the M-test (@prop:cps-m-test) the series converges uniformly in $\zeta$ on the circle. So it can be integrated term by term (@prop:cint-uniform-limit):
$$ f(z) = \frac{1}{2\pi i} \oint_{C(a, r)} \sum_{n = 0}^{\infty} \frac{f(\zeta) (z - a)^n}{(\zeta - a)^{n + 1}} \, d\zeta = \sum_{n = 0}^{\infty} a_n(r) (z - a)^n , $$
with $a_n(r)$ the integral of @eq:cif-coefficients over $C(a, r)$. So on $D(a, r)$ the function $f$ is the sum of a power series, and by @prop:cps-coefficients its coefficients are $a_n(r) = f^{(n)}(a)/n!$. This does not depend on $r$, so one series serves for all $z$ in $D(a, R)$.
:::

::: lean thm:cif-analytic
:::

This is the theorem that makes complex analysis different from real analysis. For a real function, a derivative at each point does not give a second derivative, and even a function with all derivatives need not be the sum of its Taylor series (@ex:ps-flat). For a complex function, one complex derivative at each point of an open set gives all of them.

::: corollary cor:cif-smooth (Derivatives of all orders)
A holomorphic function on an open set $U$ has complex derivatives of all orders on $U$, and each of them is holomorphic. Its real and imaginary parts have continuous partial derivatives of all orders, and they are harmonic.
:::

::: proof
Near each point $f$ is a power series, and a power series has derivatives of all orders in its disc (@cor:cps-smooth). The partial derivatives of $u$ and $v$ come from $f' = u_x + i v_x = v_y - i u_y$ by @thm:hol-cauchy-riemann, applied again to $f'$, $f''$ and so on. So all of them are continuous, and @cor:hol-harmonic-parts applies without its extra hypothesis.
:::

::: lean cor:cif-smooth
:::

So the words holomorphic and analytic name the same functions on open sets. One direction is @cor:cps-analytic-holomorphic, and the other is @thm:cif-analytic.

## The formula for derivatives

The coefficient formula @eq:cif-coefficients gives $f^{(n)}(a)$ as an integral over a circle about $a$. The same argument, with the expansion about $z$ in place of $a$, gives a formula for points that are not the centre.

::: theorem thm:cif-derivative-formula (Cauchy's formula for derivatives)
Let $f$ be holomorphic on an open set that contains $\bar D(a, r)$. Then for each $n \ge 0$ and each $z$ with $|z - a| < r$,
$$ f^{(n)}(z) = \frac{n!}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{(\zeta - z)^{n + 1}} \, d\zeta . $$ {#eq:cif-derivatives}
:::

::: proof
Let $F(z)$ be the right side of @eq:cif-formula. For $n = 0$ the statement is @thm:cif-integral-formula. The difference quotient of the integral is
$$ \frac{F(z + h) - F(z)}{h} = \frac{1}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{(\zeta - z - h)(\zeta - z)} \, d\zeta . $$
As $h \to 0$ the integrand converges uniformly on the circle to $f(\zeta)/(\zeta - z)^2$, since $|\zeta - z|$ stays at least $r - |z - a| > 0$. So $f'(z)$ is the integral with the square, by @prop:cint-uniform-limit. The same step, applied to the integral with the power $n + 1$, gives the next derivative with the factor $n + 1$, and induction on $n$ completes the proof.
:::

::: lean thm:cif-derivative-formula
:::

The formula can be read in two ways. It computes derivatives from values on a circle, and it computes integrals from derivatives. For example,
$$ \oint_{|\zeta| = 1} \frac{e^{\zeta}}{\zeta^3} \, d\zeta = \frac{2\pi i}{2!} \, \frac{d^2}{d\zeta^2} e^\zeta \Big|_{\zeta = 0} = \pi i , \qquad \oint_{|\zeta| = 2} \frac{\sin \zeta}{(\zeta - 1)^2} \, d\zeta = 2\pi i \cos 1 . $$

## The radius of the Taylor series

@thm:cif-analytic gives a lower bound for the radius of convergence of the Taylor series about $a$: it is at least the radius of the largest disc about $a$ inside $U$. When $U \neq \mathbb{C}$ this is the distance from $a$ to the complement of $U$. For an entire function the radius is $\infty$, so the series of $e^z$, $\sin z$ and every polynomial converge on all of $\mathbb{C}$.

::: example ex:cif-radius (Why the series of $1/(1 + x^2)$ stops at $1$)
On the real line $f(x) = 1/(1 + x^2)$ has derivatives of all orders, and nothing in its graph shows a problem at $|x| = 1$. Yet its series $\sum_n (-1)^n x^{2n}$ about $0$ has the radius $1$. In the complex plane the reason is plain. The function $1/(1 + z^2)$ is holomorphic on $\mathbb{C} \setminus \{i, -i\}$, and $|\pm i| = 1$. The series cannot converge on a larger disc, since a power series is bounded on smaller closed discs, while $|f(z)| \to \infty$ as $z \to i$. About $a = 1.5$ the radius is $|1.5 - i| = \sqrt{3.25} \approx 1.80$.
:::

@fig:cif-taylor-disc shows the two discs. The same reasoning gives the exact radius in many cases: if $f$ is holomorphic on $D(a, R)$ and unbounded near some point of the circle $C(a, R)$, the radius of its series about $a$ is exactly $R$.

::: figure fig:cif-taylor-disc {fig=n5-cif-taylor-disc width=0.55}
The function $1/(1 + z^2)$ is holomorphic off the two points $\pm i$, drawn as holes. The largest disc about $0$ in the region has the radius $1$, and the largest disc about $1.5$, shaded, has the radius $\sqrt{3.25} \approx 1.80$. These are the radii of the two Taylor series.
:::

::: check chk:cif-taylor
1. Find the radius of convergence of the Taylor series of $\frac{1}{z^2 - 3z + 2}$ about $0$, about $3i$ and about $1.5$.
2. Compute $\oint_{|\zeta| = 1} \frac{\cos \zeta}{\zeta^5} \, d\zeta$.
3. The function $|x|^3$ on $\mathbb{R}$ has two continuous derivatives. Explain why no holomorphic function on a disc $D(0, r)$ agrees with it on the interval $(-r, r)$.
:::
