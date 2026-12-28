---
title: Flows
---

Each point $p$ has its maximal integral curve $\gamma_p$. Now let the starting point vary as well. Following all the curves for the same time $t$ moves the points of $M$ at once, as the rotation of the globe moves all its points.

::: definition def:vff-flow (Flow)
Let $X$ be a smooth vector field on $M$, with the maximal integral curves $\gamma_p \colon J_p \to M$. The **flow domain** of $X$ is the set
$$ \mathcal{D} = \{ (t, p) \in \mathbb{R} \times M : t \in J_p \} , $$
and the **maximal flow** of $X$ is the map $\theta \colon \mathcal{D} \to M$, $\theta(t, p) = \gamma_p(t)$. We call it the **flow of a vector field**, and we write $\theta_t(p) = \theta(t, p)$. For each $t$, the map $\theta_t$ is defined on the set $M_t = \{ p \in M : (t, p) \in \mathcal{D} \}$.
:::

::: lean def:vff-flow
:::

The curve $t \mapsto \theta_t(p)$ is $\gamma_p$, and $\theta_0 = \mathrm{id}_M$. Two examples show the shape of $\mathcal{D}$ in @fig:vff-flow-domain. For the field $\partial/\partial x$ on the interval $M = (0, 1)$, the curve through $x$ is $t \mapsto x + t$ while it stays in $(0, 1)$. So $J_x = (-x, 1 - x)$, and $\mathcal{D}$ is the slanted band $-x < t < 1 - x$. For $x^2 \, \partial/\partial x$ on $\mathbb{R}$, @eq:vff-escape gives $\theta_t(x) = x/(1 - tx)$ on the region $tx < 1$.

::: figure fig:vff-flow-domain {fig=g4-vff-flow-domain width=1.0}
Two flow domains $\mathcal{D}$ in the $(t, x)$-plane. (a) The field $\partial/\partial x$ on $(0, 1)$: the band $-x < t < 1 - x$. (b) The field $x^2 \, \partial/\partial x$ on $\mathbb{R}$: the region $tx < 1$ between the two branches of the hyperbola $tx = 1$. In each panel the horizontal segment is the domain $J_x$ of one maximal integral curve.
:::

In both examples $\mathcal{D}$ is open and contains the line $t = 0$. The flow obeys a group law, as far as it is defined.

::: lemma lem:vff-group-law (The group law)
Let $p \in M$ and $s \in J_p$, and let $q = \theta_s(p)$. Then $J_q = J_p - s = \{ t - s : t \in J_p \}$, and $\theta_t(q) = \theta_{s + t}(p)$ for $t \in J_q$.
:::

::: proof
The curve $\gamma(t) = \gamma_p(s + t)$, for $t \in J_p - s$, starts at $q$, and its velocity is $\gamma_p'(s + t) = X_{\gamma(t)}$. So it is an integral curve that starts at $q$. By @thm:vff-integral-curves, $J_p - s \subseteq J_q$ and $\gamma = \gamma_q$ on $J_p - s$. In the same way the curve $t \mapsto \gamma_q(t - s)$ is an integral curve that starts at $p$, since $\gamma_q(-s) = p$ by the first part. So $J_q + s \subseteq J_p$, and the two intervals agree.
:::

::: lean lem:vff-group-law
:::

## Smooth dependence on the initial values

The flow is smooth in $p$ as well as in $t$. This needs the smooth dependence of solutions on their initial values. N3 proves the continuous dependence (@thm:cmap-dependence). The smooth dependence is a theorem of N4 (@cor:dep-ck), which we state here without proof; [@lee2013, Appendix D] proves it as well.

::: lemma lem:vff-smooth-dependence (Smooth dependence on the initial values) {lean="none: the proof is long and is left to a later pass"}
Let $F \colon W \to \mathbb{R}^n$ be smooth on an open set $W \subseteq \mathbb{R}^n$, and let $\mathbf{x}_0 \in W$. There are an $\varepsilon > 0$, an open set $V \ni \mathbf{x}_0$ in $W$ and a smooth map $\Phi \colon (-\varepsilon, \varepsilon) \times V \to W$ such that for each $\mathbf{x} \in V$ the curve $t \mapsto \Phi(t, \mathbf{x})$ solves $\mathbf{y}' = F(\mathbf{y})$, $\mathbf{y}(0) = \mathbf{x}$.
:::

