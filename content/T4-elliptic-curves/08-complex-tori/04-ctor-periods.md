---
title: Periods
---

@thm:ctor-j-agree gives every curve a lattice but no way to find it. This section finds it by integrals on the curve and the AGM.

## The invariant differential

Let $E$ be an elliptic curve over $\mathbb{C}$ with a Weierstrass equation. Its *invariant differential* is
$$ \omega = \frac{dx}{2y + a_1x + a_3} . $$ {#eq:ctor-omega}
In the coordinates of @eq:ctor-to-lattice, $\omega = dX/Y$, which is $dx/y$ on the lattice form. With $X = \wp(z)$ and $Y = \wp'(z)$ we get $dX = Y\,dz$, so
$$ \omega = dz . $$ {#eq:ctor-omega-dz}
Translations keep $dz$, so $\omega$ is unchanged by $P \mapsto P + Q$. Let $E^\circ$ be $E(\mathbb{C})$ without $O$ and the three points of order 2.

::: definition def:ctor-periods (Periods of an elliptic curve)
Let $E$ be an elliptic curve over $\mathbb{C}$. The **periods of an elliptic curve** $E$ are the integrals $\int_\gamma \omega$ along the closed paths $\gamma$ in $E^\circ$. We write $\Lambda_E$ for the set of periods.
:::

The periods form the lattice: $\Lambda_E = \Lambda$. On $U = \mathbb{C} \setminus \tfrac12\Lambda$, $\wp' \neq 0$, so $\psi \colon U \to E^\circ$ has local holomorphic inverses, any two differing by an element of $\Lambda$. So a path $\gamma$ in $E^\circ$ lifts to a path $z(t)$ in $U$, and @eq:ctor-omega-dz gives $\int_\gamma \omega = z(1) - z(0)$. For closed $\gamma$ this lies in $\Lambda$. Conversely, for $\lambda \in \Lambda$ the segment from $z_0$ to $z_0 + \lambda$ avoids $\tfrac12\Lambda$ for most $z_0$, and its image is a closed path with integral $\lambda$. @fig:ctor-loops shows the two loops for $\omega_1$ and $\omega_2$.

::: figure fig:ctor-loops {fig=t4-ctor-loops width=0.95}
Left: the period rectangle of $y^2 + y = x^3 - x$ with the loops $\alpha$ along the real axis and $\beta$ along the vertical line through $\omega_1/2$. Middle: the loops on the torus, crossing once. Right: in the $X$-coordinate, $\alpha$ runs over $[e_1, \infty)$ twice and $\beta$ over $[e_2, e_1]$ twice. Pushed slightly off the half periods, they are loops in $E^\circ$. Their integrals of $dX/Y$ are $\omega_1 \approx 2.9935$ and $\omega_2 \approx 2.4514i$.
:::

The lift also inverts $\psi$: the integral of $\omega$ from $O$ to $P = \psi(z)$ is $z$, up to a period. The map $\psi^{-1} \colon E(\mathbb{C}) \to \mathbb{C}/\Lambda_E$ is the **Abel-Jacobi map** of $E$. On real points it is the *elliptic logarithm* of @sec:ctor-real.

## The real period

Now let the $a_i$ be real, so that $f(X) = 4X^3 - g_2X - g_3$ is real. If $\Delta > 0$, $f$ has roots $e_1 > e_2 > e_3$, and the real points have $X \geq e_1$, the branch with $O$, or $e_3 \leq X \leq e_2$, the oval. If $\Delta < 0$, $f$ has one real root $e_1$ and conjugate roots $e_2$, $e_3$, and the real points have $X \geq e_1$. This is @prop:glaw-real-components in the coordinates $X$, $Y$.

::: definition def:ctor-real-period (Real period)
Let $E$ be an elliptic curve over $\mathbb{R}$. Its **real period** is
$$ \Omega_E = \int_{E(\mathbb{R})} |\omega| = 2\int_{e_1}^{\infty}\frac{dX}{\sqrt{f(X)}} + \begin{cases} 2\displaystyle\int_{e_3}^{e_2}\frac{dX}{\sqrt{f(X)}} , & \Delta > 0 , \\ 0 , & \Delta < 0 . \end{cases} $$
:::

The factor 2 counts the two signs of $Y$. These elliptic integrals (@def:ell-elliptic-integral) converge, since $f$ has simple roots.

::: proposition prop:ctor-agm-period (The real period by the AGM)
Let $E$ be an elliptic curve over $\mathbb{R}$, with the roots of $f$ named as above.

1. If $\Delta > 0$, then $\Omega_E = 2\pi/M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})$, and the branch and the oval each give half.
2. If $\Delta < 0$, put $\beta = \sqrt{3e_1^2 - g_2/4}$. Then $\Omega_E = 2\pi/M(2\sqrt\beta, \sqrt{2\beta + 3e_1})$.
:::

