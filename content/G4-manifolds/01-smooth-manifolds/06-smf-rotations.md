---
title: The rotation group
---

The rotations of space form the group $SO(3)$ of the $3 \times 3$ matrices $A$ with $A^{\mathsf T} A = I$ and $\det A = 1$. Each such $A$ is an [[orthogonal-matrix|orthogonal matrix]], and the products and inverses of rotations are rotations (@prop:orth-matrix-group). We give $SO(3)$ the subspace topology of $\mathbb{R}^9$. Then it is Hausdorff and second countable, and it is compact: it is closed, as the set of zeros of continuous functions, and bounded, since each column is a unit vector. This section finds its charts. First we describe each rotation by an axis and an angle.

## Axis and angle

For a vector $\mathbf{w} = (w^1, w^2, w^3)$ let
$$ \hat{\mathbf{w}} = \begin{pmatrix} 0 & -w^3 & w^2 \\ w^3 & 0 & -w^1 \\ -w^2 & w^1 & 0 \end{pmatrix} , \qquad \hat{\mathbf{w}} \mathbf{v} = \mathbf{w} \times \mathbf{v} . $$
Each skew-symmetric $3 \times 3$ matrix is $\hat{\mathbf{w}}$ for exactly one $\mathbf{w}$. For a unit vector $\mathbf{n}$ and an angle $\theta$, let $K = \hat{\mathbf{n}}$ and
$$ R(\mathbf{n}, \theta) = I + \sin\theta \, K + (1 - \cos\theta) \, K^2 . $$ {#eq:smf-rodrigues}
This is the formula of Rodrigues. Let us check that $R(\mathbf{n}, \theta)$ turns space by $\theta$ about $\mathbf{n}$. Since $K\mathbf{n} = \mathbf{n} \times \mathbf{n} = \mathbf{0}$, it fixes $\mathbf{n}$. For a unit vector $\mathbf{a} \perp \mathbf{n}$ let $\mathbf{b} = \mathbf{n} \times \mathbf{a}$. Then $K\mathbf{a} = \mathbf{b}$ and $K^2\mathbf{a} = \mathbf{n} \times \mathbf{b} = -\mathbf{a}$, so $R(\mathbf{n}, \theta)\mathbf{a} = \cos\theta \, \mathbf{a} + \sin\theta \, \mathbf{b}$. In the same way $R(\mathbf{n}, \theta)\mathbf{b} = -\sin\theta \, \mathbf{a} + \cos\theta \, \mathbf{b}$. In the orthonormal basis $\mathbf{a}, \mathbf{b}, \mathbf{n}$ the matrix is the rotation by $\theta$ in the plane of $\mathbf{a}$ and $\mathbf{b}$, with the third axis fixed. So $R(\mathbf{n}, \theta) \in SO(3)$, and its trace is $1 + 2\cos\theta$.

::: lemma lem:smf-axis (Each rotation has an axis)
Each $A \in SO(3)$ equals $R(\mathbf{n}, \theta)$ for a unit vector $\mathbf{n}$ and an angle $\theta \in [0, \pi]$. The angle is determined by $\operatorname{tr} A = 1 + 2\cos\theta$. For $0 < \theta < \pi$ the axis $\mathbf{n}$ is determined by $A - A^{\mathsf T} = 2\sin\theta \, \hat{\mathbf{n}}$. For $\theta = \pi$ it is determined up to its sign by $A = 2\mathbf{n}\mathbf{n}^{\mathsf T} - I$, and for $\theta = 0$, $A = I$ for every $\mathbf{n}$.
:::

::: proof
First, $1$ is an eigenvalue of $A$. Indeed, with the rules of the [[determinant|determinant]],
$$ \det(A - I) = \det(A - A A^{\mathsf T}) = \det A \, \det(I - A^{\mathsf T}) = \det(I - A) = -\det(A - I) , $$
since $I - A$ is $3 \times 3$. So $\det(A - I) = 0$. Let $\mathbf{n}$ be a unit vector with $A\mathbf{n} = \mathbf{n}$. Then $A$ maps the plane $\mathbf{n}^\perp$ to itself, as it keeps inner products. In an orthonormal basis $\mathbf{a}, \mathbf{b} = \mathbf{n} \times \mathbf{a}$ of the plane its matrix is orthogonal with the determinant $\det A = 1$. So it is the matrix of a rotation of the plane by some angle $\theta \in (-\pi, \pi]$. If $\theta < 0$, replace $\mathbf{n}$ by $-\mathbf{n}$ and $\mathbf{b}$ by $-\mathbf{b}$, which changes $\theta$ to $-\theta$. Now $A$ and $R(\mathbf{n}, \theta)$ agree on the basis $\mathbf{a}, \mathbf{b}, \mathbf{n}$, so they are equal.

The trace gives $\cos\theta$, and so $\theta \in [0, \pi]$. From @eq:smf-rodrigues, $A - A^{\mathsf T} = 2\sin\theta \, K$, since $K$ is skew-symmetric and $K^2$ is symmetric. For $\theta = \pi$, $A = I + 2K^2$, and $K^2 = \mathbf{n}\mathbf{n}^{\mathsf T} - I$ because $K^2\mathbf{v} = \mathbf{n} \times (\mathbf{n} \times \mathbf{v}) = (\mathbf{n} \cdot \mathbf{v})\mathbf{n} - \mathbf{v}$. The matrix $\mathbf{n}\mathbf{n}^{\mathsf T}$ fixes $\mathbf{n}$ up to sign.
:::

## The ball of radius $\pi$

The lemma suggests a picture. Send the rotation $R(\mathbf{n}, \theta)$ to the vector $\theta\mathbf{n}$, of length $\theta \le \pi$. Each rotation of angle less than $\pi$ gets one point of the open ball of radius $\pi$, and each rotation of angle $\pi$ gets two opposite points of its boundary sphere.

::: proposition prop:smf-so3-ball (The rotation group as a ball)
Let $\bar B$ be the closed ball of radius $\pi$ in $\mathbb{R}^3$, and define $F \colon \bar B \to SO(3)$ by $F(\mathbf{v}) = R(\mathbf{v}/\lVert \mathbf{v} \rVert, \lVert \mathbf{v} \rVert)$ and $F(\mathbf{0}) = I$.

1. $F$ is continuous and onto, and $F(\mathbf{v}) = F(\mathbf{w})$ with $\mathbf{v} \ne \mathbf{w}$ exactly when $\lVert \mathbf{v} \rVert = \pi$ and $\mathbf{w} = -\mathbf{v}$.
2. $F$ gives a homeomorphism of the quotient $\bar B/{\sim}$, which glues each point of the boundary sphere to its opposite point, onto $SO(3)$.
3. $\bar B/{\sim}$ is homeomorphic to $\mathbb{R}P^3$. So $SO(3)$ is homeomorphic to $\mathbb{R}P^3$.
:::

::: proof
1. With $\mathbf{v} = \theta\mathbf{n}$, @eq:smf-rodrigues reads
$$ F(\mathbf{v}) = I + \frac{\sin \lVert \mathbf{v} \rVert}{\lVert \mathbf{v} \rVert} \, \hat{\mathbf{v}} + \frac{1 - \cos \lVert \mathbf{v} \rVert}{\lVert \mathbf{v} \rVert^2} \, \hat{\mathbf{v}}^2 . $$
The two coefficients extend to continuous functions at $\mathbf{v} = \mathbf{0}$, with the values $1$ and $1/2$. So $F$ is continuous. It is onto by @lem:smf-axis. If $F(\mathbf{v}) = F(\mathbf{w})$, the traces give $\lVert \mathbf{v} \rVert = \lVert \mathbf{w} \rVert$. When this common length is in $(0, \pi)$, the skew parts give $\mathbf{v}/\lVert \mathbf{v} \rVert = \mathbf{w}/\lVert \mathbf{w} \rVert$, so $\mathbf{v} = \mathbf{w}$. When it is $\pi$, the axes agree up to sign. And $R(\mathbf{n}, \pi) = 2\mathbf{n}\mathbf{n}^{\mathsf T} - I = R(-\mathbf{n}, \pi)$.

2. By part 1, $F$ is constant on the classes of $\sim$, so it gives a continuous bijection from $\bar B/{\sim}$ onto $SO(3)$. The quotient is compact, as an image of $\bar B$, and $SO(3)$ is Hausdorff. A continuous bijection from a compact space onto a Hausdorff space is a homeomorphism, by G1.

3. Let $G(\mathbf{v}) = \big( \sin(\lVert \mathbf{v} \rVert/2) \, \mathbf{v}/\lVert \mathbf{v} \rVert, \ \cos(\lVert \mathbf{v} \rVert/2) \big)$, with $G(\mathbf{0}) = (0, 0, 0, 1)$. It is a homeomorphism of $\bar B$ onto the closed upper hemisphere $\{ \mathbf{x} \in S^3 : x^4 \ge 0 \}$, with the inverse $\mathbf{x} \mapsto 2\arccos(x^4) \, (x^1, x^2, x^3)/\lVert (x^1, x^2, x^3) \rVert$, and $(0, 0, 0, 1) \mapsto \mathbf{0}$. For $\lVert \mathbf{v} \rVert = \pi$ it gives $G(-\mathbf{v}) = -G(\mathbf{v})$, a point of the equator $x^4 = 0$. Each line through $0$ in $\mathbb{R}^4$ meets the closed upper hemisphere in one point, or in two opposite points of the equator. So $\mathbb{R}P^3$ is the closed upper hemisphere with opposite points of the equator glued, as for $\mathbb{R}P^2$ in @sec:smf-four-examples. Through $G$, this is $\bar B/{\sim}$.
:::

@fig:smf-so3-ball shows the picture. Near a rotation of angle less than $\pi$, the open ball is a good chart. Near a rotation of angle $\pi$, a small neighbourhood is two half-balls at opposite ends of a diameter, glued along their flat faces through the centre of the ball. So the picture is not a chart there, and we need other charts.

::: figure fig:smf-so3-ball {fig=g4-smf-so3-ball width=0.55}
The rotation group as the closed ball of radius $\pi$. The centre is the identity $I$. The point $R_1$ is the rotation by $\pi/2$ about the vertical axis, and $R_2$ is the rotation by $2\pi/3$ about an axis toward the reader. The two ends of the dashed diameter are one rotation $R_3$, the rotation by $\pi$ about the first coordinate axis.
:::

The ball shows a fact that is hard to see from the matrices. Start at $I$ and move out along a diameter to the boundary. You arrive at the opposite end and move back to $I$. This loop of rotations, the turns about one axis by angles from $0$ to $2\pi$, cannot be shrunk to $I$ in $SO(3)$, while the same loop run twice can. This is the reason for the "belt trick" of physics, and Chapter 12 proves it by lifting loops through the double cover $S^3 \to SO(3)$.

## The Cayley charts

A rotation $A$ has the angle $\pi$ exactly when $-1$ is an eigenvalue, that is, when $\det(I + A) = 0$. Let $V = \{ A \in SO(3) : \det(I + A) \ne 0 \}$, the open set of the rotations of angle less than $\pi$.

::: proposition prop:smf-cayley (The Cayley chart)
The map $c(A) = \mathbf{w}$, where $\hat{\mathbf{w}} = (I - A)(I + A)^{-1}$, is a homeomorphism of $V$ onto $\mathbb{R}^3$, with the inverse $\mathbf{w} \mapsto (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1}$. For the rotation by $\theta < \pi$ about $\mathbf{n}$,
$$ c\big( R(\mathbf{n}, \theta) \big) = -\tan(\theta/2) \, \mathbf{n} . $$ {#eq:smf-cayley}
:::

::: proof
Let $A \in V$ and $S = (I - A)(I + A)^{-1}$. The matrices $I - A$ and $(I + A)^{-1}$ commute, since $I \pm A$ commute. With $A^{\mathsf T} = A^{-1}$,
$$ S^{\mathsf T} = (I + A^{-1})^{-1}(I - A^{-1}) = (I + A)^{-1} A \, A^{-1}(A - I) = -(I + A)^{-1}(I - A) = -S , $$
so $S$ is skew-symmetric and $c(A)$ is defined. Conversely, let $S$ be skew-symmetric. If $(I + S)\mathbf{x} = \mathbf{0}$, then $\mathbf{x} \cdot \mathbf{x} = -\mathbf{x} \cdot S\mathbf{x} = 0$, so $I + S$ is invertible. Let $A = (I - S)(I + S)^{-1}$. With the factors commuting and $S^{\mathsf T} = -S$,
$$ A^{\mathsf T} A = (I - S)^{-1}(I + S)(I - S)(I + S)^{-1} = I , \qquad \det A = \frac{\det(I - S)}{\det(I + S)} = \frac{\det (I + S)^{\mathsf T}}{\det(I + S)} = 1 . $$
Also $I + A = 2(I + S)^{-1}$ is invertible, so $A \in V$. The equation $A(I + S) = I - S$ is equivalent to $S(I + A) = I - A$. So the two maps are inverse to each other. Both are continuous, with entries that are quotients of polynomials with denominators that are not $0$.

For @eq:smf-cayley, use the basis $\mathbf{a}, \mathbf{b}, \mathbf{n}$ of the computation after @eq:smf-rodrigues. $A$ fixes $\mathbf{n}$, so $S\mathbf{n} = \mathbf{0}$. On the plane of $\mathbf{a}$ and $\mathbf{b}$, identified with $\mathbb{C}$ by $\mathbf{a} \mapsto 1$ and $\mathbf{b} \mapsto i$, $A$ is multiplication by $e^{i\theta}$, and $K = \hat{\mathbf{n}}$ is multiplication by $i$. So $S$ is multiplication by
$$ \frac{1 - e^{i\theta}}{1 + e^{i\theta}} = \frac{e^{-i\theta/2} - e^{i\theta/2}}{e^{-i\theta/2} + e^{i\theta/2}} = -i\tan(\theta/2) , $$
that is, $S = -\tan(\theta/2) \, K$.
:::

The chart stretches the open ball of radius $\pi$ onto all of $\mathbb{R}^3$. Along each ray it sends the length $\theta$ to $\tan(\theta/2)$, up to the sign: the rotation by $3$ radians goes to the distance $\tan 1.5 \approx 14.10$, and the rotation by $3.14$ radians to about $1256$. The rotations of angle $\pi$ have gone to infinity.

To cover all of $SO(3)$, we move the chart by the group. For $B \in SO(3)$ let $V_B = \{ A : B^{\mathsf T} A \in V \}$ and $c_B(A) = c(B^{\mathsf T} A)$.

::: theorem thm:smf-so3 (The rotation group is a smooth manifold)
The Cayley charts $(V_B, c_B)$, for $B \in SO(3)$, form a smooth atlas of $SO(3)$. The four charts with $B = I$ and $B = R(\mathbf{e}_i, \pi)$, $i = 1, 2, 3$, already cover $SO(3)$. So $SO(3)$ is a compact smooth manifold of dimension $3$.
:::

::: proof
The set $V_B$ is open, as the set where the continuous function $\det(I + B^{\mathsf T} A)$ is not $0$. The map $A \mapsto B^{\mathsf T} A$ is a homeomorphism of $SO(3)$ that sends $V_B$ onto $V$, so $c_B$ is a homeomorphism of $V_B$ onto $\mathbb{R}^3$. The transition map
$$ c_{B'} \circ c_B^{-1}(\mathbf{w}) = c\big( B'^{\mathsf T} B \, c^{-1}(\mathbf{w}) \big) $$
is built from products, sums and inverses of matrices whose entries are polynomials in $\mathbf{w}$, with determinants that are not $0$ on its domain. So it is smooth.

Let $A \in SO(3)$. If its angle is less than $\pi$, then $A \in V_I$. Otherwise $A = 2\mathbf{n}\mathbf{n}^{\mathsf T} - I$ by @lem:smf-axis. Choose $i$ with $n^i \ne 0$ and let $B = R(\mathbf{e}_i, \pi) = 2\mathbf{e}_i\mathbf{e}_i^{\mathsf T} - I$. Then
$$ \operatorname{tr}(B^{\mathsf T} A) = \operatorname{tr}\big( 4 (\mathbf{e}_i \cdot \mathbf{n}) \, \mathbf{e}_i\mathbf{n}^{\mathsf T} - 2\mathbf{e}_i\mathbf{e}_i^{\mathsf T} - 2\mathbf{n}\mathbf{n}^{\mathsf T} + I \big) = 4(n^i)^2 - 1 > -1 , $$
so $B^{\mathsf T} A$ has an angle less than $\pi$, and $A \in V_B$.
:::

Chapter 3 shows more: $SO(3)$ is a submanifold of $\mathbb{R}^9$, and this structure is the one of the theorem. Chapter 12 makes $SO(3)$ the first example of a Lie group.

## Computing with rotations

The package `examples/G4/atlas` turns these formulas into code. The axis and the angle come from the trace and the skew part of $A$, except near the angle $\pi$, where the skew part is near $0$ and the matrix $A + I = 2\mathbf{n}\mathbf{n}^{\mathsf T}$ gives the axis instead.

::: algorithm alg:smf-axis-angle (Axis and angle of a rotation)
Input: a rotation $A \in SO(3)$.

1. Set $\theta = \arccos\big( (\operatorname{tr} A - 1)/2 \big)$, with the argument clipped to $[-1, 1]$. If $\theta$ is $0$ up to rounding, return $\mathbf{0}$.
2. If $\theta$ is not near $\pi$, let $\mathbf{w}$ be the vector of the skew part $(A - A^{\mathsf T})/2$, and set $\mathbf{n} = \mathbf{w}/\sin\theta$.
3. Otherwise, let $\mathbf{n}$ be the longest column of $A + I$, normalized. Replace $\mathbf{n}$ by $-\mathbf{n}$ if its first nonzero entry is negative, to pick one of the two glued points.
4. Return the point $\theta\mathbf{n}$ of the ball of radius $\pi$.
:::

```go file=examples/G4/atlas/rotation.go region=axisangle
// Identity returns the 3 by 3 identity matrix.
func Identity() Mat3 { return Mat3{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}} }

// Hat returns the skew-symmetric matrix K of the vector w, with K v = w x v.
func Hat(w Vec3) Mat3 {
    return Mat3{{0, -w[2], w[1]}, {w[2], 0, -w[0]}, {-w[1], w[0], 0}}
}

// Vee returns the vector w of a skew-symmetric matrix K = Hat(w), from the part K - K^T of any matrix K.
func Vee(k Mat3) Vec3 {
    return Vec3{(k[2][1] - k[1][2]) / 2, (k[0][2] - k[2][0]) / 2, (k[1][0] - k[0][1]) / 2}
}

// Mul returns the product a b.
func Mul(a, b Mat3) (c Mat3) {
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            for k := 0; k < 3; k++ {
                c[i][j] += a[i][k] * b[k][j]
            }
        }
    }
    return c
}

// Add returns a + s b.
func Add(a Mat3, s float64, b Mat3) (c Mat3) {
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            c[i][j] = a[i][j] + s*b[i][j]
        }
    }
    return c
}

// Rotation returns the rotation by the angle theta about the unit vector n, by the formula of Rodrigues
// R = I + sin(theta) K + (1 - cos(theta)) K^2 with K = Hat(n).
func Rotation(n Vec3, theta float64) Mat3 {
    k := Hat(n)
    return Add(Add(Identity(), math.Sin(theta), k), 1-math.Cos(theta), Mul(k, k))
}

// Ball returns the point theta n of the closed ball of radius pi for a rotation R of SO(3): the angle theta in
// [0, pi] from the trace, and the axis n from the skew part of R, or from R + I when theta = pi. At theta = pi the two
// points pi n and -pi n give the same rotation; Ball returns the one whose first nonzero entry is positive.
func Ball(r Mat3) Vec3 {
    c := (r[0][0] + r[1][1] + r[2][2] - 1) / 2
    c = math.Max(-1, math.Min(1, c))
    theta := math.Acos(c)
    if theta < 1e-12 {
        return Vec3{}
    }
    var n Vec3
    if math.Pi-theta > 1e-6 {
        w := Vee(r)
        s := math.Sin(theta)
        n = Vec3{w[0] / s, w[1] / s, w[2] / s}
    } else {
        // R + I = 2 n n^T at the angle pi: take the column of largest length.
        best := -1.0
        for j := 0; j < 3; j++ {
            col := Vec3{r[0][j], r[1][j], r[2][j]}
            col[j]++
            if l := math.Sqrt(col[0]*col[0] + col[1]*col[1] + col[2]*col[2]); l > best {
                best = l
                n = Vec3{col[0] / l, col[1] / l, col[2] / l}
            }
        }
        n = canonical(n)
    }
    l := math.Sqrt(n[0]*n[0] + n[1]*n[1] + n[2]*n[2])
    return Vec3{theta * n[0] / l, theta * n[1] / l, theta * n[2] / l}
}

// canonical returns n or -n, whichever has its first entry that is not zero positive.
func canonical(n Vec3) Vec3 {
    for _, x := range n {
        if math.Abs(x) > 1e-12 {
            if x < 0 {
                return Vec3{-n[0], -n[1], -n[2]}
            }
            return n
        }
    }
    return n
}

// FromBall returns the rotation of the point v of the ball of radius pi: the angle |v| about the axis v/|v|.
func FromBall(v Vec3) Mat3 {
    t := math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
    if t == 0 {
        return Identity()
    }
    return Rotation(Vec3{v[0] / t, v[1] / t, v[2] / t}, t)
}
```

The tests check that $F$ undoes the algorithm at random points of the ball, and that at the angle $\pi$ the two points $\pm\pi\mathbf{n}$ give the one matrix $2\mathbf{n}\mathbf{n}^{\mathsf T} - I$. The Cayley chart and its inverse are a few lines more. The tests check @eq:smf-cayley at $1000$ random rotations. For example, the rotation by $\pi/2$ about the $z$-axis has the Cayley vector $(0, 0, -1)$.

```go file=examples/G4/atlas/rotation.go region=cayley
// Inverse returns the inverse of a, by the adjugate, and its determinant.
func Inverse(a Mat3) (Mat3, float64) {
    var adj Mat3
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            i1, i2 := (j+1)%3, (j+2)%3
            j1, j2 := (i+1)%3, (i+2)%3
            adj[i][j] = a[i1][j1]*a[i2][j2] - a[i1][j2]*a[i2][j1]
        }
    }
    det := a[0][0]*adj[0][0] + a[0][1]*adj[1][0] + a[0][2]*adj[2][0]
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            adj[i][j] /= det
        }
    }
    return adj, det
}

// Cayley returns the Cayley chart of a rotation A of angle less than pi: the vector of the skew-symmetric matrix
// (I - A)(I + A)^{-1}. It equals -tan(theta/2) n for the rotation by theta about n.
func Cayley(a Mat3) Vec3 {
    inv, _ := Inverse(Add(Identity(), 1, a))
    return Vee(Mul(Add(Identity(), -1, a), inv))
}

// CayleyInv returns the rotation (I - S)(I + S)^{-1} of the skew-symmetric matrix S = Hat(w), the inverse of the
// Cayley chart. It is defined for every w in R^3.
func CayleyInv(w Vec3) Mat3 {
    s := Hat(w)
    inv, _ := Inverse(Add(Identity(), 1, s))
    return Mul(Add(Identity(), -1, s), inv)
}

// Dist returns the largest entry of |a - b|.
func Dist(a, b Mat3) float64 {
    d := 0.0
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            d = math.Max(d, math.Abs(a[i][j]-b[i][j]))
        }
    }
    return d
}
```

::: check chk:smf-rotations
1. Find the angle and the axis of the rotation $A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$.
2. Which point of the ball of radius $\pi$ is the rotation $\mathrm{diag}(-1, -1, 1)$?
3. Find the Cayley vector of the rotation by $\pi/2$ about the $x$-axis.
:::
