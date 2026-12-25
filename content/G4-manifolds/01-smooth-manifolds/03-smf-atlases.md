---
title: Smooth atlases
---

A topological manifold has charts, and we want to do calculus in them. A function $f$ on $M$ should be smooth near $p$ when $f \circ \varphi^{-1}$ is smooth for a chart $(U, \varphi)$ at $p$. For this to make sense, the answer must not depend on the chart. If $(V, \psi)$ is a second chart at $p$, then $f \circ \psi^{-1} = (f \circ \varphi^{-1}) \circ (\varphi \circ \psi^{-1})$ near $\psi(p)$. So we need the change of charts $\varphi \circ \psi^{-1}$ to be smooth.

## Transition maps

::: definition def:smf-transition (Transition map)
Let $(U, \varphi)$ and $(V, \psi)$ be charts of a topological $n$-manifold $M$. The **transition map** from $\varphi$ to $\psi$ is
$$ \psi \circ \varphi^{-1} \colon \varphi(U \cap V) \to \psi(U \cap V) . $$
:::

::: lean def:smf-transition
:::

The sets $\varphi(U \cap V)$ and $\psi(U \cap V)$ are open in $\mathbb{R}^n$, since $U \cap V$ is open in $U$ and $V$, and $\varphi$ and $\psi$ are homeomorphisms. The transition map is a homeomorphism between them, with the inverse $\varphi \circ \psi^{-1}$. It is a map between open sets of $\mathbb{R}^n$, so N2 tells us what it means for it to be smooth.

::: definition def:smf-compatible (Smoothly compatible charts)
Two charts $(U, \varphi)$ and $(V, \psi)$ of a topological manifold are **smoothly compatible** when $U \cap V = \emptyset$, or both transition maps $\psi \circ \varphi^{-1}$ and $\varphi \circ \psi^{-1}$ are smooth. Then each transition map is a [[diffeomorphism|diffeomorphism]] between open sets of $\mathbb{R}^n$.
:::

::: lean def:smf-compatible
:::

Both directions are needed. The map $t \mapsto t^3$ of $\mathbb{R}$ onto $\mathbb{R}$ is smooth and a homeomorphism, but its inverse is not smooth at $0$.

::: proposition prop:smf-stereographic-transition (The stereographic transition map) {lean="none: this library has not stated it yet"}
The stereographic charts $\varphi_N$ and $\varphi_S$ of $S^2$ overlap in $S^2 \setminus \{ N, S \}$, whose images are $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$. The transition map is
$$ \varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} , \qquad \mathbf{u} \ne \mathbf{0} , $$ {#eq:smf-inversion}
and it is its own inverse. Its Jacobian determinant is $-1/\lVert \mathbf{u} \rVert^4$. So the two charts are smoothly compatible.
:::

::: proof
Let $p = (x, y, z) = \varphi_N^{-1}(\mathbf{u})$ with $\mathbf{u} \ne \mathbf{0}$, so $z \ne \pm 1$. By @ex:smf-stereographic, $\lVert \mathbf{u} \rVert^2 = (1 + z)/(1 - z)$. So
$$ \varphi_S(p) = \frac{(x, y)}{1 + z} = \frac{(x, y)}{1 - z} \cdot \frac{1 - z}{1 + z} = \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} . $$
The map $\iota(\mathbf{u}) = \mathbf{u}/\lVert \mathbf{u} \rVert^2$ satisfies $\lVert \iota(\mathbf{u}) \rVert = 1/\lVert \mathbf{u} \rVert$, so $\iota(\iota(\mathbf{u})) = \mathbf{u}$. Its coordinates are quotients of polynomials with the denominator $\lVert \mathbf{u} \rVert^2 \ne 0$, so $\iota$ is smooth. With $r^2 = (u^1)^2 + (u^2)^2$, its Jacobian matrix is
$$ \frac{1}{r^4} \begin{pmatrix} r^2 - 2(u^1)^2 & -2u^1u^2 \\ -2u^1u^2 & r^2 - 2(u^2)^2 \end{pmatrix} , $$
with the determinant $\big( (r^2 - 2(u^1)^2)(r^2 - 2(u^2)^2) - 4(u^1u^2)^2 \big)/r^8 = (r^4 - 2r^4)/r^8 = -1/r^4$.
:::