::: proof
1. On the branch put $X = e_1 + s^2$. Then $dX/\sqrt{f(X)} = ds/\sqrt{(s^2 + e_1 - e_2)(s^2 + e_1 - e_3)}$, and the second form of @eq:ell-agm-period gives $\pi/(2M)$. On the oval put $X = e_3 + (e_2 - e_3)\sin^2\theta$. Then $e_1 - X = (e_1 - e_3)\cos^2\theta + (e_1 - e_2)\sin^2\theta$, and
$$ \int_{e_3}^{e_2}\frac{dX}{\sqrt{f(X)}} = \int_0^{\pi/2}\frac{d\theta}{\sqrt{(e_1 - e_3)\cos^2\theta + (e_1 - e_2)\sin^2\theta}} , $$
which is the same number by the first form of @eq:ell-agm-period.

2. With $X = e_1 + s$ we get $f = 4s(s^2 + 3e_1s + \beta^2)$, where $\beta^2 = (e_1 - e_2)(e_1 - e_3) = |e_1 - e_2|^2 > 0$. So $\Omega_E = I(3e_1)$, where
$$ I(c) = \int_0^\infty \frac{ds}{\sqrt{s(s^2 + cs + \beta^2)}} \quad (|c| < 2\beta) . $$
Put $s = \beta u^2$ and $k = c/\beta$. Then $I(c) = (2/\sqrt\beta)\int_0^\infty du/\sqrt{u^4 + ku^2 + 1}$. The integrand is unchanged under $u \mapsto 1/u$, so we may double the integral over $[1, \infty)$. There $v = u - 1/u$ gives $dv = (1 + u^{-2})\,du$ and $u^4 + ku^2 + 1 = u^2(v^2 + 2 + k)$, so
$$ \int_0^\infty \frac{du}{\sqrt{u^4 + ku^2 + 1}} = 2\int_0^\infty \frac{dv}{\sqrt{(v^2 + 4)(v^2 + 2 + k)}} = \frac{\pi}{M(2, \sqrt{2 + k})} . $$
Since $M(ta, tb) = tM(a, b)$, $I(c) = 2\pi/M(2\sqrt\beta, \sqrt{2\beta + c})$. Finally $|3e_1| < 2\beta$: with $w = e_1 - e_2$ we have $\operatorname{Re}w = 3e_1/2$, since $e_2 + e_3 = -e_1$, and $|w| = \beta$ with $w \notin \mathbb{R}$.
:::

For $y^2 + y = x^3 - x$, $\Delta = 37 > 0$, and with the roots of @sec:ctor-torsion the AGM starts from $a_0 = \sqrt{e_1 - e_3}$ and $b_0 = \sqrt{e_1 - e_2}$:

| $n$ | $a_n$ | $b_n$ |
| --- | --- | --- |
| 0 | 1.394534082398882 | 0.753638506764270 |
| 1 | 1.074086294581576 | 1.025170514349186 |
| 2 | 1.049628404465381 | 1.049343413316920 |
| 3 | 1.049485908891151 | 1.049485899217372 |
| 4 | 1.049485904054261 | 1.049485904054261 |

The gap $a_n - b_n$ is about $0.64$, $0.049$, $2.8 \cdot 10^{-4}$, $9.7 \cdot 10^{-9}$ and $1.1 \cdot 10^{-17}$, so the correct digits double at each step (@fig:ctor-agm). Hence $M = 1.0494859040542612783\ldots$ and $\Omega_E = 2\pi/M = 5.9869172924639192597\ldots$. The LMFDB lists $5.98691729\ldots$ for the curve 37.a1, and Cremona's tables use the same AGM [@cremona1997].

