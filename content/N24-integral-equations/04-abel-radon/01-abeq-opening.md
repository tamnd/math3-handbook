---
title: A slide with a given time
---

A bead slides without friction on a wire in a vertical plane. It starts at rest at the height $h$ and needs the time $T(h)$ to reach the ground (@fig:abeq-slide). If we know the wire, we can compute $T$. Niels Henrik Abel asked the converse question in 1823: we know the time $T(h)$ for each height, and we look for the wire.

::: figure fig:abeq-slide {fig=n24-abeq-slide width=0.72}
A bead on a wire. It started at rest at the height $h$ and is now at the height $y$. The thick part of the wire has the length $S(y)$.
:::

Let $S(y)$ be the length of the wire from the ground up to the height $y$. We assume that the height always decreases on the way down. Between the heights $h$ and $y$ the bead loses the potential energy $mg(h - y)$, and this is its kinetic energy $\frac12 m v^2$. So its speed at the height $y$ is $v = \sqrt{2g(h - y)}$. A piece of the wire of length $dS = S'(y) \, dy$ takes the time $\frac{dS}{v}$. The sum of these times is
$$ T(h) = \int_0^h \frac{S'(y)}{\sqrt{2g(h - y)}} \, dy . $$ {#eq:abeq-descent}
Here $S'$ is the unknown function, and it stands only under the integral. This is a Volterra equation of the first kind (@sec:volt-first-kind). Its kernel is infinite on the diagonal $y = h$, because the bead starts with the speed 0.

A length on the wire is at least the difference of the heights, so $S'(y) \ge 1$. For $S' = 1$ the bead falls straight down, and $T(h) = \sqrt{2h/g}$. No wire is faster than this.

For a given wire the integral is easy to compute, if we first remove the root. The substitution $y = h \sin^2 \psi$ in @eq:abeq-descent gives
$$ T(h) = \sqrt{\frac{2h}{g}} \int_0^{\pi/2} S'(h \sin^2 \psi) \, \sin \psi \, d\psi . $$ {#eq:abeq-descent-sine}

::: algorithm alg:abeq-descent (The time of descent)
Input: a function `ds` that returns $S'(y)$, the height $h$, the number $g$ and the number $n$ of steps. Output: an approximation of $T(h)$. The program takes the middle point of each step in @eq:abeq-descent-sine. It is the function `DescentTime` of the package `examples/N24/abel`.

```go file=examples/N24/abel/abel.go region=descent
sum := 0.0
d := math.Pi / 2 / float64(n)
for i := 0; i < n; i++ {
    psi := (float64(i) + 0.5) * d
    sum += ds(h*math.Sin(psi)*math.Sin(psi)) * math.Sin(psi) * d
}
return math.Sqrt(2*h/g) * sum
```
:::

We take three wires with $x$ and $y$ in meters, and $g = 9.81$ meters per second squared. The line has the angle $45^\circ$, so $S'(y) = \sqrt2$. The parabola is $y = \frac{x^2}{8}$ with $S'(y) = \sqrt{1 + \frac2y}$. The third wire is an arc of the cycloid $x = \varphi + \sin\varphi$, $y = 1 - \cos\varphi$, a curve that a point on a rolling circle with the radius 1 draws. For it $S'(y) = \sqrt{\frac2y}$, as @sec:abeq-tautochrone shows. The times are in seconds.

| height $h$ | 0.25 | 0.5 | 1 | 2 |
| --- | --- | --- | --- | --- |
| line | 0.3193 | 0.4515 | 0.6386 | 0.9030 |
| parabola | 1.0337 | 1.0631 | 1.1186 | 1.2197 |
| cycloid | 1.0030 | 1.0030 | 1.0030 | 1.0030 |

On the cycloid the time does not depend on the height. A bead that starts higher has a longer way, and it has exactly the speed that it needs. Christiaan Huygens found this with geometry in 1673 [@huygens1673]. Abel's method finds it from the equation, and it shows that the cycloids are the only smooth wires with this property.

The method solves @eq:abeq-descent for every function $T$ for which there is a solution. It uses the kernel a second time and an exchange of two integrals. The second half of the chapter meets the same kernel in another place: when we know the integrals of a function over the lines of the plane and look for the function.

::: check chk:abeq-opening
1. How long does a bead fall straight down from the height 1? Which entry of the table is equal to this number, and why?
2. For the time $T(h) = 0.4 \sqrt h$ there is no wire. Why?
3. Reflect the part of a wire that lies above a height $y_0$ in the vertical line through its point at this height. Does $T(h)$ change?
:::
