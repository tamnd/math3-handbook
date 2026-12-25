---
title: The Lie bracket
---

By @prop:vff-derivation, a smooth field is a derivation of $C^\infty(M)$. Two fields $X$ and $Y$ can be composed as operators, $f \mapsto X(Yf)$, but the composite is not a field: it takes second derivatives. On $\mathbb{R}^2$ let $X = \partial/\partial x$ and $Y = x \, \partial/\partial y$. Then
$$ X(Yf) = \frac{\partial}{\partial x}\Big( x \frac{\partial f}{\partial y} \Big) = \frac{\partial f}{\partial y} + x \frac{\partial^2 f}{\partial x \, \partial y} , \qquad Y(Xf) = x \frac{\partial^2 f}{\partial y \, \partial x} . $$
The second derivatives cancel in the difference, and $X(Yf) - Y(Xf) = \partial f/\partial y$. This is a field again.

::: definition def:vff-lie-bracket (Lie bracket)
Let $X$ and $Y$ be smooth vector fields on $M$. Their **Lie bracket** $[X, Y]$ is the operator on $C^\infty(M)$ given by
$$ [X, Y] f = X(Yf) - Y(Xf) . $$ {#eq:vff-bracket}
:::

::: lean def:vff-lie-bracket
:::

The operator $[X, Y]$ is linear, and it obeys the product rule: when we expand $X(Y(fg)) - Y(X(fg))$, the terms with one derivative on each factor cancel in pairs, as @exr:vff-bracket-derivation asks you to check. So by @prop:vff-derivation, $[X, Y]$ is a smooth vector field, the **Lie bracket of vector fields** $X$ and $Y$. At a point, $[X, Y]_p f = X_p(Yf) - Y_p(Xf)$.

::: proposition prop:vff-bracket-coordinates (The bracket in coordinates) {lean="none: this library has not stated it yet"}
In a chart $(x^i)$ with $X = \sum_j X^j \, \partial/\partial x^j$ and $Y = \sum_j Y^j \, \partial/\partial x^j$,
$$ [X, Y] = \sum_{i=1}^n \sum_{j=1}^n \Big( X^j \frac{\partial Y^i}{\partial x^j} - Y^j \frac{\partial X^i}{\partial x^j} \Big) \frac{\partial}{\partial x^i} . $$ {#eq:vff-bracket-coordinates}
For fields on an open set of $\mathbb{R}^n$, written as maps into $\mathbb{R}^n$, this is $[X, Y] = DY \, X - DX \, Y$.
:::

::: proof
By @eq:tgt-components, the component $i$ of $[X, Y]$ is $[X, Y] x^i = X(Y^i) - Y(X^i)$, and $X(Y^i) = \sum_j X^j \, \partial Y^i/\partial x^j$.
:::

For $X = \partial/\partial x$ and $Y = x \, \partial/\partial y$, only the term $X^1 \, \partial Y^2/\partial x = 1$ survives, so $[X, Y] = \partial/\partial y$, as we found above. Coordinate fields have bracket $0$: $[\partial/\partial x^i, \partial/\partial x^j] f = \partial_i \partial_j \hat{f} - \partial_j \partial_i \hat{f} = 0$.

## Rules for the bracket

::: theorem thm:vff-bracket-jacobi (Properties of the bracket)
For smooth vector fields $X$, $Y$, $Z$ on $M$ and $f, g \in C^\infty(M)$:

1. The bracket is bilinear over $\mathbb{R}$, and $[Y, X] = -[X, Y]$.
2. The **Jacobi identity** holds:
$$ [X, [Y, Z]] + [Y, [Z, X]] + [Z, [X, Y]] = 0 . $$ {#eq:vff-jacobi}
3. $[fX, gY] = fg \, [X, Y] + f \, (Xg) \, Y - g \, (Yf) \, X$.
4. Let $F \colon M \to N$ be smooth. If $X_1$ and $X_2$ are $F$-related to $Y_1$ and $Y_2$, then $[X_1, X_2]$ is $F$-related to $[Y_1, Y_2]$.
:::

::: proof
1. Both follow from @eq:vff-bracket at once.
2. Expand the three brackets on a function $h$. The first is $XYZh - XZYh - YZXh + ZYXh$, where $XYZh$ means $X(Y(Zh))$. The other two come by the cyclic change $X \to Y \to Z \to X$:
$$ YZXh - YXZh - ZXYh + XZYh , \qquad ZXYh - ZYXh - XYZh + YXZh . $$
Each of the six orders of $X$, $Y$, $Z$ appears twice, once with each sign, so the sum is $0$.
3. Apply $[fX, gY]$ to $h$. By the product rule, $fX(gYh) = fg \, XYh + f \, (Xg) \, Yh$, and $gY(fXh) = gf \, YXh + g \, (Yf) \, Xh$. Subtract.
4. By @lem:vff-related-functions twice, $X_1 X_2 (f \circ F) = X_1 \big( (Y_2 f) \circ F \big) = (Y_1 Y_2 f) \circ F$. Subtract the same with $1$ and $2$ exchanged, and use @lem:vff-related-functions once more.
:::

::: lean thm:vff-bracket-jacobi
:::

Item 4 says, for a diffeomorphism, $F_*[X, Y] = [F_*X, F_*Y]$. So the bracket does not depend on a chart, although @eq:vff-bracket-coordinates uses one. Item 3 shows that the bracket is not linear over $C^\infty(M)$: the derivatives of $f$ and $g$ enter. A vector space with a bilinear product that is antisymmetric and obeys @eq:vff-jacobi is a Lie algebra. So $\mathfrak{X}(M)$ is a Lie algebra under the bracket, of infinite dimension when $\dim M \ge 1$.

## The rotation fields of the sphere

For $\mathbf{a} \in \mathbb{R}^3$, let $V_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \times \mathbf{x}$, the [[cross-product|cross product]] of A1. It is the velocity field of the rotation about the axis $\mathbf{a}$, and it is tangent to $S^2$, since $\mathbf{x} \cdot (\mathbf{a} \times \mathbf{x}) = 0$. The fields of @ex:vff-sphere-rotation are $L_x = V_{\mathbf{e}_1} = (0, -z, y)$, $L_y = V_{\mathbf{e}_2} = (z, 0, -x)$ and $L_z = V_{\mathbf{e}_3} = (-y, x, 0)$.

::: proposition prop:vff-rotation-brackets (Brackets of rotation fields) {lean="none: this library has not stated it yet"}
For $\mathbf{a}, \mathbf{b} \in \mathbb{R}^3$, $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$ on $\mathbb{R}^3$ and on $S^2$. In particular
$$ [L_x, L_y] = -L_z , \qquad [L_y, L_z] = -L_x , \qquad [L_z, L_x] = -L_y . $$ {#eq:vff-rotation-brackets}
:::

::: proof
$V_{\mathbf{b}}$ is linear, so $DV_{\mathbf{b}} \, \mathbf{v} = \mathbf{b} \times \mathbf{v}$. By @prop:vff-bracket-coordinates,
$$ [V_{\mathbf{a}}, V_{\mathbf{b}}](\mathbf{x}) = \mathbf{b} \times (\mathbf{a} \times \mathbf{x}) - \mathbf{a} \times (\mathbf{b} \times \mathbf{x}) . $$
The cross product obeys its own Jacobi identity, $\mathbf{a} \times (\mathbf{b} \times \mathbf{x}) + \mathbf{b} \times (\mathbf{x} \times \mathbf{a}) + \mathbf{x} \times (\mathbf{a} \times \mathbf{b}) = \mathbf{0}$, which follows from $\mathbf{a} \times (\mathbf{b} \times \mathbf{c}) = (\mathbf{a} \cdot \mathbf{c})\mathbf{b} - (\mathbf{a} \cdot \mathbf{b})\mathbf{c}$. With $\mathbf{x} \times \mathbf{a} = -\mathbf{a} \times \mathbf{x}$ it gives $\mathbf{b} \times (\mathbf{a} \times \mathbf{x}) - \mathbf{a} \times (\mathbf{b} \times \mathbf{x}) = \mathbf{x} \times (\mathbf{a} \times \mathbf{b}) = -V_{\mathbf{a} \times \mathbf{b}}(\mathbf{x})$. On $S^2$ the fields are $\iota$-related to the fields of $\mathbb{R}^3$, so item 4 of @thm:vff-bracket-jacobi carries the result over.
:::

So the bracket of rotation fields is the cross product of their axes, up to the sign. The fields $L_x$, $L_y$, $L_z$ span a Lie algebra of dimension $3$ inside $\mathfrak{X}(S^2)$, the Lie algebra of the rotation group $SO(3)$. Chapter 12 meets it again, and explains the sign.

## The bracket measures the gap of flows

Walk along $X$ for the time $t$, then along $Y$, then back along $X$, then back along $Y$. If the flows commuted, you would come back to the start. For $X = \partial/\partial x$ and $Y = x \, \partial/\partial y$ you do not. From $(x_0, y_0)$ the four legs lead to
$$ (x_0 + t, \, y_0) , \quad (x_0 + t, \, y_0 + t(x_0 + t)) , \quad (x_0, \, y_0 + t(x_0 + t)) , \quad (x_0, \, y_0 + t(x_0 + t) - tx_0) , $$
and the last point is $(x_0, y_0 + t^2)$. The gap is $t^2 \, \partial/\partial y = t^2 [X, Y]$, as panel (a) of @fig:vff-bracket-gap shows.

::: proposition prop:vff-bracket-gap (The gap of four flows) {lean="none: the statement uses the maximal flow of a vector field, which this library has not defined yet"}
Let $X$ and $Y$ be smooth fields on $M$ with the flows $\theta$ and $\psi$, and let $p \in M$. For small $|t|$ the point
$$ c(t) = \psi_{-t} \circ \theta_{-t} \circ \psi_t \circ \theta_t(p) $$
is defined, and in a chart at $p$,
$$ \hat{c}(t) = \hat{p} + t^2 \, [X, Y]^\wedge(\hat{p}) + O(t^3) , $$ {#eq:vff-gap}
where $\hat{p}$ and $[X, Y]^\wedge$ are the point and the components of the bracket in the chart.
:::

::: proof
Let $K$ be a compact neighbourhood of $p$. By @lem:vff-uniform-time for both fields and the continuity of the flows, the four points below are defined and stay in $K$ for small $|t|$. Work in the chart, and write $\mathbf{a} = X(\hat{p})$, $\mathbf{b} = Y(\hat{p})$, $A = DX(\hat{p})$ and $B = DY(\hat{p})$, with the fields as maps into $\mathbb{R}^n$. Since $\theta$ is smooth, Taylor's theorem in $t$ gives
$$ \theta_t(\mathbf{x}) = \mathbf{x} + t \, X(\mathbf{x}) + \tfrac{t^2}{2} \, DX(\mathbf{x}) X(\mathbf{x}) + O(t^3) , $$
uniformly for $\mathbf{x}$ near $\hat{p}$, since $\frac{d^2}{dt^2} \theta_t(\mathbf{x}) = DX(\theta_t(\mathbf{x})) \, X(\theta_t(\mathbf{x}))$. The same holds for $\psi$ and $Y$. Each of the four points below is $\hat{p} + O(t)$, so $X$ and $Y$ there are $\mathbf{a}$ and $\mathbf{b}$ plus $A$ and $B$ applied to the displacement, plus $O(t^2)$. Keep the terms up to $t^2$:
$$ \begin{aligned} \mathbf{x}_1 = \theta_t(\hat{p}) &= \hat{p} + t\mathbf{a} + \tfrac{t^2}{2} A\mathbf{a} , \\ \mathbf{x}_2 = \psi_t(\mathbf{x}_1) &= \mathbf{x}_1 + t(\mathbf{b} + tB\mathbf{a}) + \tfrac{t^2}{2} B\mathbf{b} = \hat{p} + t(\mathbf{a} + \mathbf{b}) + t^2 \big( \tfrac12 A\mathbf{a} + B\mathbf{a} + \tfrac12 B\mathbf{b} \big) , \\ \mathbf{x}_3 = \theta_{-t}(\mathbf{x}_2) &= \mathbf{x}_2 - t\big( \mathbf{a} + tA(\mathbf{a} + \mathbf{b}) \big) + \tfrac{t^2}{2} A\mathbf{a} = \hat{p} + t\mathbf{b} + t^2 \big( B\mathbf{a} - A\mathbf{b} + \tfrac12 B\mathbf{b} \big) , \\ \mathbf{x}_4 = \psi_{-t}(\mathbf{x}_3) &= \mathbf{x}_3 - t(\mathbf{b} + tB\mathbf{b}) + \tfrac{t^2}{2} B\mathbf{b} = \hat{p} + t^2 (B\mathbf{a} - A\mathbf{b}) , \end{aligned} $$
each up to $O(t^3)$. By @prop:vff-bracket-coordinates, $B\mathbf{a} - A\mathbf{b} = DY \, X - DX \, Y = [X, Y]^\wedge(\hat{p})$.
:::

So the bracket is the second order defect of the flows. The first order terms $t\mathbf{a}$ and $t\mathbf{b}$ cancel for any two fields, and the bracket is what remains. For the fields $\partial/\partial x$ and $x \, \partial/\partial y$ the error term $O(t^3)$ vanishes. For the rotation fields $L_x$ and $L_y$ it does not, and the gap is $t^2 [L_x, L_y] = -t^2 L_z$ only to the second order. Panel (b) of @fig:vff-bracket-gap measures it.

::: figure fig:vff-bracket-gap {fig=g4-vff-bracket-gap width=1.0}
(a) The four legs along $X = \partial/\partial x$, $Y = x \, \partial/\partial y$, $-X$ and $-Y$ from $p = (0.3, 0.2)$, each for the time $t = 0.8$. The path misses $p$ by $(0, t^2) = (0, 0.64)$. (b) For $L_x$ and $L_y$ at $(0.3, -0.5, 0.7)$, the length of the gap against $t$ for $t = 0.2/2^k$, $k = 0, \dots, 5$, on logarithmic scales. The points lie on a line of slope $2$.
:::

The gap gives a second view of the bracket. The flow $\theta_{-t}$ carries the vector $Y$ at $\theta_t(p)$ back to the point $p$. The derivative of the result is the bracket.

::: proposition prop:vff-lie-derivative (The bracket as a derivative along a flow) {lean="none: the statement uses the maximal flow of a vector field, which this library has not defined yet"}
Let $X$ and $Y$ be smooth fields on $M$, let $\theta$ be the flow of $X$, and let $p \in M$. Then
$$ [X, Y]_p = \frac{d}{dt}\Big|_{t = 0} \, d(\theta_{-t})_{\theta_t(p)} \big( Y_{\theta_t(p)} \big) . $$ {#eq:vff-lie-derivative}
:::

::: proof
The vectors on the right lie in $T_pM$, and in a chart they are smooth in $t$. With the notation of the last proof, $D\theta_{-t}(\mathbf{x}) = I - t \, DX(\mathbf{x}) + O(t^2)$, since $\frac{\partial}{\partial t} D\theta_t(\mathbf{x}) = DX(\theta_t(\mathbf{x})) \, D\theta_t(\mathbf{x})$. At $\mathbf{x} = \theta_t(\hat{p}) = \hat{p} + t\mathbf{a} + O(t^2)$ we have $Y(\mathbf{x}) = \mathbf{b} + tB\mathbf{a} + O(t^2)$. So the vector is $(I - tA)(\mathbf{b} + tB\mathbf{a}) + O(t^2) = \mathbf{b} + t(B\mathbf{a} - A\mathbf{b}) + O(t^2)$, whose derivative at $t = 0$ is $B\mathbf{a} - A\mathbf{b}$.
:::

## Commuting flows

The bracket decides whether two flows commute. We state it for complete fields; @exr:vff-commuting-local removes this assumption near a point.

::: theorem thm:vff-commuting-flows (Commuting flows) {lean="none: the statement uses the maximal flow of a vector field, which this library has not defined yet"}
Let $X$ and $Y$ be complete smooth fields on $M$ with the flows $\theta$ and $\psi$. The following are equivalent.

1. $[X, Y] = 0$.
2. Each $\theta_t$ carries $Y$ to itself: $(\theta_t)_* Y = Y$ for all $t$.
3. The flows commute: $\theta_t \circ \psi_s = \psi_s \circ \theta_t$ for all $s, t$.
:::

::: proof
1 implies 2. Fix $p$ and put $V(t) = d(\theta_{-t})_{\theta_t(p)}\big( Y_{\theta_t(p)} \big) \in T_pM$. Let $q = \theta_t(p)$. By the group law and the chain rule, $V(t + h) = d(\theta_{-t})_q \Big( d(\theta_{-h})_{\theta_h(q)}\big( Y_{\theta_h(q)} \big) \Big)$. The linear map $d(\theta_{-t})_q$ does not depend on $h$, so by @eq:vff-lie-derivative at $q$, $V'(t) = d(\theta_{-t})_q \big( [X, Y]_q \big) = 0$. So $V(t) = V(0) = Y_p$. By @eq:vff-pushforward, $V(t)$ is the value of $(\theta_{-t})_* Y$ at $p$, so $(\theta_{-t})_* Y = Y$ for all $t$.

2 implies 1. By 2 and @eq:vff-pushforward, the vector in @eq:vff-lie-derivative is $\big( (\theta_{-t})_* Y \big)_p = Y_p$ for all $t$, so its derivative $[X, Y]_p$ is $0$.

2 implies 3. By 2, $Y$ is $\theta_t$-related to itself. By @prop:vff-related-flows, $\theta_t$ carries the flow of $Y$ to itself: $\theta_t \circ \psi_s = \psi_s \circ \theta_t$.

3 implies 2. Differentiate $\theta_t(\psi_s(p)) = \psi_s(\theta_t(p))$ with respect to $s$ at $s = 0$. The chain rule gives $d(\theta_t)_p(Y_p) = Y_{\theta_t(p)}$.
:::

For $\partial/\partial x$ and $\partial/\partial y$ the flows are the translations, which commute. For $\partial/\partial x$ and $x \, \partial/\partial y$ they do not, and for the rotations about two axes of $\mathbb{R}^3$ they do not either. Turning a book a quarter turn about one axis and then about another gives a different position than the other order.

## Computing a bracket

The bracket can be computed from @eq:vff-bracket-coordinates with numerical derivatives, and checked against the gap of @prop:vff-bracket-gap.

::: algorithm alg:vff-bracket (A bracket and the gap of flows)
Input: smooth fields $X$ and $Y$ on an open set of $\mathbb{R}^n$, a point $\mathbf{x}$, a step $h$ and a time $t$.

1. Compute $DY(\mathbf{x}) X(\mathbf{x})$ and $DX(\mathbf{x}) Y(\mathbf{x})$ by central differences with the step $h$, and return their difference as $[X, Y](\mathbf{x})$.
2. Follow $X$, $Y$, $-X$ and $-Y$ from $\mathbf{x}$ for the time $t$ each by @alg:vff-flow, and return the end point minus $\mathbf{x}$ as the gap.

Output: $[X, Y](\mathbf{x})$, with an error of order $h^2$, and the gap, which is $t^2 [X, Y](\mathbf{x}) + O(t^3)$.
:::

```go file=examples/G4/flow/flow.go region=bracket
// Bracket returns the Lie bracket [X, Y](x) = DY(x) X(x) - DX(x) Y(x) in coordinates, with the derivatives of the
// fields along X(x) and Y(x) by central differences with the step h.
func Bracket(X, Y Field, x []float64, h float64) []float64 {
    dyx := directional(Y, x, X(x), h)
    dxy := directional(X, x, Y(x), h)
    out := make([]float64, len(x))
    for i := range x {
        out[i] = dyx[i] - dxy[i]
    }
    return out
}

// directional returns DF(x) v = (F(x + hv) - F(x - hv))/(2h) for a field F.
func directional(F Field, x, v []float64, h float64) []float64 {
    p, m := F(axpy(x, h, v)), F(axpy(x, -h, v))
    out := make([]float64, len(x))
    for i := range x {
        out[i] = (p[i] - m[i]) / (2 * h)
    }
    return out
}

// Gap returns the point reached from x by following X, Y, -X and -Y for the time t each, minus x: the gap
// theta^Y_{-t} theta^X_{-t} theta^Y_t theta^X_t (x) - x, which is t^2 [X, Y](x) + O(t^3). Each flow takes n steps.
func Gap(X, Y Field, x []float64, t float64, n int) []float64 {
    y := Flow(X, x, t, n)
    y = Flow(Y, y, t, n)
    y = Flow(X, y, -t, n)
    y = Flow(Y, y, -t, n)
    return axpy(y, -1, x)
}
```

The tests check that $[\partial/\partial x, x \, \partial/\partial y] = \partial/\partial y$ at $(0.4, -1.2)$, and that $[L_x, L_y] = -L_z$ at $(0.3, -0.5, 0.7)$, both to $10^{-9}$. The gap of $\partial/\partial x$ and $x \, \partial/\partial y$ at the origin for $t = 0.3$ is $(0, 0.09)$ to $10^{-12}$, as computed above. For $L_x$ and $L_y$ at $(0.3, -0.5, 0.7)$, with $50$ steps for each flow, the error $\lvert \mathrm{gap}/t^2 - [L_x, L_y] \rvert$ is

| $t$ | $0.2$ | $0.1$ | $0.05$ | $0.025$ |
| --- | --- | --- | --- | --- |
| error | $0.090874$ | $0.047944$ | $0.024611$ | $0.012465$ |

It halves with $t$, as the term $O(t^3)$ of @eq:vff-gap predicts.

::: check chk:vff-bracket
1. Compute $[x \, \partial/\partial y, \ y \, \partial/\partial x]$ on $\mathbb{R}^2$.
2. Compute $[\partial/\partial x, \ e^x \, \partial/\partial y]$, and the gap of the four flows from the origin.
3. Use @eq:vff-rotation-brackets to find $[L_x, [L_x, L_y]]$, and check the Jacobi identity for $L_x$, $L_y$ and $L_z$.
:::
