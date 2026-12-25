---
title: Vector bundles
---

The definition asks for the two features of @sec:vbd-pictures: a vector space over each point, and a product structure over small open sets that respects the operations.

::: definition def:vbd-vector-bundle (Vector bundle)
Let $M$ be a smooth manifold and $k \ge 0$ an integer. A smooth **vector bundle** of rank $k$ over $M$ is a smooth manifold $E$ with a smooth surjective map $\pi \colon E \to M$ such that:

1. each fibre $E_p = \pi^{-1}(p)$ is a real vector space of dimension $k$;
2. each point of $M$ has an open neighbourhood $U$ with a diffeomorphism $\Phi \colon \pi^{-1}(U) \to U \times \mathbb{R}^k$ that maps each fibre $E_p$, $p \in U$, onto $\{ p \} \times \mathbb{R}^k$ by a linear isomorphism.

The manifold $E$ is the total space, $M$ is the base and $\pi$ is the projection. A bundle of rank $1$ is a line bundle.
:::

::: lean def:vbd-vector-bundle
:::

::: definition def:vbd-trivialization (Local trivialization)
A map $\Phi$ as in condition 2 of @def:vbd-vector-bundle is a **local trivialization** of $E$ over $U$. We write $\Phi(\xi) = (\pi(\xi), \Phi_p(\xi))$ for $\xi \in E_p$, so that $\Phi_p \colon E_p \to \mathbb{R}^k$ is a linear isomorphism. A local trivialization over all of $M$ is a global trivialization.
:::

::: lean def:vbd-trivialization
:::

@fig:vbd-trivialization draws two local trivializations of one line bundle over overlapping intervals.

::: figure fig:vbd-trivialization {fig=g4-vbd-trivialization width=1.0}
A line bundle over an interval $U_\alpha \cup U_\beta$, drawn as a band of lines. (a) The trivialization $\Phi_\alpha$ over $U_\alpha$ makes the lines over $U_\alpha$ vertical and marks the heights $\pm 1$. (b) The trivialization $\Phi_\beta$ over $U_\beta$ does the same with other marks. (c) On the overlap, the height in $\Phi_\alpha$ is $g_{\alpha\beta}(p)$ times the height in $\Phi_\beta$, and the factor $g_{\alpha\beta}(p)$ changes with $p$.
:::

## First examples

::: example ex:vbd-product (Product bundles)
$M \times \mathbb{R}^k$ with $\pi(p, v) = p$ is a bundle of rank $k$, with the identity as a global trivialization. The cylinder $E_0$ of @ex:vbd-cylinder is the case $M = S^1$, $k = 1$.
:::