The map $\iota$ is the inversion in the unit circle. @fig:smf-transition shows what it does to a polar grid. Each ray from $0$ goes to itself, the circle of radius $r$ goes to the circle of radius $1/r$, and the unit circle stays fixed. The sign of the Jacobian is negative: $\iota$ reverses orientation.

::: figure fig:smf-transition {fig=g4-smf-transition width=0.9}
The transition map $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$ of the two stereographic charts. (a) A polar grid with the radii $0.5$, $1$ and $2$ and a shaded sector. (b) Its image: the circles of radii $0.5$ and $2$ change places, the rays and the unit circle stay, and the sector moves outside the unit circle.
:::

## Atlases

::: definition def:smf-atlas (Smooth atlas)
A **smooth atlas** of a topological $n$-manifold $M$ is a family $\mathcal{A} = \{ (U_\alpha, \varphi_\alpha) \}$ of charts whose domains cover $M$ and which are smoothly compatible in pairs.
:::

::: lean def:smf-atlas
:::

The two stereographic charts form a smooth atlas of $S^2$, by @prop:smf-stereographic-transition. One space has many atlases. The six graph charts of @sec:smf-four-examples form a second smooth atlas of $S^2$, and @sec:smf-examples shows that it gives the same calculus as the first one. To say what "the same" means, we collect all the charts that are compatible with an atlas.

::: lemma lem:smf-compatible-pair (Two charts compatible with an atlas)
Let $\mathcal{A}$ be a smooth atlas of $M$, and let $(U, \varphi)$ and $(V, \psi)$ be charts of $M$ that are smoothly compatible with each chart of $\mathcal{A}$. Then $(U, \varphi)$ and $(V, \psi)$ are smoothly compatible with each other.
:::

::: proof
Let $\mathbf{x} \in \varphi(U \cap V)$ and $p = \varphi^{-1}(\mathbf{x})$. Choose a chart $(W, \theta)$ of $\mathcal{A}$ with $p \in W$. On the open set $\varphi(U \cap V \cap W)$, which contains $\mathbf{x}$, we have
$$ \psi \circ \varphi^{-1} = (\psi \circ \theta^{-1}) \circ (\theta \circ \varphi^{-1}) . $$
Both factors are smooth, by the hypothesis. So $\psi \circ \varphi^{-1}$ is smooth near each point of its domain, and smoothness is a local property. The same argument with $\varphi$ and $\psi$ exchanged shows that $\varphi \circ \psi^{-1}$ is smooth.
:::

::: lean lem:smf-compatible-pair
:::

Compatibility is not transitive in general: the charts $t \mapsto t^3$ and $t \mapsto t$ of $\mathbb{R}$ are each compatible with the chart $t \mapsto t^3$ of the open set $(1, 2)$, and they are not compatible with each other. The lemma needs the domains of the middle charts to cover $M$.

::: definition def:smf-maximal-atlas (Maximal atlas)
A smooth atlas $\mathcal{A}$ of $M$ is a **maximal atlas** when it is not contained in a larger smooth atlas. Then each chart that is smoothly compatible with all the charts of $\mathcal{A}$ already lies in $\mathcal{A}$.
:::

::: lean def:smf-maximal-atlas
:::

::: theorem thm:smf-maximal-atlas (Each atlas lies in one maximal atlas) {lean="none: this library has not stated it yet"}
Let $\mathcal{A}$ be a smooth atlas of a topological manifold $M$.

1. The family $\overline{\mathcal{A}}$ of all charts of $M$ that are smoothly compatible with each chart of $\mathcal{A}$ is a maximal smooth atlas. It is the only maximal smooth atlas that contains $\mathcal{A}$.
2. Two smooth atlases $\mathcal{A}$ and $\mathcal{B}$ give the same maximal atlas exactly when $\mathcal{A} \cup \mathcal{B}$ is a smooth atlas.
:::

