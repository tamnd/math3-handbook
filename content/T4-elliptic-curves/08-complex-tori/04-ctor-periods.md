---
title: Periods
---

@thm:ctor-j-agree gives every curve over $\mathbb{C}$ a lattice, but it gives no way to find it. This section finds the lattice as a set of integrals on the curve, and computes the real period by the AGM. For a curve over $\mathbb{Q}$ these integrals are new invariants, and they carry information that $j$ does not.

## The invariant differential

Let $E$ be an elliptic curve over $\mathbb{C}$, given by a Weierstrass equation. Its *invariant differential* is
$$ \omega = \frac{dx}{2y + a_1x + a_3} . $$ {#eq:ctor-omega}
In the coordinates @eq:ctor-to-lattice, $dX = dx$ and $Y = 2y + a_1x + a_3$, so $\omega = dX/Y$. This is $dx/y$ on the lattice form, and $dx/(2y)$ on a short form. Now put $X = \wp(z)$ and $Y = \wp'(z)$. Then $dX = \wp'(z)\,dz = Y\,dz$, and so
$$ \omega = dz . $$ {#eq:ctor-omega-dz}
On the torus the differential is $dz$. A translation $z \mapsto z + c$ keeps $dz$, so $\omega$ is unchanged by the translations $P \mapsto P + Q$ of the curve, which explains its name.

To integrate $\omega$ along a path we avoid the points where the formula breaks down. Let $E^\circ$ be $E(\mathbb{C})$ without $O$ and the three points of order 2. For a path $\gamma(t) = (x(t), y(t))$ in $E^\circ$, with $0 \leq t \leq 1$,
$$ \int_\gamma \omega = \int_0^1 \frac{x'(t)\,dt}{2y(t) + a_1x(t) + a_3} . $$

::: definition def:ctor-periods (Periods of an elliptic curve)
Let $E$ be an elliptic curve over $\mathbb{C}$. The **periods of an elliptic curve** $E$ are the integrals $\int_\gamma \omega$ along the closed paths $\gamma$ in $E^\circ$. We write $\Lambda_E$ for the set of periods.
:::

The periods are the lattice of $E$: $\Lambda_E = \Lambda$. Here is the reason. Let $U$ be $\mathbb{C}$ without the points of $\tfrac12\Lambda$. Then $\psi$ maps $U$ onto $E^\circ$, and $\psi(z) = \psi(w)$ exactly when $z - w \in \Lambda$. On $U$, $\wp' \neq 0$, so near each point of $U$ the map $\psi$ has a holomorphic inverse. Two local inverses differ by a translation by an element of $\Lambda$. So a path $\gamma$ in $E^\circ$ lifts to a path $z(t)$ in $U$ with $\psi(z(t)) = \gamma(t)$, and @eq:ctor-omega-dz gives
$$ \int_\gamma \omega = \int_0^1 z'(t)\,dt = z(1) - z(0) . $$
If $\gamma$ is closed, $\psi(z(1)) = \psi(z(0))$, so this lies in $\Lambda$. Conversely, let $\lambda \in \Lambda$. The segment from $z_0$ to $z_0 + \lambda$ meets $\tfrac12\Lambda$ only for $z_0$ on countably many lines, so we can pick $z_0$ off them. The image of the segment is a closed path in $E^\circ$ with integral $\lambda$.

@fig:ctor-loops shows the two loops that give a basis. The horizontal segment from $z_0$ to $z_0 + \omega_1$ and the vertical one from $z_0$ to $z_0 + \omega_2$ become two closed curves on the torus that cross once. Their integrals are $\omega_1$ and $\omega_2$.

::: figure fig:ctor-loops {fig=t4-ctor-loops width=0.95}
Left: the period rectangle of $y^2 + y = x^3 - x$ with two loops, $\alpha$ along the real axis and $\beta$ along the vertical line through $\omega_1/2$. Middle: the same loops on the glued torus, crossing once. Right: what they become in the $X$-coordinate. The loop $\alpha$ runs over $[e_1, \infty)$ twice, on the real branch. The loop $\beta$ runs over $[e_2, e_1]$ twice, where $Y$ is imaginary. Their integrals of $dX/Y$ are $\omega_1 \approx 2.9935$ and $\omega_2 \approx 2.4514i$.
:::

The lift also inverts $\psi$. Fix $z_0$ near $0$ and a path $\gamma$ in $E^\circ$ from $\psi(z_0)$ to $P = \psi(z_1)$. Then $\int_\gamma \omega = z_1 - z_0$ modulo $\Lambda$. As $z_0 \to 0$ this tends to $z_1$, so $z_1$ is "the integral of $\omega$ from $O$ to $P$", well defined up to a period. The inverse map $\psi^{-1} \colon E(\mathbb{C}) \to \mathbb{C}/\Lambda_E$ is the **Abel-Jacobi map** of $E$. On real points it is the *elliptic logarithm*, which @sec:ctor-real computes.

## The real period

Now let $E$ have real coefficients $a_i$. Then $g_2$, $g_3$ and $\Delta$ are real, and so is the cubic $f(X) = 4X^3 - g_2X - g_3$.

- If $\Delta > 0$, $f$ has three real roots $e_1 > e_2 > e_3$. The real points of the lattice form are $Y = \pm\sqrt{f(X)}$ for $X \geq e_1$, the branch with $O$, and for $e_3 \leq X \leq e_2$, the oval.
- If $\Delta < 0$, $f$ has one real root $e_1$ and two conjugate roots $e_2$, $e_3$. The real points are $Y = \pm\sqrt{f(X)}$ for $X \geq e_1$.

Chapter 2 described these pieces for a short form (@prop:glaw-real-components). The substitution @eq:ctor-to-lattice is real, so it maps $E(\mathbb{R})$ onto the real points of the lattice form. On $E(\mathbb{R})$ the differential $\omega = dX/Y$ is real.

::: definition def:ctor-real-period (Real period)
Let $E$ be an elliptic curve over $\mathbb{R}$. Its **real period** is
$$ \Omega_E = \int_{E(\mathbb{R})} |\omega| = 2\int_{e_1}^{\infty}\frac{dX}{\sqrt{f(X)}} + \begin{cases} 2\displaystyle\int_{e_3}^{e_2}\frac{dX}{\sqrt{f(X)}} , & \Delta > 0 , \\ 0 , & \Delta < 0 . \end{cases} $$
:::

The factor 2 counts the two signs of $Y$ over each $X$. The integrals are elliptic integrals in the sense of @def:ell-elliptic-integral, improper at the ends, and they converge, since $f$ has simple roots and $\sqrt{f(X)}$ grows like $2X^{3/2}$. If the curve is minimal over $\mathbb{Z}$, which Chapter 3 defines, the real period enters the conjecture of Birch and Swinnerton-Dyer. The AGM computes it.

::: proposition prop:ctor-agm-period (The real period by the AGM)
Let $E$ be an elliptic curve over $\mathbb{R}$, with the roots of $f$ named as above.

1. If $\Delta > 0$, then $\displaystyle\Omega_E = \frac{2\pi}{M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})}$, and the branch and the oval each contribute half.
2. If $\Delta < 0$, put $\beta = \sqrt{3e_1^2 - g_2/4}$. Then $\displaystyle\Omega_E = \frac{2\pi}{M(2\sqrt\beta, \sqrt{2\beta + 3e_1})}$.
:::

::: proof
1. On the branch put $X = e_1 + s^2$. Then $dX = 2s\,ds$ and $\sqrt{f(X)} = 2s\sqrt{(s^2 + e_1 - e_2)(s^2 + e_1 - e_3)}$, so
$$ \int_{e_1}^{\infty}\frac{dX}{\sqrt{f(X)}} = \int_0^\infty \frac{ds}{\sqrt{(s^2 + e_1 - e_2)(s^2 + e_1 - e_3)}} = \frac{\pi}{2M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})} $$
by @thm:ell-agm-period with $a = \sqrt{e_1 - e_3} \geq b = \sqrt{e_1 - e_2}$. On the oval put $X = e_3 + (e_2 - e_3)\sin^2\theta$ with $0 \leq \theta \leq \pi/2$. Then $X - e_3 = (e_2 - e_3)\sin^2\theta$, $e_2 - X = (e_2 - e_3)\cos^2\theta$ and
$$ e_1 - X = (e_1 - e_3)\cos^2\theta + (e_1 - e_2)\sin^2\theta . $$
Also $dX = 2(e_2 - e_3)\sin\theta\cos\theta\,d\theta$ and $\sqrt{f(X)} = 2(e_2 - e_3)\sin\theta\cos\theta\sqrt{e_1 - X}$. So
$$ \int_{e_3}^{e_2}\frac{dX}{\sqrt{f(X)}} = \int_0^{\pi/2}\frac{d\theta}{\sqrt{(e_1 - e_3)\cos^2\theta + (e_1 - e_2)\sin^2\theta}} , $$
which is the same number by the first form of @eq:ell-agm-period. Adding twice each gives $2\pi/M$.

