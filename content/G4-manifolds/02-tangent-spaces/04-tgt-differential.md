---
title: The differential in coordinates
---

A smooth map carries curves to curves, so it should carry tangent vectors to tangent vectors. With derivations this takes one line. This section defines the differential of a smooth map, proves the chain rule, and then uses charts to put coordinates on each tangent space. The result is that $\dim T_pM = n$, and that the differential is the Jacobian matrix of N2 in these coordinates.

## The differential

::: definition def:tgt-differential (Differential)
Let $F \colon M \to N$ be a smooth map and $p \in M$. The **differential** of $F$ at $p$ is the map $dF_p \colon T_pM \to T_{F(p)}N$ given by
$$ dF_p(v)(f) = v(f \circ F) \qquad \text{for } v \in T_pM , \ f \in C^\infty(N) . $$ {#eq:tgt-differential}
:::

::: lean def:tgt-differential
:::

The function $f \circ F$ is smooth on $M$ by @prop:tgt-composition, so the right side makes sense. The map $dF_p(v)$ is linear in $f$, and it is a derivation at $F(p)$:
$$ dF_p(v)(fg) = v\big( (f \circ F)(g \circ F) \big) = f(F(p)) \, dF_p(v)(g) + g(F(p)) \, dF_p(v)(f) . $$
The map $dF_p$ is linear in $v$, since the sum and multiples of derivations are taken value by value. So $dF_p$ is a linear map between the tangent spaces. Many books write $F_*$ for it and call it the pushforward. @fig:tgt-differential shows the picture behind the definition, which @prop:tgt-velocity-derivation below makes precise: $dF_p$ sends the velocity of a curve through $p$ to the velocity of its image.

::: figure fig:tgt-differential {fig=g4-tgt-differential width=1.0}
The differential of the stereographic chart $\varphi_N \colon S^2 \setminus \{ N \} \to \mathbb{R}^2$. (a) A curve $\gamma$ on $S^2$ through a point $p$, with its velocity $\gamma'(0)$ in the tangent plane at $p$. (b) The image curve $\varphi_N \circ \gamma$ in the plane, with its velocity $d(\varphi_N)_p\big( \gamma'(0) \big)$.
:::

