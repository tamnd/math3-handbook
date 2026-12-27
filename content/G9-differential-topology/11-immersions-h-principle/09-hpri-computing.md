---
title: Computing
---

The proofs of this chapter are constructions. This section makes a corrugated curve, writes an eversion of the sphere as a formula, and lets a program prove that the formula has no crease.

## A curve of a given length

::: algorithm alg:hpri-corrugate (Corrugation)
**Input:** a map $f$, a direction $j$, loops $\gamma_q$ with $\overline{\gamma_q} = \partial_jf(q)$, a natural number $N$, a point $q = (p, x)$.

**Output:** the value $f_N(q)$ of @eq:hpri-corrugation with $\chi = 1$.

1. Let $u$ be the fractional part of $N x_j$. This is allowed since $\Gamma(q, u)$ has period $1$ in $u$.
2. Compute $I_1 = \int_0^u \gamma_q(s) \, ds$ and $I_2 = \int_0^1 \gamma_q(s) \, ds$ with a rule for integrals.
3. Return $f(q) + \frac{1}{N} (I_1 - u I_2)$.
:::

In step 3 the mean $I_2$ is used and not $\partial_jf(q)$. So no derivative of $f$ is needed, and the result is continuous in $x_j$ even if $I_2$ has an error.

```go file=examples/G9/immersions/corrugate.go region=corrugate
func Corrugate(f func(float64) complex128, gamma Loops, N int) func(float64) complex128 {
    n := float64(N)
    return func(x float64) complex128 {
        g := func(s float64) complex128 { return gamma(x, s) }
        u := n*x - math.Floor(n*x)
        wave := integral(g, u) - complex(u, 0)*integral(g, 1)
        return f(x) + wave/complex(n, 0)
    }
}
```

The table in @ex:hpri-long-curve comes from this program. The number $\alpha$ is found by bisection, since $J$ is decreasing on $[0, \pi]$. Another program follows the regular homotopy of @eq:hpri-wg in $100$ steps. It goes from the circle with two turns to the curve $e^{2\pi i s} + 2 e^{4\pi i s}$, and it adds the small angles between neighbouring derivatives. At each step the turning number is $2$.

## An eversion by formulas

The formulas below follow Bednorz and Bednorz [@bednorz2019]. The cylinder with its parameters, the coordinate $h$, the maps that close the ends and the first component of the unwinding are theirs. So is the computation of the normal vector in @lem:hpri-cylinder. Apart from a vertical shift we changed three things. The factor $1 + 2az$ stands in place of an exponential function, the parameters $a$ and $p$ move together, and the height in the unwinding is simpler.

