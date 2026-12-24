---
title: The degree modulo 2 and Brouwer's theorem
---

The map $z \mapsto z^3$ of the circle, in complex notation, covers the circle three times. Each point has three preimages, and each regular value of a nearby map has an odd number of preimages. This section shows that the parity of the number of preimages is an invariant of smooth homotopy. It uses this invariant to prove that the identity of a sphere is not homotopic to a constant map, and that each continuous map of a closed ball into itself has a fixed point.

## Compact manifolds of dimension one

The parity argument rests on one fact about curves: a compact curve has an even number of ends.

::: proposition prop:pou-one-manifolds (Compact 1-manifolds) {lean="none: the proof is long and is left to a later pass"}
Each compact connected smooth $1$-manifold with boundary is diffeomorphic to the circle $S^1$ or to the interval $[0, 1]$. So the boundary of each compact smooth $1$-manifold with boundary has an even number of points.
:::

::: proof
We give a sketch in three steps; [@milnor1965, Appendix] has the details.

1. Put an inner product on each tangent line, depending smoothly on the point, by a partition of unity as in @sec:pou-uses. Then each point has a parametrization by arc length, a map $\gamma$ from an interval with $\lVert \gamma' \rVert = 1$ that is a diffeomorphism onto an open set.
2. Two parametrizations by arc length whose images meet can be compared. In the parameters, the set where they agree is one or two intervals, and on each the parameters differ by a translation or a reflection. If it is one interval, the two parametrizations join into one on a longer interval. If it is two intervals, the union of the images is a circle.
3. Take a parametrization by arc length that cannot be extended. If no circle appears, its length is finite by compactness, and each of its two ends converges to a boundary point of the manifold. So the manifold is an arc, with two boundary points.

The second statement follows, since a compact manifold has finitely many components, and each has $0$ or $2$ boundary points.
:::

## Counting preimages

From now on $M$ and $N$ are smooth manifolds of the same dimension $n$, with $M$ compact and without boundary, and $F \colon M \to N$ is smooth.

::: lemma lem:pou-stack (Stack of records) {lean="none: the proof needs the inverse function theorem for manifolds, which Mathlib does not have"}
Let $y$ be a regular value of $F$. Then $F^{-1}(y)$ is finite, say $\{ p_1, \dots, p_k \}$, and $y$ has an open neighbourhood $V$ such that $F^{-1}(V)$ is a disjoint union of open sets $U_1, \dots, U_k$, each mapped by $F$ diffeomorphically onto $V$. In particular each point of $V$ is a regular value with exactly $k$ preimages.
:::

::: proof
At each $p \in F^{-1}(y)$ the differential $dF_p$ is onto, so it is an isomorphism between spaces of dimension $n$. By the inverse function theorem (@thm:tgt-inverse-function), $F$ maps an open neighbourhood of $p$ diffeomorphically onto an open neighbourhood of $y$. In particular $p$ is the only point of $F^{-1}(y)$ near $p$. So $F^{-1}(y)$ is a closed subset of the compact space $M$ whose points are isolated, and it is finite. Take such neighbourhoods $U'_i$ of the $p_i$, pairwise disjoint, mapped onto $V_i$. The set $F(M \setminus \bigcup_i U'_i)$ is compact and does not contain $y$. Let $V$ be the intersection of the $V_i$ with the complement of this compact set, and $U_i = U'_i \cap F^{-1}(V)$.
:::

So the number $\# F^{-1}(y)$ is locally constant on the regular values. It can change at a critical value. For the height $(x, y) \mapsto y$ of the circle $S^1$, the number of preimages is $2$ between the critical values $\pm 1$ and $0$ outside them. So it jumps by $2$ at each critical value. The parity does not change, and the next lemma shows why.

::: lemma lem:pou-homotopy-count (Homotopy invariance of the parity) {lean="none: the proof needs the classification of compact 1-manifolds, which this library has not stated yet"}
Let $F, G \colon M \to N$ be smoothly homotopic, and let $y$ be a regular value of both. Then $\# F^{-1}(y) \equiv \# G^{-1}(y) \pmod 2$.
:::

