---
title: Submersions and the Hopf map
---

A submersion $\pi \colon M \to N$ is locally a projection $(\mathbf{x}, \mathbf{y}) \mapsto \mathbf{x}$. This section draws three consequences: local sections exist, submersions are open maps, and smooth maps out of $N$ can be tested on $M$. Then it studies the Hopf map $S^3 \to S^2$, a submersion whose fibres are circles.

## Local sections

::: theorem thm:sie-submersion-sections (Local sections) {lean="none: the proof needs the inverse function theorem for manifolds, which Mathlib does not have"}
A smooth map $\pi \colon M \to N$ is a submersion if and only if each point $p \in M$ lies in the image of a smooth local section of $\pi$. Such a section is a smooth map $\sigma \colon V \to M$ on an open set $V \ni \pi(p)$ with $\pi \circ \sigma = \mathrm{id}_V$ and $\sigma(\pi(p)) = p$.
:::

::: proof
Let $\pi$ be a submersion and $p \in M$. By @cor:sie-local-forms there are charts $(U, \varphi)$ at $p$ and $(V_0, \psi)$ at $\pi(p)$, with $\pi(U) \subseteq V_0$, in which $\psi \circ \pi \circ \varphi^{-1}(\mathbf{x}, \mathbf{y}) = \mathbf{x}$, where $\mathbf{x} \in \mathbb{R}^n$ and $\mathbf{y} \in \mathbb{R}^{m-n}$. After a translation, $\varphi(p) = \mathbf{0}$. Shrink $U$ so that $\varphi(U) = A \times B$ is a product of open balls about $\mathbf{0}$. Since $\psi(\pi(p)) = \mathbf{0}$ lies in $A$, the set $V = \psi^{-1}(A)$ is an open neighbourhood of $\pi(p)$. Let
$$ \sigma(q) = \varphi^{-1}\big( \psi(q), \mathbf{0} \big) , \qquad q \in V . $$
It is smooth, $\sigma(\pi(p)) = \varphi^{-1}(\mathbf{0}) = p$, and $\psi(\pi(\sigma(q))) = \psi(q)$, so $\pi(\sigma(q)) = q$.

Conversely, let $\sigma$ be a local section with $\sigma(\pi(p)) = p$. By the chain rule, $d\pi_p \circ d\sigma_{\pi(p)} = \mathrm{id}$ on $T_{\pi(p)}N$. So $d\pi_p$ is onto.
:::

@fig:sie-section shows a local section of the submersion $F(x, y) = x + y^2/4$ of $\mathbb{R}^2$ onto $\mathbb{R}$. The section is a curve through $p$ that meets each level curve near $p$ once.

::: figure fig:sie-section {fig=g4-sie-section width=1.0}
A local section. (a) The level curves $x + y^2/4 = c$ of the submersion $F(x, y) = x + y^2/4$, and a curve $\sigma$ through $p = (0.5, 1)$ that meets each level curve near $p$ once, with $F(\sigma(c)) = c$. (b) The domain of $\sigma$, an interval about $F(p) = 0.75$.
:::

::: proposition prop:sie-open-map (Submersions are open maps) {lean="none: the proof needs the theorem on local sections of a submersion, which this library has not stated yet"}
A submersion $\pi \colon M \to N$ maps open sets to open sets. If $M$ is compact and not empty and $N$ is connected, a submersion $\pi \colon M \to N$ is onto, and $N$ is compact.
:::

::: proof
Let $W \subseteq M$ be open and $p \in W$. Take a local section $\sigma \colon V \to M$ with $\sigma(\pi(p)) = p$. The set $\sigma^{-1}(W)$ is open, it contains $\pi(p)$, and it lies in $\pi(W)$, because $q = \pi(\sigma(q))$ with $\sigma(q) \in W$. So $\pi(W)$ is open. If $M$ is compact, $\pi(M)$ is compact, so closed in the Hausdorff space $N$, and it is open. If $N$ is connected and $M$ is not empty, $\pi(M) = N$.
:::

So there is no submersion of a nonempty compact manifold into $\mathbb{R}^n$ for $n \ge 1$, since $\mathbb{R}^n$ is connected and not compact. In particular, each smooth function on a nonempty compact manifold has a critical point, which also follows from the existence of a maximum.

