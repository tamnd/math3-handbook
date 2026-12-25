---
title: Computing critical values
---

::: algorithm alg:msrd-cantor-map (The function that climbs on a Cantor set)
*Input:* $x \in [0, 1]$ and a depth $D \geq 3$.

*Output:* $g(x)$ with an error of at most $3^{-D}$, and $g'(x)$ with an error of at most $2s_D$.

1. Start with $I = [0, 1]$ for $C$ and $J = [0, 1]$ for $K$.
2. For $n = 0, \dots, D - 1$ find the gap of $I$. If $x$ lies in it, let $t \in (0, 1)$ be its position there and $c$ the first point of $J$. Return $c + 3^{-n-1}(1 + h(t))$ and $s_n h'(t)$. If $x$ lies on one side of the gap, replace $I$ and $J$ by their parts on this side.
3. Return the first point of $J$, and $0$ for the derivative.
:::

*Why it is correct.* In each step $g$ maps $I$ onto $J$. After $D$ steps $J$ has length $3^{-D}$, and $g' \leq 2s_D$ on $I$ because the slopes do not increase from step $3$ on.

In the program `a` and `c` are the first points of $I$ and $J$, and `k` is the length of $J$. The function `step` returns $h(t)$ and $h'(t)$.

```go file=examples/G9/sard/cantor.go region=cantor
// Climb returns g(x) and g'(x) for 0 <= x <= 1. The error of g is at most 3^-depth.
func Climb(x float64, depth int) (g, slope float64) {
    a, c, k := 0.0, 0.0, 1.0 // at step n we have k = 3^-n
    for n := range depth {
        size := math.Ldexp(1, -n) / float64(n+1)
        child := math.Ldexp(1, -n-1) / float64(n+2)
        gap := size - 2*child
        t := (x - a - child) / gap
        switch {
        case t <= 0:
        case t < 1:
            h, dh := step(t)
            return c + k/3*(1+h), k / 3 / gap * dh
        default:
            a, c = a+child+gap, c+2*k/3
        }
        k /= 3
    }
    return c, 0
}
```

The package `examples/G9/sard` contains this algorithm and the next one. In rational numbers it finds that $g$ sends all $2048$ end points of the intervals of step $10$ of $C$ to those of $K$.

Now let $f$ be a trigonometric polynomial with period $2\pi$ in $x$ and $y$, that is, a function on the torus.

::: algorithm alg:msrd-critical-values (Critical points from many starts)
*Input:* a trigonometric polynomial $f$ and a number $s$.

*Output:* a list of critical points of $f$ with their values.

1. From each point of a grid of $s \times s$ points run Newton's method for the equation $df = 0$.
2. If it reaches a point with $|df| < 10^{-11}$, add this point to the list, unless it is there already.
3. Add $1$ for each critical point where the determinant of the second derivatives is positive, and $-1$ where it is negative.
:::

*What it proves.* The list can miss a critical point. On the torus the sum of step 3 over all critical points is $0$ if they are nondegenerate, by the theorem of Poincaré and Hopf (Chapter 4). So another sum shows that a point is missing.

For the height $(2 + \cos y)\cos x$ on the torus with the radii $2$ and $1$, the program finds four points with the values $-3, -1, 1, 3$. They are the points with $x, y \in \{0, \pi\}$.

A grid can also give a set that contains all critical values. Let $B$ be a bound for the norm of the second derivative of $f$. Let $h = \sqrt{2} \, \pi/s$, so that each point of the torus has a grid point within the distance $h$. If $p$ is critical and $z$ is a grid point near it, then
$$ |df_z| \leq Bh , \qquad |f(z) - f(p)| \leq \tfrac12 Bh^2 . $$ {#eq:msrd-blind}
Mark the grid points with $|df_z| \leq Bh$. All critical values lie in the union $E_s$ of the intervals of length $Bh^2$ around the values $f(z)$ at the marked points. For the height we take $B = 4$:

| $s$ | $25$ | $50$ | $100$ | $200$ |
| --- | --- | --- | --- | --- |
| marked points | $79$ | $60$ | $60$ | $60$ |
| length of $E_s$ | $1.678$ | $0.315$ | $0.0789$ | $0.0197$ |

Does the length go to $0$ for each $f$? Let $V_\eta$ be the set of all numbers $f(z) + t$ with $|df_z| \leq \eta$ and $|t| \leq \eta$. It is compact, and $E_s \subseteq V_\eta$ for large $s$. The intersection of all $V_\eta$ is the set of the critical values. So the length of $V_\eta$ goes to the length of this set, and this is $0$ by @thm:msrd-morse-sard.

::: check chk:msrd-computing
1. Use @alg:msrd-cantor-map by hand for $x = \frac12$. Which value and which derivative do you get?
2. Prove the two estimates in @eq:msrd-blind.
3. Let all critical points of $f$ be nondegenerate. Show that the length of $E_s$ is at most a constant times $1/s^2$.
:::