::: proof
Take a smooth homotopy $H \colon M \times \mathbb{R} \to N$ from $F$ to $G$ that equals $F$ for $t \le 1/3$ and $G$ for $t \ge 2/3$, as in @sec:pou-transversality. By @lem:pou-stack, $y$ has a neighbourhood $V$ of regular values of $F$ and $G$ on which both counts are constant. By @thm:pou-sard, $V$ contains a regular value $z$ of $H$. So we may replace $y$ by $z$, and assume that $y$ is a regular value of $H$ as well.

Then $H^{-1}(y)$ is an embedded submanifold of $M \times \mathbb{R}$ of dimension $1$ (@thm:sie-regular-level-set), and a closed subset. For $t < 1/3$ it is the set $F^{-1}(y) \times (-\infty, 1/3)$, a finite union of vertical lines, and for $t > 2/3$ it is $G^{-1}(y) \times (2/3, \infty)$. So the part $W = H^{-1}(y) \cap \big( M \times [0, 1] \big)$ is a compact $1$-manifold with boundary, and its boundary is
$$ \partial W = \big( F^{-1}(y) \times \{ 0 \} \big) \cup \big( G^{-1}(y) \times \{ 1 \} \big) . $$
By @prop:pou-one-manifolds this set has an even number of points.
:::

The proof pairs the preimages: each arc of $W$ joins two of them, two at the bottom, two at the top, or one at each end. The arcs that turn back are where the count changes by $2$.

To compare two regular values of one map we move one to the other by a diffeomorphism.

::: lemma lem:pou-homogeneity (Homogeneity) {lean="none: this library has not stated it yet"}
Let $N$ be a connected smooth manifold and $y, z \in N$. Then there is a diffeomorphism $\phi \colon N \to N$ that is smoothly homotopic to the identity, with $\phi(y) = z$.
:::

::: proof
Call $y$ and $z$ related when such a $\phi$ exists. This is an equivalence relation, by composition and inverses of the diffeomorphisms. We show that each class is open; then each class is also closed, as the complement of the other classes, and there is one class since $N$ is connected.

Let $y \in N$, and take a chart centred at $y$ whose image contains the ball $B_3$. Let $\beta = b_{1,2}$ be the bump of @eq:pou-bump-rn, and $L$ a bound for $\lVert \nabla \beta \rVert$. For $\lVert \mathbf{v} \rVert < \min(1, 1/L)$ and $s \in [0, 1]$, let $\phi_s(\mathbf{x}) = \mathbf{x} + s \beta(\mathbf{x}) \mathbf{v}$. Then $\phi_s$ is the identity outside $B_2$, and $\phi_1(\mathbf{0}) = \mathbf{v}$.

