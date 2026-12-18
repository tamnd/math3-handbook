---
title: First examples
---

This section builds the stock of smooth manifolds that the rest of the book uses. Most examples come from three operations: take an open subset, take a graph, take a product. At the end we return to the sphere and show that its two natural atlases give one smooth structure.

## Open subsets and vector spaces

The space $\mathbb{R}^n$ has the atlas with the one chart $(\mathbb{R}^n, \mathrm{id})$. Its maximal atlas is the standard smooth structure of $\mathbb{R}^n$. A chart of $\mathbb{R}^n$ is in this structure exactly when it is a diffeomorphism from an open set of $\mathbb{R}^n$ onto an open set of $\mathbb{R}^n$.

::: proposition prop:smf-open-subset (Open subsets)
Let $M$ be a smooth $n$-manifold and $W \subseteq M$ an open set. The charts $(U \cap W, \varphi|_{U \cap W})$, for the smooth charts $(U, \varphi)$ of $M$, form a smooth atlas of $W$. With this structure, $W$ is a smooth $n$-manifold, an open submanifold of $M$.
:::

::: proof
$W$ is Hausdorff and second countable as a subspace of $M$. The set $U \cap W$ is open in $U$, so $\varphi(U \cap W)$ is open in $\mathbb{R}^n$, and $\varphi$ restricts to a homeomorphism of $U \cap W$ onto it. These domains cover $W$. The transition map of two restricted charts is the restriction of a transition map of $M$ to an open set, so it is smooth.
:::

So each open set of $\mathbb{R}^n$ is a smooth manifold, and so is each open set of $S^2$, such as $S^2$ without its poles.

A real vector space $V$ of dimension $n$ has no preferred coordinates. Each basis $\mathbf{b}_1, \dots, \mathbf{b}_n$ gives the linear isomorphism $E \colon \mathbb{R}^n \to V$, $E(\mathbf{x}) = x^1 \mathbf{b}_1 + \dots + x^n \mathbf{b}_n$. We give $V$ the topology that makes $E$ a homeomorphism, and the chart $(V, E^{-1})$. Two bases give charts whose transition map $E'^{-1} \circ E$ is linear and invertible, so smooth with a smooth inverse. So the topology and the smooth structure of $V$ do not depend on the basis. This is the standard smooth structure of $V$. An example is the space $M(m \times n, \mathbb{R})$ of real $m \times n$ matrices, a manifold of dimension $mn$ with the entries as coordinates.

::: example ex:smf-gl (The invertible matrices)
The invertible $n \times n$ matrices form the set
$$ \mathrm{GL}_n(\mathbb{R}) = \{ A \in M(n \times n, \mathbb{R}) : \det A \ne 0 \} . $$
The determinant is a polynomial in the $n^2$ entries, so it is continuous, and $\mathrm{GL}_n(\mathbb{R})$ is the preimage of the open set $\mathbb{R} \setminus \{ 0 \}$. So it is open in $\mathbb{R}^{n^2}$, and @prop:smf-open-subset makes it a smooth manifold of dimension $n^2$. For $n = 1$ it is $\mathbb{R} \setminus \{ 0 \}$, two open half-lines. For each $n$ the sets $\det A > 0$ and $\det A < 0$ are disjoint, open and nonempty, and they cover $\mathrm{GL}_n(\mathbb{R})$. So it is not connected.
:::

The group $SO(3)$ lies in $\mathrm{GL}_3(\mathbb{R})$, but it is not open there: a small change of one entry of a rotation gives a matrix that is not orthogonal. So @prop:smf-open-subset does not apply to it. @sec:smf-rotations gives it charts in another way.

## Graphs

::: proposition prop:smf-graph-charts (Graphs of smooth maps)
Let $U \subseteq \mathbb{R}^n$ be open and $f \colon U \to \mathbb{R}^k$ smooth. Its graph
$$ \Gamma(f) = \{ (\mathbf{x}, f(\mathbf{x})) : \mathbf{x} \in U \} \subseteq \mathbb{R}^{n+k} $$
with the subspace topology is a topological $n$-manifold, and the one chart $\pi(\mathbf{x}, \mathbf{y}) = \mathbf{x}$ is a smooth atlas of it.
:::