::: proof
1. Each chart of $\mathcal{A}$ is compatible with the other charts of $\mathcal{A}$, by the definition of an atlas, and with itself, since its transition map to itself is the identity. So $\mathcal{A} \subseteq \overline{\mathcal{A}}$, and the domains of $\overline{\mathcal{A}}$ cover $M$. Two charts of $\overline{\mathcal{A}}$ are compatible with each other by @lem:smf-compatible-pair. So $\overline{\mathcal{A}}$ is a smooth atlas.

It is maximal. Let $(U, \varphi)$ be a chart compatible with each chart of $\overline{\mathcal{A}}$. Then it is compatible with each chart of $\mathcal{A} \subseteq \overline{\mathcal{A}}$, so it lies in $\overline{\mathcal{A}}$. It is the only one. Let $\mathcal{M}$ be a maximal atlas with $\mathcal{A} \subseteq \mathcal{M}$. Each chart of $\mathcal{M}$ is compatible with each chart of $\mathcal{A}$, so $\mathcal{M} \subseteq \overline{\mathcal{A}}$. Since $\mathcal{M}$ is maximal and $\overline{\mathcal{A}}$ is an atlas, $\mathcal{M} = \overline{\mathcal{A}}$.

2. Suppose that $\mathcal{A} \cup \mathcal{B}$ is a smooth atlas. Its maximal atlas contains $\mathcal{A}$ and $\mathcal{B}$, so by part 1 it equals $\overline{\mathcal{A}}$ and $\overline{\mathcal{B}}$. Conversely, suppose that $\overline{\mathcal{A}} = \overline{\mathcal{B}}$. Then $\mathcal{A} \cup \mathcal{B}$ lies in this one atlas, so its charts are compatible in pairs, and their domains cover $M$.
:::

::: definition def:smf-smooth-structure (Smooth structure)
A **smooth structure** on a topological manifold $M$ is a maximal smooth atlas of $M$.
:::

::: lean def:smf-smooth-structure
:::

::: definition def:smf-smooth-manifold (Smooth manifold)
A **smooth manifold** of dimension $n$ is a topological $n$-manifold $M$ together with a smooth structure on $M$.
:::

::: lean def:smf-smooth-manifold
:::

::: definition def:smf-chart (Smooth chart)
Let $M$ be a smooth manifold. A **smooth chart** of $M$ is a chart that lies in its smooth structure. A **smooth coordinate ball** is the domain $U$ of a smooth chart $(U, \varphi)$ with $\varphi(U)$ an open ball of $\mathbb{R}^n$.
:::

::: lean def:smf-chart
:::

In practice we never write down a maximal atlas. It is far too large: it contains, for example, the restriction of each smooth chart to each open subset of its domain. We give a smooth atlas, and @thm:smf-maximal-atlas makes it a smooth structure. So $S^2$ with the two stereographic charts is a smooth manifold. When we say "a smooth chart of $S^2$", we mean any chart compatible with these two. Each point of a smooth manifold lies in a smooth coordinate ball, since we can restrict a smooth chart to a ball about $\varphi(p)$ in $\varphi(U)$.

From now on, a manifold means a smooth manifold, and a chart of a manifold means a smooth chart, unless we say otherwise.

## Two structures on the line

::: proposition prop:smf-cube-root (The chart $t^3$) {lean="none: this library has not stated it yet"}
The maps $\varphi(t) = t$ and $\psi(t) = t^3$ are charts of $\mathbb{R}$ with the domain $\mathbb{R}$. Each one is a smooth atlas by itself, and the two are not smoothly compatible. So they give two different smooth structures on $\mathbb{R}$.
:::

::: proof
The map $\psi$ is a continuous bijection of $\mathbb{R}$ with the continuous inverse $t \mapsto t^{1/3}$, so it is a homeomorphism, and $(\mathbb{R}, \psi)$ is a chart. An atlas with one chart is a smooth atlas, since the transition map of a chart to itself is the identity. The transition map $\varphi \circ \psi^{-1}(t) = t^{1/3}$ has the difference quotient $h^{1/3}/h = h^{-2/3}$ at $0$, which is not bounded as $h \to 0$. So it is not differentiable at $0$, and the charts are not compatible. By @thm:smf-maximal-atlas, the two maximal atlases are different.
:::

