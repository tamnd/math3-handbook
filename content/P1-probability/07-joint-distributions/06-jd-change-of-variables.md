---
title: Functions of two variables and Bertrand's paradox
---

A dart lands at the point $(X, Y)$, where $X$ and $Y$ are independent and standard normal, as in @fig:jd-joint-density-surface. How far from the centre does it land? The distance $R = \sqrt{X^2 + Y^2}$ and the angle $\Theta$ of the point are two new random variables, functions of the pair $(X, Y)$. In this section we find their joint law. For one variable, @thm:density-transform gave the density of $g(X)$ for a monotone $g$, with the factor $|h'|$ of the inverse $h$. In the plane the factor is a determinant. Then we come back to Bertrand's chords.

## The change of variables in the plane {#sec:jd-plane-link link=N2}

This part uses the change of variables in double integrals from N2, Chapter 11. We state the formula, justify it for linear maps and polar coordinates, and point to N2 for the proof. Nothing later in P1 depends on this part.

Let $D$ and $E$ be open sets of the plane, and let $T : D \to E$ be a bijection with the inverse $S : E \to D$. Write $S(u, v) = (x(u, v), y(u, v))$, and assume that $T$ and $S$ have continuous partial derivatives. The Jacobian of $S$ is the determinant
$$ J_S(u, v) = \frac{\partial x}{\partial u} \frac{\partial y}{\partial v} - \frac{\partial x}{\partial v} \frac{\partial y}{\partial u} . $$
Near a point, $S$ is close to a linear map, and it takes a small rectangle of the sides $du$ and $dv$ to nearly a parallelogram of the area $|J_S(u, v)| \, du \, dv$.

::: theorem thm:jd-change-of-variables (Change of variables in the plane)
Let $(X, Y)$ have a joint density $f$ that is 0 outside $D$, and let $T$, $S$ be as above. Then $(U, V) = T(X, Y)$ has the joint density
$$ g(u, v) = f\big(S(u, v)\big) \, |J_S(u, v)| \quad \text{for } (u, v) \in E , \qquad g = 0 \text{ outside } E . $$
:::

::: proof
N2, Chapter 11 proves the change of variables formula $\iint_{S(B)} f(x, y) \, dx \, dy = \iint_B f(S(u, v)) \, |J_S(u, v)| \, du \, dv$ for regions $B \subseteq E$. With $B$ a rectangle, $\{(U, V) \in B\} = \{(X, Y) \in S(B)\}$, so
$$ \mathbb{P}\big((U, V) \in B\big) = \iint_{S(B)} f = \iint_B g , $$
which is @def:joint-density for $g$.
:::

::: lean thm:jd-change-of-variables
:::

Linear maps need only one-variable calculus. Take the shear $U = X + cY$, $V = Y$, with the inverse $S(u, v) = (u - cv, v)$ and $J_S = 1$. Substitute $x = s - cy$ in the inner integral, for fixed $y$:
$$ \mathbb{P}(U \le u, V \le v) = \int_{-\infty}^{v} \int_{-\infty}^{u - cy} f(x, y) \, dx \, dy = \int_{-\infty}^{v} \int_{-\infty}^{u} f(s - cy, y) \, ds \, dy . $$
So $(U, V)$ has the joint density $f(u - cv, v)$, as the theorem says. Changes of scale and the exchange of $X$ and $Y$ work in the same way. Each invertible $2 \times 2$ matrix is a product of such elementary maps (A1), and the factors $|J|$ multiply like the determinants.

For polar coordinates, let $D$ be the plane without the half-line $\{(x, 0) : x \ge 0\}$, and $E = (0, \infty) \times (0, 2\pi)$, with $S(r, \theta) = (r \cos\theta, r \sin\theta)$. Then
$$ J_S(r, \theta) = \cos\theta \cdot r \cos\theta - (-r \sin\theta) \cdot \sin\theta = r . $$
Here the factor can be checked by elementary geometry. The set $\{r_1 < r \le r_2, \ \theta_1 < \theta \le \theta_2\}$ is a piece of a ring with the area $\frac12 (\theta_2 - \theta_1)(r_2^2 - r_1^2) = \int_{\theta_1}^{\theta_2} \int_{r_1}^{r_2} r \, dr \, d\theta$. The half-line that we removed is a line, so it has the probability 0.

::: example ex:jd-polar-normal (A worked example: the dart in polar coordinates)
Let $X$ and $Y$ be independent and standard normal, with the joint density $f(x, y) = \frac{1}{2\pi} e^{-(x^2 + y^2)/2}$. Let $(R, \Theta)$ be the polar coordinates of $(X, Y)$. By @thm:jd-change-of-variables,
$$ g(r, \theta) = \frac{1}{2\pi} e^{-r^2/2} \cdot r = \frac{1}{2\pi} \cdot r e^{-r^2/2} , \qquad r > 0 , \ 0 < \theta < 2\pi . $$
The density factors, so by @thm:independence-product-density, $R$ and $\Theta$ are independent, $\Theta$ is uniform on $(0, 2\pi)$, and $R$ has the density $r e^{-r^2/2}$. The dart lands within the distance $r$ with the probability
$$ \mathbb{P}(R \le r) = \int_0^r s e^{-s^2/2} \, ds = 1 - e^{-r^2/2} . $$
For $r = 1$ this is $0.39$, and for $r = 2$ it is $0.86$. Also $\mathbb{P}(R^2 > t) = e^{-t/2}$, so $R^2 = X^2 + Y^2$ has the exponential law with the rate $\frac12$.
:::

