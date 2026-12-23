---
title: Computing in a Hadamard manifold
---

In $\mathbb{H}^2$ all distances have closed formulas. We use the hyperboloid with the form $\langle p, q \rangle_L = p_1 q_1 + p_2 q_2 - p_3 q_3$ and $\cosh d(p, q) = -\langle p, q \rangle_L$ (@ex:rmet-hyperbolic-distance). For close points this formula loses all digits, because $\cosh d - 1 \approx \frac{1}{2} d^2$. The form of the difference is better: $\langle p - q, p - q \rangle_L = 2 \cosh d - 2 = 4 \sinh^2 \frac{d}{2}$.

## Triangles

Put $z = (0, 0, 1)$, and let $x$ and $y$ be at the distances $a$ and $b$ with the angle $\gamma$ between them. Then $-\langle x, y \rangle_L$ is
$$ \cosh c = \cosh a \cosh b - \sinh a \sinh b \cos \gamma . $$ {#eq:chad-law}
Subtract $\cosh(a - b)$ on both sides and use $\cosh u - 1 = 2 \sinh^2 \frac{u}{2}$ and $1 - \cos \gamma = 2 \sin^2 \frac{\gamma}{2}$. The result has only positive terms:
$$ \sinh^2 \tfrac{c}{2} = \sinh^2 \tfrac{a - b}{2} + \sinh a \sinh b \sin^2 \tfrac{\gamma}{2} . $$ {#eq:chad-half}
For the angle let $s = \frac{1}{2}(a + b + c)$. From @eq:chad-law we get $2 \sin^2 \frac{\gamma}{2} \sinh a \sinh b = \cosh c - \cosh(a - b) = 2 \sinh(s - a) \sinh(s - b)$. In the same way $2 \cos^2 \frac{\gamma}{2} \sinh a \sinh b = \cosh(a + b) - \cosh c = 2 \sinh s \sinh(s - c)$. The quotient is
$$ \tan^2 \tfrac{\gamma}{2} = \frac{\sinh(s - a) \sinh(s - b)}{\sinh s \sinh(s - c)} . $$ {#eq:chad-tangent}
In the plane the same formula holds without the letters $\sinh$.

::: algorithm alg:chad-triangle (Hyperbolic triangle)
Input: two sides $a, b > 0$ and the angle $\gamma \in (0, \pi)$ between them.

1. Compute $c$ from @eq:chad-half.
2. Compute the other two angles from @eq:chad-tangent, with the letters exchanged.
3. For the comparison triangle, use the plane form of @eq:chad-tangent with the same $a, b, c$.
:::

```go file=examples/G8/hadamard/hadamard.go region=triangle
// ThirdSide returns the side opposite the angle gamma between the sides a and b.
func ThirdSide(a, b, gamma float64) float64 {
    u, v := math.Sinh((a-b)/2), math.Sin(gamma/2)
    return 2 * math.Asinh(math.Sqrt(u*u+math.Sinh(a)*math.Sinh(b)*v*v))
}

// Angles returns the angles opposite the sides a, b, c, which satisfy the strict triangle inequalities. With f = sinh
// they belong to the hyperbolic triangle, and with f(x) = x to the plane triangle.
func Angles(f func(float64) float64, a, b, c float64) [3]float64 {
    s := (a + b + c) / 2
    fs, fa, fb, fc := f(s), f(s-a), f(s-b), f(s-c)
    half := func(x, y, z float64) float64 { return 2 * math.Atan(math.Sqrt(y*z/(fs*x))) }
    return [3]float64{half(fa, fb, fc), half(fb, fc, fa), half(fc, fa, fb)}
}
```

For $a = b = 1$ and $\gamma = 60°$ the program gives $c = 1.11633$. A test takes $1000$ random triples of points, leaves out $16$ that lie almost on a geodesic, and takes ten chords in each other triangle. It checks that no angle and no chord is larger than in the comparison triangle.

## The centre of a finite set

The centre of @prop:chad-ball is the point where the largest distance is least. The function $F$ is not smooth, but a simple rule converges: go towards a farthest point, with smaller and smaller steps.

::: algorithm alg:chad-centre (Farthest point rule)
Input: a finite set $A \subset H$ that is not empty, a point $c_1 \in H$, and an error $\varepsilon > 0$.

1. Let $R$ be the largest distance from $c_1$ to a point of $A$.
2. For $i = 1, 2, \dots$ find a farthest point $a_i$ of $A$ from $c_i$. Let $c_{i+1}$ be the point at the fraction $\frac{1}{i + 1}$ of the geodesic from $c_i$ to $a_i$.
3. Stop as soon as $i \ge (R/\varepsilon)^2$, and return $c_i$.
:::

::: proposition prop:chad-rate (The error)
Let $c$ be the centre and $r$ the radius of $A$. The points of @alg:chad-centre satisfy
$$ d(c_i, c)^2 \le \frac{d(c_1, c)^2 + (i - 1) r^2}{i^2} . $$ {#eq:chad-rate}
So the returned point has $d(c_i, c) \le \varepsilon$. If $c_1 \in A$, then $d(c_i, c)^2 \le r^2/i$.
:::

::: proof
Let $e_i = d(c_i, c)$ and $t = \frac{1}{i + 1}$. We have $d(c, a_i) \le r$, and $d(c_i, a_i)^2 = F(c_i) \ge r^2 + e_i^2$ by @eq:chad-centre. So @eq:chad-cat0 for the point $c$ and the geodesic from $c_i$ to $a_i$ gives
$$ e_{i+1}^2 \le (1 - t) e_i^2 + t r^2 - t(1 - t)(r^2 + e_i^2) = (1 - t)^2 e_i^2 + t^2 r^2 . $$
Multiply by $(i + 1)^2$. Then $(i + 1)^2 e_{i+1}^2 \le i^2 e_i^2 + r^2$, and the sum over $i$ is @eq:chad-rate. By @eq:chad-centre $r^2 + e_1^2 \le F(c_1) = R^2$. So $e_i^2 \le \frac{R^2}{i}$, which is at most $\varepsilon^2$ at the stop. If $c_1 \in A$, then $e_1 \le r$.
:::

```go file=examples/G8/hadamard/hadamard.go region=walk
// Farthest returns the index of a point of A with the greatest distance from c, and this distance.
func Farthest(A []Point, c Point) (k int, r float64) {
    for i, a := range A {
        if d := Dist(c, a); d > r {
            k, r = i, d
        }
    }
    return k, r
}

// Walk returns c and the next n steps of the farthest point rule for A. The step i goes the
// fraction 1/(i+1) of the way to a farthest point of A.
func Walk(A []Point, c Point, n int) []Point {
    out := []Point{c}
    for i := 1; i <= n; i++ {
        k, _ := Farthest(A, c)
        c = Along(c, A[k], 1/float64(i+1))
        out = append(out, c)
    }
    return out
}
```

The rule needs only distances and geodesics, so it works in each Hadamard manifold for which these are known. For the error $\varepsilon$ it takes about $(R/\varepsilon)^2$ steps. `Walk` gets the number of steps as input. In @fig:chad-centre (b) the true error is far below the bound, but it still falls slowly. In $\mathbb{H}^2$ there is also a finite method.

::: proposition prop:chad-support (Points that fix the ball)
Let $A \subset \mathbb{H}^2$ be finite with at least two points. Then two or three points of $A$ have the same smallest ball as $A$.
:::

::: proof
Let $c$ be the centre and $r > 0$ the radius. For each $a \in A$ with $d(c, a) = r$ let $u_a$ be the unit vector at $c$ that points to $a$. Suppose that $0$ is not in the convex hull of these vectors, and let $w \ne 0$ be the point of the hull nearest to $0$. By @eq:chad-projection in $T_c\mathbb{H}^2$ we have $|u_a|^2 \ge |w|^2 + |w - u_a|^2$, so $\langle w, u_a \rangle \ge |w|^2 > 0$ for all of them. By the first variation the distances to these points decrease if $c$ moves in the direction $w$, and the other points stay at distances less than $r$. This contradicts the choice of $c$.

So $0$ is in the convex hull. This hull is a segment or a polygon with corners among the vectors $u_a$. A polygon can be cut into triangles with the same corners. So $0$ is a combination of two or three of the vectors with positive coefficients. One vector is not enough, since $|u_a| = 1$. Let $S$ be the set of these two or three points. For $z \ne c$ let $w = \exp_c^{-1}(z)$. Some $a \in S$ has $\langle w, u_a \rangle \le 0$, and then $d(z, a)^2 \ge d(z, c)^2 + r^2 > r^2$ by @thm:chad-cosine. So $c$ is also the centre of $S$, with the same radius.
:::

For two points the centre is the middle, which is $p + q$ divided by its length. The centre $x$ of three points $p, q, s$ on the boundary has $\langle x, p \rangle_L = \langle x, q \rangle_L = \langle x, s \rangle_L$. So $x$ is a multiple of the vector that is orthogonal to $p - q$ and $p - s$ for the form $\langle , \rangle_L$. The function `Ball` of the package starts with a set $S$ of one point of $A$. In each round it adds to $S$ a farthest point of $A$ from the centre of $S$, and it then keeps the two or three points that fix the ball. The old ball does not contain the new point, so the radius grows in each round. Hence no set $S$ comes back, and the method stops. @exr:chad-hundred-centres compares it with @alg:chad-centre.

::: check chk:chad-computing
1. What happens to $\gamma$ in @eq:chad-tangent if $c$ tends to $a + b$?
2. How many steps does @alg:chad-centre take for $R = 1$ and $\varepsilon = 0.01$?
3. Let $A$ have two points, and let $c_1$ be one of them. Is $c_2$ the centre? Is $c_3$?
:::