@fig:smf-cube-root shows the two transition maps. The cube root has a vertical tangent at $0$. The two structures are different sets of charts. Chapter 2 shows that the map $t \mapsto t^{1/3}$ is a diffeomorphism from $\mathbb{R}$ with the chart $\psi$ to $\mathbb{R}$ with the chart $\varphi$, so the two manifolds are the same up to diffeomorphism.

::: figure fig:smf-cube-root {fig=g4-smf-cube-root width=0.8}
The transition maps of the charts $\varphi(t) = t$ and $\psi(t) = t^3$ of $\mathbb{R}$. (a) $\psi \circ \varphi^{-1}(t) = t^3$ is smooth. (b) $\varphi \circ \psi^{-1}(t) = t^{1/3}$ has a vertical tangent at $0$, so it is not smooth.
:::

The line with two origins has the same lesson in another form.

::: proposition prop:smf-two-origins (The line with two origins has a smooth atlas) {lean="none: this library has not stated it yet"}
Let $L$ be the line with two origins, with the charts $\varphi_i \colon U_i \to \mathbb{R}$ that take $0_i$ to $0$ and each other point $x$ to $x$. The two charts form a smooth atlas, and $L$ is second countable and not Hausdorff.
:::

::: proof
The overlap $U_1 \cap U_2$ is $L$ without both origins, and $\varphi_1(U_1 \cap U_2) = \mathbb{R} \setminus \{ 0 \}$. The transition map $\varphi_2 \circ \varphi_1^{-1}$ is the identity of $\mathbb{R} \setminus \{ 0 \}$, which is smooth. The other two statements are @prop:spq-two-origins and the remarks of @sec:smf-charts.
:::

So smooth transition maps do not make a space Hausdorff. This is why the definition of a smooth manifold starts from a topological manifold.

## The chart lemma

Often we have a set with natural coordinate maps and no topology yet. The next theorem builds the topology and the smooth structure in one step. @sec:smf-projective uses it for the Grassmannians.

::: theorem thm:smf-chart-lemma (The smooth manifold chart lemma) {lean="none: this library has not stated it yet"}
Let $M$ be a set, and let $\{ U_\alpha \}$ be a family of subsets of $M$ with maps $\varphi_\alpha \colon U_\alpha \to \mathbb{R}^n$. Suppose that:

1. each $\varphi_\alpha$ is one to one, and $\varphi_\alpha(U_\alpha)$ is open in $\mathbb{R}^n$;
2. for all $\alpha$ and $\beta$, the set $\varphi_\alpha(U_\alpha \cap U_\beta)$ is open in $\mathbb{R}^n$;
3. when $U_\alpha \cap U_\beta \ne \emptyset$, the map $\varphi_\beta \circ \varphi_\alpha^{-1} \colon \varphi_\alpha(U_\alpha \cap U_\beta) \to \varphi_\beta(U_\alpha \cap U_\beta)$ is smooth;
4. countably many of the sets $U_\alpha$ cover $M$;
5. for $p \ne q$ in $M$, there is one $U_\alpha$ that contains $p$ and $q$, or there are disjoint sets $U_\alpha \ni p$ and $U_\beta \ni q$.

Then $M$ has exactly one topology in which each $U_\alpha$ is open and each $\varphi_\alpha$ is a homeomorphism onto its image. With this topology, $M$ is a topological $n$-manifold, and $\{ (U_\alpha, \varphi_\alpha) \}$ is a smooth atlas of $M$.
:::

