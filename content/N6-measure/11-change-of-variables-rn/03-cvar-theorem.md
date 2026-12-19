---
title: The change of variables theorem
---

A diffeomorphism $\varphi : U \to V$ between open sets of $\mathbb{R}^n$ is a bijection such that $\varphi$ and $\varphi^{-1}$ are of class $C^1$ (@def:diffeomorphism). The map of @fig:cvar-opening is an example, with $U = \{ x > 0 \}$ and $V$ the plane without the half line $\{ (u, 0) : u \le 0 \}$.

::: theorem thm:cvar-change-of-variables (Change of variables)
Let $U, V \subseteq \mathbb{R}^n$ be open, and let $\varphi : U \to V$ be a $C^1$ diffeomorphism.

1. For every measurable $E \subseteq U$, $m(\varphi(E)) = \int_E |\det D\varphi| \, dm$.
2. For every measurable $f : V \to [0, \infty]$,
$$ \int_V f \, dm = \int_U (f \circ \varphi) \, |\det D\varphi| \, dm . $$ {#eq:cvar-cov}
3. A measurable $f : V \to \mathbb{R}$ is integrable on $V$ if and only if $(f \circ \varphi) |\det D\varphi|$ is integrable on $U$, and then @eq:cvar-cov holds.
:::

::: proof
The plan has four steps. The measure $E \mapsto m(\varphi(E))$ has a density $g$. Small cubes and @prop:cvar-cube-image give $g \le |\det D\varphi|$. Monotone convergence carries the inequality to functions. The same inequality for $\varphi^{-1}$ gives equality.

*A measure.* For measurable $E \subseteq U$ put $\nu(E) = m(\varphi(E))$, which is defined by @cor:cvar-c1-measurable. Since $\varphi$ is one-to-one, $\nu$ is a measure. If $m(E) = 0$, then $\nu(E) = 0$, so $\nu \ll m$. A compact set $K \subseteq U$ has the compact image $\varphi(K)$, so $\nu(K) < \infty$, and $U$ is a countable union of compact sets. So $\nu$ is σ-finite, and by @thm:radn-radon-nikodym there is a measurable $g : U \to [0, \infty)$ with $\nu(E) = \int_E g \, dm$ for every measurable $E \subseteq U$.

*The density is at most $|\det D\varphi|$.* Let $K \subseteq U$ be compact. Then $g \mathbf{1}_K$ is integrable on $\mathbb{R}^n$, since $\nu(K) < \infty$, and by @thm:ldiff-lebesgue-differentiation almost every point is a Lebesgue point of it. The interiors of countably many such sets $K$ cover $U$, and for $x$ inside $K$ the small cubes about $x$ lie in $K$. The cubes $Q(x, s)$ lie in the balls $B(x, \sqrt{n} s)$ and fill a fixed part of them, so they shrink nicely to $x$ as $s \to 0$ (@def:ldiff-shrink-nicely). So by @prop:ldiff-nicely and @prop:cvar-cube-image, for almost every $x \in U$ and every $\varepsilon > 0$,
$$ g(x) = \lim_{s \to 0} \frac{1}{s^n} \int_{Q(x, s)} g \, dm = \lim_{s \to 0} \frac{m(\varphi(Q(x, s)))}{s^n} \le |\det D\varphi(x)| + \varepsilon . $$
So $g \le |\det D\varphi|$ almost everywhere, and
$$ m(\varphi(E)) \le \int_E |\det D\varphi| \, dm \qquad \text{for every measurable } E \subseteq U . $$ {#eq:cvar-half}

*Functions.* Let $f \ge 0$ be measurable on $V$. The set $\{ f \circ \varphi > t \}$ is $\varphi^{-1}(\{ f > t \})$, which is measurable by @cor:cvar-c1-measurable for $\varphi^{-1}$. For $f = \mathbf{1}_{\varphi(E)}$ we have $f \circ \varphi = \mathbf{1}_E$, so @eq:cvar-half says $\int_V f \le \int_U (f \circ \varphi) |\det D\varphi|$. This holds for simple $f$ by linearity, and for every measurable $f \ge 0$ by the monotone convergence theorem (@thm:mct-monotone).

*Equality.* The inverse $\psi = \varphi^{-1} : V \to U$ is a $C^1$ diffeomorphism too. By the chain rule $D\varphi(\psi(y)) \, D\psi(y) = I$, so $|\det D\varphi(\psi(y))| \, |\det D\psi(y)| = 1$. Apply the inequality to $\psi$ and to the function $h = (f \circ \varphi) |\det D\varphi|$ on $U$:
$$ \int_U (f \circ \varphi) |\det D\varphi| \, dm \le \int_V (h \circ \psi) |\det D\psi| \, dm = \int_V f \, dm . $$
So @eq:cvar-cov holds for $f \ge 0$, and part 1 is the case $f = \mathbf{1}_{\varphi(E)}$. For part 3, apply part 2 to $|f|$, $f^+$ and $f^-$.
:::

For $f$ continuous on a compact Jordan measurable set $D$, both sides are Riemann integrals. The Riemann integral over $D$ is the integral of $f \mathbf{1}_D$ over a box. The proof of @thm:lint-riemann works for boxes in $\mathbb{R}^n$, and with @prop:omeas-jordan it shows that these Riemann integrals agree with the Lebesgue integrals. So @thm:cvar-change-of-variables contains @thm:change-of-variables of N2. The density $g$ in the proof is the Radon-Nikodym derivative $\frac{d\nu}{dm}$, and the proof shows that $\frac{d\nu}{dm} = |\det D\varphi|$.

::: example ex:cvar-square-map
For the map $\varphi(x, y) = (x^2 - y^2, 2xy)$ we have $\det D\varphi(x, y) = 4(x^2 + y^2)$. It is one-to-one on $\{ x > 0 \}$. So for $Q = [0.5, 1.5] \times [0, 1]$,
$$ m(\varphi(Q)) = \int_{0.5}^{1.5} \int_0^1 4(x^2 + y^2) \, dy \, dx = 4 \Big( \frac{1.5^3 - 0.5^3}{3} + \frac13 \Big) = \frac{17}{3} . $$
:::

@alg:cvar-image-area checks this number by counting the points of a fine grid that lie in $\varphi(Q)$.

::: algorithm alg:cvar-image-area (Area of an image by counting)
1. given $\varphi$, the square $Q$, a box $W$ of side $a$ that holds $\varphi(Q)$, and $k \ge 1$
2. cut $W$ into $k^2$ squares of side $h = a / k$, and let $c$ be the number of their centres that lie in $\varphi(Q)$
3. return $c h^2$, and compare it with the midpoint sum of $|\det D\varphi|$ over $Q$
:::

A centre $(u, v)$ lies in $\varphi(Q)$ when its square root with $x > 0$ lies in $Q$.

```go file=examples/N6/jacobian/jacobian.go region=area
for i := range n {
    for j := range n {
        u := u0 + (float64(i)+0.5)*h
        v := v0 + (float64(j)+0.5)*h
        if InImage(u, v) {
            count++
        }
    }
}
```

::: check chk:cvar-theorem
1. Let $\varphi(x) = 2x$ on $\mathbb{R}^n$. Find $\int f(2x) \, dx$ in terms of $\int f$.
2. In the proof, why is $\nu \ll m$?
3. Is $\varphi(x) = x^3$ a $C^1$ diffeomorphism of $\mathbb{R}$?
:::