2. Divide $f$ by $X - e_1$. Since $e_1$ is a root, $f(X) = 4(X - e_1)(X^2 + e_1X + e_1^2 - g_2/4)$. With $X = e_1 + s$ the quadratic factor is $s^2 + 3e_1s + \beta^2$, and $\beta^2 = 3e_1^2 - g_2/4$ is its value at $s = 0$. This value is $(e_1 - e_2)(e_1 - e_3) = |e_1 - e_2|^2 > 0$, so $\beta$ is real. So $\Omega_E = I(3e_1)$, where for $|c| < 2\beta$ we put
$$ I(c) = \int_0^\infty \frac{ds}{\sqrt{s(s^2 + cs + \beta^2)}} . $$
We show $I(c) = 2\pi/M(2\sqrt\beta, \sqrt{2\beta + c})$. Put $s = \beta u^2$. Then $I(c) = (2/\sqrt\beta)\int_0^\infty du/\sqrt{u^4 + ku^2 + 1}$ with $k = c/\beta$. The substitution $u \mapsto 1/u$ leaves this integrand unchanged, so the integral is twice the integral over $[1, \infty)$. There put $v = u - 1/u$. Then $dv = (1 + u^{-2})\,du$, $u + 1/u = \sqrt{v^2 + 4}$ and $u^4 + ku^2 + 1 = u^2(v^2 + 2 + k)$. Hence
$$ \int_0^\infty \frac{du}{\sqrt{u^4 + ku^2 + 1}} = 2\int_0^\infty \frac{dv}{\sqrt{(v^2 + 4)(v^2 + 2 + k)}} = \frac{\pi}{M(2, \sqrt{2 + k})} , $$
by the second form of @eq:ell-agm-period; the integral is symmetric in $a$ and $b$, so their order does not matter. Since $M(ta, tb) = tM(a, b)$ for $t > 0$, we get $I(c) = 2\pi/M(2\sqrt\beta, \sqrt{2\beta + c})$.