::: theorem thm:tgt-chain-rule (The chain rule)
Let $F \colon M \to N$ and $G \colon N \to P$ be smooth maps and $p \in M$. Then
$$ d(G \circ F)_p = dG_{F(p)} \circ dF_p . $$ {#eq:tgt-chain-rule}
Also $d(\mathrm{id}_M)_p = \mathrm{id}_{T_pM}$. If $F$ is a diffeomorphism, then $dF_p$ is an isomorphism, with the inverse $d(F^{-1})_{F(p)}$.
:::

::: proof
For $v \in T_pM$ and $f \in C^\infty(P)$,
$$ d(G \circ F)_p(v)(f) = v(f \circ G \circ F) = dF_p(v)(f \circ G) = dG_{F(p)}\big( dF_p(v) \big)(f) . $$
The identity gives $d(\mathrm{id})_p(v)(f) = v(f)$. If $F$ has the smooth inverse $F^{-1}$, apply @eq:tgt-chain-rule to $F^{-1} \circ F = \mathrm{id}_M$ and to $F \circ F^{-1} = \mathrm{id}_N$.
:::

::: lean thm:tgt-chain-rule
:::

Compare this with the chain rule of N2, where the proof needed estimates of remainders. Here all the analysis sits in @thm:tgt-basis, and the chain rule is a formal consequence of the definition. The analysis comes back when we compute $dF_p$ in coordinates.

The differential also respects open subsets. If $U \subseteq M$ is open, then $F|_U = F \circ \iota$, and $d(F|_U)_p = dF_p \circ d\iota_p$. Under the identification of @prop:tgt-open-subset, $d\iota_p$ is the identity, so $d(F|_U)_p = dF_p$. We may compute a differential in any open set about $p$.

::: corollary cor:tgt-dimension (The dimension of the tangent space) {lean="none: the proof needs the theorem on the tangent space of Euclidean space, which this library has not stated yet"}
Let $M$ be a smooth $n$-manifold and $p \in M$. Then $\dim T_pM = n$.
:::

::: proof
Let $(U, \varphi)$ be a smooth chart at $p$. By @prop:tgt-composition, $\varphi \colon U \to \varphi(U)$ is a diffeomorphism, so $d\varphi_p \colon T_pU \to T_{\varphi(p)}\varphi(U)$ is an isomorphism by @thm:tgt-chain-rule. The first space is $T_pM$, by @prop:tgt-open-subset, and the second has dimension $n$, by @thm:tgt-basis.
:::

## Differentials between Euclidean spaces

For an open set $U \subseteq \mathbb{R}^n$ we identify $T_{\mathbf{a}}U$ with $\mathbb{R}^n$ by @thm:tgt-basis: the vector $\mathbf{v}$ stands for the derivation $D_{\mathbf{v}}|_{\mathbf{a}}$. What is $dF_{\mathbf{a}}$ under this identification?

::: proposition prop:tgt-jacobian (The differential is the Jacobian) {lean="none: this library has the tangent space as the space of derivations at a point, but not this result"}
Let $U \subseteq \mathbb{R}^n$ and $V \subseteq \mathbb{R}^m$ be open, and let $F \colon U \to V$ be smooth. Then
$$ dF_{\mathbf{a}}\Big( \frac{\partial}{\partial x^j}\Big|_{\mathbf{a}} \Big) = \sum_{i=1}^m \frac{\partial F^i}{\partial x^j}(\mathbf{a}) \, \frac{\partial}{\partial y^i}\Big|_{F(\mathbf{a})} . $$ {#eq:tgt-jacobian}
So in the bases of coordinate derivations, $dF_{\mathbf{a}}$ has the [[jacobian-matrix|Jacobian matrix]] $\big( \partial F^i/\partial x^j(\mathbf{a}) \big)$, and $dF_{\mathbf{a}}(D_{\mathbf{v}}) = D_{\mathbf{w}}$ with $\mathbf{w} = DF(\mathbf{a})\mathbf{v}$, the [[total-derivative|total derivative]] of N2.
:::

::: proof
By @eq:tgt-basis, the coefficient of $\partial/\partial y^i$ in $dF_{\mathbf{a}}(\partial/\partial x^j|_{\mathbf{a}})$ is its value on the coordinate function $y^i$. This value is $\partial/\partial x^j|_{\mathbf{a}} (y^i \circ F) = \partial F^i/\partial x^j(\mathbf{a})$.
:::

So for open sets of Euclidean spaces nothing is new: the differential is the total derivative. The difference is that $dF_p$ now makes sense on every manifold.

## Coordinate tangent vectors

A chart turns this into coordinates on $T_pM$. Let $(U, \varphi)$ be a smooth chart at $p$, and write $\varphi = (x^1, \dots, x^n)$, so that the coordinate functions $x^i$ are smooth functions on $U$.

::: definition def:tgt-coordinate-vectors (Coordinate tangent vectors)
The **coordinate tangent vectors** of the chart $(U, \varphi)$ at $p$ are
$$ \frac{\partial}{\partial x^i}\Big|_p = (d\varphi_p)^{-1}\Big( \frac{\partial}{\partial x^i}\Big|_{\varphi(p)} \Big) , \qquad i = 1, \dots, n . $$
They act on a function $f$ defined near $p$ by the partial derivatives of its local representative:
$$ \frac{\partial}{\partial x^i}\Big|_p f = \frac{\partial \hat{f}}{\partial x^i}\big( \varphi(p) \big) , \qquad \hat{f} = f \circ \varphi^{-1} . $$ {#eq:tgt-coordinate-vector}
:::

::: lean def:tgt-coordinate-vectors
:::

The formula follows from @eq:tgt-differential with $F = \varphi^{-1}$, since $(d\varphi_p)^{-1} = d(\varphi^{-1})_{\varphi(p)}$. By @cor:tgt-dimension and its proof, the coordinate tangent vectors at $p$ form a basis of $T_pM$. Each $v \in T_pM$ is
$$ v = \sum_{i=1}^n v(x^i) \, \frac{\partial}{\partial x^i}\Big|_p , $$ {#eq:tgt-components}
as one sees by applying $d\varphi_p$ and @eq:tgt-basis. The numbers $v^i = v(x^i)$ are the components of $v$ in the chart.

::: example ex:tgt-north-pole (Coordinate vectors at the north pole)
Take the chart $\varphi_S$ of $S^2$, with $\varphi_S(N) = \mathbf{0}$ and $\varphi_S^{-1}(\mathbf{u}) = (2\mathbf{u}, 1 - s)/(1 + s)$. Let $f$ be a smooth function on $\mathbb{R}^3$ and use its restriction to $S^2$. By @eq:tgt-coordinate-vector and the chain rule,
$$ \frac{\partial}{\partial u^1}\Big|_N f = \frac{\partial}{\partial u^1} f\big( \varphi_S^{-1}(\mathbf{u}) \big) \Big|_{\mathbf{u} = \mathbf{0}} = \nabla f(N) \cdot \frac{\partial \varphi_S^{-1}}{\partial u^1}(\mathbf{0}) = \nabla f(N) \cdot (2, 0, 0) , $$
since $\partial s/\partial u^1 = 2u^1$ vanishes at $\mathbf{0}$. So $\partial/\partial u^1|_N$ acts as the directional derivative along $2\mathbf{e}_1$, and $\partial/\partial u^2|_N$ along $2\mathbf{e}_2$. They span the plane $N^\perp$ of @sec:tgt-velocities. The factor $2$ says that the chart $\varphi_S$ shrinks lengths by $2$ near $N$.
:::

## The differential in coordinates

Now let $F \colon M \to N$ be smooth, with charts $(U, \varphi) = (x^j)$ at $p$ and $(V, \psi) = (y^i)$ at $F(p)$, and $F(U) \subseteq V$. Let $\hat{F} = \psi \circ F \circ \varphi^{-1}$. Since $F = \psi^{-1} \circ \hat{F} \circ \varphi$ on $U$, the chain rule and @prop:tgt-jacobian give
$$ dF_p\Big( \frac{\partial}{\partial x^j}\Big|_p \Big) = \sum_{i=1}^m \frac{\partial \hat{F}^i}{\partial x^j}\big( \varphi(p) \big) \, \frac{\partial}{\partial y^i}\Big|_{F(p)} . $$ {#eq:tgt-differential-coordinates}
In words: in the bases of coordinate tangent vectors, the matrix of $dF_p$ is the Jacobian matrix of the local representative. This is how we compute differentials in practice.

::: example ex:tgt-height-differential (The differential of the height function)
By @eq:tgt-height-north, the height function in the chart $\varphi_N$ is $\hat{h} = (s - 1)/(s + 1)$. Its partial derivatives are
$$ \frac{\partial \hat{h}}{\partial u^i} = \frac{2u^i (s + 1) - 2u^i (s - 1)}{(s + 1)^2} = \frac{4u^i}{(s + 1)^2} . $$
So $dh_p\big( \partial/\partial u^i|_p \big) = 4u^i/(s + 1)^2 \cdot d/dt$, where $d/dt$ is the coordinate vector of $\mathbb{R}$. It vanishes only at $\mathbf{u} = \mathbf{0}$, the south pole. In the chart $\varphi_S$ the same computation, with $\hat{h} = (1 - s)/(1 + s)$, shows that $dh$ vanishes at the north pole and nowhere else in that chart.
:::

::: example ex:tgt-column-differential (The rotation group at the identity)
Take $F(A) = A\mathbf{e}_3$ of @ex:tgt-column, the Cayley chart $c$ at $I$ with $c(I) = \mathbf{0}$, and the chart $\varphi_S$ at $F(I) = N$. For small $\mathbf{w}$, $c^{-1}(\mathbf{w}) = (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1} = I - 2\hat{\mathbf{w}} + O(\lVert \mathbf{w} \rVert^2)$. Since $\hat{\mathbf{w}}\mathbf{e}_3 = \mathbf{w} \times \mathbf{e}_3 = (w^2, -w^1, 0)$,
$$ F\big( c^{-1}(\mathbf{w}) \big) = (-2w^2, \, 2w^1, \, 1) + O(\lVert \mathbf{w} \rVert^2) , \qquad \hat{F}(\mathbf{w}) = \varphi_S\big( F(c^{-1}(\mathbf{w})) \big) = (-w^2, \, w^1) + O(\lVert \mathbf{w} \rVert^2) . $$
So the matrix of $dF_I$ is $\begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \end{pmatrix}$. It has rank $2$, and its kernel is spanned by $\partial/\partial w^3|_I$. The curves of rotations about the $z$-axis fix $\mathbf{e}_3$, and their velocities form this kernel.
:::

## The change of coordinates

Two charts at $p$ give two bases of $T_pM$. How are they related? Apply @eq:tgt-differential-coordinates to the identity map, with the chart $\varphi = (x^i)$ on the source and $\tilde{\varphi} = (\tilde{x}^j)$ on the target. The local representative is the transition map $\tilde{\varphi} \circ \varphi^{-1}$.

::: proposition prop:tgt-change-of-coordinates (The change of coordinates rule) {lean="none: this library has the tangent space as the space of derivations at a point, but not this result"}
Let $(x^i)$ and $(\tilde{x}^j)$ be the coordinates of two smooth charts at $p$. Then
$$ \frac{\partial}{\partial x^i}\Big|_p = \sum_{j=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, \frac{\partial}{\partial \tilde{x}^j}\Big|_p , $$ {#eq:tgt-change-basis}
where $\partial \tilde{x}^j/\partial x^i(p)$ is the partial derivative of the transition map $\tilde{\varphi} \circ \varphi^{-1}$ at $\varphi(p)$. The components of $v \in T_pM$ change by
$$ \tilde{v}^j = \sum_{i=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, v^i . $$ {#eq:tgt-change-components}
:::

::: proof
The first formula is @eq:tgt-differential-coordinates for the identity of $M$. For the second, $\tilde{v}^j = v(\tilde{x}^j)$ by @eq:tgt-components. Write $v = \sum_i v^i \, \partial/\partial x^i|_p$ and apply @eq:tgt-coordinate-vector to $f = \tilde{x}^j$.
:::

The rule @eq:tgt-change-components is the second way of @sec:tgt-velocities: a tangent vector has a vector of components in each chart, and they change by the Jacobian matrix of the transition map. This is the old definition of a contravariant vector in physics.

::: example ex:tgt-polar (Polar coordinates)
On $\mathbb{R}^2$ minus a ray, take the polar chart $(r, \theta)$, with $x = r\cos\theta$ and $y = r\sin\theta$. By @eq:tgt-change-basis with $(x^i) = (r, \theta)$ and $(\tilde{x}^j) = (x, y)$,
$$ \frac{\partial}{\partial r} = \cos\theta \, \frac{\partial}{\partial x} + \sin\theta \, \frac{\partial}{\partial y} , \qquad \frac{\partial}{\partial \theta} = -r\sin\theta \, \frac{\partial}{\partial x} + r\cos\theta \, \frac{\partial}{\partial y} . $$
The vector $\partial/\partial r$ is the unit vector pointing away from $\mathbf{0}$, and $\partial/\partial \theta$ has length $r$ and points along the circle. A coordinate vector depends on the whole chart, not only on its own coordinate. In the chart $(r, \tilde{\theta})$ with $\tilde{\theta} = \theta - r$, the first coordinate vector is $\partial/\partial r + \partial/\partial \theta$, since along a curve with $\tilde{\theta}$ fixed both $r$ and $\theta$ grow at the rate $1$.
:::

@fig:tgt-coordinate-change shows two charts of $S^2$ at one point. The stereographic chart $\varphi_N$ and the chart of longitude and latitude give two bases of the same plane.

::: figure fig:tgt-coordinate-change {fig=g4-tgt-coordinate-change width=0.9}
Two coordinate bases of $T_pS^2$ at the point $p$ of longitude $\pi/4$ and latitude $\pi/6$. The vectors $\partial/\partial u^1$ and $\partial/\partial u^2$ come from the stereographic chart $\varphi_N$, and the vectors $\partial/\partial \theta$ and $\partial/\partial \phi$ from the chart of longitude $\theta$ and latitude $\phi$. The grid lines of both charts pass through $p$.
:::

## Velocities of curves

A smooth curve in $M$ is a smooth map $\gamma \colon J \to M$ on an open interval $J$. Its velocity is the image of the unit vector of $\mathbb{R}$.

::: definition def:tgt-velocity (Velocity of a curve)
Let $\gamma \colon J \to M$ be a smooth curve and $t_0 \in J$. The **velocity of a curve** $\gamma$ at $t_0$ is
$$ \gamma'(t_0) = d\gamma_{t_0}\Big( \frac{d}{dt}\Big|_{t_0} \Big) \in T_{\gamma(t_0)}M . $$
It acts on functions by $\gamma'(t_0) f = (f \circ \gamma)'(t_0)$.
:::

::: lean def:tgt-velocity
:::

In a chart $(x^i)$, the curve has the components $\hat{\gamma}^i = x^i \circ \gamma$, and @eq:tgt-differential-coordinates gives $\gamma'(t_0) = \sum_i (\hat{\gamma}^i)'(t_0) \, \partial/\partial x^i|_{\gamma(t_0)}$. If $M$ is an open set of $\mathbb{R}^n$, this is the usual velocity vector of N1 and N2.

::: proposition prop:tgt-velocity-derivation (Each tangent vector is a velocity) {lean="none: this library has the tangent space as the space of derivations at a point, but not this result"}
Let $v \in T_pM$. There is a smooth curve $\gamma \colon (-\delta, \delta) \to M$ with $\gamma(0) = p$ and $\gamma'(0) = v$. If $F \colon M \to N$ is smooth, then $(F \circ \gamma)'(0) = dF_p(v)$.
:::

::: proof
Let $(U, \varphi)$ be a chart at $p$ and $\hat{\mathbf{v}} = (v(x^1), \dots, v(x^n))$ the components of $v$. Choose $\delta > 0$ such that $\varphi(p) + t\hat{\mathbf{v}} \in \varphi(U)$ for $\lvert t \rvert < \delta$, and let $\gamma(t) = \varphi^{-1}\big( \varphi(p) + t\hat{\mathbf{v}} \big)$. Its components are $\hat{\gamma}^i(t) = x^i(p) + t v^i$, with the derivatives $v^i$, so $\gamma'(0) = v$ by @eq:tgt-components. The last statement is the chain rule: $(F \circ \gamma)'(0) = d(F \circ \gamma)_0(d/dt) = dF_p\big( \gamma'(0) \big)$.
:::

So the first way of @sec:tgt-velocities also gives $T_pM$. Two curves through $p$ define the same derivation exactly when their components have the same derivatives at $0$ in one chart, and so in each chart.

## Level sets

We now compare $T_pM$ with the tangent space of N2 when $M$ is a set in $\mathbb{R}^N$. The inclusion $\iota \colon M \to \mathbb{R}^N$ has a differential $d\iota_p \colon T_pM \to T_p\mathbb{R}^N = \mathbb{R}^N$.

::: proposition prop:tgt-level-set (Derivations and velocities agree) {lean="none: this library has the tangent space as the space of derivations at a point, but not this result"}
Let $M \subseteq \mathbb{R}^N$ be a smooth $n$-manifold whose charts satisfy the conditions of @lem:smf-ambient-charts. That is, each inverse chart is smooth into $\mathbb{R}^N$, and each chart is the restriction of a smooth map on an open set of $\mathbb{R}^N$. Then $d\iota_p$ is one to one, and its image is the tangent space $T_pM$ of the set $M$ in the sense of N2 (@def:tangent-space-level-set). If $M$ is the level set $\mathbf{G} = \mathbf{c}$ of a smooth map $\mathbf{G}$, and $p$ is a regular point of $\mathbf{G}$, then this image is $\ker D\mathbf{G}(p)$.
:::

::: proof
Let $(U, \varphi)$ be a chart at $p$, the restriction of a smooth map $\Phi$ on an open set $O \supseteq U$. In the chart $\varphi$ and the identity chart of $\mathbb{R}^N$, the local representative of $\iota$ is $\varphi^{-1}$, so $d\iota_p$ has the matrix $D(\varphi^{-1})(\varphi(p))$. From $\Phi \circ \varphi^{-1} = \mathrm{id}$ on $\varphi(U)$ and the chain rule of N2, $D\Phi(p) \, D(\varphi^{-1})(\varphi(p)) = I_n$. So $D(\varphi^{-1})(\varphi(p))$ is one to one, and so is $d\iota_p$.

Let $v \in T_pM$, and take $\gamma$ as in @prop:tgt-velocity-derivation. Then $d\iota_p(v) = (\iota \circ \gamma)'(0)$, the velocity in $\mathbb{R}^N$ of a smooth curve in $M$, so it lies in the space of N2. Conversely, let $\mathbf{w} = \mathbf{c}'(0)$ for a curve $\mathbf{c}$ of class $C^1$ in $M$ with $\mathbf{c}(0) = p$. Near $0$ the curve stays in $U$, and $\varphi \circ \mathbf{c} = \Phi \circ \mathbf{c}$ is of class $C^1$. Then $\mathbf{c} = \varphi^{-1} \circ (\varphi \circ \mathbf{c})$, and $\mathbf{w} = D(\varphi^{-1})(\varphi(p)) \, (\varphi \circ \mathbf{c})'(0)$ lies in the image of $d\iota_p$. The last statement is @prop:tangent-space-kernel of N2.
:::

For $S^2$ the conditions hold by the proof of @thm:smf-sphere, so $d\iota_p(T_pS^2) = \mathbf{p}^\perp$. From now on we identify $T_pS^2$ with the plane $\mathbf{p}^\perp$ in this way, and likewise for $S^n$ and for the other level sets of Chapter 3.

## Computing differentials

The formula @eq:tgt-differential-coordinates gives an algorithm. The package `examples/G4/tangent` computes a derivation by a central difference, and a differential from the Jacobian matrix of a local representative.

::: algorithm alg:tgt-derivation (A derivation by central differences)
Input: a smooth function $f$ on an open set of $\mathbb{R}^n$, a point $\mathbf{x}$, a vector $\mathbf{v}$ and a step $h > 0$.

1. Compute $f(\mathbf{x} + h\mathbf{v})$ and $f(\mathbf{x} - h\mathbf{v})$.
2. Return $\big( f(\mathbf{x} + h\mathbf{v}) - f(\mathbf{x} - h\mathbf{v}) \big)/(2h)$.

Output: $D_{\mathbf{v}} f(\mathbf{x})$, with an error of order $h^2$.
:::

```go file=examples/G4/tangent/tangent.go region=derivation
// Derivation returns the derivation at x along v of a function f on an open set of R^n, by the central difference
// (f(x + hv) - f(x - hv))/(2h). Its error is of order h^2 for a smooth f.
func Derivation(f func(x []float64) float64, x, v []float64, h float64) float64 {
    n := len(x)
    plus := make([]float64, n)
    minus := make([]float64, n)
    for i := 0; i < n; i++ {
        plus[i] = x[i] + h*v[i]
        minus[i] = x[i] - h*v[i]
    }
    return (f(plus) - f(minus)) / (2 * h)
}
```

The error is of order $h^2$ by Taylor's theorem: the terms of order $h^2$ in $f(\mathbf{x} \pm h\mathbf{v})$ cancel in the difference. The tests check this. At $\mathbf{x} = (0.3, 0.7)$ and $\mathbf{v} = (1, 2)$, for $f = e^x \cos y$, the errors for $h = 10^{-2}$ and $h = 5 \cdot 10^{-3}$ are $1.603 \cdot 10^{-4}$ and $4.007 \cdot 10^{-5}$, with the ratio $3.9999$. The tests also check the Leibniz rule @eq:tgt-leibniz for this derivation at $1000$ random points, with a largest defect of $2.24 \cdot 10^{-9}$, and the polar rule of @ex:tgt-polar at $200$ random points.

::: algorithm alg:tgt-pushforward (The differential in charts)
Input: a chart inverse $\varphi^{-1}$ of $M$, a map $F \colon M \to N$, a chart $\psi$ of $N$, a point $\mathbf{x} = \varphi(p)$, the components $\mathbf{v}$ of a tangent vector at $p$, and a step $h$.

1. Form the local representative $\hat{F} = \psi \circ F \circ \varphi^{-1}$.
2. For $j = 1, \dots, n$, compute the column $j$ of the Jacobian matrix $J$ of $\hat{F}$ at $\mathbf{x}$ by @alg:tgt-derivation along $\mathbf{e}_j$.
3. Return $J\mathbf{v}$.

Output: the components of $dF_p(v)$ in the chart $\psi$, by @eq:tgt-differential-coordinates.
:::

```go file=examples/G4/tangent/tangent.go region=pushforward
// Map is a map between open sets of R^n and R^m, such as the local representative psi o F o phi^{-1} of a smooth
// map F between manifolds in the charts phi and psi.
type Map func(x []float64) []float64

// Local returns the local representative psi o F o phi^{-1} of F, from the inverse of the chart phi of the source,
// the map F on the points of the source, and the chart psi of the target.
func Local[P, Q any](phiInv func(x []float64) P, f func(p P) Q, psi func(q Q) []float64) Map {
    return func(x []float64) []float64 { return psi(f(phiInv(x))) }
}

// Jacobian returns the m x n Jacobian matrix of f at x by central differences with the step h: its column j is the
// derivation of the m coordinates of f along the coordinate vector e_j.
func Jacobian(f Map, x []float64, h float64) [][]float64 {
    n := len(x)
    m := len(f(x))
    jac := make([][]float64, m)
    for i := range jac {
        jac[i] = make([]float64, n)
    }
    e := make([]float64, n)
    for j := 0; j < n; j++ {
        e[j] = 1
        for i := 0; i < m; i++ {
            fi := func(y []float64) float64 { return f(y)[i] }
            jac[i][j] = Derivation(fi, x, e, h)
        }
        e[j] = 0
    }
    return jac
}

// Pushforward returns the differential dF_p(v) in coordinates: the Jacobian matrix of the local representative at
// the point x = phi(p), times the coordinate vector v of a tangent vector at p.
func Pushforward(f Map, x, v []float64, h float64) []float64 {
    jac := Jacobian(f, x, h)
    out := make([]float64, len(jac))
    for i, row := range jac {
        for j, a := range row {
            out[i] += a * v[j]
        }
    }
    return out
}
```

The tests run the algorithm on the examples of this chapter. For the height function at $\mathbf{u} = (1, 0)$, the point $(1, 0, 0)$, the differential is $(1, 0)$, as $4\mathbf{u}/(s + 1)^2$ predicts. For the map $A \mapsto A\mathbf{e}_3$ at $I$, the Jacobian matrix is the one of @ex:tgt-column-differential, and the push of $\partial/\partial w^3$ is $\mathbf{0}$.

::: check chk:tgt-differential
1. Let $F \colon \mathbb{R}^2 \to \mathbb{R}^2$, $F(x, y) = (x^2 - y^2, 2xy)$. Write $dF_{(1, 1)}(\partial/\partial x)$ in the basis $\partial/\partial x, \partial/\partial y$.
2. In polar coordinates, express $\partial/\partial x$ in terms of $\partial/\partial r$ and $\partial/\partial \theta$.
3. What is the velocity of the curve $\gamma(t) = \varphi_N^{-1}(t, 0)$ at $t = 0$, as a vector of $\mathbb{R}^3$?
:::