::: proof
$\Gamma(f)$ is Hausdorff and second countable as a subspace of $\mathbb{R}^{n+k}$. The map $\pi \colon \Gamma(f) \to U$ is the restriction of a linear map, so it is continuous. It is one to one and onto, with the inverse $\mathbf{x} \mapsto (\mathbf{x}, f(\mathbf{x}))$, which is continuous because $f$ is. So $\pi$ is a homeomorphism onto the open set $U$, and $\Gamma(f)$ is locally Euclidean. An atlas with one chart is smooth.
:::

The upper hemisphere $\{ z > 0 \}$ of $S^2$ is the graph of $f(x, y) = \sqrt{1 - x^2 - y^2}$ over the open unit disc. So the graph charts of @sec:smf-four-examples are charts of this kind. The next part of the section shows that they fit together.

## Products

::: proposition prop:smf-product (Products)
Let $M_1, \dots, M_k$ be smooth manifolds of the dimensions $n_1, \dots, n_k$. The product charts
$$ \big( U_1 \times \dots \times U_k, \ \varphi_1 \times \dots \times \varphi_k \big) , $$
for smooth charts $(U_i, \varphi_i)$ of $M_i$, form a smooth atlas of $M_1 \times \dots \times M_k$ with the [[product-topology|product topology]]. With this structure the product is a smooth manifold of dimension $n_1 + \dots + n_k$.
:::

::: proof
A finite product of Hausdorff spaces is Hausdorff, and a finite product of second countable spaces is second countable: the products of the sets of countable bases form a countable basis. The product of the homeomorphisms $\varphi_i \colon U_i \to \varphi_i(U_i)$ is a homeomorphism of the open set $U_1 \times \dots \times U_k$ onto the open set $\varphi_1(U_1) \times \dots \times \varphi_k(U_k)$ of $\mathbb{R}^{n_1 + \dots + n_k}$. These domains cover the product. The transition map of two product charts is
$$ (\psi_1 \times \dots \times \psi_k) \circ (\varphi_1 \times \dots \times \varphi_k)^{-1} = (\psi_1 \circ \varphi_1^{-1}) \times \dots \times (\psi_k \circ \varphi_k^{-1}) , $$
and a map whose components are smooth functions of separate groups of variables is smooth.
:::

The circle $S^1$ has the two stereographic charts of @sec:smf-charts, with $n = 1$. It also has angle charts. The map $\theta \mapsto (\cos\theta, \sin\theta)$ is a homeomorphism from $(0, 2\pi)$ onto $S^1 \setminus \{ (1, 0) \}$ and from $(-\pi, \pi)$ onto $S^1 \setminus \{ (-1, 0) \}$. Their inverses $\alpha_0$ and $\alpha_\pi$ are charts. On the upper half circle the transition map $\alpha_\pi \circ \alpha_0^{-1}$ is $\theta \mapsto \theta$, and on the lower half circle it is $\theta \mapsto \theta - 2\pi$. So it is smooth, and in the same way its inverse is smooth. @exr:smf-circle-charts shows that the angle charts are compatible with the stereographic charts. So all four lie in one smooth structure on $S^1$.

::: example ex:smf-torus (The torus $T^n$)
The torus $T^n = S^1 \times \dots \times S^1$, with $n$ factors, is a smooth $n$-manifold by @prop:smf-product. The products of angle charts give $2^n$ charts, each one a choice of the interval $(0, 2\pi)$ or $(-\pi, \pi)$ for each angle. Their transition maps are translations by multiples of $2\pi$ on each piece of their domains. For $n = 2$ these are the four charts of @sec:smf-four-examples, through the homeomorphism of $S^1 \times S^1$ onto the torus of revolution @eq:smf-torus. @fig:smf-torus-charts shows the four domains.
:::

::: figure fig:smf-torus-charts {fig=g4-smf-torus-charts width=1.0}
The four angle charts of the torus. Each panel shades the domain of one chart. The chart leaves out the circle around the tube at $u = 0$ or $u = \pi$, and the circle around the hole at $v = 0$ or $v = \pi$, as the captions say. Each point of the torus lies in at least one domain.
:::

Other products give more examples: the cylinder $S^1 \times \mathbb{R}$, the manifold $S^2 \times S^1$ of dimension $3$, and $S^2 \times S^2$ of dimension $4$. Chapter 3 shows that the torus of revolution in $\mathbb{R}^3$ is a smooth manifold in its own right, with the same structure as $S^1 \times S^1$.

## The sphere $S^n$