## Maps out of a quotient

A surjective submersion behaves like a quotient map, and smooth maps out of its target can be tested upstairs.

::: corollary cor:sie-characteristic (Smooth maps through a submersion) {lean="none: the proof needs the theorem on local sections of a submersion, which this library has not stated yet"}
Let $\pi \colon M \to N$ be a surjective submersion and $P$ a manifold.

1. A map $G \colon N \to P$ is smooth if and only if $G \circ \pi$ is smooth.
2. If $F \colon M \to P$ is smooth and constant on each fibre $\pi^{-1}(q)$, there is exactly one smooth map $G \colon N \to P$ with $G \circ \pi = F$.
:::

::: proof
If $G$ is smooth, so is $G \circ \pi$. Conversely, let $G \circ \pi$ be smooth and $q \in N$. As $\pi$ is onto, $q = \pi(p)$ for some $p$. Take a local section $\sigma$ on $V \ni q$. On $V$, $G = G \circ \pi \circ \sigma$, a composite of smooth maps. So $G$ is smooth near each point.

For part 2, define $G(q) = F(p)$ for any $p$ with $\pi(p) = q$. This does not depend on the choice of $p$, since $F$ is constant on the fibre, and $G \circ \pi = F$. As $\pi$ is onto, $G$ is the only such map, and it is smooth by part 1.
:::

The quotient map $\pi \colon S^2 \to \mathbb{R}P^2$ is a surjective submersion, since it is a local diffeomorphism by @prop:tgt-double-cover. The map $F(x, y, z) = (x^2, y^2, z^2, xy, yz, zx)$ from $S^2$ to $\mathbb{R}^6$ takes the same value at $\mathbf{p}$ and $-\mathbf{p}$. By @cor:sie-characteristic it gives a smooth map $G \colon \mathbb{R}P^2 \to \mathbb{R}^6$.

## The Hopf map

