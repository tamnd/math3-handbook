---
title: Hyperbolic geometry by computer
---

In the hyperboloid model a point is a vector of three numbers, a line is its unit normal, and an isometry is a $3 \times 3$ matrix. The package examples/G2/hyper computes with them in floating point, and Chapters 11 and 12 use it again.

## Distance with full accuracy

The formula $d = \operatorname{arcosh}(-\langle x, y \rangle)$ loses half the digits for close points: near $1$, $\operatorname{arcosh} t \approx \sqrt{2(t - 1)}$, so a rounding error of $10^{-16}$ in $t$ gives an error of $10^{-8}$ in $d$. The program uses the identity from the proof of @lem:hyb-swap:
$$\langle x - y, x - y \rangle = 2 (\cosh d - 1) = 4 \sinh^2 \frac{d}{2}, \qquad d = 2 \operatorname{arsinh} \frac{\sqrt{\langle x - y, x - y \rangle}}{2}.$$
The difference $x - y$ keeps full relative accuracy, and so does $d$. The listing also holds the reflection of @def:hyb-reflection and the normal of @lem:hyb-swap.

```go file=examples/G2/hyper/hyper.go region=reflection
// Form returns the Lorentz form <x, y> = x1 y1 + x2 y2 - x3 y3.
func Form(x, y Vec) float64 {
    return x[0]*y[0] + x[1]*y[1] - x[2]*y[2]
}

// Dist returns the distance of two points of the hyperboloid. It is
// arcosh(-<x, y>), computed as 2 arsinh(|x - y|/2) with |v|^2 = <v, v>,
// which keeps full accuracy when x and y are close.
func Dist(x, y Vec) float64 {
    d := Add(x, Scale(-1, y))
    return 2 * math.Asinh(math.Sqrt(math.Max(0, Form(d, d)))/2)
}

// Reflection returns the matrix of x -> x - 2 <x, n> n, the reflection in
// the line with the spacelike unit normal n.
func Reflection(n Vec) Mat {
    var r Mat
    jn := Vec{n[0], n[1], -n[2]} // <x, n> = jn . x
    for i := range 3 {
        for j := range 3 {
            r[i][j] = -2 * n[i] * jn[j]
        }
        r[i][i]++
    }
    return r
}

// Bisector returns the unit normal of the reflection that swaps the
// distinct points x and y: the vector x - y scaled to <n, n> = 1.
func Bisector(x, y Vec) Vec {
    d := Add(x, Scale(-1, y))
    return Scale(1/math.Sqrt(Form(d, d)), d)
}
```

## Three reflections

The proof of @thm:hyb-three-reflections becomes the following steps.

::: algorithm alg:hyb-decompose (An isometry as reflections)
1. given $A$ in $\mathrm{O}^+(2,1)$, compute $p = A e_3$
2. if $p \ne e_3$, let $n_1 = (p - e_3) / \sqrt{\langle p - e_3, p - e_3 \rangle}$ and replace $A$ by $r_{n_1} A$, which fixes $e_3$
3. read the $2 \times 2$ block $Q$ in the upper left corner of $A$
4. if $\det Q < 0$, $Q$ is the reflection in the line at the angle $t$, where $2t$ is the angle of the first column of $Q$; add the normal $(-\sin t, \cos t, 0)$
5. otherwise $Q$ is a rotation by an angle $t$; if $t \ne 0$, add the normals $(-\sin(t/2), \cos(t/2), 0)$ and $(0, 1, 0)$
:::

The normals of step 5 belong to the lines at the angles $t / 2$ and $0$, whose reflections compose to a rotation by $t$ (@prop:hyb-two-reflections).

```go file=examples/G2/hyper/hyper.go region=decompose
// Decompose returns at most three unit normals n1, ..., nk such that
// A = R(n1) ... R(nk), for A in O+(2,1) and R = Reflection.
func Decompose(a Mat, tol float64) []Vec {
    var ns []Vec
    p := a.Apply(Origin)
    if Dist(p, Origin) > tol {
        n := Bisector(p, Origin) // R(n) swaps p and the origin
        ns = append(ns, n)
        a = Mul(Reflection(n), a) // now a fixes the origin
    }
    // a acts on the plane x3 = 0 by the 2 by 2 block q.
    q00, q01, q10 := a[0][0], a[0][1], a[1][0]
    if q00*a[1][1]-q01*q10 < 0 { // one reflection
        t := math.Atan2(q10, q00) / 2 // the mirror is at the angle t
        return append(ns, Vec{-math.Sin(t), math.Cos(t), 0})
    }
    t := math.Atan2(q10, q00) // a rotation by t
    if math.Abs(t) > tol {
        ns = append(ns, Vec{-math.Sin(t / 2), math.Cos(t / 2), 0}, Vec{0, 1, 0})
    }
    return ns
}
```

## Classify and solve

::: algorithm alg:hyb-classify (The kind of an isometry)
1. given $A$ in $\mathrm{O}^+(2,1)$ and a tolerance $\varepsilon$, compute $\det A$ and $\operatorname{tr} A$
2. if $\det A < 0$, report that $A$ reverses orientation
3. if $\operatorname{tr} A < 3 - \varepsilon$, report elliptic; if $\operatorname{tr} A > 3 + \varepsilon$, report a translation
4. otherwise report the identity if $A$ is within $\varepsilon$ of $I$, and parabolic if not
:::

This is @thm:hyb-classification. Rounding moves the trace of a parabolic matrix off $3$, so the test needs a tolerance.

::: algorithm alg:hyb-solve (Solve a triangle from its sides)
1. given the sides $a$, $b$, $c$ of a triangle, compute $\cos \alpha = (\cosh b \cosh c - \cosh a) / (\sinh b \sinh c)$
2. clamp the value to $[-1, 1]$ and take $\arccos$
3. do the same for $\beta$ and $\gamma$ with the sides permuted
:::

The function Solve follows @thm:hyb-law-cosines. For the sides $1$, $1.5$ and $2$ it gives the angles $0.3295$, $0.6264$ and $1.6237$, with the defect $0.5620$.

The tests check the functions to $10^{-12}$. They check that each reflection lies in the group, has the determinant $-1$, and swaps the points it was built from. For $1000$ random isometries they multiply the reflections of Decompose and compare with the matrix. For random triangles they place the vertices, measure the angles, and compare with Solve, the law of sines and @thm:hyb-angle-sum.

::: check chk:hyb-compute
1. Find the normal that step 2 of @alg:hyb-decompose gives for $A = B_2$.
2. What does @alg:hyb-classify report for the matrix $J$ times $-1$, that is $\operatorname{diag}(-1, -1, 1)$?
3. Why does the program not compute the distance as $\operatorname{arcosh}(-\langle x, y \rangle)$?
:::