*A cylinder.* The sphere without its poles is a cylinder. Write a point of $S^2$ as $(\zeta, s)$ with $\zeta \in \mathbb{C}$, $s \in \mathbb{R}$ and $|\zeta|^2 + s^2 = 1$. For $\zeta \neq 0$ let $\varphi$ be the angle of $\zeta$ and $h = 2s/|\zeta|^2$. Since $h = 2s/(1 - s^2)$ increases from $-\infty$ to $\infty$, $(h, \varphi)$ are coordinates on the sphere without its poles. For real $t$ and for $p \in [0, 1]$ put $u = e^{i\varphi}$, $\kappa = 1 - p$ and
$$ G_{t,p}(h, \varphi) = (w, z), \qquad w = tu + i(hu + p \overline{u}), \qquad z = h \sin 2\varphi - \frac{t}{2} \cos 2\varphi - \kappa h . $$ {#eq:hpri-cylinder}
We only use the pairs with $p = 1$, $|t| \leq 3/2$ and the pairs with $t = 3/2$, $0 \leq p \leq 1$. For fixed $\varphi$ the image is a line. So each surface is made of straight lines, one for each $\varphi$.

::: lemma lem:hpri-cylinder (The cylinder has no crease) {lean="none: a computation for one family of maps; it was not formalized"}
For these pairs $(t, p)$ the map $G_{t,p}$ is an immersion. For $t = 3/2$ we have $|w| \geq 1/2$.
:::

::: proof
The derivatives of $w$ are $w_h = iu$ and $w_\varphi = itu - hu + p\overline{u}$. The vertical component of the normal vector $G_h \times G_\varphi$ is the imaginary part of $\overline{w_h} w_\varphi$, which is $h - p \cos 2\varphi$. Where it is not $0$, the map is an immersion. Let $h = p \cos 2\varphi$. Then $w_\varphi = iu(t - p \sin 2\varphi)$. We write the horizontal component of the normal vector as a complex number:
$$ \begin{aligned} i(z_h w_\varphi - z_\varphi w_h) &= -u \bigl( (\sin 2\varphi - \kappa)(t - p \sin 2\varphi) - 2p \cos^2 2\varphi - t \sin 2\varphi \bigr) \\ &= u \bigl( p(2 - \sin^2 2\varphi - \kappa \sin 2\varphi) + \kappa t \bigr) . \end{aligned} $$
For $p = 1$ we have $\kappa = 0$, and the factor of $u$ is at least $1$. For $t = 3/2$ it is at least $p(1 - \kappa) + \kappa t = p^2 + \frac{3}{2}(1 - p) > 0$. So the normal vector is never $\mathbf{0}$.

From $w \overline{u} = t + ih + ip\overline{u}^2$ we get $|w|^2 = (t + p \sin 2\varphi)^2 + (h + p \cos 2\varphi)^2$. For $t = 3/2$ the first square is at least $1/4$.
:::

*Closing the ends.* For $h \to \pm\infty$ the cylinder runs to infinity. Two maps bring it back. With $a = p/4$ let
$$ C(w, z) = \Bigl( \frac{w}{(p + |w|^2)^{1/4}}, \ \frac{z}{p + |w|^2} \Bigr), \qquad E(w, z) = \Bigl( \frac{(1 + 2az) w}{a^2 + |w|^2}, \ \frac{z(a^2 - |w|^2) + a}{a^2 + |w|^2} \Bigr) . $$ {#eq:hpri-closing}
The map $C$ makes the surface flat far away, and $E$ is similar to an inversion: it brings infinity to the point $(0, 0)$. We put $F_{t,p} = E \circ C \circ G_{t,p}$. In the coordinates $(\zeta, s)$ all denominators at the poles cancel. With
$$ \begin{aligned} A &= t|\zeta|^2 + 2is + ip \overline{\zeta}^2, & Z &= 2s \operatorname{Im} \zeta^2 - \tfrac{t}{2} |\zeta|^2 \operatorname{Re} \zeta^2 - 2 \kappa s |\zeta|^2 , \\ S &= p|\zeta|^4 + |A|^2, & D &= \tfrac{p^2}{16} |\zeta|^2 \sqrt{S} + |A|^2 \end{aligned} $$
we get
$$ F_{t,p}(\zeta, s) = \frac{1}{D} \Bigl( \Bigl( 1 + \frac{pZ}{2S} \Bigr) S^{1/4} A \zeta, \ \frac{Z}{S} \Bigl( \frac{p^2}{16} |\zeta|^2 \sqrt{S} - |A|^2 \Bigr) + \frac{p}{4} |\zeta|^2 \sqrt{S} \Bigr) . $$ {#eq:hpri-explicit}
To check this, note that $A\zeta = |\zeta|^3 w$, $Z = |\zeta|^4 z$ and $S = |\zeta|^4 (p + |w|^2)$ for $(w, z) = G_{t,p}(h, \varphi)$.

*Unwinding.* For $p = 0$ and $t = 3/2$ the surface is not yet a round sphere. For $\lambda \in [0, 1]$ and $\mu = 1 - \lambda$ put, with $t = 3/2$ and with $Z$ for $p = 0$,
$$ A_\lambda = t(\mu |\zeta|^2 + \lambda) + 2i\mu s, \qquad F^\lambda(\zeta, s) = \Bigl( \frac{A_\lambda \zeta}{|A_\lambda|^{3/2}}, \ -\frac{\mu Z}{|A_0|^2} + \frac{\lambda s}{\sqrt{t}} \Bigr) . $$ {#eq:hpri-unwind}
Then $F^0 = F_{3/2, 0}$, and $F^1(\zeta, s) = (\zeta, s)/\sqrt{t}$ is the round sphere of radius $\sqrt{2/3}$.

::: proposition prop:hpri-explicit (An explicit eversion) {lean="none: a computation for one family of maps; it was not formalized"}
All maps $F_{t,p}$ for the pairs $(t, p)$ above and all maps $F^\lambda$ are smooth immersions $S^2 \to \mathbb{R}^3$, and they depend smoothly on the parameters. Let $R(w, z) = (iw, z)$. Then $F_{-t,1}(\zeta, s) = R \bigl( F_{t,1}(i\zeta, -s) \bigr)$. The path
$$ \iota/\sqrt{t} = F^1 \to F^0 = F_{3/2,0} \to F_{3/2,1} \to F_{-3/2,1} \to -\iota/\sqrt{t} $$
is a sphere eversion up to the scale. Its last part is the first part backwards, with $(\zeta, s)$ replaced by $(i\zeta, -s)$ and with $R$ applied to the values.
:::

::: proof
*Plan.* Away from the poles we show that $C$ and $E$ are injective immersions on the places where we use them. At the poles we compute the differential. The unwinding is a direct computation.

*The map $C$.* It multiplies $z$ by a positive function of $|w|$ and changes $|w| = \varrho$ to $\varrho (p + \varrho^2)^{-1/4}$. The derivative of this function is $(p + \varrho^2)^{-5/4} (p + \varrho^2/2)$, which is positive for $p > 0$, and for $p = 0$ if $\varrho > 0$. So $C$ is a diffeomorphism from $\mathbb{R}^3$ to its image for $p > 0$. For $p = 0$ it is one on the set $w \neq 0$, and by @lem:hpri-cylinder the values of $G_{3/2,0}$ lie there.

*The map $E$.* For $a = 0$ it is $(w, z) \mapsto (w/|w|^2, -z)$, a diffeomorphism of the set $w \neq 0$. For $a > 0$ let $\sigma(v) = (2v, 1 - |v|^2)/(1 + |v|^2)$ be the inverse of a stereographic projection onto $S^2$. Then
$$ E(w, z) = \Bigl( 0, \frac{1}{2a} \Bigr) + \frac{1 + 2az}{2a} \, \sigma \Bigl( \frac{w}{a} \Bigr) . $$
These are polar coordinates around the point $(0, 1/2a)$, with the distance $(1 + 2az)/2a$ and the direction $\sigma(w/a)$. So $E$ is an injective immersion on the set $1 + 2az > 0$.

*The values of $C \circ G$ lie in this set.* For $(w, z) = G_{t,p}(h, \varphi)$ we must show $\frac{p}{2} |z| < p + |w|^2$. Let $y = |h + p \cos 2\varphi|$. Then $|h| \leq y + p$ and $|z| \leq (y + p)(1 + \kappa) + \frac{3}{4}$, where $1 + \kappa = 2 - p$. Since $p(2 - p) \leq 1$, this gives
$$ \frac{p}{2} |z| \leq \frac{y}{2} + \frac{p}{2} + \frac{3p}{8} \leq y^2 + \frac{1}{16} + \frac{7p}{8} . $$
For $p = 1$ the right side is less than $1 + y^2 \leq p + |w|^2$. For $t = 3/2$ it is less than $p + y^2 + \frac{1}{4} \leq p + |w|^2$. So $F_{t,p}$ is an immersion away from the poles.

*The poles.* At $\zeta = 0$ we have $s = \pm 1$, $A = 2is$, $Z = 0$ and $S = D = 4$. Away from the poles $S = |\zeta|^4 (p + |w|^2)$ is positive, since $p > 0$ or $|w| \geq \frac{1}{2}$, and then $D > 0$ too. So $S$ and $D$ are positive on the whole sphere, and @eq:hpri-explicit is smooth. Near a pole $\zeta$ is a coordinate. The differential of the first component at $\zeta = 0$ is the multiplication by $S^{1/4} A / D = is/\sqrt{2} \neq 0$. So $F_{t,p}$ is an immersion at the poles.

*The unwinding.* The number $A_\lambda$ is never $0$: at $s = 0$ it is $t$, and for $s \neq 0$ either $\mu s \neq 0$ or $\mu = 0$ and $A_\lambda = t$. At the poles the differential of the first component is the multiplication by $A_\lambda/|A_\lambda|^{3/2} \neq 0$. For the other points write the first component as $w = \varrho e^{i(\varphi + \theta)}$, where $\varrho$ and the angle $\theta$ of $A_\lambda$ depend only on $s$. Then $w_\varphi = iw$ and $w_s = (\varrho'/\varrho + i\theta')w$. The vertical component of the normal vector is $\operatorname{Im}(\overline{w_s} w_\varphi) = \varrho \varrho'$. With $x = |\zeta|^2 = 1 - s^2$ we have
$$ \varrho^4 = \frac{x^2}{t^2 (\mu x + \lambda)^2 + 4\mu^2 (1 - x)} , $$
and its derivative with respect to $x$ has the sign of $t^2 \lambda (\mu x + \lambda) + 4\mu^2 - 2\mu^2 x$. This is positive for $0 < x \leq 1$. So $\varrho' \neq 0$, except on the equator $s = 0$, where $x' = 0$.

On the equator $w_s = i\theta' w$, and the horizontal part of the normal vector is $i(H_s w_\varphi - H_\varphi w_s) = -(H_s - \theta' H_\varphi) w$, where $H$ is the height. There $\theta' = 2\mu/t$. In the coordinates of the cylinder $Z/|A_0|^2 = (h \sin 2\varphi - \frac{t}{2} \cos 2\varphi - h)/(t^2 + h^2)$, and $dh/ds = 2$ at $s = 0$. So
$$ H_\varphi = -\frac{\mu}{t} \sin 2\varphi, \qquad H_s = \frac{2\mu}{t^2} (1 - \sin 2\varphi) + \frac{\lambda}{\sqrt{t}}, \qquad H_s - \theta' H_\varphi = \frac{2\mu}{t^2} (1 - \lambda \sin 2\varphi) + \frac{\lambda}{\sqrt{t}} > 0 . $$

*The symmetry.* Replace $(t, \zeta, s)$ by $(-t, \zeta, s)$ in one place and by $(t, i\zeta, -s)$ in the other, with $p = 1$. Since $(i\zeta)^2 = -\zeta^2$, we get $A(t; i\zeta, -s) = -A(-t; \zeta, s)$ and $Z(t; i\zeta, -s) = Z(-t; \zeta, s)$, and $S$ and $D$ are equal. So the heights are equal, and the first component of $F_{t,1}(i\zeta, -s)$ is $-i$ times the one of $F_{-t,1}(\zeta, s)$. This is the claim.

*The path.* Each part is a regular homotopy, and with the step of @lem:pou-step in each parameter they fit together smoothly. The last part begins at $R(F_{3/2,1}(i\zeta, -s)) = F_{-3/2,1}(\zeta, s)$, and it ends at $R(F^1(i\zeta, -s)) = (i \cdot i\zeta, -s)/\sqrt{t} = -(\zeta, s)/\sqrt{t}$.
:::

@fig:hpri-eversion shows six stages. In the middle, for $t = 0$, the symmetry says $F_{0,1}(\zeta, s) = R(F_{0,1}(i\zeta, -s))$. A quarter turn of space maps the surface to itself, and it exchanges the red side and the blue side. So the two sides have equal rights in the middle of the eversion.

::: figure fig:hpri-eversion {fig=g9-hpri-eversion width=1.0}
Six stages of the eversion of @prop:hpri-explicit, cut open. The outer side of the first sphere is red, the inner side is blue. (a) The round sphere $F^1$. (b) The twisted sphere $F^0$. (c) $F_{3/2,1}$. (d) $F_{3/4,1}$. (e) The middle $F_{0,1}$. (f) $F_{-3/2,1}$: now most of the outer side is blue.
:::

This is the program for $F_{t,p}$. The type `T` can be a type of numbers. In the proof it is a type of functions with intervals. The file has a second function for $F^\lambda$.

```go file=examples/G9/immersions/eversion.go region=bend
func Bend[T Real[T]](a, b, s, t, p T) [3]T {
    r := a.Sq().Add(b.Sq())
    c, d := a.Sq().Sub(b.Sq()), a.Mul(b).Scale(2) // zeta^2 = c + id
    x := t.Mul(r).Add(p.Mul(d))                   // A = x + iy
    y := s.Scale(2).Add(p.Mul(c))
    z := s.Mul(d).Scale(2).Sub(t.Mul(r).Mul(c).Scale(0.5)).
        Sub(t.Const(1).Sub(p).Mul(s).Mul(r).Scale(2))
    n := x.Sq().Add(y.Sq())
    S := p.Mul(r.Sq()).Add(n)
    root := S.Sqrt()
    e := p.Mul(r).Mul(root).Scale(0.25)
    g := e.Mul(p).Scale(0.25)
    h, i := z.Mul(S.Inv()), g.Add(n).Inv()
    k := i.Mul(root.Sqrt()).Mul(t.Const(1).Add(p.Mul(h).Scale(0.5)))
    return [3]T{
        k.Mul(x.Mul(a).Sub(y.Mul(b))),
        k.Mul(x.Mul(b).Add(y.Mul(a))),
        i.Mul(h.Mul(g.Sub(n)).Add(e)),
    }
}
```

## A test for creases

Can a program confirm @prop:hpri-explicit without our computation? It can look at the least singular value of $d(F_{t,p})_x$, the smallest length of the image of a unit tangent vector. @fig:hpri-test shows the minimum over the sphere for each stage. But a grid has gaps, and a crease can hide in them. We need a bound on how fast the normal vector changes.

::: figure fig:hpri-test {fig=g9-hpri-test width=1.0}
The least singular value of the differential over the whole sphere, along the first half of the eversion. The second half has the same values, by the symmetry. The dashed curve belongs to the map that pushes the halves of the sphere through each other. It reaches $0$ at the crease.
:::

The sphere is the image of the six faces of a cube: a face with the coordinates $(v_1, v_2) \in [-1, 1]^2$ goes to $(\pm 1, v_1, v_2)/\sqrt{1 + v_1^2 + v_2^2}$ or to a permutation of this. On a face, let $n = \partial_1 f \times \partial_2 f$, a function of $(v_1, v_2, t)$, where $t$ is the parameter of the family. The map is an immersion where $n \neq \mathbf{0}$.

::: lemma lem:hpri-clear (A box without a crease) {lean="none: Mathlib has the mean value inequality that the proof uses"}
Let $B \subset \mathbb{R}^3$ be a box with the centre $c$ and the half sides $\delta_1, \delta_2, \delta_3$. Let $n \colon B \to \mathbb{R}^3$ be $C^1$ and let $d \in \mathbb{R}^3$ be a vector. Suppose that
$$ d \cdot n(c) > \sum_{j=1}^3 \delta_j L_j, \qquad L_j \geq \max_B \, \lvert d \cdot \partial_j n \rvert . $$ {#eq:hpri-clear}
Then $n$ has no zero in $B$.
:::

::: proof
For $b \in B$ let $g(\tau) = d \cdot n(c + \tau(b - c))$ for $0 \leq \tau \leq 1$. Then $|g'(\tau)| \leq \sum_j |b_j - c_j| L_j \leq \sum_j \delta_j L_j$. So $d \cdot n(b) = g(1) \geq g(0) - \sum_j \delta_j L_j > 0$.
:::

The numbers $L_j$ are Lipschitz constants for one box. They need the second derivatives of $f$ on the whole box, and we do not compute them by hand. As in @alg:trnv-certificate each number is replaced by an interval that contains it, and each operation rounds the lower end down and the upper end up. The program carries the value of a function together with its derivatives and uses the product rule and the chain rule. So the errors of the floating point numbers are inside the intervals. If the test says "clear", the inequality @eq:hpri-clear holds for the exact numbers. This assumes that the program and the machine follow their rules.

::: algorithm alg:hpri-crease-test (Test for creases)
**Input:** a family $f$ of maps $S^2 \to \mathbb{R}^3$, a time interval, a depth.

**Output:** "no crease", or a small box that is still open.

1. Cut the faces of the cube, times the time interval, into boxes.
2. For a box with the centre $c$ let $d$ be an approximate value of $n(c)$. Compute intervals for $d \cdot n(c)$ and for $d \cdot \partial_j n$ on the box, and test @eq:hpri-clear with their ends.
3. If the inequality holds, the box is clear. Otherwise cut it into halves across the side with the largest product $\delta_j L_j$, and go to step 2 for each half. If a bound $L_j$ is infinite, cut the longest side.
4. If a box was cut as often as the depth allows and is not clear, return it. If all boxes are clear, return "no crease".
:::

```go file=examples/G9/immersions/crease.go region=clear
func (b Box) Clear(f Family) (bool, [3]float64) {
    mid, box := b.normal(f, false), b.normal(f, true)
    var d [3]float64
    for i := range d {
        d[i] = mid[0][i].Lo
    }
    low := dot(d, mid[0]).Lo
    var part [3]float64
    for j := range part {
        s := dot(d, box[j+1])
        part[j] = up(max(-s.Lo, s.Hi) * b.Rad[j])
        low = down(low - part[j])
    }
    return low > 0, part
}
```

By the rotation $(\zeta, s) \mapsto (-\zeta, s)$, which changes $w$ to $-w$, four of the six faces are enough. The program proves that the first half of the eversion is free of creases. No box is left open:

| Part | Family | Parameter | Boxes |
| --- | --- | --- | ---: |
| unwinding | $F^\lambda$ | $0 \leq \lambda \leq 1$ | $144142$ |
| from $F^0$ to $F_{3/2,1}$ | $F_{3/2,p}$ | $0 \leq p \leq 1$ | $1462997$ |
| the middle | $F_{t,1}$ | $0 \leq t \leq 3/2$ | $5325423$ |

The second half is the same by the symmetry in @prop:hpri-explicit. This run took less than two hours on a busy server. Without the flag `-full` the test looks at a fiftieth of each parameter interval.

The answer "a box is still open" proves nothing: the depth can be too small. For the family $(x, y, (1 - 2t)z)$ of @ex:hpri-flat the test must end like this at each depth. With depth $24$ it returns boxes that contain a point of the equator at a time with $|t - \frac{1}{2}| < 0.0002$. This is where the crease is.

::: pitfall pit:hpri-grid (A small number is not zero, and a positive one is no proof)
The least singular value on a grid was positive for each stage. This does not exclude a crease between the grid points. On the other side the minimum $0.11$ in @fig:hpri-test is small, and it is not a sign of a crease. Only a bound for the change, as in @lem:hpri-clear, turns finitely many values into a proof.
:::

::: check chk:hpri-computing
1. In @alg:hpri-corrugate, what goes wrong if step 3 uses $\partial_jf(q)$ and the numerical value of $I_2$ differs from it by $10^{-3}$?
2. Compute $F_{0,1}$ at the points $(\zeta, 0)$ of the equator with $\zeta = 1$ and with $\zeta = i$.
3. The test uses the vector $d$ near $n(c)$. Is @lem:hpri-clear false for another $d$? Why is this choice good?
:::