Write points of $\mathbb{C}^2 = \mathbb{R}^4$ as $(z_1, z_2)$ with $z_1 = x_1 + i x_2$ and $z_2 = x_3 + i x_4$, and points of $\mathbb{R}^3$ as $(w, h)$ with $w \in \mathbb{C}$ and $h \in \mathbb{R}$. The sphere $S^3$ is the set $|z_1|^2 + |z_2|^2 = 1$. The **Hopf map** is
$$ H \colon S^3 \to S^2 , \qquad H(z_1, z_2) = \big( 2 z_1 \bar{z}_2, \; |z_1|^2 - |z_2|^2 \big) . $$ {#eq:sie-hopf}
It is the restriction of a polynomial map $\mathbb{R}^4 \to \mathbb{R}^3$, so it is smooth on $S^3$.

::: proposition prop:sie-hopf-map (The Hopf map) {lean="none: this library has not stated it yet"}
The map $H$ takes values in $S^2$, it is a surjective submersion, and the fibre through $(z_1, z_2)$ is the circle $\{ (\lambda z_1, \lambda z_2) : |\lambda| = 1 \}$.
:::

::: proof
*Values in $S^2$.* $|2 z_1 \bar{z}_2|^2 + (|z_1|^2 - |z_2|^2)^2 = (|z_1|^2 + |z_2|^2)^2 = 1$.

*A formula in a chart.* Let $\varphi_N(w, h) = w/(1 - h)$ be the stereographic chart of @eq:smf-stereographic, on $S^2$ minus the north pole $N = (0, 1)$, written with complex values. On $S^3$, $1 - h = 1 - |z_1|^2 + |z_2|^2 = 2|z_2|^2$. So on the open set $\{ z_2 \ne 0 \} = H^{-1}(S^2 \setminus \{N\})$,
$$ \varphi_N \circ H(z_1, z_2) = \frac{2 z_1 \bar{z}_2}{2 |z_2|^2} = \frac{z_1}{z_2} . $$ {#eq:sie-hopf-chart}
In the same way, with $\varphi_S(w, h) = w/(1 + h)$ and $1 + h = 2|z_1|^2$, we get $\varphi_S \circ H = \bar{z}_2/\bar{z}_1$ on $\{ z_1 \ne 0 \}$.

*Fibres.* First, $H(\lambda z) = H(z)$ for $|\lambda| = 1$, since $\lambda \bar\lambda = 1$. Let $H(z) = H(z')$. The third coordinates and $|z_1|^2 + |z_2|^2 = 1$ give $|z_1| = |z_1'|$ and $|z_2| = |z_2'|$. If $z_2 \ne 0$, @eq:sie-hopf-chart gives $z_1/z_2 = z_1'/z_2'$, so $z' = \lambda z$ with $\lambda = z_2'/z_2$, and $|\lambda| = 1$. If $z_2 = 0$, then $z_2' = 0$ and $z' = \lambda z$ with $\lambda = z_1'/z_1$.

*Onto.* $H(1, 0) = N$, and for $a \in \mathbb{C}$ the point $(a, 1)/\sqrt{1 + |a|^2}$ maps to $\varphi_N^{-1}(a)$ by @eq:sie-hopf-chart.

*Submersion.* Let $z \in S^3$ with $z_2 \ne 0$. The vectors $\mathbf{v} = (-\bar{z}_2, \bar{z}_1)$ and $i\mathbf{v}$ are orthogonal to $z$ in $\mathbb{R}^4$, so they lie in $T_z S^3 = z^\perp$. The function $f(z) = z_1/z_2$ is smooth on the open set $z_2 \ne 0$ of $\mathbb{C}^2$, and its derivative along a vector $(a, b)$ is $(a z_2 - z_1 b)/z_2^2$. For $c \in \mathbb{C}$ and the vector $c\mathbf{v}$ this gives
$$ \frac{-c \bar{z}_2 z_2 - z_1 c \bar{z}_1}{z_2^2} = -\frac{c}{z_2^2} . $$
As $c$ runs over $\mathbb{C}$, these values fill $\mathbb{C} = \mathbb{R}^2$. So the differential of $\varphi_N \circ H$ at $z$ is onto, and $H$ is a submersion at $z$. At the points with $z_2 = 0$ we have $z_1 \ne 0$, and the same computation with $\bar{z}_2/\bar{z}_1$ gives the values $\bar{c}/\bar{z}_1^2$, which also fill $\mathbb{C}$.
:::

The direction $iz$ of the fibre is the third tangent vector at $z$, and $dH_z(iz) = 0$. In the orthonormal basis $iz, \mathbf{v}, i\mathbf{v}$ of $T_zS^3$, the matrix of $dH_z$ has one zero column, and the other two columns are orthogonal vectors of length $2$.

To see the fibres, project $S^3$ minus the point $(0, i)$ to $\mathbb{R}^3$ by the stereographic map $(x_1, x_2, x_3, x_4) \mapsto (x_1, x_2, x_3)/(1 - x_4)$. A circle in $S^3$ goes to a circle in $\mathbb{R}^3$, or to a line if it passes through $(0, i)$. The fibre over $N$ is the set $\{ (e^{it}, 0) \}$, which goes to the unit circle of the $(x_1, x_2)$-plane. The fibre over the south pole is $\{ (0, e^{it}) \}$, which passes through $(0, i)$ and goes to the $x_3$-axis. @fig:sie-hopf draws these two and the fibres over six points of a circle of latitude. Each two fibres are linked once: one passes through the disc bounded by the other.

::: figure fig:sie-hopf {fig=g4-sie-hopf width=1.0}
The Hopf map. (a) The north pole, the south pole and six points on the circle of latitude $30^\circ$ north of $S^2$. (b) Their fibres in $S^3$, drawn in $\mathbb{R}^3$ by stereographic projection. The fibre over the north pole is the unit circle, the fibre over the south pole is the vertical axis, and the other six lie on a torus about the unit circle. Each two of them are linked.
:::

The Hopf map is the first case of a family. The sphere $S^{2n+1} \subseteq \mathbb{C}^{n+1}$ maps onto complex projective space by $z \mapsto [z]$, and the fibres are again the circles $\lambda z$. For $n = 1$, $\mathbb{C}P^1$ is the sphere $S^2$, and through the chart $z_1/z_2$ the map is $H$. The quotient map $S^n \to \mathbb{R}P^n$ is the real analogue, with fibres of two points $\pm\mathbf{p}$.

## Computing the differential of the Hopf map

The algorithm below checks the proposition numerically at random points of $S^3$.

::: algorithm alg:sie-hopf (The differential of the Hopf map)
Input: a point $z = (z_1, z_2)$ of $S^3$ and a step $h$.

1. Form the basis $iz$, $\mathbf{v} = (-\bar{z}_2, \bar{z}_1)$, $i\mathbf{v}$ of $T_zS^3$, as vectors of $\mathbb{R}^4$.
2. For each basis vector $\mathbf{u}$, compute $dH_z(\mathbf{u}) = J\mathbf{u}$, where $J$ is the $3 \times 4$ Jacobian matrix of the polynomial formula @eq:sie-hopf on $\mathbb{R}^4$, found by central differences with the step $h$ as in @alg:tgt-pushforward.
3. Put the three results as the columns of a $3 \times 3$ matrix, and compute its singular values by @alg:sie-rank.

Output: the matrix of $dH_z$ and its singular values.
:::

```go file=examples/G4/rank/rank.go region=hopf
// Hopf returns the Hopf map of the point (z1, z2) of S^3 in C^2: the point (2 z1 conj(z2), |z1|^2 - |z2|^2) of
// S^2 in C x R = R^3.
func Hopf(z1, z2 complex128) [3]float64 {
    w := 2 * z1 * cmplx.Conj(z2)
    a, b := cmplx.Abs(z1), cmplx.Abs(z2)
    return [3]float64{real(w), imag(w), a*a - b*b}
}

// HopfReal is the Hopf map as a map from R^4 to R^3, with z1 = x0 + i x1 and z2 = x2 + i x3. Its formula makes
// sense on all of R^4, so tangent.Jacobian can differentiate it.
func HopfReal(x []float64) []float64 {
    p := Hopf(complex(x[0], x[1]), complex(x[2], x[3]))
    return p[:]
}

// Fibre returns the point e^{it} (z1, z2) of the fibre of the Hopf map through (z1, z2).
func Fibre(z1, z2 complex128, t float64) (complex128, complex128) {
    e := cmplx.Exp(complex(0, t))
    return e * z1, e * z2
}

// TangentBasis returns an orthonormal basis of the tangent space of S^3 at (z1, z2), as vectors of R^4: the
// direction i z of the fibre, then w = (-conj(z2), conj(z1)) and i w, which span the complex line orthogonal to z.
func TangentBasis(z1, z2 complex128) [3][]float64 {
    vec := func(a, b complex128) []float64 { return []float64{real(a), imag(a), real(b), imag(b)} }
    w1, w2 := -cmplx.Conj(z2), cmplx.Conj(z1)
    return [3][]float64{vec(1i*z1, 1i*z2), vec(w1, w2), vec(1i*w1, 1i*w2)}
}

// HopfDifferential returns the 3 x 3 matrix of dH at (z1, z2) in the basis TangentBasis of the tangent space of
// S^3 and the standard basis of R^3.
func HopfDifferential(z1, z2 complex128) [][]float64 {
    x := []float64{real(z1), imag(z1), real(z2), imag(z2)}
    basis := TangentBasis(z1, z2)
    out := make([][]float64, 3)
    for i := range out {
        out[i] = make([]float64, 3)
    }
    for j, v := range basis {
        col := tangent.Pushforward(HopfReal, x, v, 1e-6)
        for i := 0; i < 3; i++ {
            out[i][j] = col[i]
        }
    }
    return out
}
```

At $200$ random points of $S^3$ the tests find $|H(z)| = 1$ within $10^{-12}$, find $H$ constant along the fibre $e^{it}z$, and find the singular values $2, 2, 0$ within $10^{-6}$. So the rank is $2$ at each point, as @prop:sie-hopf-map says.

::: check chk:sie-submersions
1. Compute $H(1/\sqrt{2}, i/\sqrt{2})$.
2. Is the projection $\mathbb{R}^2 \to \mathbb{R}$, $(x, y) \mapsto x$, restricted to the circle $S^1$, a submersion?
3. Use @prop:sie-open-map to show that $S^2$ has no submersion onto $S^1 \times \mathbb{R}$.
:::
