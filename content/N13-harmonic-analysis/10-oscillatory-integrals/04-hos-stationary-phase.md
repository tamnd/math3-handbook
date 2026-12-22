---
title: The main term in one variable
---

## The theorem

The lemma of van der Corput gives the order $\lambda^{-1/2}$ for a phase with $\varphi'' \ne 0$. Now we want the main term itself. By @cor:hos-localization only a small neighborhood of the critical points counts. There the phase looks like $\varphi(x_0) + \frac12 \varphi''(x_0) (x - x_0)^2$, and we know the integral of $e^{i\lambda x^2}$. This is the method of **stationary phase**.

We first treat the phase $x^2$ with a general amplitude, and then change the variable. For the first step we need an exact integral. For $\lambda > 0$
$$ \int_{-\infty}^\infty e^{i\lambda x^2 - x^2} \, dx = \Big( \frac{\pi}{1 - i\lambda} \Big)^{1/2} = \Big( \frac\pi\lambda \Big)^{1/2} e^{i\pi/4} \, \Big( 1 + \frac i\lambda \Big)^{-1/2} , $$ {#eq:hos-gauss}
with the roots that have a positive real part. The reason is that $\int e^{-zx^2} \, dx$ and $(\pi/z)^{1/2}$ are holomorphic functions of $z$ for $\operatorname{Re} z > 0$. They are equal for real $z$, so they are equal everywhere. We take $z = 1 - i\lambda = -i\lambda (1 + \frac i\lambda)$.

::: lemma lem:hos-quadratic-line (The phase $x^2$) {lean="none: new; Mathlib has the Gaussian integrals but not this expansion"}
Let $b$ be a Schwartz function on $\mathbb{R}$. Then there is a constant $C$ with
$$ \Big| \int e^{i\lambda x^2} \, b(x) \, dx - \Big( \frac\pi\lambda \Big)^{1/2} e^{i\pi/4} \, b(0) \Big| \le C \lambda^{-3/2} \qquad (\lambda \ge 1) . $$ {#eq:hos-quadratic-line}
:::

::: proof
We subtract from $b$ a function with the same value at $0$ whose integral we know. Put
$$ b(x) = b(0) \, e^{-x^2} + x \, g(x) . $$
The function $g(x) = \frac1x (b(x) - b(0) e^{-x^2})$ is smooth at $0$ by Taylor's formula, and it is a Schwartz function. By @eq:hos-gauss the first part has the integral $(\frac\pi\lambda)^{1/2} e^{i\pi/4} \, b(0) \, (1 + O(\frac1\lambda))$. In the second part the factor $x$ cancels the critical point:
$$ \int e^{i\lambda x^2} \, x \, g(x) \, dx = \int \frac{1}{2i\lambda} \, \frac{d}{dx} \big( e^{i\lambda x^2} \big) \, g(x) \, dx = -\frac{1}{2i\lambda} \int e^{i\lambda x^2} \, g'(x) \, dx . $$ {#eq:hos-factor-x}
It remains to show that the last integral is $O(\lambda^{-1/2})$. For this we do the same once more. We write $g'(x) = g'(0) \, e^{-x^2} + x \, h(x)$ with a Schwartz function $h$. The first part has an integral of the order $\lambda^{-1/2}$ by @eq:hos-gauss, and the second has the order $\lambda^{-1}$ by @eq:hos-factor-x with $h$ in place of $g$.
:::

::: theorem thm:hos-one-variable (Stationary phase in one variable) {lean="none: new; Mathlib has no method of stationary phase"}
Let $\varphi$ be real and smooth on an open interval $J$, and let $a \in C_c^\infty(J)$. Let $x_0$ be the only critical point of $\varphi$ in $\operatorname{supp} a$, let $\varphi''(x_0) \ne 0$, and let $s = \pm 1$ be the sign of $\varphi''(x_0)$. Then there is a constant $C$ with
$$ \Big| \int e^{i\lambda\varphi(x)} \, a(x) \, dx - e^{i\lambda\varphi(x_0)} \, e^{i\pi s/4} \Big( \frac{2\pi}{\lambda \, |\varphi''(x_0)|} \Big)^{1/2} a(x_0) \Big| \le C \lambda^{-3/2} \qquad (\lambda \ge 1) . $$ {#eq:hos-one-variable}
:::

The main term has the order $\lambda^{-1/2}$, and the error is smaller by the factor $\frac1\lambda$. If $\operatorname{supp} a$ contains several critical points, all with $\varphi'' \ne 0$, then there are finitely many. We cut $a$ by @eq:hos-partition, and the main terms add up.

::: proof (Proof of @thm:hos-one-variable)
If $s = -1$, we replace $\varphi$ by $-\varphi$ and $a$ by $\bar a$ and take complex conjugates. So let $\varphi''(x_0) > 0$.

*The change of variables.* Taylor's formula with the integral as remainder gives
$$ \varphi(x) = \varphi(x_0) + (x - x_0)^2 \, q(x) , \qquad q(x) = \int_0^1 (1 - t) \, \varphi''(x_0 + t(x - x_0)) \, dt . $$
Here $q$ is smooth and $q(x_0) = \frac12 \varphi''(x_0) > 0$. So near $x_0$ the function $y(x) = (x - x_0) \sqrt{q(x)}$ is smooth with $y'(x_0) = \sqrt{q(x_0)} > 0$. By the inverse function theorem there is an open interval $V \ni x_0$ on which $y$ has a smooth inverse $x(y)$. On $V$ we have $\varphi = \varphi(x_0) + y^2$.

*The two parts.* Let $\eta \in C_c^\infty(V)$ be $1$ near $x_0$. The support of $(1 - \eta) a$ has no critical point, so this part of the amplitude gives at most $C\lambda^{-2}$. For the part $\eta a$ we put $x = x(y)$ and get
$$ \int e^{i\lambda\varphi} \, \eta a \, dx = e^{i\lambda\varphi(x_0)} \int e^{i\lambda y^2} \, b(y) \, dy , \qquad b(y) = (\eta a)(x(y)) \, x'(y) . $$
The function $b$ is in $C_c^\infty(\mathbb{R})$, and $b(0) = \frac{a(x_0)}{y'(x_0)} = a(x_0) \, \big( \frac{2}{\varphi''(x_0)} \big)^{1/2}$. Now @eq:hos-quadratic-line gives @eq:hos-one-variable.
:::

## The Airy function

::: example ex:hos-airy (The main term of $\operatorname{Ai}$)
Let $x = -r$ with $r > 0$. In @eq:hos-airy we put $t = \sqrt r \, u$. With $\lambda = r^{3/2}$ and $\varphi(u) = \frac{u^3}{3} - u$
$$ \operatorname{Ai}(-r) = \frac{\sqrt r}{2\pi} \int_{-\infty}^\infty e^{i\lambda\varphi(u)} \, du . $$ {#eq:hos-airy-scaled}
The critical points are $u = \pm 1$, with $\varphi(\pm 1) = \mp \frac23$ and $\varphi''(\pm 1) = \pm 2$. The two main terms of @eq:hos-one-variable are complex conjugates, and
$$ \operatorname{Ai}(-r) = \pi^{-1/2} \, r^{-1/4} \cos\big( \tfrac23 r^{3/2} - \tfrac\pi4 \big) + O(r^{-7/4}) \qquad (r \ge 1) . $$ {#eq:hos-airy-main}
For the error we used $\sqrt r \, \lambda^{-3/2} = r^{1/2 - 9/4}$. For $r = 5$ the value is $0.35076$ and the main term is $0.34968$. For $r = 2$ they are $0.22741$ and $0.21510$ (@fig:hos-airy).
:::

::: figure fig:hos-airy {fig=n13-hos-airy width=0.9}
The Airy function on $[-15, 3]$ (solid) and the main term of @eq:hos-airy-main for $x \le -0.4$ (dashed). At $x = -5$ the two differ by $0.0011$. Near $x = 0$ the two critical points meet, and the main term is not a good value there.
:::

The theorem needs an amplitude with compact support, and the integral in @eq:hos-airy-scaled is improper. So the example needs one more step, which bounds the part far from the critical points. Let $\eta \in C_c^\infty(\mathbb{R})$ be $1$ on $[-2, 2]$. The theorem and a partition give the integral of $e^{i\lambda\varphi} \eta$. For the rest let $v > 0$ be so large that $\eta = 0$ outside $(-v, v)$. We integrate by parts on $[-v, v]$, where $\varphi' = u^2 - 1 \ge 3$ on the support of $1 - \eta$:
$$ \int_{-v}^v e^{i\lambda\varphi} (1 - \eta) \, du = \Big[ \frac{e^{i\lambda\varphi}}{i\lambda\varphi'} \Big]_{-v}^v - \frac{1}{i\lambda} \int_{-v}^v e^{i\lambda\varphi} \Big( \frac{1 - \eta}{\varphi'} \Big)' \, du . $$
We first let $v \to \infty$ with $\lambda$ fixed. The boundary terms tend to $0$ because $\varphi'(\pm v) \to \infty$. The function $g_1 = \big( \frac{1 - \eta}{\varphi'} \big)'$ is $O(|u|^{-3})$, so the last integral converges absolutely over $\mathbb{R}$. Now a second integration by parts, with $\frac{g_1}{\varphi'}$ in place of $\frac{1 - \eta}{\varphi'}$, gives one more factor $\frac1\lambda$. So the ends contribute at most $C\lambda^{-2}$, and @eq:hos-airy-main holds.

::: example ex:hos-bessel (The Bessel function $J_0$)
Let $J_0(r) = \frac{1}{2\pi} \int_0^{2\pi} e^{ir\sin\theta} \, d\theta$. The integrand has period $2\pi$, so there are no end points. The phase $\sin\theta$ has the critical points $\frac\pi2$ and $\frac{3\pi}{2}$, and @exr:hos-bessel derives
$$ J_0(r) = \Big( \frac{2}{\pi r} \Big)^{1/2} \cos\big( r - \tfrac\pi4 \big) + O(r^{-3/2}) \qquad (r \ge 1) . $$ {#eq:hos-bessel}
For $r = 10$ the value is $-0.24594$ and the main term is $-0.24676$. For $r = 100$ they are $0.019986$ and $0.020083$.
:::

## Computing the integral

The rule of Simpson needs several points for each wave, so its cost grows like $\lambda$. The method of Filon needs fewer points. On a short interval with the midpoint $m$ and the half length $h$ we put $x = m + ht$ and split off the linear part of the phase:
$$ e^{i\lambda\varphi(x)} \, a(x) = e^{i\lambda\varphi(m)} \, e^{i\theta t} \, G(t) , \qquad \theta = \lambda h \varphi'(m) . $$ {#eq:hos-filon}
The function $G$ does not oscillate if $\lambda h^2 |\varphi''|$ is small. So a polynomial of degree $2$ is close to $G$, and its product with $e^{i\theta t}$ can be integrated exactly.

::: algorithm alg:hos-filon (Method of Filon)
Input: the functions $a$, $\varphi$ and $\varphi'$ on $[\alpha, \beta]$, the parameter $\lambda$ and the number of parts.

1. Divide $[\alpha, \beta]$ into equal parts of the length $2h$. On each part compute $G(-1)$, $G(0)$ and $G(1)$ from @eq:hos-filon, and let $p_0 + p_1 t + p_2 t^2$ be the polynomial with these values.
2. Compute $M_j = \int_{-1}^1 t^j e^{i\theta t} \, dt$ for $j = 0, 1, 2$ from the exact formulas, or from the power series if $|\theta| < 1$.
3. Add $h \, e^{i\lambda\varphi(m)} (p_0 M_0 + p_1 M_1 + p_2 M_2)$ to the sum.
:::

```go file=examples/N13/oscillatory/oscillatory.go region=filon
h := (beta - alpha) / float64(2*parts)
for k := 0; k < parts; k++ {
    m := alpha + float64(2*k+1)*h
    f, d := phi(m), dphi(m)
    g := func(t float64) complex128 {
        x := m + h*t
        return a(x) * wave(lambda*(phi(x)-f-h*t*d))
    }
    left, mid, right := g(-1), g(0), g(1)
    m0, m1, m2 := moments(lambda * h * d)
    part := mid*m0 + (right-left)/2*m1 + (right+left-2*mid)/2*m2
    sum += complex(h, 0) * wave(lambda*f) * part
}
```

A fixed small value of $\lambda h^2 |\varphi''|$ needs only about $C\sqrt\lambda$ parts. For $\int_0^1 e^{i\lambda x^2} \, dx$ with $\lambda = 10^5$ there are about $16000$ waves in $[0, 1]$. With $4000$ parts the error is $2 \cdot 10^{-10}$.

::: check chk:hos-stationary-phase
1. Find the main term of $\int e^{i\lambda\cos x} \, a(x) \, dx$ for $a \in C_c^\infty((-1, 1))$.
2. In the proof of @lem:hos-quadratic-line, why does one integration by parts not give the bound $O(\lambda^{-3/2})$ at once?
3. In the Airy integral, why do we let $v \to \infty$ before $\lambda \to \infty$?
:::