::: example ex:vbd-tangent (The tangent and cotangent bundles)
Let $M$ be a smooth $n$-manifold and $(U, \varphi) = (x^i)$ a smooth chart. The map
$$ \Phi \Big( p, \sum_{i=1}^n v^i \frac{\partial}{\partial x^i}\Big|_p \Big) = \big( p, \, (v^1, \dots, v^n) \big) $$ {#eq:vbd-tangent-trivialization}
sends $\pi^{-1}(U) \subseteq TM$ onto $U \times \mathbb{R}^n$, and it is linear on each tangent space. Followed by $\varphi \times \mathrm{id}$, it is the natural chart @eq:tgt-natural-chart of $TM$, so it is a diffeomorphism. Thus $TM$ is a vector bundle of rank $n$ by @thm:tgt-tangent-bundle, and each chart gives a local trivialization. In the same way, the components $(\xi_1, \dots, \xi_n)$ of $\sum_i \xi_i \, dx^i|_p$ give local trivializations of $T^*M$ (@def:tgt-cotangent-bundle).
:::

The Möbius band $E_1$ has the local trivializations @eq:vbd-mobius-chart, but it is not yet a smooth manifold. @prop:vbd-mobius below makes it one with a general construction.

## Transition functions

Two local trivializations over overlapping sets compare the same fibre with $\mathbb{R}^k$ in two ways. We write $\mathrm{GL}(k, \mathbb{R})$ for the group of the invertible real $k \times k$ matrices, an open set of $\mathbb{R}^{k^2}$.

::: definition def:vbd-transition (Transition function)
Let $\Phi_\alpha$ and $\Phi_\beta$ be local trivializations of $E$ over $U_\alpha$ and $U_\beta$. For $p \in U_\alpha \cap U_\beta$ the map $\Phi_{\alpha, p} \circ \Phi_{\beta, p}^{-1}$ is a linear isomorphism of $\mathbb{R}^k$. Its matrix $g_{\alpha\beta}(p)$ is defined by
$$ \Phi_\alpha \circ \Phi_\beta^{-1}(p, v) = \big( p, \, g_{\alpha\beta}(p) \, v \big) , \qquad p \in U_\alpha \cap U_\beta , \ v \in \mathbb{R}^k . $$ {#eq:vbd-transition}
The map $g_{\alpha\beta} \colon U_\alpha \cap U_\beta \to \mathrm{GL}(k, \mathbb{R})$ is the **transition function** from $\Phi_\beta$ to $\Phi_\alpha$.
:::

::: lean def:vbd-transition
:::

The transition function is smooth. Its column $j$ at $p$ is the second component of $\Phi_\alpha \circ \Phi_\beta^{-1}(p, \mathbf{e}_j)$, a smooth function of $p$.

::: example ex:vbd-tangent-transition (The transition functions of TM)
Let $(U_\alpha, (x^i))$ and $(U_\beta, (\tilde{x}^j))$ be charts, with the trivializations @eq:vbd-tangent-trivialization. By @eq:tgt-change-components the components $v^i$ in the chart $\tilde{x}$ become $\sum_i (\partial x^j/\partial \tilde{x}^i) \, v^i$ in the chart $x$. So the transition function $g_{\alpha\beta}(p)$ of $TM$ is the Jacobian matrix of $\varphi_\alpha \circ \varphi_\beta^{-1}$ at $\varphi_\beta(p)$. For $T^*M$ it is the inverse of the transpose of this matrix, by @eq:tgt-covector-change.
:::

For $TS^2$ with the stereographic charts $\varphi_N$ and $\varphi_S$, the transition from $\varphi_N$ to $\varphi_S$ is the Jacobian of the inversion @eq:smf-inversion. With $\mathbf{u} = \varphi_N(p)$, it is
$$ g_{SN}(p) = D\Big( \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} \Big) = \frac{1}{\lVert \mathbf{u} \rVert^4} \big( \lVert \mathbf{u} \rVert^2 I - 2 \mathbf{u}\mathbf{u}^{\mathsf T} \big) . $$ {#eq:vbd-ts2-transition}
On the equator $\lVert \mathbf{u} \rVert = 1$ this is $I - 2\mathbf{u}\mathbf{u}^{\mathsf T}$, the reflection in the line orthogonal to $\mathbf{u}$. @sec:vbd-clutching reads a winding number from it.

## The cocycle condition

::: theorem thm:vbd-cocycle (Transition functions and the cocycle condition)
1. Let $(\Phi_\alpha)$ be local trivializations of a vector bundle of rank $k$ over the sets $U_\alpha$, with the transition functions $g_{\alpha\beta}$. Then $g_{\alpha\alpha}(p) = I$ for $p \in U_\alpha$, and
$$ g_{\alpha\beta}(p) \, g_{\beta\gamma}(p) = g_{\alpha\gamma}(p) , \qquad p \in U_\alpha \cap U_\beta \cap U_\gamma . $$ {#eq:vbd-cocycle}
2. Conversely, let $(U_\alpha)$ be an open cover of a smooth $n$-manifold $M$, and let $g_{\alpha\beta} \colon U_\alpha \cap U_\beta \to \mathrm{GL}(k, \mathbb{R})$ be smooth maps with $g_{\alpha\alpha} = I$ and @eq:vbd-cocycle. Then there is a vector bundle $\pi \colon E \to M$ of rank $k$ with local trivializations $\Phi_\alpha$ over $U_\alpha$ whose transition functions are the maps $g_{\alpha\beta}$.
:::

::: lean thm:vbd-cocycle
:::

The rule @eq:vbd-cocycle is the **cocycle condition**, and a family $(g_{\alpha\beta})$ that obeys it is a cocycle. With $\gamma = \alpha$ it gives $g_{\alpha\beta} \, g_{\beta\alpha} = I$, so $g_{\beta\alpha}(p) = g_{\alpha\beta}(p)^{-1}$.

::: proof
1. $\Phi_\alpha \circ \Phi_\alpha^{-1}$ is the identity, and $(\Phi_\alpha \circ \Phi_\beta^{-1}) \circ (\Phi_\beta \circ \Phi_\gamma^{-1}) = \Phi_\alpha \circ \Phi_\gamma^{-1}$ over $U_\alpha \cap U_\beta \cap U_\gamma$. Compare the matrices on the two sides.

2. On the triples $(\alpha, p, v)$ with $p \in U_\alpha$ and $v \in \mathbb{R}^k$, let $(\beta, p, w) \sim (\alpha, p, g_{\alpha\beta}(p) w)$. This relation is reflexive since $g_{\alpha\alpha} = I$, symmetric since $g_{\beta\alpha} = g_{\alpha\beta}^{-1}$, and transitive by @eq:vbd-cocycle. Let $E$ be the set of the classes $[\alpha, p, v]$, and $\pi[\alpha, p, v] = p$. The fibre $E_p$ is a vector space through any $\alpha$ with $p \in U_\alpha$, by $[\alpha, p, v] + [\alpha, p, w] = [\alpha, p, v + w]$. This does not depend on $\alpha$, since $g_{\alpha\beta}(p)$ is linear.

For each $\alpha$ and each chart $(V, \varphi)$ of $M$ with $V \subseteq U_\alpha$, let $\psi[\alpha, p, v] = (\varphi(p), v)$ on $\pi^{-1}(V)$. We check the conditions of @thm:smf-chart-lemma for these maps into $\mathbb{R}^{n + k}$. Each $\psi$ is one to one onto the open set $\varphi(V) \times \mathbb{R}^k$. The image of an overlap is $\varphi(V \cap V') \times \mathbb{R}^k$, which is open. For a second such map $\psi'$ with $V' \subseteq U_\beta$, the transition is
$$ \psi' \circ \psi^{-1}(\mathbf{x}, v) = \big( \varphi' \circ \varphi^{-1}(\mathbf{x}), \ g_{\beta\alpha}(\varphi^{-1}(\mathbf{x})) \, v \big) , $$
which is smooth. Countably many such $V$ cover $M$, since $M$ is second countable. Two points of $E$ in one fibre lie in one domain, and two points in different fibres lie in the preimages of disjoint sets $V$, since $M$ is Hausdorff. So $E$ is a smooth manifold of dimension $n + k$.

In these charts, $\pi$ is $(\mathbf{x}, v) \mapsto \mathbf{x}$ followed by $\varphi^{-1}$, so it is smooth. The map $\Phi_\alpha[\alpha, p, v] = (p, v)$ is a bijection of $\pi^{-1}(U_\alpha)$ onto $U_\alpha \times \mathbb{R}^k$, linear on the fibres. In the charts it is the identity, so it is a diffeomorphism. Finally $\Phi_\alpha \circ \Phi_\beta^{-1}(p, w) = \Phi_\alpha[\beta, p, w] = \Phi_\alpha[\alpha, p, g_{\alpha\beta}(p) w] = (p, g_{\alpha\beta}(p) w)$.
:::

For $TM$ the cocycle condition is the chain rule: the Jacobian of $\varphi_\alpha \circ \varphi_\gamma^{-1}$ is the product of the Jacobians of $\varphi_\alpha \circ \varphi_\beta^{-1}$ and $\varphi_\beta \circ \varphi_\gamma^{-1}$. We can test it numerically on $TS^2$. Besides $\varphi_N$ and $\varphi_S$, the sphere has the six graph charts: on the hemisphere where the coordinate $x^i$ has a fixed sign, drop that coordinate.

::: algorithm alg:vbd-cocycle (The cocycle condition for TS^2)
Input: three charts $a$, $b$, $c$ of $S^2$, each given by a formula $\varphi$ that is smooth on an open set of $\mathbb{R}^3$, with its inverse $\psi$; a point $p$ of their common domain.

1. For two of the charts, compute $g_{ba}(p) = D\varphi_b(p) \, D\psi_a(\varphi_a(p))$, a $2 \times 3$ matrix times a $3 \times 2$ matrix. By the chain rule this is the Jacobian of $\varphi_b \circ \psi_a$ at $\varphi_a(p)$.
2. Compute $g_{ca}(p)$, $g_{cb}(p)$ and $g_{ba}(p)$ in this way.

Output: the largest entry of $\lvert g_{ca}(p) - g_{cb}(p) \, g_{ba}(p) \rvert$, which @thm:vbd-cocycle says is $0$.
:::

```go file=examples/G4/bundle/bundle.go region=cocycle
// Chart is a chart of S^2 with the derivatives that the transition functions of TS^2 need. Phi is the chart, given
// by a formula that is smooth on an open set of R^3, and DPhi is the 2 by 3 matrix of its derivative there. Psi is
// the inverse of the chart, and DPsi the 3 by 2 matrix of its derivative, whose columns span the tangent plane.
type Chart struct {
    Name string
    In   func(p Vec3) bool
    Phi  func(p Vec3) Vec2
    Psi  func(u Vec2) Vec3
    DPhi func(p Vec3) [2][3]float64
    DPsi func(u Vec2) [3][2]float64
}

// North is the stereographic chart (x, y)/(1 - z) from the north pole, defined off the north pole.
var North = Chart{
    Name: "N",
    In:   func(p Vec3) bool { return p[2] < 1-1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 - p[2]), p[1] / (1 - p[2])} },
    Psi: func(u Vec2) Vec3 {
        s := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (s + 1), 2 * u[1] / (s + 1), (s - 1) / (s + 1)}
    },
    DPhi: func(p Vec3) [2][3]float64 {
        d := 1 - p[2]
        return [2][3]float64{{1 / d, 0, p[0] / (d * d)}, {0, 1 / d, p[1] / (d * d)}}
    },
    DPsi: func(u Vec2) [3][2]float64 { return stereoInvD(u, 1) },
}

// South is the stereographic chart (x, y)/(1 + z) from the south pole, defined off the south pole.
var South = Chart{
    Name: "S",
    In:   func(p Vec3) bool { return p[2] > -1+1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 + p[2]), p[1] / (1 + p[2])} },
    Psi: func(u Vec2) Vec3 {
        s := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (s + 1), 2 * u[1] / (s + 1), (1 - s) / (s + 1)}
    },
    DPhi: func(p Vec3) [2][3]float64 {
        d := 1 + p[2]
        return [2][3]float64{{1 / d, 0, -p[0] / (d * d)}, {0, 1 / d, -p[1] / (d * d)}}
    },
    DPsi: func(u Vec2) [3][2]float64 { return stereoInvD(u, -1) },
}

// stereoInvD is the derivative of u -> (2u, e(|u|^2 - 1))/(|u|^2 + 1), the inverse of North for e = 1 and of
// South for e = -1.
func stereoInvD(u Vec2, e float64) [3][2]float64 {
    s := u[0]*u[0] + u[1]*u[1]
    q := (s + 1) * (s + 1)
    var d [3][2]float64
    for j := 0; j < 2; j++ {
        for i := 0; i < 2; i++ {
            d[i][j] = -4 * u[i] * u[j] / q
        }
        d[j][j] += 2 / (s + 1)
        d[2][j] = e * 4 * u[j] / q
    }
    return d
}

// Graph returns the graph chart of the hemisphere where the coordinate i has the sign s (1 or -1): it drops the
// coordinate i, and its inverse puts back s*sqrt(1 - |u|^2) in that place.
func Graph(i int, s float64) Chart {
    keep := [2]int{(i + 1) % 3, (i + 2) % 3}
    if keep[0] > keep[1] {
        keep[0], keep[1] = keep[1], keep[0]
    }
    var dphi [2][3]float64
    dphi[0][keep[0]], dphi[1][keep[1]] = 1, 1
    name := []string{"x", "y", "z"}[i] + map[bool]string{true: "+", false: "-"}[s > 0]
    return Chart{
        Name: name,
        In:   func(p Vec3) bool { return s*p[i] > 1e-9 },
        Phi:  func(p Vec3) Vec2 { return Vec2{p[keep[0]], p[keep[1]]} },
        Psi: func(u Vec2) Vec3 {
            var p Vec3
            p[keep[0]], p[keep[1]] = u[0], u[1]
            p[i] = s * math.Sqrt(1-u[0]*u[0]-u[1]*u[1])
            return p
        },
        DPhi: func(Vec3) [2][3]float64 { return dphi },
        DPsi: func(u Vec2) [3][2]float64 {
            var d [3][2]float64
            d[keep[0]][0], d[keep[1]][1] = 1, 1
            r := math.Sqrt(1 - u[0]*u[0] - u[1]*u[1])
            d[i][0], d[i][1] = -s*u[0]/r, -s*u[1]/r
            return d
        },
    }
}

// Transition returns the transition function g_ba(p) of TS^2 at a point p of the overlap of the charts a and b:
// the Jacobian matrix of Phi_b o Psi_a at Phi_a(p), as the product DPhi_b(p) DPsi_a(Phi_a(p)) by the chain rule.
// It sends the components of a tangent vector in the chart a to its components in the chart b.
func Transition(a, b Chart, p Vec3) Mat2 {
    db, da := b.DPhi(p), a.DPsi(a.Phi(p))
    var g Mat2
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            for k := 0; k < 3; k++ {
                g[i][j] += db[i][k] * da[k][j]
            }
        }
    }
    return g
}

// Mul returns the product AB.
func Mul(A, B Mat2) Mat2 {
    var C Mat2
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            C[i][j] = A[i][0]*B[0][j] + A[i][1]*B[1][j]
        }
    }
    return C
}

// CocycleDefect returns the largest entry of |g_ca(p) - g_cb(p) g_ba(p)| at a point p of the three charts, which
// the cocycle condition says is 0.
func CocycleDefect(a, b, c Chart, p Vec3) float64 {
    lhs, rhs := Transition(a, c, p), Mul(Transition(b, c, p), Transition(a, b, p))
    d := 0.0
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            d = math.Max(d, math.Abs(lhs[i][j]-rhs[i][j]))
        }
    }
    return d
}

// InversionJacobian is the closed form of the transition from North to South, the Jacobian of u -> u/|u|^2:
// (|u|^2 I - 2 u u^T)/|u|^4.
func InversionJacobian(u Vec2) Mat2 {
    s := u[0]*u[0] + u[1]*u[1]
    var g Mat2
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            g[i][j] = -2 * u[i] * u[j] / (s * s)
        }
        g[i][i] += 1 / s
    }
    return g
}
```

The test `TestCocycle` samples $1000$ random points on each of the triple overlaps of the graph charts $x^+, y^+, z^+$, of $x^-, y^+, z^-$ and of $z^-, x^+, y^-$, and of $\varphi_N, \varphi_S$ and $x^+$. The largest defects are about $4 \times 10^{-14}$, $6 \times 10^{-14}$, $5 \times 10^{-14}$ and $5 \times 10^{-15}$, rounding errors. The product in the wrong order, $g_{ba} \, g_{cb}$, misses $g_{ca}$ by more than $10^{-3}$ at a test point. The test `TestStereographicTransition` checks $g_{SN}$ against the closed form @eq:vbd-ts2-transition.

## Bundle maps

::: definition def:vbd-bundle-map (Bundle homomorphism)
Let $\pi \colon E \to M$ and $\pi' \colon E' \to M'$ be vector bundles. A **bundle homomorphism** over a smooth map $f \colon M \to M'$ is a smooth map $F \colon E \to E'$ with $\pi' \circ F = f \circ \pi$ that is linear on each fibre, as a map $E_p \to E'_{f(p)}$. When $M' = M$ and $f = \mathrm{id}$, it is a bundle homomorphism over $M$. A bundle isomorphism is a bundle homomorphism over $M$ with an inverse that is also a bundle homomorphism. Isomorphic bundles are written $E \cong E'$.
:::

::: lean def:vbd-bundle-map
:::

In local trivializations over $U$, a bundle homomorphism over $M$ has the form $(p, v) \mapsto (p, A(p) v)$ for a smooth map $A$ from $U$ to the $k' \times k$ matrices.

::: lemma lem:vbd-fibrewise-iso (Isomorphisms on the fibres) {lean="none: this library has not stated it yet"}
A bundle homomorphism $F \colon E \to E'$ over $M$ that is a linear isomorphism on each fibre is a bundle isomorphism.
:::

::: proof
$F$ is a bijection, and its inverse is linear on each fibre. Near each point choose local trivializations $\Phi$ of $E$ and $\Phi'$ of $E'$ over one set $U$. Then $\Phi' \circ F \circ \Phi^{-1}(p, v) = (p, A(p) v)$ with $A(p)$ invertible, and $\Phi \circ F^{-1} \circ \Phi'^{-1}(p, w) = (p, A(p)^{-1} w)$. The entries of $A(p)^{-1}$ are smooth by Cramer's rule, so $F^{-1}$ is smooth.
:::

Two cocycles on one cover give isomorphic bundles when $g'_{\alpha\beta} = \lambda_\alpha \, g_{\alpha\beta} \, \lambda_\beta^{-1}$ for smooth maps $\lambda_\alpha \colon U_\alpha \to \mathrm{GL}(k, \mathbb{R})$: the maps $[\alpha, p, v] \mapsto [\alpha, p, \lambda_\alpha(p) v]$ fit together into an isomorphism. A bundle $E$ with trivializations $\Phi_\alpha$ is isomorphic to the bundle that @thm:vbd-cocycle builds from its transition functions, by $\xi \mapsto [\alpha, \pi(\xi), \Phi_{\alpha, \pi(\xi)}(\xi)]$. So that bundle is unique up to isomorphism.

::: proposition prop:vbd-mobius (The Möbius bundle) {lean="none: this library has not stated it yet"}
Cover $S^1$ by $U_1 = S^1 \setminus \{ (1, 0) \}$ and $U_2 = S^1 \setminus \{ (-1, 0) \}$. Their overlap is the union of the open upper half $A$ and the open lower half $B$ of the circle. Let
$$ g_{12} = 1 \ \text{on } A , \qquad g_{12} = -1 \ \text{on } B , $$ {#eq:vbd-mobius-cocycle}
with $g_{21} = g_{12}^{-1} = g_{12}$ and $g_{11} = g_{22} = 1$. This is a cocycle, and its bundle is the Möbius band $E_1$: the maps @eq:vbd-mobius-chart for $t_0 = 0$ and $t_0 = -\pi$ are local trivializations with this transition function. The constant cocycle $1$ gives the cylinder $E_0$. The two bundles are not isomorphic.
:::

::: proof
With two sets, each triple of subscripts has a repeated entry, and @eq:vbd-cocycle reduces to $g_{12} g_{21} = 1$, which holds. Let $\Phi_1$ and $\Phi_2$ be the maps @eq:vbd-mobius-chart for $t_0 = 0$ and $t_0 = -\pi$, over $U_1$ and $U_2$. A point $[t, v]$ over $A$ has an angle $t \in (0, \pi)$, which lies in both intervals $(0, 2\pi)$ and $(-\pi, \pi)$, so $\Phi_1$ and $\Phi_2$ both give the height $v$, and $g_{12} = 1$. A point over $B$ has the angle $t \in (\pi, 2\pi)$ for $\Phi_1$. For $\Phi_2$ we must write it as $[t - 2\pi, -v]$, with $t - 2\pi \in (-\pi, 0)$. So $\Phi_1 \circ \Phi_2^{-1}(p, w) = (p, -w)$, and $g_{12} = -1$. We give $E_1$ the smooth structure of the bundle of @thm:vbd-cocycle, through the bijection that sends $[t, v]$ to $[i, p, \Phi_{i, p}[t, v]]$ for $p \in U_i$. The trivializations $(p, v) \mapsto (p, v)$ over $U_1$ and $U_2$ have the transition function $1$, so the constant cocycle gives $E_0$. An isomorphism $E_0 \to E_1$ would carry the section $(p, 1)$ to a section of $E_1$ with no zero, which @ex:vbd-mobius-section rules out.
:::

@fig:vbd-mobius-cocycle shows the gluing: two strips, one over each arc, glued straight over $A$ and with a flip over $B$.

::: figure fig:vbd-mobius-cocycle {fig=g4-vbd-mobius-cocycle width=1.0}
The Möbius band from the cocycle @eq:vbd-mobius-cocycle. (a) The strips $U_1 \times \mathbb{R}$ and $U_2 \times \mathbb{R}$ as two rectangles over the arcs of angles $(0, 2\pi)$ and $(-\pi, \pi)$. Over the upper half $A$ the heights agree. Over the lower half $B$ the height $v$ of one strip is glued to the height $-v$ of the other. (b) The band that results, with the marked heights of panel (a).
:::

::: check chk:vbd-definition
1. Let $\Phi_\alpha$ and $\Phi_\beta$ be trivializations of a line bundle over $U$ with $\Phi_\beta = 2\Phi_\alpha$ in each fibre. What is $g_{\alpha\beta}$?
2. Find $g_{SN}$ of @eq:vbd-ts2-transition at $\mathbf{u} = (2, 0)$, and check that its determinant is $-1/\lVert \mathbf{u} \rVert^4$.
3. On the cover of @prop:vbd-mobius, let $g_{12} = -1$ on $A$ and $g_{12} = 1$ on $B$. Which bundle is this?
:::
