---
title: The kicked rotor
---

The simplest system in which one can see the KAM theorem is a wheel that gets a kick once in each unit of time. Its motion from kick to kick is an explicit map of the plane. A few lines of code show tori, islands and chaos.

## From kicks to a map

::: definition def:kam-kicked-rotor (Kicked rotor)
The **kicked rotor** with the kick strength $K \ge 0$ is the system with the angle $q$, the momentum $p$ and the Hamiltonian function
$$ H = \frac{p^2}2 + K\cos q\sum_{m \in \mathbb{Z}}\delta(t - m) . $$ {#eq:kam-rotor-hamiltonian}
Between the kicks $p$ is constant and $q$ grows at the rate $p$. At each kick $p$ jumps by $K\sin q$.
:::

::: lean def:kam-kicked-rotor
:::

Let $(q, p)$ be the state immediately before a kick. Then the state immediately before the next kick is
$$ p' = p + K\sin q , \qquad q' = q + p' , $$ {#eq:kam-rotor}
with $q$ modulo $2\pi$. In this section a prime on $q$ or $p$ marks the image and not a derivative. For $K = 0$ each circle $p = \text{const}$ is invariant, and the points on it turn by the angle $p$. So $p$ is the action and also the frequency, and the perturbation has the size $K$.

The map @eq:kam-rotor is old in this volume. With $p = \sqrt K\,P$ it is the symplectic Euler method of @def:cano-symplectic-euler with the step $\sqrt K$ for the pendulum $\frac12P^2 + \cos q$. For small $K$ the method follows the pendulum well. The map also commutes with $p \mapsto p + 2\pi$. So the picture repeats itself with the period $2\pi$ in $p$.

::: algorithm alg:kam-rotor (Orbit of the kicked rotor)
*Input:* $K$, a start $(q, p)$ and the number $N$ of kicks.

1. Set $M = \begin{pmatrix}1 & 0\\0 & 1\end{pmatrix}$ and $r = \lvert p\rvert$.
2. Repeat $N$ times: multiply $M$ from the left by $\begin{pmatrix}1 + K\cos q & 1\\K\cos q & 1\end{pmatrix}$. Then add $K\sin q$ to $p$, add the new $p$ to $q$, and replace $r$ by $\max(r, \lvert p\rvert)$.

*Output:* the last point, the derivative $M$ of the $N$-th iterate in the variables $(q, p)$, and $r$.
:::

```go file=examples/C8/kam/kam.go region=rotor
j := [2][2]float64{{1, 0}, {0, 1}}
top := math.Abs(p)
for i := 0; i < n; i++ {
    c := k * math.Cos(q)
    p += k * math.Sin(q)
    q = math.Mod(q+p, 2*math.Pi)
    for s := 0; s < 2; s++ {
        j[1][s] += c * j[0][s]
        j[0][s] += j[1][s]
    }
    top = math.Max(top, math.Abs(p))
}
return q, p, j, top
```

## Why sections preserve area

::: proposition prop:kam-section-area (Area is preserved)
1. The map @eq:kam-rotor has the determinant $1$ at each point.
2. Let $n = 1$, and let $H(q, p, t)$ have the period $T$ in $t$. The map that sends the state at the time $0$ to the state at the time $T$ preserves $dq \wedge dp$.
3. Let $H(q, p)$ have two degrees of freedom. On the surface $q^2 = c$, $H = E$, at points with $\partial H/\partial p_2 > 0$, use the coordinates $(q^1, p_1)$. The return map of the flow to this surface preserves $dq^1 \wedge dp_1$, where it is defined.
:::

::: lean prop:kam-section-area
:::

You prove this in @exr:kam-section-area. Claim 3 is the reason why Poincaré's surface of section, @def:pbt-poincare-map, is so useful in mechanics. An energy surface of dimension three becomes a map of a plane region, and an invariant torus becomes an invariant curve.

## What the pictures show

The fixed points of @eq:kam-rotor on the cylinder have $p \in 2\pi\mathbb{Z}$ and $q = 0$ or $q = \pi$. At $q = 0$ the derivative has the trace $2 + K$, so this point is a saddle for $K > 0$. At $q = \pi$ the trace is $2 - K$, so this point is elliptic for $0 < K < 4$. You check this in @exr:kam-fixed-points.

Around the elliptic point there are closed curves for small $K$, and @fig:kam-rotor-small shows them.

::: figure fig:kam-rotor-small {fig=c8-kam-rotor-small width=0.7}
The kicked rotor for $K = 0.5$, with $40$ starts. Around $(\pi, 0)$ lie closed curves, the main island. Above and below, circles go around the cylinder. Smaller islands lie at $p = \pm\pi$. The two accent curves are the circles with the golden frequency.
:::

::: example ex:kam-portraits (Three kick strengths)
*Weak kicks,* $K = 0.5$. Most orbits lie on curves, as in @fig:kam-rotor-small. The orbit from $(0.1, 0)$ starts near the saddle. During $100\,000$ kicks its largest $\lvert p\rvert$ is between $1.44$ and $1.47$. It cannot cross the circles that go around the cylinder.

*Medium kicks,* $K = 0.97$. This is @fig:kam-opening. Chaotic bands have grown around the saddles, and a few circles still separate them.

*Strong kicks,* $K = 2$. This is @fig:kam-rotor-large. No circle goes around the cylinder. The orbit from $(0.1, 0)$ climbs, and after $100\,000$ kicks its largest $\lvert p\rvert$ is more than $50$ in our run. The exact value has no meaning, because two orbits that start $10^{-9}$ apart are more than $1$ apart after $40$ kicks. For $K = 0.5$ the same two orbits are still within $10^{-6}$ after $40$ kicks.
:::

::: figure fig:kam-rotor-large {fig=c8-kam-rotor-large width=0.7}
The kicked rotor for $K = 2$. One orbit fills the grey region. The white islands are regions that it never enters, and some orbits inside them are drawn in accent. The momentum becomes large, and the picture shows it modulo $2\pi$.
:::

One invariant circle that goes around the cylinder is a wall. Its copies under $p \mapsto p + 2\pi$ are walls too. The map is continuous and keeps the upper end of the cylinder at the top, so an orbit between two walls stays there. In more degrees of freedom this argument is false, and we return to it in @sec:kam-resonances.

## The theorem of Moser

::: theorem thm:kam-twist (Twist theorem) {lean="none: the book quotes the theorem without a proof, and Mathlib does not have it"}
Let $\alpha \colon [a, b] \to \mathbb{R}$ be smooth with $\alpha' \ne 0$, and let
$$ f_\varepsilon(\theta, r) = \bigl( \theta + \alpha(r) + \varepsilon F(\theta, r) , \; r + \varepsilon G(\theta, r) \bigr) $$ {#eq:kam-twist}
with $F$ and $G$ smooth and of period $2\pi$ in $\theta$. They may also depend smoothly on $\varepsilon$. Suppose that each closed curve around the annulus that is close to a circle $r = \text{const}$ meets its image under $f_\varepsilon$. Let $\beta$ lie strictly between $\alpha(a)$ and $\alpha(b)$, and let $(\beta, 2\pi)$ be Diophantine. Then for small $\varepsilon > 0$ there is a closed invariant curve around the annulus, close to $\alpha(r) = \beta$, on which $f_\varepsilon$ is a rotation by $\beta$ in a suitable angle.
:::

Moser proved this in 1962 [@moser1962], and it is enough that $F$ and $G$ have sufficiently many derivatives. We do not prove it here. The condition on closed curves replaces the Hamiltonian structure. It holds for the kicked rotor. The mean of $K\sin q$ is $0$, so a curve around the cylinder and its image have the same area below them, and they must meet. With $\alpha(p) = p$ and $\varepsilon = K$ the theorem gives infinitely many invariant circles for small $K$.

::: example ex:kam-forced (A forced rotor stays bounded)
Let $H = \frac12p^2 + \varepsilon U(q, t)$, where $U$ is smooth and has the period $2\pi$ in $q$ and in $t$. The map of the state from the time $0$ to the time $2\pi$ is
$$ q' = q + 2\pi p + O(\varepsilon) , \qquad p' = p + O(\varepsilon) . $$ {#eq:kam-forced}
It has the form @eq:kam-twist with $\alpha(p) = 2\pi p$. It preserves area by @prop:kam-section-area. The momentum changes at the rate $-\varepsilon\,\partial U/\partial q$, and the mean of this over $q$ is $0$. As for the kicked rotor, a curve around the cylinder has the same area below it as its image. So for small $\varepsilon$ there are invariant circles in each strip $m \le p \le m + 1$ with $\lvert m\rvert \le M$. An orbit that starts with $\lvert p\rvert \le M - 1$ stays between two of them, and $p$ is bounded for all time. The bound @eq:kam-trivial would allow a growth without limit.
:::

How large can $K$ be? Greene studied the circle with the golden frequency. He found numerically that it breaks at $K \approx 0.971635$, and that no other circle survives longer [@greene1979]. This is not a theorem. It is proved that no circle around the cylinder exists for $K > 4/3$ [@mather1984], and with the help of a computer for $K > 63/64$ [@mackay1985].

::: check chk:kam-standard-map
1. Compute the first three kicks from $(q, p) = (\pi/2, 0)$ for $K = \pi/2$.
2. Why is $q = \pi$, $p = 2\pi$ a fixed point on the cylinder but not a point of rest of the wheel?
3. For which $K$ does the fixed point $(\pi, 0)$ have complex eigenvalues with the angle $\pi/2$?
:::
