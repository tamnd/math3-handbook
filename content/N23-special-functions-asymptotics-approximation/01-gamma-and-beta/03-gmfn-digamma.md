---
title: The digamma function
---

## The series

Products are hard to differentiate, and sums are easy. The logarithmic derivative turns the product of $\Gamma$ into a sum. By @cor:gz-gamma-no-zeros, $\Gamma$ has no zeros, so the quotient in the next definition is holomorphic.

::: definition def:gmfn-digamma (Digamma function) {lean="none: Mathlib has this as Complex.digamma, and the tie comes with the Lean module of the chapter"}
The **digamma function** is
$$ \psi(z) = \frac{\Gamma'(z)}{\Gamma(z)} , \qquad z \in \mathbb{C} \setminus \{0, -1, -2, \dots\} . $$ {#eq:gmfn-digamma}
Its derivatives $\psi', \psi'', \dots$ are the **polygamma functions**. We write $\psi^{(m)}$ for the derivative of order $m \ge 1$. The first one, $\psi'$, has the name *trigamma function*.
:::

::: theorem thm:gmfn-digamma-series (The series of the digamma function) {lean="none: Mathlib has the recurrence as Complex.digamma_apply_add_one and some values, and not this series"}
Let $z \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$.

1. With Euler's constant $\gamma$,
$$ \psi(z) = -\gamma - \frac1z + \sum_{n=1}^{\infty} \Big( \frac1n - \frac{1}{n + z} \Big) . $$ {#eq:gmfn-digamma-series}
2. For each integer $m \ge 1$,
$$ \psi^{(m)}(z) = (-1)^{m+1} \, m! \sum_{n=0}^{\infty} \frac{1}{(n + z)^{m+1}} . $$ {#eq:gmfn-polygamma}
3. $\psi(z + 1) = \psi(z) + \frac1z$.

The series in 1 and 2 converge absolutely, and uniformly on each compact subset of the domain.
:::

::: proof
*The convergence.* Let $K$ be a compact subset of the domain, and let $|z| \le R$ on $K$. For $n \ge 2R$ and $z \in K$ we have $|n + z| \ge \frac n2$, so
$$ \Big| \frac1n - \frac{1}{n + z} \Big| = \frac{|z|}{n |n + z|} \le \frac{2R}{n^2} , \qquad \frac{1}{|n + z|^{m+1}} \le \frac{2^{m+1}}{n^{m+1}} . $$
The finite number of terms with $n < 2R$ is bounded on $K$. So the M-test (@prop:nsp-m-test) gives the absolute and uniform convergence on $K$.

*The sum.* Let $P_N(z) = z e^{\gamma z} \prod_{n=1}^{N} (1 + \frac zn) e^{-z/n}$. By @eq:gz-weierstrass, $P_N \to 1/\Gamma$ locally uniformly on $\mathbb{C}$, so $P_N' \to (1/\Gamma)'$ by @thm:cif-weierstrass. In the domain $1/\Gamma$ has no zeros, and therefore $P_N'/P_N \to (1/\Gamma)' / (1/\Gamma) = -\psi$. The logarithmic derivative of the finite product is
$$ \frac{P_N'(z)}{P_N(z)} = \frac1z + \gamma + \sum_{n=1}^{N} \Big( \frac{1}{n + z} - \frac1n \Big) . $$
We let $N \to \infty$ and change the sign. This is part 1.

*The derivatives.* A locally uniform limit of holomorphic functions can be differentiated term by term (@thm:cif-weierstrass). The derivative of order $m$ of $-\frac{1}{n + z}$ is $(-1)^{m+1} m! \, (n + z)^{-m-1}$. The term $-\frac1z$ is the term $n = 0$ of @eq:gmfn-polygamma.

*The recurrence.* The derivative of $\Gamma(z + 1) = z \Gamma(z)$ is $\Gamma'(z + 1) = \Gamma(z) + z \Gamma'(z)$. We divide by $\Gamma(z + 1) = z \Gamma(z)$.
:::

It is often useful to put the terms together in another way. Since $\frac{1}{N + 1} \to 0$, the partial sums with $N$ terms in @eq:gmfn-digamma-series show that
$$ \psi(z) + \gamma = \sum_{n=0}^{\infty} \Big( \frac{1}{n + 1} - \frac{1}{n + z} \Big) . $$ {#eq:gmfn-digamma-shifted}

::: example ex:gmfn-digamma-values (Values at integers and at one half)
At $z = 1$ all terms of @eq:gmfn-digamma-shifted are 0, so $\psi(1) = -\gamma$. The recurrence gives $\psi(n + 1) = H_n - \gamma$ with the harmonic number $H_n = 1 + \frac12 + \dots + \frac1n$. For example, $\psi(2) = 1 - \gamma = 0.4227843$.

At $z = \frac12$ the terms are $\frac{1}{n + 1} - \frac{2}{2n + 1} = 2 \big( \frac{1}{2n + 2} - \frac{1}{2n + 1} \big)$. Their sum is $-2 \big( 1 - \frac12 + \frac13 - \frac14 + \cdots \big) = -2 \ln 2$. So
$$ \psi \big( \tfrac12 \big) = -\gamma - 2 \ln 2 = -1.9635100 . $$ {#eq:gmfn-digamma-half}
:::

By part 2, $\psi'(x) = \sum_{n \ge 0} (n + x)^{-2} > 0$ for $x > 0$. So $\ln \Gamma$ has a positive second derivative, and we see again that $\Gamma$ is log-convex. @fig:gmfn-digamma shows $\psi$ on the real line. Between two poles it increases from $-\infty$ to $\infty$.

::: figure fig:gmfn-digamma {fig=n23-gmfn-digamma width=0.72}
The digamma function on $(-4, 4)$. The dashed lines are at the poles $0, -1, -2, -3$ and at $\pm 4$. Near each pole $-n$, $\psi(x)$ is close to $-\frac{1}{x + n}$. The dot is the only positive zero, $x_0 = 1.4616$. The square is the point $(1, -\gamma)$.
:::

::: example ex:gmfn-gamma-minimum (The least value of the gamma function)
On $(0, \infty)$ the function $\psi$ is strictly increasing, $\psi(1) = -\gamma < 0$ and $\psi(2) = 1 - \gamma > 0$. So $\psi$ has exactly one zero $x_0$ there, and it lies in $(1, 2)$. Since $\Gamma' = \psi \, \Gamma$, $\Gamma$ decreases on $(0, x_0]$ and increases on $[x_0, \infty)$. Newton's method $x \mapsto x - \psi(x)/\psi'(x)$ from $x = 1.5$ gives
$$ x_0 = 1.4616321450 , \qquad \Gamma(x_0) = 0.8856031944 . $$
This is the least value of $\Gamma$ on $(0, \infty)$.
:::

## Reflection and the logarithm of the gamma function

::: proposition prop:gmfn-digamma-reflection (Reflection for the digamma function) {lean="none: Mathlib has this as Complex.digamma_one_sub, and the tie comes with the Lean module of the chapter"}
For $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \psi(1 - z) - \psi(z) = \pi \cot \pi z . $$ {#eq:gmfn-digamma-reflection}
:::

::: proof
Take the logarithmic derivative of both sides of $\Gamma(z) \Gamma(1 - z) = \pi / \sin \pi z$ (@thm:gz-reflection). The left side gives $\psi(z) - \psi(1 - z)$, and the right side gives $-\pi \cot \pi z$.
:::

Both series of $\psi$ in this formula are series of fractions, and together they are the partial fractions of the cotangent (@prop:ent-cotangent).

Next we need a logarithm of $\Gamma$ in the complex plane. For $z$ in the slit plane $\mathbb{C} \setminus (-\infty, 0]$ let
$$ \operatorname{Log} \Gamma(z) = -\gamma z - \operatorname{Log} z + \sum_{k=1}^{\infty} \Big( \frac zk - \operatorname{Log} \Big( 1 + \frac zk \Big) \Big) . $$ {#eq:gmfn-log-gamma}
For $|z| \le R$ and $k \ge 2R$ the term number $k$ is at most $|z/k|^2 \le R^2/k^2$, by @prop:cps-log-series. So the series converges locally uniformly, and its sum is holomorphic on the slit plane. It is real for $z > 0$. By @eq:gz-weierstrass its exponential is $\Gamma(z)$, and by @eq:gmfn-digamma-series its derivative is $\psi(z)$. For $z > 0$ it is therefore $\ln \Gamma(z)$. The equation
$$ \operatorname{Log} \Gamma(z + 1) = \operatorname{Log} \Gamma(z) + \operatorname{Log} z $$ {#eq:gmfn-log-gamma-shift}
holds for $z > 0$, and by the identity theorem it holds on the slit plane.

The function $\operatorname{Log} \Gamma(z)$ is not the principal logarithm of the number $\Gamma(z)$. For $z = 1 + 5i$ a computation gives
$$ \operatorname{Log} \Gamma(1 + 5i) = -6.13032 + 3.81590 \, i , \qquad \operatorname{Log} \big( \Gamma(1 + 5i) \big) = -6.13032 - 2.46729 \, i . $$ {#eq:gmfn-two-logs}
The two numbers differ by $2\pi i$. The first function is holomorphic, so its imaginary part passes through $\pi$ without a jump. The second one jumps there.

::: proposition prop:gmfn-taylor (The power series at 1) {lean="none: Mathlib has no holomorphic logarithm of the complex gamma function and no power series for it"}
For $|z| < 1$, with the zeta function $\zeta(k) = \sum_{n \ge 1} n^{-k}$,
$$ \operatorname{Log} \Gamma(1 + z) = -\gamma z + \sum_{k=2}^{\infty} \frac{(-1)^k \zeta(k)}{k} \, z^k . $$ {#eq:gmfn-taylor}
:::

::: proof
The function $g(z) = \operatorname{Log} \Gamma(1 + z)$ is holomorphic for $|z| < 1$, because $\operatorname{Re}(1 + z) > 0$. So it is the sum of its Taylor series there (@thm:cif-analytic). We have $g(0) = 0$ and $g'(0) = \psi(1) = -\gamma$. For $k \ge 2$, @eq:gmfn-polygamma with $m = k - 1$ gives $g^{(k)}(0) = \psi^{(k-1)}(1) = (-1)^k (k - 1)! \, \zeta(k)$. We divide by $k!$.
:::

The same proof works at each integer $c \ge 1$. The function is holomorphic for $|w| < c$, and
$$ \operatorname{Log} \Gamma(c + w) = \ln (c - 1)! + (H_{c-1} - \gamma) w + \sum_{k=2}^{\infty} \frac{(-1)^k w^k}{k} \sum_{j=c}^{\infty} \frac{1}{j^k} , \qquad |w| < c . $$ {#eq:gmfn-taylor-integer}

::: example ex:gmfn-taylor-half (A series for a known number)
Put $z = -\frac12$ in @eq:gmfn-taylor. The left side is $\ln \Gamma(\frac12) = \frac12 \ln \pi$. So
$$ \frac{\ln \pi}{2} = \frac{\gamma}{2} + \sum_{k=2}^{\infty} \frac{\zeta(k)}{k \, 2^k} . $$
With the terms up to $k = 10$ the right side is $0.5722826$, and the exact value is $0.5723649$. Each further term is about half of the one before it.
:::

## An integral with a parameter

::: example ex:gmfn-digamma-integral (An integral for the digamma function)
For $\operatorname{Re} z > 0$,
$$ \psi(z) + \gamma = \int_0^1 \frac{1 - t^{z - 1}}{1 - t} \, dt . $$ {#eq:gmfn-digamma-integral}
We expand $\frac{1}{1 - t} = \sum_{n \ge 0} t^n$ for $0 < t < 1$. The integral of the term number $n$ is $\int_0^1 (t^n - t^{n + z - 1}) \, dt = \frac{1}{n + 1} - \frac{1}{n + z}$, and the sum of these numbers is $\psi(z) + \gamma$ by @eq:gmfn-digamma-shifted. It remains to exchange the sum and the integral. The sum of the absolute values is
$$ \sum_{n=0}^{\infty} \int_0^1 t^n \big| 1 - t^{z - 1} \big| \, dt = \int_0^1 \frac{|1 - t^{z - 1}|}{1 - t} \, dt , $$
by @prop:mct-series. This is finite: near $t = 1$ the quotient is bounded, since $t^{z - 1}$ has a derivative there, and near $t = 0$ it is at most a constant times $1 + t^{\operatorname{Re} z - 1}$. So @cor:mct-series-signed allows the exchange.

For $z = \frac13$ the substitution $t = s^3$ turns @eq:gmfn-digamma-integral into the integral of a rational function, $\psi(\frac13) + \gamma = 3 \int_0^1 \frac{s^2 - 1}{1 - s^3} \, ds = -3 \int_0^1 \frac{1 + s}{1 + s + s^2} \, ds$. @sec:gmfn-gauss-digamma computes $\psi$ at each rational number in another way.
:::

Many functions of this volume are integrals over a half-line whose integrand depends on a complex number $z$. N5 has a lemma for integrals over a compact interval (@prop:cif-integral-holomorphic). Here is the form that we need.

::: lemma lem:gmfn-parameter (Holomorphic integrals over a half-line) {lean="none: Mathlib has hasDerivAt_integral_of_dominated_loc_of_deriv_le for this purpose, with a bound for the derivative and not for the function"}
Let $D \subseteq \mathbb{C}$ be open. Let $f \colon (0, \infty) \times D \to \mathbb{C}$ be measurable, and let $z \mapsto f(t, z)$ be holomorphic on $D$ for each $t > 0$. Suppose that for each compact set $K \subset D$ there is an integrable function $g_K \colon (0, \infty) \to [0, \infty)$ with
$$ |f(t, z)| \le g_K(t) \qquad \text{for all } t > 0 \text{ and } z \in K . $$
Then $F(z) = \int_0^\infty f(t, z) \, dt$ is holomorphic on $D$, and for each $n \ge 1$
$$ F^{(n)}(z) = \int_0^\infty \frac{\partial^n f}{\partial z^n}(t, z) \, dt , $$ {#eq:gmfn-parameter}
where the integral converges absolutely.
:::

::: proof
Let $a \in D$, and let the closed disc $K$ with center $a$ and radius $r > 0$ lie in $D$.

*The function $F$ is continuous.* For each $t$ the integrand is continuous in $z$, and it has the integrable bound $g_K(t)$ for $z \in K$. So $F$ is continuous on $K$ by @thm:mct-parameter-continuity.

*The function $F$ is holomorphic.* Let $T$ be a closed triangle in the interior of $K$, with the boundary curve $\partial T$ of length $\ell$. The function $|f(t, z)|$ has the bound $g_K(t)$ on $(0, \infty) \times \partial T$, and the integral of this bound is $\ell \int g_K < \infty$. So Fubini's theorem (@thm:fub-fubini) gives
$$ \oint_{\partial T} F(z) \, dz = \int_0^\infty \oint_{\partial T} f(t, z) \, dz \, dt = 0 , $$
because the inner integral is 0 by Cauchy's theorem. By Morera's theorem (@thm:cif-morera) $F$ is holomorphic in the interior of $K$.

*The derivatives.* Let $C$ be the circle $|\zeta - a| = r$. We use Cauchy's formula for derivatives (@thm:cif-derivative-formula) for $F$ and for $f(t, \cdot)$, and between the two we use Fubini's theorem with the bound $g_K(t) \, r^{-n-1}$:
$$ F^{(n)}(a) = \frac{n!}{2\pi i} \oint_C \frac{F(\zeta) \, d\zeta}{(\zeta - a)^{n+1}} = \int_0^\infty \frac{n!}{2\pi i} \oint_C \frac{f(t, \zeta) \, d\zeta}{(\zeta - a)^{n+1}} \, dt = \int_0^\infty \frac{\partial^n f}{\partial z^n}(t, a) \, dt . $$
Fubini's theorem also says that the last integral converges absolutely.
:::

The half-line enters only through the measure $dt$. The lemma and its proof stay the same for any interval in place of $(0, \infty)$, and we use it for $(0, 1)$, for $(x, \infty)$ and for $\mathbb{R}$.

::: example ex:gmfn-gamma-derivatives (Derivatives of the gamma function)
Let $D$ be the half-plane $\operatorname{Re} z > 0$ and $f(t, z) = e^{-t} t^{z - 1}$. On a compact set $K \subset D$ we have $a \le \operatorname{Re} z \le b$ with $0 < a \le b$, so $|f(t, z)| \le e^{-t} (t^{a - 1} + t^{b - 1})$, and this is integrable. The lemma gives again that $\Gamma$ is holomorphic for $\operatorname{Re} z > 0$, and
$$ \Gamma^{(n)}(z) = \int_0^\infty e^{-t} t^{z - 1} (\ln t)^n \, dt , \qquad \operatorname{Re} z > 0 , \; n \ge 0 . $$ {#eq:gmfn-gamma-derivatives}
:::

::: check chk:gmfn-digamma
1. Compute $\psi(\frac52)$ from @eq:gmfn-digamma-half.
2. Find $\psi'(1)$ and the residue of $\psi$ at the point $-n$ for an integer $n \ge 0$.
3. Let $f(t, z) = z \, e^{-t z^2}$ for $t > 0$ and $z \in \mathbb{C}$. For real $z$ the integral over $(0, \infty)$ exists. Which hypothesis of @lem:gmfn-parameter fails near $z = 0$, and what is the integral?
:::