It is left to check $|3e_1| < 2\beta$. Put $w = e_1 - e_2$. Since $e_1 + e_2 + e_3 = 0$ and $e_3 = \bar e_2$, we have $\operatorname{Re} e_2 = -e_1/2$, so $\operatorname{Re} w = 3e_1/2$ and $|w| = \beta$. Then $2\beta \pm 3e_1 = 2(|w| \pm \operatorname{Re} w) > 0$, since $w$ is not real.
:::

For $y^2 + y = x^3 - x$, @eq:ctor-37a gives $\Delta = 37 > 0$ and the roots of @sec:ctor-torsion. The AGM starts from $a_0 = \sqrt{e_1 - e_3}$ and $b_0 = \sqrt{e_1 - e_2}$:

| $n$ | $a_n$ | $b_n$ |
| --- | --- | --- |
| 0 | 1.394534082398882 | 0.753638506764270 |
| 1 | 1.074086294581576 | 1.025170514349186 |
| 2 | 1.049628404465381 | 1.049343413316920 |
| 3 | 1.049485908891151 | 1.049485899217372 |
| 4 | 1.049485904054261 | 1.049485904054261 |

The gap $a_n - b_n$ is about $0.64$, $0.049$, $2.8 \cdot 10^{-4}$, $9.7 \cdot 10^{-9}$ and $1.1 \cdot 10^{-17}$: the number of correct digits doubles at each step (@fig:ctor-agm). So $M = 1.0494859040542612783\ldots$ and
$$ \Omega_E = \frac{2\pi}{M} = 5.9869172924639192597\ldots , $$
to 20 digits. It agrees with the value $5.98691729\ldots$ that the LMFDB lists for the curve 37.a1. Cremona computes periods with the same AGM [@cremona1997].

::: figure fig:ctor-agm {fig=t4-ctor-agm width=0.9}
The AGM for the real period of $y^2 + y = x^3 - x$. Left: the numbers $a_n$ (falling) and $b_n$ (rising) for $n = 0, \dots, 4$, meeting at $M \approx 1.0495$. Right: the gap $a_n - b_n$ on a logarithmic scale, from $0.64$ at $n = 0$ to $1.1 \cdot 10^{-17}$ at $n = 4$.
:::

## The periods by the AGM

The same means give a basis of $\Lambda_E$. For $\Delta > 0$ the lattice is rectangular, and for $\Delta < 0$ it is rhombic; @thm:ctor-real-components in the next section proves this and the formulas in steps 3 and 6 below.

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

The package finds the roots by the trigonometric or Cardano formula and polishes them by Newton's method. It calls the AGM of the package of N5.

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

// RealPeriod returns the real period: w1 times the number of components
// of E(R), which is 2 when disc > 0 and 1 when disc < 0.
func (c Curve) RealPeriod() (float64, error) {
    w1, _, err := c.Periods()
    if err != nil {
        return 0, err
    }
    if _, _, disc := c.Invariants(); disc > 0 {
        return 2 * real(w1), nil
    }
    return real(w1), nil
}
```

The test `TestRealPeriod37a` checks $\Omega_E = 5.98691729246392$ for $y^2 + y = x^3 - x$. A second function, `PeriodsBig`, repeats the algorithm with `big.Float` for integer coefficients, and `TestPeriodsBig` checks 20 digits. For this curve the periods are
$$ \omega_1 = 2.9934586462319596298\ldots , \qquad \omega_2 = 2.4513893819867900609\ldots\,i , $$
and $\tau = \omega_2/\omega_1 \approx 0.818915\,i$. For $y^2 = x^3 - 2$, with $\Delta = -1728 < 0$, the algorithm gives $\omega_1 = \Omega_E \approx 2.163682$ and $\omega_2 \approx 1.081841 + 1.873803\,i$.

::: check chk:ctor-periods
1. What is the invariant differential of $y^2 + y = x^3 - x$, and what is it in the coordinates $X$, $Y$ of @eq:ctor-37a?
2. A curve over $\mathbb{R}$ has $\Delta > 0$. Its branch contributes $3.1$ to $\Omega_E$. What does the oval contribute?
3. Check that the AGM of $\sqrt2$ and $1$ gives the real period $2\varpi \approx 5.244115$ of $y^2 = x^3 - x$, with roots $1, 0, -1$.
:::
