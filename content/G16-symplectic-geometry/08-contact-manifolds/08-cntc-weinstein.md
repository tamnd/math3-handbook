---
title: Weinstein's conjecture
---

All our examples of Reeb flows on closed manifolds had closed orbits. The ellipsoid has at least two. On the torus $T^3$ there are infinitely many. Is there always one?

This is not a property of flows in general. In @ex:hflw-linear-flow a Hamiltonian flow on a closed level of $T^4$ has no closed orbit at all. But on that level the symplectic form is not exact, so the level does not have contact type. Rabinowitz had found periodic orbits on special hypersurfaces of $\mathbb{R}^{2n}$. Weinstein looked for the geometric content of the hypotheses, and in 1979 he formulated a conjecture with the contact condition [@weinstein1979]. Today it is stated for all contact forms.

The **Weinstein conjecture** says: *for each contact form on a closed manifold, the Reeb field has a closed orbit.* It speaks of every form, not of one form for each structure. This is a strong claim, since by @ex:cntc-forms-differ the closed orbits change with the form.

## What is known

The following cases are theorems, which we state without proof.

- *Hypersurfaces in a phase space.* In 1987 Viterbo proved the conjecture for closed hypersurfaces of contact type in $\mathbb{R}^{2n}$ [@viterbo1987]. Chapter 11 proves this case with symplectic capacities.
- *Overtwisted structures and the sphere.* In 1993 Hofer proved it in dimension $3$ for overtwisted structures and for all contact forms on $S^3$ [@hofer1993]. He used holomorphic curves in the symplectization.
- *Dimension three.* In 2007 Taubes proved it for all closed manifolds of dimension $3$, with the equations of Seiberg and Witten [@taubes2007].

In higher dimensions there are results for many classes of manifolds. A preprint of Oh, posted in December 2024, announced a proof of the general case [@oh2024]. The author withdrew it in September 2025, because he could not rule out one possibility in the argument. As of December 2026 we know of no proof, so we call the general case open.

## A test by a program

For the unit ball $\{\pi(|z_1|^2 + |z_2|^2) \le 1\}$ all Reeb orbits on the boundary are closed with the period $1$. What remains of them after a small change? Take the star-shaped hypersurface
$$ S_\varepsilon = \{H = 1\} , \qquad H = \pi(|z_1|^2 + |z_2|^2) + \varepsilon\pi^2q_1^2q_2^2 . $$ {#eq:cntc-quartic}
In the direction $u$ its points are closer to $0$ by a factor that depends on $q_1$ and $q_2$. By @eq:cntc-period and @eq:cntc-sphere-forms, we expect that the period of an orbit that survives is its old period, minus $\varepsilon$ times the mean of $\pi^2q_1^2q_2^2$ over the old orbit. The orbits that survive should be those at which this mean is critical among all orbits. The mean is
$$ m = \frac{\pi^2}{4}|z_1|^2|z_2|^2\Big(1 + \frac12\cos 2\phi\Big) , $$ {#eq:cntc-mean}
where $\phi$ is the angle between $z_1$ and $z_2$. The orbits of the ball form the sphere $\mathbb{C}P^1$. On it $m$ has six critical points: $z_2 = 0$ and $z_1 = 0$ with $m = 0$, and four points with $\pi|z_1|^2 = \pi|z_2|^2 = \frac12$. There $\phi = 0, \pi$ gives $m = \frac{3}{32}$, and $\phi = \pm\frac\pi2$ gives $m = \frac{1}{32}$.

This is a heuristic argument. The program tests it. It starts at each of the six circles and looks for a point $z$ and a time $T$ such that the flow of $H$ brings $z$ back.

```go file=examples/G16/contact/contact.go region=closed
// Closed looks for a closed characteristic of {H = 1} in R^4 near z, with the period near T for the field of H.
// It runs Gauss-Newton steps for the equations flow_T(z) = z, H(z) = 1 and (z - z0).X(z0) = 0.
func Closed(h func(Vec) float64, x func(Vec) Vec, z Vec, T float64) (Vec, float64, float64) {
    z0 := z
    res := func(u [5]float64) (r [6]float64) {
        p := Vec{u[0], u[1], u[2], u[3]}
        e, x0 := Flow(x, p, u[4]), x(z0)
        for i := range p {
            r[i] = e[i] - p[i]
            r[5] += (p[i] - z0[i]) * x0[i]
        }
        r[4] = h(p) - 1
        return r
    }
    u := [5]float64{z[0], z[1], z[2], z[3], T}
    for k := 0; k < 12; k++ {
        u = gaussNewton(res, u)
    }
    worst := 0.0
    for _, r := range res(u) {
        worst = math.Max(worst, math.Abs(r))
    }
    return Vec{u[0], u[1], u[2], u[3]}, u[4], worst
}
```

For $\varepsilon = 0.1$ it finds six closed characteristics, with errors below $10^{-10}$ in the equations. The table compares the areas, which are the periods of the Reeb field.

| Orbit | $1 - \varepsilon m$ | Computed period |
|---|---|---|
| $z_2 = 0$, and $z_1 = 0$ | $1$ | $1$ |
| near $z_1 = \pm z_2$ | $0.990625$ | $0.99095$ |
| near $z_1 = \pm iz_2$ | $0.996875$ | $0.99690$ |

In the first row the numbers are exact, because on the plane $z_2 = 0$ the field $X_H$ is that of the ball. The other differences are of the order $\varepsilon^2$. A computation of this kind finds orbits near a known one. It does not show that there are no others, and it proves no case of the conjecture.

## The shortest period

For the ellipsoid $\partial E(a, b)$ with $a \le b$ the shortest period is $a$. This is the area of the smallest disc that a coordinate plane cuts out of $E(a, b)$. Can one see this number from outside, without the flow? Imagine that we push $E(a, b)$ through a hole, or into a cylinder, by symplectic maps. Chapters 10 and 11 define symplectic capacities, and for the ellipsoid the shortest period turns out to be such a number. There closed orbits become a tool to show that one domain does not fit into another.

::: check chk:cntc-weinstein
1. Why does @ex:hflw-linear-flow not contradict the conjecture?
2. Show that $S_\varepsilon$ is star-shaped for each $\varepsilon \ge 0$.
3. Name two closed manifolds of dimension $3$ for which this chapter proves the conjecture for one contact form, and find a closed orbit on each.
:::