The continuity of $\Phi$ already follows from @thm:cmap-dependence, applied with the same field in both problems: two solutions of the cut off problem of @lem:vff-cutoff with the starting points $\mathbf{x}$ and $\mathbf{z}$ satisfy $|\Phi(t, \mathbf{x}) - \Phi(t, \mathbf{z})| \le |\mathbf{x} - \mathbf{z}| \, e^{L|t|}$. The derivative $D_{\mathbf{x}} \Phi$ solves the linearized equation $\mathbf{Y}' = DF(\Phi) \, \mathbf{Y}$, and the proof in N4 shows that the difference quotients converge to it.

## The fundamental theorem on flows

::: theorem thm:vff-fundamental-flows (The fundamental theorem on flows) {lean="none: this library has the flow domain, the maximal flow and the group law (def:vff-flow, lem:vff-group-law), but not that the flow domain is open, which needs about 300 to 500 more lines of chart work, nor the smooth dependence on the initial point, which Mathlib does not have"}
Let $X$ be a smooth vector field on $M$, with the flow domain $\mathcal{D}$ and the maximal flow $\theta$.

1. $\mathcal{D}$ is open in $\mathbb{R} \times M$ and contains $\{0\} \times M$, and $\theta \colon \mathcal{D} \to M$ is smooth.
2. For each $t$, the set $M_t$ is open, and $\theta_t$ is a diffeomorphism of $M_t$ onto $M_{-t}$ with the inverse $\theta_{-t}$.
3. If $p \in M_s$ and $\theta_s(p) \in M_t$, then $p \in M_{s + t}$ and $\theta_t(\theta_s(p)) = \theta_{s + t}(p)$.
4. For $p \in M_t$, $d(\theta_t)_p(X_p) = X_{\theta_t(p)}$.
:::

::: proof
Item 3 is @lem:vff-group-law. We prove item 1 first.

*A local flow.* Let $q \in M$. Apply @lem:vff-smooth-dependence in a chart $(U, \varphi)$ at $q$ to the components $\hat{X}$. It gives an $\varepsilon > 0$, an open set $U_0 \ni q$ and a smooth map $\Phi$ on $(-\varepsilon, \varepsilon) \times \varphi(U_0)$. For $p \in U_0$, the curve $t \mapsto \varphi^{-1}(\Phi(t, \varphi(p)))$ is an integral curve that starts at $p$. By @thm:vff-integral-curves it is a restriction of $\gamma_p$. So $(-\varepsilon, \varepsilon) \times U_0 \subseteq \mathcal{D}$, and $\theta$ is smooth there.

*All of $\mathcal{D}$.* Let $\mathcal{W}$ be the set of the $(t, p) \in \mathcal{D}$ that have a neighbourhood $I \times U$ in $\mathcal{D}$ on which $\theta$ is smooth. Here $I$ is an open interval that contains $0$ and $t$, and $U$ is open. Then $\mathcal{W}$ is open and $\theta$ is smooth on $\mathcal{W}$. We show $\mathcal{W} = \mathcal{D}$. Suppose that $(t_0, p_0) \in \mathcal{D} \setminus \mathcal{W}$, say with $t_0 > 0$; the case $t_0 < 0$ is the same. Let $\tau$ be the infimum of the $t \ge 0$ with $(t, p_0) \notin \mathcal{W}$. The local flow at $p_0$ gives $\tau > 0$, and $\tau \le t_0$, so $\tau \in J_{p_0}$. Let $q_0 = \theta_\tau(p_0)$, and take $\varepsilon$ and $U_0$ for the local flow at $q_0$. By the continuity of $\gamma_{p_0}$ there is a $t_1 \in (\tau - \varepsilon, \tau)$ with $\theta_{t_1}(p_0) \in U_0$. Since $t_1 < \tau$, the point $(t_1, p_0)$ lies in $\mathcal{W}$, with a neighbourhood $I \times U_1$ on which $\theta$ is smooth. Shrink $U_1$ so that $\theta_{t_1}(U_1) \subseteq U_0$. For $p \in U_1$ and $|t - t_1| < \varepsilon$, item 3 gives
$$ \theta(t, p) = \theta\big( t - t_1, \theta(t_1, p) \big) , $$
and the right side is smooth in $(t, p)$ as a composite of smooth maps. So $\theta$ is smooth on $(I \cup (t_1 - \varepsilon, t_1 + \varepsilon)) \times U_1$, which contains $[0, t_1 + \varepsilon) \times \{p_0\}$. Then $(t, p_0) \in \mathcal{W}$ for $0 \le t < t_1 + \varepsilon$, and $t_1 + \varepsilon > \tau$. This contradicts the choice of $\tau$.

