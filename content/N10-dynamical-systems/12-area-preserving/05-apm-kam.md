---
title: Invariant circles
---

@fig:apm-birkhoff zooms into a band of the cylinder for the standard map at $K = 0.8$. Two curves cross the band from side to side, and the map turns them by different amounts. Between them sits a chain of three islands around one periodic orbit, with a second periodic orbit in the gaps of the chain.

::: figure fig:apm-birkhoff {fig=n10-apm-birkhoff panels=1 width=1.0}
The standard map at $K = 0.8$ on the band $1.2 \le r \le 3.2$. Orbits from $(\pi, r)$ for $13$ values of $r$ from $2.1$ to $2.7$, followed for $3000$ steps. The orbits from $r = 2.1$ and $r = 2.7$ (accent) fill invariant circles with the rotation numbers $0.291$ and $0.425$. The dots are the orbit of type $1/3$ through $\theta = \pi$, with residue $0.15$, at the centres of three islands. The hollow dots are the orbit of type $1/3$ through $\theta = 0$, with residue $-0.15$, where the islands meet.
:::

An **invariant circle** of a map of the cylinder is a closed curve that goes once round the cylinder and that the map takes onto itself. The curves $r = c$ are invariant circles of $T_0$. Birkhoff proved that an invariant circle of a twist map is the graph $r = g(\theta)$ of a continuous function [@meiss1992]. The map restricted to it is a homeomorphism of the circle, so it has a rotation number $\rho$ (@def:rotn-rotation-number), measured in turns.

## The Poincaré-Birkhoff theorem

Between two invariant circles the map turns one less than $1/3$ of a turn per step, and the other more. Poincaré stated in 1912 that this forces periodic orbits of type $1/3$ between them [@poincare1912], and Birkhoff proved it a year later [@birkhoff1913a].

::: remark rem:apm-poincare-birkhoff (The Poincaré-Birkhoff theorem)
Let $F$ be an area-preserving homeomorphism of the annulus $\mathbb{S} \times [a, b]$ that maps each boundary circle onto itself. Suppose that a lift moves the points of $r = a$ in the direction of decreasing $\theta$ and the points of $r = b$ in the direction of increasing $\theta$. Then $F$ has at least two fixed points.
:::

We sketch the proof for a twist map. On each radial segment $\theta = c$ the displacement $\theta' - \theta$ grows with $r$, from a negative value to a positive one, so it vanishes at exactly one point $(c, g(c))$. The curve $C$ of these points goes round the annulus, and $F$ moves each of its points radially. So $F(C)$ is a graph $r = \tilde g(\theta)$ too. The region between $r = a$ and $C$ goes to the region between $r = a$ and $F(C)$, with the same area, so $g - \tilde g$ has the integral $0$ over a turn. If it is not identically zero it changes sign, so it has at least two zeros, and each zero is a fixed point.

Applied to $F^q$ shifted by $-2\pi p$, the theorem gives orbits of type $p/q$ in every band between invariant circles with rotation numbers on either side of $p/q$. For twist maps Birkhoff found at least two [@katok1995]. In @fig:apm-birkhoff they are the orbits found as a minimum and a saddle of $W$ in @sec:apm-twist. So invariant circles with rational rotation numbers are rare: they break up into chains of islands. Circles with irrational rotation numbers survive when the number is badly approximated by fractions.

## The theorem of Kolmogorov, Arnold and Moser

An irrational number $\omega$ satisfies the Diophantine condition with the constants $c > 0$ and $\nu \ge 2$ if
$$ \Big| \omega - \frac{p}{q} \Big| \ge \frac{c}{q^\nu} \qquad \text{for all integers } p \text{ and } q \ge 1 . $$ {#eq:apm-diophantine}
The golden number $\omega = (\sqrt5 - 1)/2$ satisfies it with $\nu = 2$. Over $q \le 1000$ the least value of $q^2 |\omega - p/q|$ is $0.381966$, at $q = 1$. For the Fibonacci denominators $q = 2, 3, 5, 8, 13$ the values are $0.472136$, $0.437694$, $0.450850$, $0.445825$ and $0.447744$, and they tend to $1/\sqrt5 = 0.447214$.

::: theorem thm:apm-kam (The KAM theorem for the standard map)
Let $\omega \in (0, 1)$ satisfy the Diophantine condition. There is a $K_0 > 0$ such that for $|K| < K_0$ the standard map $T_K$ has an invariant circle $r = g(\theta)$, with $g$ real analytic, on which $T_K$ is conjugate to the rotation by $2\pi\omega$.
:::

Kolmogorov announced the theorem for flows with analytic Hamiltonians [@kolmogorov1954], and Arnold proved it [@arnold1963]. Moser proved the version for twist maps of an annulus [@moser1962]. As $K \to 0$ the circles of the theorem fill all of a bounded band but for a part whose area tends to $0$ [@meiss1992]. So for small $K$ most orbits are regular, as at $K = 0.5$ in @fig:apm-standard.

## The last invariant circle

Greene found a test for a circle of rotation number $\omega$ that a computer can apply [@greene1979]. Let $p/q$ run through the best approximations of $\omega$, the Fibonacci ratios for the golden number. The orbit of type $p/q$ through $\theta = \pi$ has the residue
$$ R = \frac{2 - \operatorname{tr} M}{4} , \qquad M = DT_K^q \text{ at a point of the orbit} . $$ {#eq:apm-residue}
By @prop:apm-trace the orbit is elliptic when $0 < R < 1$ and hyperbolic when $R < 0$ or $R > 1$. The function `Residue` of the package `symplectic` computes it from the orbit that `PeriodicOrbit` finds:

| $p/q$ | $K = 0.93$ | $K = 0.95$ | $K = 0.9716$ | $K = 1$ |
|---|---|---|---|---|
| $3/5$ | $0.194$ | $0.216$ | $0.242$ | $0.2799$ |
| $8/13$ | $0.1379$ | $0.1829$ | $0.2465$ | $0.3617$ |
| $21/34$ | $0.05366$ | $0.1128$ | $0.2484$ | $0.6875$ |
| $55/89$ | $0.004404$ | $0.03101$ | $0.2487$ | $3.776$ |
| $144/233$ | $6.262 \times 10^{-6}$ | $0.001038$ | $0.2477$ | $388$ |
| $233/377$ | $9 \times 10^{-9}$ | $3.471 \times 10^{-5}$ | $0.2466$ | $4.004 \times 10^{4}$ |

Greene's criterion says that the circle exists when the residues tend to $0$, and that it has broken when they grow without bound. Near the critical value they stay close to $0.25$. The table shows all three behaviours, and Greene located the critical value at $K \approx 0.9716$. In @fig:apm-opening, at $K = 0.97$, the orbit of type $377/610$ has the residue $0.08$ and lies close to the golden circle. The criterion is supported by much evidence but not proved in general. MacKay and Percival proved that $T_K$ has no invariant circle for $K > 63/64$ [@mackay1985], improving the bound $K > 4/3$ of Mather [@mather1984]. Above the critical value no circle crosses the cylinder, and an orbit can climb in $r$ without limit.

::: check chk:apm-kam
1. Which invariant circles of $T_0$ have the rotation number $\frac13$? Are they made of periodic points?
2. Explain why no rational number satisfies @eq:apm-diophantine.
3. Find the residue of the fixed point $(0, 0)$ of $T_K$, viewed as an orbit of type $0/1$.
:::