::: figure fig:ctor-agm {fig=t4-ctor-agm width=0.9}
The AGM for the real period of $y^2 + y = x^3 - x$. Left: $a_n$ (falling) and $b_n$ (rising) for $n = 0, \dots, 4$, meeting at $M \approx 1.0495$. Right: the gap $a_n - b_n$ on a logarithmic scale, from $0.64$ to $1.1 \cdot 10^{-17}$.
:::

## The periods by the AGM

The same means give a basis of $\Lambda_E$. @sec:ctor-real proves that the lattice is rectangular for $\Delta > 0$ and rhombic for $\Delta < 0$, and proves steps 3 and 6.

::: algorithm alg:ctor-periods (The periods by the AGM)
Input: a Weierstrass equation over $\mathbb{R}$ with $\Delta \neq 0$.
1. $g_2, g_3, \Delta \gets$ @alg:ctor-invariants; $e_1, e_2, e_3 \gets$ the roots of $4X^3 - g_2X - g_3$
2. if $\Delta > 0$, with $e_1 > e_2 > e_3$:
3. | $\omega_1 \gets \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})$; $\omega_2 \gets i\pi/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$
4. | return $\omega_1$, $\omega_2$ and $\Omega_E = 2\omega_1$
5. if $\Delta < 0$, with $e_1$ real: $\beta \gets \sqrt{3e_1^2 - g_2/4}$
6. | $\omega_1 \gets 2\pi/M(2\sqrt\beta, \sqrt{2\beta + 3e_1})$; $\omega_2 \gets \omega_1/2 + i\pi/M(2\sqrt\beta, \sqrt{2\beta - 3e_1})$
7. | return $\omega_1$, $\omega_2$ and $\Omega_E = \omega_1$
:::

The package finds the roots by Cardano's formula, polishes them by Newton's method, and calls the AGM of N5. `RealPeriod` multiplies $\omega_1$ by the number of real components.

```go file=examples/T4/torus/periods.go region=periods
// Periods returns a basis (w1, w2) of the lattice of c, with w1 > 0 the
// least positive real period. If disc > 0 the lattice is rectangular and
// w2 is purely imaginary. If disc < 0 it is rhombic, with Re w2 = w1/2.
func (c Curve) Periods() (w1, w2 complex128, err error) {
    g2, g3, disc := c.Invariants()
    if disc == 0 {
        return 0, 0, ErrSingular
    }
    e := roots(g2, g3, disc)
    if disc > 0 {
        e1, e2, e3 := e[0], e[1], e[2]
        m1, _ := elliptic.AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
        m2, _ := elliptic.AGM(math.Sqrt(e1-e3), math.Sqrt(e2-e3))
        return complex(math.Pi/m1, 0), complex(0, math.Pi/m2), nil
    }
    e1 := e[0]
    beta := math.Sqrt(3*e1*e1 - g2/4) // sqrt((e1 - e2)(e1 - e3))
    m1, _ := elliptic.AGM(2*math.Sqrt(beta), math.Sqrt(2*beta+3*e1))
    m2, _ := elliptic.AGM(2*math.Sqrt(beta), math.Sqrt(2*beta-3*e1))
    p := 2 * math.Pi / m1
    return complex(p, 0), complex(p/2, math.Pi/m2), nil
}

```

The test `TestRealPeriod37a` checks $\Omega_E$ to 13 digits. `PeriodsBig` repeats the algorithm with `big.Float`, and `TestPeriodsBig` checks $\Omega_E = 2\omega_1 = 5.9869172924639192597\ldots$ and $\omega_2 = 2.4513893819867900609\ldots\,i$ to 20 digits. For $y^2 = x^3 - 2$, with $\Delta = -1728$, it gives $\omega_1 = \Omega_E \approx 2.163682$ and $\omega_2 \approx 1.081841 + 1.873803\,i$.

::: check chk:ctor-periods
1. What is the invariant differential of $y^2 + y = x^3 - x$, and what is it in the coordinates $X$, $Y$ of @eq:ctor-37a?
2. A curve over $\mathbb{R}$ has $\Delta > 0$. Its branch contributes $3.1$ to $\Omega_E$. What does the oval contribute?
3. Check that the AGM of $\sqrt2$ and $1$ gives the real period $2\varpi \approx 5.244115$ of $y^2 = x^3 - x$, with roots $1, 0, -1$.
:::