Item 2. $M_t$ is open, since $\mathcal{D}$ is open. Let $p \in M_t$. By @lem:vff-group-law with $s = t$, the domain of the curve through $\theta_t(p)$ is $J_p - t$, which contains $-t$. So $\theta_t(p) \in M_{-t}$ and $\theta_{-t}(\theta_t(p)) = \theta_0(p) = p$. In the same way $\theta_t \circ \theta_{-t}$ is the identity of $M_{-t}$. Both maps are smooth by item 1.

Item 4. For small $|s|$, item 3 gives $\theta_t(\gamma_p(s)) = \gamma_p(s + t)$. The derivative at $s = 0$, by the chain rule @thm:tgt-chain-rule, is $d(\theta_t)_p(\gamma_p'(0)) = \gamma_p'(t)$, which is the claim.
:::

The proof shows how local information spreads along a curve: near each point of $\gamma_{p_0}$ the flow is smooth for a short time, and the group law joins these short pieces into the whole curve.

::: example ex:vff-sphere-flow (The flow of the rotation field)
By @ex:vff-latitude, the flow of the rotation field $Z = (-y, x, 0)$ of $S^2$ is
$$ \theta_t(x, y, z) = (x\cos t - y\sin t, \ x\sin t + y\cos t, \ z) = R_t \, p , $$
where $R_t \in SO(3)$ is the rotation by the angle $t$ about the $z$-axis. Here $\mathcal{D} = \mathbb{R} \times S^2$, and the group law is $R_s R_t = R_{s + t}$. Panel (b) of @fig:vff-sphere-rotation shows $\theta_{\pi/3}$ on a small square. Item 4 says that $R_t$ carries the field to itself: $R_t Z(p) = Z(R_t p)$, which you can check from the formula.
:::

## Computing a flow

Most flows have no formula. To draw them we integrate @eq:vff-ode numerically. The classical Runge-Kutta method takes four values of the field for each step, and its error over a fixed time is of order $h^4$ in the step $h$.

::: algorithm alg:vff-flow (A flow by the Runge-Kutta method)
Input: a smooth field $X$ on an open set of $\mathbb{R}^n$, or on a manifold in $\mathbb{R}^n$ given by a field of $\mathbb{R}^n$; a point $\mathbf{x}$; a time $t$; the count of steps $m$.

1. Put $h = t/m$ and $\mathbf{y} = \mathbf{x}$.
2. Repeat $m$ times: compute $\mathbf{k}_1 = X(\mathbf{y})$, $\mathbf{k}_2 = X(\mathbf{y} + \frac{h}{2}\mathbf{k}_1)$, $\mathbf{k}_3 = X(\mathbf{y} + \frac{h}{2}\mathbf{k}_2)$ and $\mathbf{k}_4 = X(\mathbf{y} + h\mathbf{k}_3)$, and replace $\mathbf{y}$ by $\mathbf{y} + \frac{h}{6}(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)$.

Output: an approximation of $\theta_t(\mathbf{x})$, with an error of order $h^4$.
:::

```go file=examples/G4/flow/flow.go region=flow
// Field is a vector field on an open set of R^n, or on a manifold in R^n: it gives the vector X(x) at the point x.
type Field func(x []float64) []float64

// axpy returns x + a*v.
func axpy(x []float64, a float64, v []float64) []float64 {
    out := make([]float64, len(x))
    for i := range x {
        out[i] = x[i] + a*v[i]
    }
    return out
}

// Step returns one step of the classical Runge-Kutta method of order 4 for x' = X(x), from x with the step h.
func Step(X Field, x []float64, h float64) []float64 {
    k1 := X(x)
    k2 := X(axpy(x, h/2, k1))
    k3 := X(axpy(x, h/2, k2))
    k4 := X(axpy(x, h, k3))
    out := make([]float64, len(x))
    for i := range x {
        out[i] = x[i] + h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
    }
    return out
}

// Flow returns theta_t(x), the point at the time t on the integral curve of X that starts at x, by n steps of
// Step. A negative t runs the curve backwards.
func Flow(X Field, x []float64, t float64, n int) []float64 {
    h := t / float64(n)
    y := append([]float64(nil), x...)
    for k := 0; k < n; k++ {
        y = Step(X, y, h)
    }
    return y
}
```

The package also holds the fields of this chapter.

```go file=examples/G4/flow/flow.go region=fields
// Rotation returns the field x -> a x x on R^3, the velocity of the rotation about the axis a. It is tangent to
// every sphere about 0. Rotation([]float64{0, 0, 1}) is (-y, x, 0).
func Rotation(a []float64) Field {
    return func(x []float64) []float64 {
        return []float64{a[1]*x[2] - a[2]*x[1], a[2]*x[0] - a[0]*x[2], a[0]*x[1] - a[1]*x[0]}
    }
}

// Hopf is the field (-x2, x1, -x4, x3) on R^4, which is tangent to S^3 and has no zero there: it is
// multiplication by i on C^2.
func Hopf(x []float64) []float64 {
    return []float64{-x[1], x[0], -x[3], x[2]}
}

// Torus returns the field d/dtheta + alpha d/dphi on the torus of revolution with the radii a > b, as a field on
// R^3: at the point with the angles (theta, phi) it is the derivative of the parametrization along (1, alpha).
func Torus(a, b, alpha float64) Field {
    return func(x []float64) []float64 {
        theta := math.Atan2(x[1], x[0])
        r := math.Hypot(x[0], x[1])
        phi := math.Atan2(x[2], r-a)
        st, ct, sp, cp := math.Sin(theta), math.Cos(theta), math.Sin(phi), math.Cos(phi)
        R := a + b*cp
        return []float64{-R*st - alpha*b*sp*ct, R*ct - alpha*b*sp*st, alpha * b * cp}
    }
}

// TorusPoint is the point of the torus of revolution with the radii a > b at the angles theta and phi.
func TorusPoint(a, b, theta, phi float64) []float64 {
    R := a + b*math.Cos(phi)
    return []float64{R * math.Cos(theta), R * math.Sin(theta), b * math.Sin(phi)}
}
```

The tests check the method against the flows we know. For the rotation field and $p = (0.6, 0, 0.8)$, the flow at $t = 1.3$ with $200$ steps matches $R_{1.3}\,p$ to $10^{-10}$, and the point stays on $S^2$ to $10^{-12}$. Two flows for the times $0.7$ and $0.6$ give the flow for the time $1.3$ to $10^{-10}$, as the group law says. On the torus with the radii $2$ and $0.75$, the flow of $\partial/\partial u + \sqrt{2} \, \partial/\partial v$ for the time $2$ with $400$ steps lands at the angles $(u_0 + 2, v_0 + 2\sqrt{2})$ to $10^{-8}$. On $S^3$ the curve of the Hopf field through $(\frac12, \frac12, \frac12, \frac12)$ closes after the time $2\pi$, to $10^{-9}$ with $1000$ steps.

The method does not know about the manifold. A field of $\mathbb{R}^3$ that is tangent to $S^2$ has its exact curves on $S^2$, but each step of the method leaves the sphere by a tiny amount. Over long times this error grows, and programs then project the points back to the manifold or integrate in charts.

::: check chk:vff-flows
1. Find the flow domain of $\partial/\partial x$ on $M = \mathbb{R} \setminus \{0\}$.
2. Find the flow of $x \, \partial/\partial x + 2y \, \partial/\partial y$ on $\mathbb{R}^2$, and check the group law.
3. For $Z$ and $R_t$ of @ex:vff-sphere-flow, check $R_t Z(p) = Z(R_t p)$.
:::