Each $\phi_s$ is injective: if $\phi_s(\mathbf{x}) = \phi_s(\mathbf{x}')$, then $\lVert \mathbf{x} - \mathbf{x}' \rVert = s \lvert \beta(\mathbf{x}) - \beta(\mathbf{x}') \rvert \lVert \mathbf{v} \rVert \le L \lVert \mathbf{v} \rVert \lVert \mathbf{x} - \mathbf{x}' \rVert$, which forces $\mathbf{x} = \mathbf{x}'$. Its Jacobian determinant is $1 + s \nabla\beta(\mathbf{x}) \cdot \mathbf{v} > 0$, so it is a local diffeomorphism. It maps $B_2$ into $B_2$, since $\beta(\mathbf{x}) \le L(2 - \lVert \mathbf{x} \rVert)$, and the image of $B_2$ is open and closed in the connected set $B_2$. So $\phi_s$ is a diffeomorphism of $\mathbb{R}^n$. Carried to $N$ by the chart and extended by the identity, $\phi_1$ is a diffeomorphism of $N$ that moves $y$ to the point with the coordinates $\mathbf{v}$. The map $(p, t) \mapsto \phi_{h(t)}(p)$, with the step $h$ of @eq:pou-step, is a smooth homotopy from the identity to $\phi_1$. So all points near $y$ are related to $y$.
:::

## The degree modulo 2

::: theorem thm:pou-mod2-degree (The degree modulo 2 is well defined) {lean="none: the proof needs Sard's theorem for manifolds, which Mathlib does not have"}
Let $M$ be a compact smooth $n$-manifold without boundary, $N$ a connected smooth $n$-manifold, and $F \colon M \to N$ smooth. Then the parity of $\# F^{-1}(y)$ is the same for all regular values $y$ of $F$. If $G$ is smoothly homotopic to $F$, then $G$ gives the same parity.
:::

::: proof
Let $y$ and $z$ be regular values of $F$. Take $\phi$ as in @lem:pou-homogeneity with $\phi(y) = z$. If $K$ is a smooth homotopy from the identity of $N$ to $\phi$, then $(p, t) \mapsto K\big( F(p), t \big)$ is a smooth homotopy from $F$ to $\phi \circ F$. The preimage of $z$ under $\phi \circ F$ is $F^{-1}(y)$, and $z$ is a regular value of $\phi \circ F$, since $\phi$ is a diffeomorphism. By @lem:pou-homotopy-count applied to $F$ and $\phi \circ F$ at the value $z$,
$$ \# F^{-1}(z) \equiv \# (\phi \circ F)^{-1}(z) = \# F^{-1}(y) \pmod 2 . $$
For the second statement, take a value $y$ that is regular for both $F$ and $G$; it exists by @thm:pou-sard, since the union of two sets of measure zero has measure zero. Then @lem:pou-homotopy-count applies.
:::

::: definition def:pou-mod2-degree (Degree modulo 2) {lean="none: this library has no degree modulo 2 yet"}
In the situation of @thm:pou-mod2-degree, the **degree modulo 2** of $F$ is the number $\deg_2 F \in \{ 0, 1 \}$ with $\deg_2 F \equiv \# F^{-1}(y) \pmod 2$ for every regular value $y$ of $F$.
:::

Some examples, with $n \ge 1$:

1. The identity of $M$, for $M$ compact and connected, has $\deg_2 = 1$: each point is a regular value with one preimage.
2. A constant map $F = c$ has $\deg_2 F = 0$: each point $y \ne c$ is a regular value with no preimage.
3. The map $z \mapsto z^k$ of $S^1$ has $\deg_2 = k \bmod 2$: each point has $\lvert k \rvert$ preimages, all regular for $k \ne 0$.
4. The quotient map $S^2 \to \mathbb{R}P^2$ has $\deg_2 = 0$: each point has two preimages.

By examples 1 and 2, the identity of a compact connected manifold of positive dimension is not smoothly homotopic to a constant map.

For a map $F \colon S^1 \to S^1$ the count can be refined. At a regular point $p$, the differential $dF_p$ either keeps or reverses the direction of the circle; count $+1$ or $-1$ accordingly. The signed count of $F^{-1}(y)$ does not depend on the regular value $y$, and it is the integer degree, the number of times that $F$ winds the circle around itself. Chapter 10 defines it for maps of oriented manifolds of any dimension. @fig:pou-degree shows a map of degree $1$ with folds.

::: figure fig:pou-degree {fig=g4-pou-degree width=1.0}
A map $F \colon S^1 \to S^1$ of degree $1$ that folds back twice, drawn as the angle $F(\theta) = \theta + 1.6 \sin 2\theta$ over $\theta \in [0, 2\pi]$. The values of $F$ stay in $[0, 2\pi]$. (a) The graph with the horizontal lines of two regular values $y_1 = 3$ and $y_2 = 1.5$. The preimages are marked, filled where $F$ increases and hollow where it decreases. (b) The same preimages on the domain circle, with the signs of $F'$: $y_1$ has $1$ preimage and $y_2$ has $3$, both odd, and both signed counts are $1$.
:::

::: algorithm alg:pou-degree (The degree of a map of the circle)
Input: a smooth map $F$ of $S^1$ given on angles, a value $y$, and a number $m$ of sample points.

1. For $i = 0, \dots, m$ let $\theta_i = 2\pi i/m$ and $d_i = F(\theta_i) - y$, reduced to the interval $(-\pi, \pi]$.
2. For each $i < m$ with $d_i$ and $d_{i+1}$ of opposite signs and $\lvert d_{i+1} - d_i \rvert < \pi$, count a preimage in $[\theta_i, \theta_{i+1}]$, with the sign $+1$ if $d_{i+1} > d_i$ and $-1$ otherwise.
3. Report the number of preimages and the sum of the signs.

Output: the number $\# F^{-1}(y)$, its parity $\deg_2 F$, and the integer degree.
:::

The condition $\lvert d_{i+1} - d_i \rvert < \pi$ skips the jump of the reduced difference from $\pi$ to $-\pi$, which is not a preimage. For $m$ large enough, each preimage of a regular value is counted once. The package `examples/G4/whitney` runs the algorithm on the map of @fig:pou-degree, at many values $y$, and its test checks that the counts are odd and the signed counts are all $1$.

```go file=examples/G4/whitney/degree.go region=degree
// Reduce returns the angle x reduced to the interval (-pi, pi].
func Reduce(x float64) float64 {
    x = math.Mod(x+math.Pi, 2*math.Pi)
    if x <= 0 {
        x += 2 * math.Pi
    }
    return x - math.Pi
}

// Count counts the preimages of the value y under a map f of the circle, given on angles, from m samples. A
// preimage is a sign change of d(t) = f(t) - y reduced to (-pi, pi], with no jump across pi. It returns the number
// of preimages and the sum of their signs, +1 where f increases and -1 where it decreases.
func Count(f func(float64) float64, y float64, m int) (count, signed int) {
    prev := Reduce(f(0) - y)
    for i := 1; i <= m; i++ {
        t := 2 * math.Pi * float64(i) / float64(m)
        d := Reduce(f(t) - y)
        if math.Abs(d-prev) < math.Pi && ((prev < 0 && d >= 0) || (prev >= 0 && d < 0)) {
            count++
            if d > prev {
                signed++
            } else {
                signed--
            }
        }
        prev = d
    }
    return count, signed
}

// Folded is the map of the circle with the lift F(t) = t + 1.6 sin 2t, of degree 1 with two folds.
func Folded(t float64) float64 { return t + 1.6*math.Sin(2*t) }

// Power returns the map z -> z^k of the circle, on angles t -> kt.
func Power(k int) func(float64) float64 {
    return func(t float64) float64 { return float64(k) * t }
}
```

## Retractions and Brouwer's theorem

Let $\bar{B}^n$ be the closed unit ball of $\mathbb{R}^n$, a smooth manifold with boundary $S^{n-1}$ (@ex:smf-closed-ball). A map on $\bar{B}^n$ is smooth when it extends to a smooth map near each point, as in Chapter 1.

::: proposition prop:pou-no-retraction (No retraction of the ball) {lean="none: the proof needs the theorem that the degree modulo 2 is well defined, which this library has not stated yet"}
There is no smooth map $r \colon \bar{B}^n \to S^{n-1}$ with $r(\mathbf{x}) = \mathbf{x}$ for all $\mathbf{x} \in S^{n-1}$.
:::

A map of a space onto a subset that fixes each point of the subset is a **retraction**. The proposition says that the sphere is not a smooth retract of the ball.

::: proof
For $n = 1$ the ball $[-1, 1]$ is connected and $S^0 = \{ \pm 1 \}$ is not, so there is not even a continuous map of the ball onto $S^0$. Let $n \ge 2$, and suppose that $r$ exists. Let
$$ H(\mathbf{x}, t) = r\big( h(t) \mathbf{x} \big) , \qquad \mathbf{x} \in S^{n-1}, \ t \in \mathbb{R} , $$
with the step $h$ of @eq:pou-step. It is smooth, since $h(t)\mathbf{x}$ lies in the ball and $r$ is smooth there. $H(\mathbf{x}, 0) = r(\mathbf{0})$ is constant, and $H(\mathbf{x}, 1) = r(\mathbf{x}) = \mathbf{x}$. So the identity of $S^{n-1}$ is smoothly homotopic to a constant map. But $\deg_2$ of the identity is $1$ and $\deg_2$ of a constant map is $0$, by @thm:pou-mod2-degree, since $S^{n-1}$ is compact, connected and of dimension $n - 1 \ge 1$.
:::

::: theorem thm:pou-brouwer (Brouwer's fixed point theorem) {lean="none: Mathlib has no Brouwer fixed point theorem"}
Each continuous map $f \colon \bar{B}^n \to \bar{B}^n$ has a fixed point.
:::

This is **Brouwer's fixed point theorem** [@brouwer1911]. The proof turns a map without fixed points into a retraction, as in @fig:pou-retraction.

::: figure fig:pou-retraction {fig=g4-pou-retraction width=0.6}
The retraction of the proof of @thm:pou-brouwer. If $g(\mathbf{x}) \ne \mathbf{x}$ for each $\mathbf{x}$, the ray from $g(\mathbf{x})$ through $\mathbf{x}$ meets the circle at a point $r(\mathbf{x})$. Three points $\mathbf{x}$ are drawn with their rays; a point $\mathbf{x}$ on the circle is its own image $r(\mathbf{x})$.
:::

::: proof
First let $g \colon \bar{B}^n \to \bar{B}^n$ be smooth, and suppose that $g(\mathbf{x}) \ne \mathbf{x}$ for all $\mathbf{x}$. Let $\mathbf{u} = \mathbf{x} - g(\mathbf{x})$, and let $r(\mathbf{x}) = \mathbf{x} + t \mathbf{u}$, where $t \ge 0$ solves $\lVert \mathbf{x} + t\mathbf{u} \rVert^2 = 1$:
$$ t(\mathbf{x}) = \frac{-\mathbf{x} \cdot \mathbf{u} + \sqrt{(\mathbf{x} \cdot \mathbf{u})^2 + \lVert \mathbf{u} \rVert^2 \big( 1 - \lVert \mathbf{x} \rVert^2 \big)}}{\lVert \mathbf{u} \rVert^2} . $$
The term under the root is positive on $\bar{B}^n$. It could vanish only where $\lVert \mathbf{x} \rVert = 1$ and $\mathbf{x} \cdot \mathbf{u} = 0$, that is, $\mathbf{x} \cdot g(\mathbf{x}) = 1$; with $\lVert g(\mathbf{x}) \rVert \le 1$ this forces $g(\mathbf{x}) = \mathbf{x}$. So $r$ is smooth, by the formula, on a neighbourhood of $\bar{B}^n$. For $\lVert \mathbf{x} \rVert = 1$ we have $\mathbf{x} \cdot \mathbf{u} = 1 - \mathbf{x} \cdot g(\mathbf{x}) \ge 0$, so $t(\mathbf{x}) = 0$ and $r(\mathbf{x}) = \mathbf{x}$. This contradicts @prop:pou-no-retraction. So each smooth $g$ has a fixed point.

Now let $f$ be continuous with no fixed point. The function $\lVert f(\mathbf{x}) - \mathbf{x} \rVert$ is continuous and positive on the compact set $\bar{B}^n$, so it is at least some $\varepsilon \in (0, 1)$. By the Stone-Weierstrass theorem (@thm:sw-stone-weierstrass) there is a map $P$ with polynomial components and $\lVert P - f \rVert < \varepsilon/3$ on $\bar{B}^n$. Then $g = P/(1 + \varepsilon/3)$ is smooth, maps $\bar{B}^n$ into $\bar{B}^n$, and satisfies $\lVert g - f \rVert < 2\varepsilon/3$. Hence $\lVert g(\mathbf{x}) - \mathbf{x} \rVert > \varepsilon/3$ for all $\mathbf{x}$, against the first part.
:::

The same argument with the Whitney approximation theorem (@prop:pou-approximation) gives the continuous form of @prop:pou-no-retraction, and the continuous form of examples 1 and 2.

::: corollary cor:pou-sphere-identity (The identity of a sphere) {lean="none: the proof needs the theorem that the degree modulo 2 is well defined, which this library has not stated yet"}
For $n \ge 1$, the identity map of $S^n$ is not homotopic to a constant map.
:::

::: proof
By @prop:pou-approximation, part 2, a homotopy between the two smooth maps would give a smooth homotopy. Then they would have the same degree modulo $2$, but the identity has $\deg_2 = 1$ and a constant map has $\deg_2 = 0$.
:::

::: check chk:pou-degree-mod-2
1. Compute $\deg_2$ of the antipodal map $\mathbf{x} \mapsto -\mathbf{x}$ of $S^n$.
2. Find all preimages of the value $\pi$ for the map $\theta \mapsto 2\theta$ of $S^1$, and check that their number is even.
3. Does the map $f(\mathbf{x}) = -\mathbf{x}$ of $\bar{B}^2$ have a fixed point? Does the rotation of $\bar{B}^2$ by an angle $\alpha$?
:::