::: proof
Let $\mathcal{B}$ be the family of the sets $\varphi_\alpha^{-1}(V)$ with $V$ open in $\mathbb{R}^n$. We show that $\mathcal{B}$ is a basis of a topology. Its sets cover $M$, since the $U_\alpha = \varphi_\alpha^{-1}(\varphi_\alpha(U_\alpha))$ do. For two of its sets,
$$ \varphi_\alpha^{-1}(V) \cap \varphi_\beta^{-1}(W) = \varphi_\alpha^{-1}\Big( V \cap (\varphi_\beta \circ \varphi_\alpha^{-1})^{-1}(W) \Big) , $$
where $\varphi_\beta \circ \varphi_\alpha^{-1}$ is the map on $\varphi_\alpha(U_\alpha \cap U_\beta)$ of condition 3. This map is continuous on an open set, by conditions 2 and 3, so the preimage of $W$ is open in $\mathbb{R}^n$. So the intersection lies in $\mathcal{B}$, and $\mathcal{B}$ is a basis.

In this topology each $U_\alpha$ is open. The map $\varphi_\alpha$ is continuous on $U_\alpha$, since $\varphi_\alpha^{-1}(V)$ is a basic set. It is open, since the formula above with $V = \varphi_\alpha(U_\alpha)$ shows that $\varphi_\alpha$ maps $U_\alpha \cap \varphi_\beta^{-1}(W)$ onto an open set. So $\varphi_\alpha$ is a homeomorphism onto its open image. In any topology with these two properties, each set of $\mathcal{B}$ is open, and each open set $O$ is the union of the sets $O \cap U_\alpha = \varphi_\alpha^{-1}(\varphi_\alpha(O \cap U_\alpha))$, which lie in $\mathcal{B}$. So the topology is unique.

It remains to check the conditions of a manifold. $M$ is locally Euclidean, by the charts. It is Hausdorff: two points of one $U_\alpha$ have disjoint neighbourhoods in $U_\alpha$, which is homeomorphic to an open set of $\mathbb{R}^n$, and two points of disjoint sets $U_\alpha$ and $U_\beta$ are separated by them. It is second countable: each $U_\alpha$ has a countable basis, as a space homeomorphic to an open set of $\mathbb{R}^n$, and countably many $U_\alpha$ cover $M$. Finally, the charts are smoothly compatible by condition 3.
:::

On the line with two origins, condition 5 fails for the points $0_1$ and $0_2$.

## Testing an atlas by computer

A computer test of an atlas finds errors fast, such as a wrong sign in a chart or a wrong domain. The package `examples/G4/atlas` describes a chart of $S^2$ by four functions: a test for the points of its domain, the map $\varphi$, the inverse $\varphi^{-1}$, and a test for the points of its image.

::: algorithm alg:smf-transition (Testing the transition maps of an atlas)
Input: two charts $(U, \varphi)$ and $(V, \psi)$ of $S^2$, a square $[-L, L]^2$, a grid size $n$ and a margin $m > 0$.

1. For each point $\mathbf{u}$ of the $n \times n$ grid in $[-L, L]^2$, test whether $\mathbf{u}$ and eight points at the distance $m$ from it lie in $\varphi(U \cap V)$. If not, go to the next point.
2. Compute $p = \varphi^{-1}(\mathbf{u})$, and record $\lVert \varphi(p) - \mathbf{u} \rVert$.
3. Compute the Jacobian matrix of $\psi \circ \varphi^{-1}$ at $\mathbf{u}$ by central differences with the step $h = 10^{-6}$, and record the absolute value of its determinant.
4. Return the number of points tested, the largest error of step 2 and the smallest determinant of step 3.
:::