The example also works backwards. In 1958 George Box and Mervin Muller used it to make normal random numbers from uniform ones [@boxmuller1958]. Let $U_1$ and $U_2$ be independent and uniform on $(0, 1)$, and put $R = \sqrt{-2 \log U_1}$ and $\Theta = 2\pi U_2$. Then $\mathbb{P}(R > r) = \mathbb{P}(U_1 < e^{-r^2/2}) = e^{-r^2/2}$, so $R$ has the density $r e^{-r^2/2}$, and $\Theta$ is uniform on $(0, 2\pi)$. By the example, $X = R \cos\Theta$ and $Y = R \sin\Theta$ are two independent standard normal variables. @fig:jd-polar-normal shows such pairs. Chapter 13 uses this method for simulation.

::: figure fig:jd-polar-normal {fig=p1-polar-normal width=1}
Two independent normal variables in polar form. (a) 400 pairs made by the method of Box and Muller, with the circles $r = 1$ and $r = 2$ and the polar coordinates of one point. The angle is uniform, so the cloud looks the same in each direction. (b) A histogram of the 400 distances $R$, with the density $r e^{-r^2/2}$.
:::

## Bertrand's paradox

Now we come back to the chords of @fig:jd-bertrand-chords. Let the circle be the unit circle. A chord at the distance $d \in [0, 1)$ from the centre has the length $2\sqrt{1 - d^2}$, since half of the chord, the distance $d$ and a radius form a right triangle. The side of the inscribed equilateral triangle is $\sqrt3$, and $2\sqrt{1 - d^2} > \sqrt3$ exactly when $d < \frac12$. So in each model we need the probability that the distance of the chord from the centre is less than $\frac12$.

1. Two endpoints. Let the endpoints have the angles $A$ and $B$, independent and uniform on $[0, 2\pi)$. The angle $\Delta$ from $A$ to $B$, counted counterclockwise in $[0, 2\pi)$, is uniform: for each fixed value of $A$ it is uniform, and $A$ is independent of $B$. The chord has the length $2 \sin(\Delta / 2)$. This is more than $\sqrt3$ exactly when $\Delta / 2 \in (\frac{\pi}{3}, \frac{2\pi}{3})$, an interval of the length $\frac{2\pi}{3}$ for $\Delta$. The probability is $\frac13$.
2. A distance on a radius. Choose a uniform direction, and on the radius in this direction a distance $d$ uniform on $[0, 1]$; take the chord perpendicular to the radius at that point. Then $\mathbb{P}(d < \frac12) = \frac12$.
3. A midpoint. Choose a point $M$ uniform in the disc, and take the chord with the midpoint $M$. Its distance from the centre is $|M|$, and $|M| < \frac12$ means that $M$ is in the disc of the radius $\frac12$. The probability is the ratio of the areas, $\frac{\pi/4}{\pi} = \frac14$.

The three answers are correct, for three different experiments. The package `examples/P1/bertrand` draws chords by the three methods. Here is the second one:

```go file=examples/P1/bertrand/bertrand.go region=radius
d := r.Float64() // the distance of the chord from the centre
return 2 * math.Sqrt(1-d*d)
```

With $10^6$ chords for each model, the fractions of long chords and the mean lengths are:

| model | long chords | exact | mean length | exact |
|---|---|---|---|---|
| two endpoints | 0.3336 | $\frac13$ | 1.2730 | $4/\pi \approx 1.2732$ |
| distance on a radius | 0.4991 | $\frac12$ | 1.5699 | $\pi/2 \approx 1.5708$ |
| midpoint in the disc | 0.2500 | $\frac14$ | 1.3333 | $\frac43$ |

Each fraction is within two standard deviations $\sqrt{p(1 - p)/10^6} \le 0.0005$ of its exact value, as @ex:jd-sample-mean predicts for a mean of independent indicators. The exact mean lengths come from @thm:lotus.

Which model is the right one? For Bertrand, none. In 1973 Edwin Jaynes looked at long straws thrown onto a circle on the floor [@jaynes1973]. The answer should not change when the circle is moved or scaled a little. Only the second model has this property, and his throws gave about $\frac12$.

::: pitfall pit:jd-uniform-depends-on-coordinates (Uniform in which coordinates?)
"Uniform" has a meaning only for a given set of coordinates. A point with the polar coordinates $R$ uniform on $(0, 1)$ and $\Theta$ uniform on $(0, 2\pi)$ is not uniform in the disc. Half of such points lie in the disc of the radius $\frac12$, which has a quarter of the area. Bertrand's second and third models differ in this way: the distance of the chord is uniform in the second model, and the area is uniform in the third.
:::

::: check chk:jd-change-of-variables
1. A point $(X, Y)$ is uniform in the unit disc. Find $\mathbb{P}(R \le r)$ for $R = \sqrt{X^2 + Y^2}$ and the density of $R$.
2. For the normal dart, with $X$ and $Y$ independent and standard normal, find $\mathbb{P}(X^2 + Y^2 > 4)$ and $\mathbb{P}(Y > 0, \ X^2 + Y^2 \le 1)$.
3. In the model of two endpoints, find the probability that the chord is longer than the radius.
:::
