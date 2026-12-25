---
title: The fastest descent
---

In June 1696 Johann Bernoulli asked the mathematicians of Europe for the curve of fastest descent between two points [@bernoulli1696]. The curve is the **brachistochrone**, from the Greek words for shortest and time. We write its problem as an integral, and we compute that integral for the wires of @fig:varp-opening.

## The time along a wire

Let the bead have the mass $m$, and measure the depth $y$ downward from the start. The force of the wire is normal to the wire and does no work. So the energy $\frac12 m v^2 - mgy$ keeps its value at the start, which is $0$, and the speed at the depth $y$ is $v = \sqrt{2gy}$.

Let the wire be $\sigma(s) = (x(s), y(s))$ for $0 \le s \le 1$, a $C^1$ curve with $\sigma(0) = (0, 0)$ and $y(s) > 0$ for $s > 0$. A piece of the length $\lvert\sigma'(s)\rvert \, ds$ takes the time $\lvert\sigma'(s)\rvert \, ds/v$. The time of descent is
$$ T(\sigma) = \int_0^1 \frac{\lvert\sigma'(s)\rvert}{\sqrt{2g\,y(s)}} \, ds . $$ {#eq:varp-descent-time}
At $s = 0$ the integrand need not be bounded, since the bead starts from rest. If $y'(0) > 0$, then $y(s) \ge cs$ for some $c > 0$ and all $s \in [0, 1]$. The integrand is then at most $C/\sqrt s$ with a constant $C$, and the improper integral converges.

The straight line $\sigma(s) = (as, bs)$ to the point $(a, b)$, with $a \ge 0$ and $b > 0$, has the time
$$ T = \sqrt{\frac{a^2 + b^2}{2gb}} \int_0^1 \frac{ds}{\sqrt s} = \sqrt{\frac{2(a^2 + b^2)}{gb}} . $$ {#eq:varp-line-time}
For the cycloid (@def:pmc-cycloid) $x = r(\theta - \sin\theta)$, $y = r(1 - \cos\theta)$ the length element is $r\sqrt{2 - 2\cos\theta} \, d\theta$ and the speed is $\sqrt{2gr(1 - \cos\theta)}$. The quotient is constant, $\sqrt{r/g} \, d\theta$. So the bead reaches the point with the parameter $\theta_1$ at the time
$$ T = \theta_1 \sqrt{r/g} . $$ {#eq:varp-cycloid-time}

## Computing the time

::: algorithm alg:varp-descent-time (The time of descent along a curve)
1. input: a $C^1$ curve $(x(s), y(s))$ on $[0, 1]$ with $y(0) = 0$, $y'(0) > 0$ and $y > 0$ on $(0, 1]$; $g > 0$; the number $n \ge 1$ of nodes
2. set $\Sigma = 0$
3. for $i = 0, \dots, n - 1$: set $u = (i + \frac12)/n$ and $s = u^2$, and add $2u\lvert\sigma'(s)\rvert/\sqrt{2g\,y(s)}$ to $\Sigma$
4. return $\Sigma/n$
:::

The substitution $s = u^2$ turns @eq:varp-descent-time into the integral of $f(u) = 2u\lvert\sigma'(u^2)\rvert/\sqrt{2g\,y(u^2)}$ over $[0, 1]$. Since $y(u^2)/u^2 \to y'(0) > 0$, the function $f$ has a finite limit at $u = 0$. So $f$ extends to a continuous function, and its midpoint sums converge to its integral. The nodes are never $0$, so step 3 divides by a positive number. The function `DescentTime` of the package `variational` carries out the steps.

```go file=examples/C8/variational/variational.go region=descent
sum := 0.0
for i := 0; i < n; i++ {
    u := (float64(i) + 0.5) / float64(n)
    s := u * u
    speed := math.Sqrt(2 * g * y(s))
    sum += 2 * u * math.Hypot(dx(s), dy(s)) / speed
}
return sum / float64(n)
```

::: example ex:varp-descent-times (Four wires to one point)
Let $(a, b) = (\pi, 2)$ and $g = 9.81$. The cycloid with $r = 1$ reaches this point at $\theta_1 = \pi$, its lowest point. To use the algorithm, set $\theta = \pi\sqrt s$. Then $y'(0) = \pi^2/2 > 0$, and $f$ is constant.

| Wire | Time in s |
| --- | --- |
| straight line, @eq:varp-line-time | $1.18904$ |
| arc of the circle with the center $(R, 0)$, $R = (\pi^2 + 4)/(2\pi) = 2.20742$ | $1.02848$ |
| parabola $y = 2\sqrt{x/\pi}$ | $1.01287$ |
| cycloid, $\pi/\sqrt g$ | $1.00303$ |

The line takes about $19$ percent longer than the cycloid. A steep start gives speed early, and that gain is larger than the loss from the longer path. Galileo knew that arcs of a circle are faster than their chords, and he inferred that the arc of a circle is the fastest path [@galilei1914, Third Day]. The table shows that it is not.
:::

A table of examples cannot show that the cycloid is best among all curves. For that we need a condition that the best curve must satisfy.

::: check chk:varp-opening
1. Check that @eq:varp-line-time gives the time of free fall from the height $b$ when $a = 0$.
2. The end of a straight wire must lie on the vertical line $x = a$, with $a > 0$. Which end gives the least time, and what is this time?
3. A wire starts horizontally, as $\sigma(s) = (s, s^2)$. What does @eq:varp-descent-time give, and what does the bead do?
:::