```go file=examples/G4/atlas/atlas.go region=transition
// Transition returns the transition map from chart a to chart b, u -> b.Phi(a.Inv(u)), and reports whether u lies
// in the image under a of the overlap of the two domains.
func Transition(a, b Chart, u Vec2) (Vec2, bool) {
    if !a.Image(u) {
        return Vec2{}, false
    }
    p := a.Inv(u)
    if !a.In(p) || !b.In(p) {
        return Vec2{}, false
    }
    return b.Phi(p), true
}

// Jacobian returns the 2 by 2 Jacobian matrix of the transition from a to b at u, by central differences with the
// step h, and its determinant.
func Jacobian(a, b Chart, u Vec2, h float64) (j [2][2]float64, det float64) {
    for c := 0; c < 2; c++ {
        up, um := u, u
        up[c] += h
        um[c] -= h
        fp, _ := Transition(a, b, up)
        fm, _ := Transition(a, b, um)
        for r := 0; r < 2; r++ {
            j[r][c] = (fp[r] - fm[r]) / (2 * h)
        }
    }
    return j, j[0][0]*j[1][1] - j[0][1]*j[1][0]
}

// Report is the result of a test of one transition map.
type Report struct {
    From, To   string
    Samples    int     // the sample points that lie in the overlap
    MaxRoundup float64 // the largest |a.Phi(a.Inv(u)) - u|
    MinAbsDet  float64 // the smallest |det| of the Jacobian at the samples
}

// Check evaluates the transition map from a to b at the n by n points of the grid [-L, L]^2 that lie in the image of
// the overlap, at a distance at least margin from the edge of that image. It checks that a.Inv is a right inverse of
// a.Phi there, and records the smallest |det| of the Jacobian of the transition map.
func Check(a, b Chart, n int, L, margin float64) Report {
    rep := Report{From: a.Name, To: b.Name, MinAbsDet: math.Inf(1)}
    for i := 0; i < n; i++ {
        for k := 0; k < n; k++ {
            u := Vec2{-L + 2*L*(float64(i)+0.5)/float64(n), -L + 2*L*(float64(k)+0.5)/float64(n)}
            if !inside(a, b, u, margin) {
                continue
            }
            rep.Samples++
            back := a.Phi(a.Inv(u))
            rep.MaxRoundup = math.Max(rep.MaxRoundup, math.Hypot(back[0]-u[0], back[1]-u[1]))
            _, det := Jacobian(a, b, u, 1e-6)
            rep.MinAbsDet = math.Min(rep.MinAbsDet, math.Abs(det))
        }
    }
    return rep
}

// inside reports whether the disc of radius margin about u lies in the image of the overlap, tested at its centre
// and eight points of its edge.
func inside(a, b Chart, u Vec2, margin float64) bool {
    if _, ok := Transition(a, b, u); !ok {
        return false
    }
    for k := 0; k < 8; k++ {
        t := float64(k) * math.Pi / 4
        if _, ok := Transition(a, b, Vec2{u[0] + margin*math.Cos(t), u[1] + margin*math.Sin(t)}); !ok {
            return false
        }
    }
    return true
}
```

For the two stereographic charts the test agrees with @prop:smf-stereographic-transition at 1000 random points. The table gives four of the Jacobian matrices. Each one is a multiple of a reflection, as $\iota$ keeps angles and reverses orientation.

| $\mathbf{u}$ | Jacobian matrix of $\varphi_S \circ \varphi_N^{-1}$ | determinant |
| --- | --- | --- |
| $(1, 0)$ | $\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$ | $-1$ |
| $(2, 0)$ | $\begin{pmatrix} -1/4 & 0 \\ 0 & 1/4 \end{pmatrix}$ | $-1/16$ |
| $(1, 1)$ | $\begin{pmatrix} 0 & -1/2 \\ -1/2 & 0 \end{pmatrix}$ | $-1/4$ |
| $(1/2, 0)$ | $\begin{pmatrix} -4 & 0 \\ 0 & 4 \end{pmatrix}$ | $-16$ |

A small determinant warns of a point where a transition map may fail to be a diffeomorphism. A test at grid points cannot prove smoothness, since a grid can miss the one bad point of a map such as $t^{1/3}$.

::: check chk:smf-atlases
1. Find the transition map $\varphi_S \circ \varphi_N^{-1}$ at $\mathbf{u} = (3, 4)$, and the Jacobian determinant there.
2. Is $\psi(t) = t^3 + t$ smoothly compatible with the identity chart of $\mathbb{R}$?
3. Let $\mathcal{A}$ be the atlas $\{ (\mathbb{R}, t \mapsto t) \}$ of $\mathbb{R}$. Is the chart $(0, \infty) \to \mathbb{R}$, $t \mapsto \log t$, in the maximal atlas of $\mathcal{A}$?
:::
