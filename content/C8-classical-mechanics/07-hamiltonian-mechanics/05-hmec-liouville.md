---
title: The volume of phase space is constant
---

Take a small disk of states of the pendulum, and let each of them move for the time $t$. The disk becomes a long, bent strip. @fig:hmec-liouville shows it at four times. The strip has the area of the disk.

::: figure fig:hmec-liouville {fig=c8-hmec-liouville width=0.95}
A disk of states of the pendulum $H = \frac12p^2 - \cos q$ at the times $0$, $1.5$, $3$ and $5$. Its center is $(0, 1.4)$ and its radius is $0.5$. The thin curves are levels of $H$, and the dashed one is the separatrix. The states with more energy need more time for a turn and fall behind, so the region is drawn out. Its area is $\pi/4$ at all times.
:::

## The Liouville volume

::: definition def:hmec-liouville-volume (Liouville volume) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $P$ be a phase space of dimension $2n$. The form $\omega^n = \omega \wedge \dots \wedge \omega$ vanishes at no point, so it gives $P$ an orientation. The **Liouville volume** of a compact region $D \subseteq P$ is
$$ \operatorname{vol}(D) = \frac{1}{n!}\int_D \omega^n , $$ {#eq:hmec-volume}
with this orientation, for each $D$ whose integral is defined. In a natural chart of $T^*Q$ it is the volume $\int_D dq^1 \cdots dq^n\,dp_1 \cdots dp_n$.
:::

The last claim is @eq:dfm-canonical: $\omega^n$ is $\pm n!\,dq^1 \wedge \dots \wedge dq^n \wedge dp_1 \wedge \dots \wedge dp_n$, and the sign only fixes the orientation. The volume does not depend on the natural chart. A change of $q$ stretches the $p$ by the inverse factor. For $n = 1$ the volume is the area, and it has the units of an action, mass times length squared over time.

## Liouville's theorem

If $H$ depends on $t$, a motion depends on the time at which it starts. We write $\Phi_{t,s}(z)$ for the state at the time $t$ of the motion that is at $z$ at the time $s$. If $H$ does not depend on $t$, then $\Phi_{t,s} = \Phi_{t-s}$ is the flow. Motions may leave $P$ in finite time, so $\Phi_{t,s}$ is defined on an open set $P_{t,s} \subseteq P$. It is a diffeomorphism onto the open set $P_{s,t}$, and $\Phi_{t,s} = \Phi_{t,r} \circ \Phi_{r,s}$ on $P_{t,s}$ for $r$ between $s$ and $t$ (@thm:vff-fundamental-flows for the field $\partial_t + X_H$ on $\mathbb{R} \times P$).

::: theorem thm:hmec-liouville (Liouville's theorem) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $H$ be a smooth function on a phase space $P$ of dimension $2n$, which may depend on $t$. Then

1. $\Phi_{t,s}^*\,\omega = \omega$ on $P_{t,s}$;
2. $\operatorname{vol}(\Phi_{t,s}(D)) = \operatorname{vol}(D)$ for each compact region $D \subseteq P_{t,s}$ with a volume.
:::

::: proof
1. On $\mathbb{R} \times P$ take the field $Y = \partial_t + X_H$ and the $2$-form $\Omega = \omega + dH \wedge dt$. Here $\omega$ is pulled back from $P$, and $dH$ contains the term $(\partial H/\partial t)\,dt$. The flow of $Y$ over the time $t - s$ carries $(s, z)$ to $(t, \Phi_{t,s}(z))$. By the definition of $X_H$, $i_Y\omega = dH - (\partial H/\partial t)\,dt$. Also $dH(Y) = \partial H/\partial t$, since $dH(X_H) = \omega(X_H, X_H) = 0$. So
    $$ i_Y\Omega = dH - \frac{\partial H}{\partial t}\,dt + \frac{\partial H}{\partial t}\,dt - dH = 0 . $$
    Since $d\Omega = d\omega + ddH \wedge dt = 0$, Cartan's formula (@thm:dfm-cartan) gives $\mathcal{L}_Y\Omega = d(i_Y\Omega) + i_Yd\Omega = 0$. By @thm:tlie-invariance the flow of $Y$ keeps $\Omega$. On vectors tangent to the slices $\{s\} \times P$ and $\{t\} \times P$ the form $dt$ is $0$, and $\Omega$ is $\omega$. This gives $\Phi_{t,s}^*\,\omega = \omega$.
2. The pullback respects products of forms, so $\Phi_{t,s}^*\,\omega^n = \omega^n$. In particular $\Phi_{t,s}$ preserves the orientation. By @thm:stk-integral-well-defined, $\int_{\Phi_{t,s}(D)}\omega^n = \int_D\Phi_{t,s}^*\,\omega^n = \int_D\omega^n$.
:::

If $H$ does not contain $t$, part 1 is @thm:dfm-hamiltonian-flow. In matrices it reads as follows. By @eq:hmec-omega, $\omega(a, b) = a \cdot Jb$. So the derivative $X = D\Phi_{t,s}(z)$ in natural charts satisfies
$$ X^{\mathsf T}JX = J . $$ {#eq:hmec-symplectic-matrix}
@exr:hmec-liouville proves this again in $\mathbb{R}^{2n}$, from the variational equation.

In $\mathbb{R}^{2n}$ part 2 has a shorter proof. The [[divergence|divergence]] of the field is
$$ \sum_{i=1}^n \Bigl( \frac{\partial}{\partial q^i}\frac{\partial H}{\partial p_i} - \frac{\partial}{\partial p_i}\frac{\partial H}{\partial q^i} \Bigr) = 0 . $$ {#eq:hmec-divergence}
So @prop:dep-volume gives the claim for an $H$ without $t$. This proof shows less. For $n > 1$ part 1 is stronger than part 2: the linear map $(q^1, q^2, p_1, p_2) \mapsto (2q^1, \frac12q^2, p_1, p_2)$ has determinant $1$, but it carries $\omega$ to $2\,dq^1 \wedge dp_1 + \frac12\,dq^2 \wedge dp_2$.

The theorem answers the question at the start of this chapter. For $L = \frac12W(q)v^2$ on the line, the motions satisfy $v' = -\frac12(W'/W)v^2$. In the plane of $q$ and $v$ the divergence is $-(W'/W)v$, so the areas can change where $W' \ne 0$ and $v \ne 0$. In the plane of $q$ and $p = Wv$ they never change.

## Friction shrinks the volume

::: proposition prop:hmec-damped (Damped systems)
Let $U$ be a smooth function on an open set of $\mathbb{R}^n$, $m > 0$ and $c$ constants, and
$$ \frac{dq^i}{dt} = \frac{p_i}{m} , \qquad \frac{dp_i}{dt} = -\frac{\partial U}{\partial q^i} - cp_i . $$ {#eq:hmec-damped}
If the flow $\Phi_t$ is defined on a compact Jordan measurable set $D$, then the volume in the variables $(q, p)$ satisfies $\operatorname{vol}(\Phi_t(D)) = e^{-nct}\operatorname{vol}(D)$.
:::

::: proof
The first terms are Hamilton's equations of $\lvert p\rvert^2/(2m) + U$, with divergence $0$. The terms $-cp_i$ add $-c$ for each $i$. So the divergence is the constant $-nc$, and part 2 of @prop:dep-volume gives the claim.
:::

::: lean prop:hmec-damped
:::

Here $p = mq'$, and the friction force is $-cmq'$. If it is written as $-bq'$, then $c = b/m$. With $v = p/m$ in place of $p$ all volumes change by the same factor $m^{-n}$, so the ratio stays $e^{-nct}$. @fig:hmec-damped shows a region at four times.

::: figure fig:hmec-damped {fig=c8-hmec-damped width=0.95}
The disk of @fig:hmec-liouville under the damped equations $q' = p$ and $p' = -\sin q - 0.2p$, at the same times. The area is $e^{-0.2t}\pi/4$. At $t = 5$ it is $e^{-1}\pi/4 = 0.288932$, about $37$ percent of the start.
:::

In @fig:hmec-damped the states spiral toward the state of rest, and the area goes to $0$. No Hamiltonian system can do this. But @ex:hmec-time gives a Hamiltonian function for the same motions. There is no contradiction. The canonical momentum there is $e^{ct}mq'$, and in the variables $(q, e^{ct}mq')$ the area is constant. In the variables $(q, mq')$ it is smaller by the factor $e^{-ct}$, as the proposition says.

## Computing the area

The boundary of $\Phi_t(D)$ is the image of the boundary of $D$. So it is enough to carry a closed curve.

::: algorithm alg:hmec-phase-area (The area of a carried region)
1. input: a closed curve $\gamma \colon [0, 1] \to \mathbb{R}^2$, a procedure for $\Phi_t$, an integer $N \ge 3$, and a distance $\delta > 0$
2. compute the points $z_i = \Phi_t(\gamma(i/N))$ for $i = 0, \dots, N$, for example with @alg:foe-rk4
3. while two neighbors are more than $\delta$ apart, compute the image of the point of $\gamma$ halfway between their parameters, and put it between them
4. return $\frac12\sum(q_ip_{i+1} - q_{i+1}p_i)$ over all neighbors in the closed polygon
:::

Step 4 is the shoelace formula of @prop:shoelace. Step 3 ends because $\Phi_t \circ \gamma$ is uniformly continuous. The result is the area of a polygon, so it has an error even with exact points. The code sets $d = 0$ to add no points.

```go file=examples/C8/phaseflow/phaseflow.go region=area
var z []Point
var add func(s0, s1 float64, a, b Point)
add = func(s0, s1 float64, a, b Point) {
    if d > 0 && math.Hypot(a[0]-b[0], a[1]-b[1]) > d {
        s := (s0 + s1) / 2
        m := flow(c(s))
        add(s0, s, a, m)
        add(s, s1, m, b)
        return
    }
    z = append(z, a)
}
first := flow(c(0))
a := first
for i := 1; i <= n; i++ {
    b := first
    if i < n {
        b = flow(c(float64(i) / float64(n)))
    }
    add(float64(i-1)/float64(n), float64(i)/float64(n), a, b)
    a = b
}
return z, Shoelace(z)
```

::: example ex:hmec-disk (A disk of states of the pendulum)
The disk of @fig:hmec-liouville has the area $\pi/4 = 0.785398$. We carry $2000$ points of its boundary with Runge-Kutta steps of about $0.01$. The table gives the area of the polygon and its length.

| $t$ | area | length of the boundary |
|---|---|---|
| $0$ | $0.785397$ | $3.14$ |
| $1.5$ | $0.785397$ | $3.38$ |
| $3$ | $0.785396$ | $5.42$ |
| $5$ | $0.785394$ | $6.82$ |

The area is right to $10^{-5}$, and the boundary has more than doubled. With $40$ points and no refinement the area at $t = 5$ is $0.7744$. With $\delta = 0.02$ the algorithm adds points until it has $500$, and it finds $0.7853$. The equal area does not mean that the region keeps its shape.
:::

::: check chk:hmec-liouville
1. Find the flow of $H = \frac12p^2$ on the plane. What does it do to the square $[0, 1] \times [0, 1]$?
2. The oscillator $mq'' + bq' + kq = 0$ has $m = 2$ and $b = 0.6$. By what factor does the area in the plane of $q$ and $p = mq'$ change in the time $10$?
3. A linear map of the plane keeps every area and its orientation. Does it keep $dq \wedge dp$?
:::