Let $S^n = \{ \mathbf{x} \in \mathbb{R}^{n+1} : \lVert \mathbf{x} \rVert = 1 \}$, with the coordinates $\mathbf{x} = (x^1, \dots, x^{n+1})$. It has two natural atlases. The stereographic atlas has the two charts
$$ \varphi_N(\mathbf{x}) = \frac{(x^1, \dots, x^n)}{1 - x^{n+1}} , \qquad \varphi_S(\mathbf{x}) = \frac{(x^1, \dots, x^n)}{1 + x^{n+1}} , $$ {#eq:smf-stereo-n}
with the inverse $\varphi_N^{-1}(\mathbf{u}) = \big( 2\mathbf{u}, \lVert \mathbf{u} \rVert^2 - 1 \big)/\big( \lVert \mathbf{u} \rVert^2 + 1 \big)$, as in @ex:smf-stereographic. The graph atlas has $2n + 2$ charts. For $i = 1, \dots, n + 1$ let $U_i^\pm = \{ \mathbf{x} \in S^n : \pm x^i > 0 \}$, an open hemisphere, and let $\gamma_i^\pm \colon U_i^\pm \to B^n$ forget the coordinate $x^i$, where $B^n$ is the open unit ball of $\mathbb{R}^n$. The inverse puts it back:
$$ (\gamma_i^\pm)^{-1}(u^1, \dots, u^n) = \big( u^1, \dots, u^{i-1}, \ \pm\sqrt{1 - \lVert \mathbf{u} \rVert^2}, \ u^i, \dots, u^n \big) . $$
By @prop:smf-graph-charts, each $\gamma_i^\pm$ is a homeomorphism onto $B^n$.

The two atlases have a common feature. Each chart is the restriction to $S^n$ of a smooth map on an open set of $\mathbb{R}^{n+1}$, and each inverse chart is smooth as a map into $\mathbb{R}^{n+1}$. This is enough for compatibility.

::: lemma lem:smf-ambient-charts (Charts that come from the ambient space)
Let $M \subseteq \mathbb{R}^N$ be a topological $n$-manifold with the subspace topology. Let $(U, \varphi)$ and $(V, \psi)$ be charts of $M$ such that $\varphi^{-1}$ and $\psi^{-1}$ are smooth as maps into $\mathbb{R}^N$. Suppose also that $\varphi$ and $\psi$ are restrictions of smooth maps $\Phi$ and $\Psi$ defined on open sets $O_\varphi \supseteq U$ and $O_\psi \supseteq V$ of $\mathbb{R}^N$. Then the two charts are smoothly compatible.
:::

::: proof
On the open set $\varphi(U \cap V)$ we have $\psi \circ \varphi^{-1} = \Psi \circ \varphi^{-1}$, since $\varphi^{-1}$ takes its values in $U \cap V \subseteq O_\psi$. This is a composition of smooth maps, so it is smooth. Exchange the two charts for the other transition map.
:::

::: theorem thm:smf-sphere (One smooth structure on the sphere)
The stereographic charts and the graph charts of $S^n$ together form a smooth atlas. So the stereographic atlas and the graph atlas define the same smooth structure on $S^n$, the standard smooth structure.
:::

::: proof
We check the conditions of @lem:smf-ambient-charts. The formula @eq:smf-stereo-n for $\varphi_N$ makes sense on the open set $\{ x^{n+1} < 1 \}$ of $\mathbb{R}^{n+1}$, and it is smooth there. The same holds for $\varphi_S$ on $\{ x^{n+1} > -1 \}$. The inverse $\varphi_N^{-1}$ is a quotient of polynomials with a denominator at least $1$, so it is smooth on $\mathbb{R}^n$, and so is $\varphi_S^{-1}$. The chart $\gamma_i^\pm$ is the restriction of a linear map of $\mathbb{R}^{n+1}$, which forgets a coordinate. Its inverse is smooth on $B^n$, since $1 - \lVert \mathbf{u} \rVert^2 > 0$ there and the square root is smooth on $(0, \infty)$. So any two of the $2n + 4$ charts are compatible, and the charts cover $S^n$. By @thm:smf-maximal-atlas, the stereographic atlas, the graph atlas and their union lie in one maximal atlas.
:::

The proof never wrote a transition map down. A direct computation is still useful, as a check and as a source of numbers. Take $n = 2$. The third coordinate of $\varphi_N^{-1}(\mathbf{u})$ is $(\lVert \mathbf{u} \rVert^2 - 1)/(\lVert \mathbf{u} \rVert^2 + 1)$, which is positive exactly when $\lVert \mathbf{u} \rVert > 1$. So the overlap of $U_N$ and the upper hemisphere $U_3^+$ is the set $\lVert \mathbf{u} \rVert > 1$ in the north chart, not the unit disc, and there $\gamma_3^+ \circ \varphi_N^{-1}(\mathbf{u}) = 2\mathbf{u}/(\lVert \mathbf{u} \rVert^2 + 1)$. Mistakes of this kind, with the wrong domain, are easy to make, and a computer test finds them.

The package `examples/G4/atlas` gives the eight charts of $S^2$ in this form. It runs @alg:smf-transition on each ordered pair. Of the $8 \cdot 7 = 56$ ordered pairs, exactly $50$ overlap: only the opposite graph charts $U_i^+$ and $U_i^-$ miss each other. On each overlap the Jacobian determinant stays away from $0$, as @thm:smf-sphere predicts.

```go file=examples/G4/atlas/atlas.go region=charts
// Chart is a chart of S^2: its domain as a test on points of S^2, the map Phi to R^2, the inverse Inv, and a test
// for the points of R^2 in the image.
type Chart struct {
    Name  string
    In    func(p Vec3) bool
    Phi   func(p Vec3) Vec2
    Inv   func(u Vec2) Vec3
    Image func(u Vec2) bool
}

// North is the stereographic projection from the north pole (0, 0, 1), defined on S^2 minus that pole.
var North = Chart{
    Name: "north",
    In:   func(p Vec3) bool { return p[2] < 1-1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 - p[2]), p[1] / (1 - p[2])} },
    Inv: func(u Vec2) Vec3 {
        r := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (r + 1), 2 * u[1] / (r + 1), (r - 1) / (r + 1)}
    },
    Image: func(u Vec2) bool { return true },
}

// South is the stereographic projection from the south pole (0, 0, -1), defined on S^2 minus that pole.
var South = Chart{
    Name: "south",
    In:   func(p Vec3) bool { return p[2] > -1+1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 + p[2]), p[1] / (1 + p[2])} },
    Inv: func(u Vec2) Vec3 {
        r := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (r + 1), 2 * u[1] / (r + 1), (1 - r) / (r + 1)}
    },
    Image: func(u Vec2) bool { return true },
}

// Graph returns the graph chart of S^2 on the open hemisphere where the coordinate i has the sign s (+1 or -1). The
// chart forgets the coordinate i, and the inverse puts it back as s sqrt(1 - |u|^2).
func Graph(i int, s float64) Chart {
    keep := [2]int{(i + 1) % 3, (i + 2) % 3}
    if keep[0] > keep[1] {
        keep[0], keep[1] = keep[1], keep[0]
    }
    name := [3]string{"x", "y", "z"}[i]
    if s > 0 {
        name += "+"
    } else {
        name += "-"
    }
    return Chart{
        Name: name,
        In:   func(p Vec3) bool { return s*p[i] > 1e-9 },
        Phi:  func(p Vec3) Vec2 { return Vec2{p[keep[0]], p[keep[1]]} },
        Inv: func(u Vec2) Vec3 {
            var p Vec3
            p[keep[0]], p[keep[1]] = u[0], u[1]
            p[i] = s * math.Sqrt(1-u[0]*u[0]-u[1]*u[1])
            return p
        },
        Image: func(u Vec2) bool { return u[0]*u[0]+u[1]*u[1] < 1 },
    }
}

// GraphAtlas returns the six graph charts of S^2.
func GraphAtlas() []Chart {
    var out []Chart
    for i := 0; i < 3; i++ {
        out = append(out, Graph(i, 1), Graph(i, -1))
    }
    return out
}

// Inversion is the closed form u / |u|^2 of the transition map from the north chart to the south chart.
func Inversion(u Vec2) Vec2 {
    r := u[0]*u[0] + u[1]*u[1]
    return Vec2{u[0] / r, u[1] / r}
}
```

::: check chk:smf-examples
1. Is the set of $2 \times 2$ matrices of rank exactly $1$ an open subset of $M(2 \times 2, \mathbb{R})$?
2. How many angle charts does the product $T^3$ get from the two angle charts of $S^1$, and what is its dimension?
3. Compute $\gamma_3^+ \circ \varphi_S^{-1}(\mathbf{u})$ for $S^2$, and find the set of $\mathbf{u}$ where it is defined.
:::
