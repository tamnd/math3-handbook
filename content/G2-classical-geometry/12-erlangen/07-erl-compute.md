---
title: Reflections by computer
---

The package examples/G2/erlangen turns the proofs of this chapter into programs. It uses the vectors and matrices of the package hyper of Chapter 10. A diagonal form is a list of numbers, a reflection is a matrix, and an isometry of each of the three planes is a $3 \times 3$ matrix.

## Reflections of a diagonal form

For a diagonal form $B = \operatorname{diag}(d_1, \ldots, d_n)$ step 3 of @alg:erl-form-reflection has the entries $\delta_{ij} - 2 v_i d_j v_j / q$. The function Decompose follows the shorter proof in @sec:erl-beyond: for $i = n, \ldots, 1$ it reflects the image of $e_i$ back to $e_i$. It needs a form of the signature $(n, 0)$ or $(n - 1, 1)$, with the negative entry last, so that each vector $v$ it reflects in is anisotropic.

```go file=examples/G2/erlangen/erlangen.go region=form
// A Form is the diagonal form B(x, y) = d1 x1 y1 + ... + dn xn yn.
type Form []float64

// Apply returns B(x, y).
func (b Form) Apply(x, y []float64) float64 {
    s := 0.0
    for i, d := range b {
        s += d * x[i] * y[i]
    }
    return s
}

// Reflection returns the matrix of r_v(x) = x - 2 B(x, v)/B(v, v) v, the
// reflection of B in a vector v with B(v, v) != 0.
func (b Form) Reflection(v []float64) [][]float64 {
    n, q := len(b), b.Apply(v, v)
    r := make([][]float64, n)
    for i := range n {
        r[i] = make([]float64, n)
        for j := range n {
            r[i][j] = -2 * v[i] * b[j] * v[j] / q
        }
        r[i][i]++
    }
    return r
}
```

```go file=examples/G2/erlangen/erlangen.go region=cartan
// Decompose returns vectors v1, ..., vk with k <= n and A = r_v1 ... r_vk,
// for A in O(B). At most one entry of B may be negative, and it must be the
// last. Step i makes the product fix e_i, for i = n, ..., 1.
func (b Form) Decompose(a [][]float64, tol float64) [][]float64 {
    n := len(b)
    var vs [][]float64
    for i := n - 1; i >= 0; i-- {
        v := make([]float64, n) // v = A e_i - e_i
        for k := range n {
            v[k] = a[k][i]
        }
        v[i]--
        if norm(v) <= tol {
            continue // A fixes e_i already
        }
        vs = append(vs, v)
        a = mul(b.Reflection(v), a) // r_v maps A e_i to e_i
    }
    return vs
}
```

The test for $A$ fixing $e_i$ compares $v$ with a tolerance. For $\mathrm{O}(B)$ with $B$ indefinite the group is not compact, and an element with entries near $1000$ loses six digits to rounding. The tests use elements with entries at most $30$.

## One algorithm for three planes

::: algorithm alg:erl-three-reflections (An isometry of a plane as reflections)
1. given $\varepsilon$ in $\{1, 0, -1\}$ and the matrix $A$ of an isometry of $S^2$, $\mathrm{E}^2$ or $\mathbf{H}^2$, compute $w = A e_3$
2. if $w \ne e_3$, let $m = (w_1, w_2, \varepsilon (w_3 - 1))$; if $w_3 > 0$, replace $m_3$ by $-(w_1^2 + w_2^2)/(1 + w_3)$; add $m$ and replace $A$ by $r_m A$, which fixes $e_3$
3. read the $2 \times 2$ block $Q$ in the upper left corner of $A$
4. if $\det Q < 0$, add the covector $(-\sin t, \cos t, 0)$, where $2t$ is the angle of the first column of $Q$
5. otherwise $Q$ is a rotation by an angle $t$; if $t \ne 0$, add $(-\sin(t/2), \cos(t/2), 0)$ and $(0, 1, 0)$
:::

This is the proof of @thm:erl-three-reflections, with the formula $(\ast)$ of @sec:erl-three-reflections in step 2. For $w$ near $e_3$ the difference $w_3 - 1$ loses digits, and $(\ast)$ does not. For $\varepsilon = 1$ and $w = -e_3$ the formula $(\ast)$ divides by zero, and step 2 keeps $m = (0, 0, -2)$. Steps 3 to 5 are the steps of @alg:hyb-decompose, since the three planes have the same stabilizer.

```go file=examples/G2/erlangen/erlangen.go region=chart
// Reflect returns the matrix I - 2 (J m) m^T / (m^T J m), J = diag(1, 1, e).
// For e = 1 or e = -1 it is the reflection of the form diag(1, 1, e) in the
// vector J m. For e = 0 it is the reflection of the chart x3 = 1 in the line
// m1 u1 + m2 u2 + m3 = 0. In each case it fixes the plane m . x = 0.
func Reflect(e float64, m Vec) Mat {
    jm := Vec{m[0], m[1], e * m[2]}
    q := m[0]*jm[0] + m[1]*jm[1] + m[2]*jm[2]
    var r Mat
    for i := range 3 {
        for j := range 3 {
            r[i][j] = -2 * jm[i] * m[j] / q
        }
        r[i][i]++
    }
    return r
}

// Decompose returns at most three covectors m1, ..., mk with
// A = Reflect(e, m1) ... Reflect(e, mk). A is in O(3) for e = 1, in
// O+(2,1) for e = -1, and the matrix [[Q, t], [0, 1]] of the motion
// u -> Q u + t of the plane for e = 0.
func Decompose(e float64, a Mat, tol float64) []Vec {
    var ms []Vec
    w := a.Apply(hyper.Origin) // the image of the base point e3
    if math.Hypot(w[0], w[1]) > tol || w[2] < 0 {
        m := Vec{w[0], w[1], e * (w[2] - 1)} // J(w - e3)
        // For w3 > 0 the same value, without cancellation:
        if w[2] > 0 {
            m[2] = -(w[0]*w[0] + w[1]*w[1]) / (1 + w[2])
        }
        ms = append(ms, m)
        a = hyper.Mul(Reflect(e, m), a) // now a fixes e3
    }
    // a is diag(Q, 1) with Q in O(2): one or two lines through e3.
    q00, q01, q10 := a[0][0], a[0][1], a[1][0]
    if q00*a[1][1]-q01*q10 < 0 { // Q is the reflection in the line at angle t
        t := math.Atan2(q10, q00) / 2
        return append(ms, Vec{-math.Sin(t), math.Cos(t), 0})
    }
    if t := math.Atan2(q10, q00); math.Abs(t) > tol { // Q is a rotation by t
        ms = append(ms, Vec{-math.Sin(t / 2), math.Cos(t / 2), 0}, Vec{0, 1, 0})
    }
    return ms
}
```

## The Klein distance

KleinDist follows @def:erl-cayley-klein-distance. The line through $p$ and $q$ is $p + s (q - p)$, so $P$, $Q$ have $s = 0, 1$, and the ends $A$, $B$ of the chord are the roots $a < 0 < 1 < b$ of a quadratic equation. The program computes the root of larger size with the usual formula and the other from the product $a b$ of the roots, to avoid cancellation. By @lem:pmap-cross-ratio-coordinates the cross ratio is a ratio of the differences of the parameters.

```go file=examples/G2/erlangen/erlangen.go region=klein
// KleinDist returns the distance of the points p and q of the open unit
// disc in the Klein model: half of |log (A, B; P, Q)|, where A and B are the
// ends of the chord through p and q.
func KleinDist(p, q [2]float64) float64 {
    d := [2]float64{q[0] - p[0], q[1] - p[1]}
    dd := d[0]*d[0] + d[1]*d[1]
    if dd == 0 {
        return 0
    }
    // p + s d lies on the unit circle when dd s^2 + 2 pd s + pp - 1 = 0.
    pd, pp := p[0]*d[0]+p[1]*d[1], p[0]*p[0]+p[1]*p[1]
    root := math.Sqrt(pd*pd - dd*(pp-1))
    var a, b float64 // the roots, a < 0 < 1 < b, with a b = (pp - 1)/dd
    if pd >= 0 {
        a = (-pd - root) / dd
        b = (pp - 1) / (dd * a)
    } else {
        b = (-pd + root) / dd
        a = (pp - 1) / (dd * b)
    }
    // The cross ratio (A, B; P, Q) in the coordinate s, where P is 0, Q is 1.
    cr := (0 - a) * (1 - b) / ((0 - b) * (1 - a))
    return math.Abs(math.Log(cr)) / 2
}
```

The tests check each claim of the chapter to $10^{-9}$. For the forms $\operatorname{diag}(1, 1, 1)$, $\operatorname{diag}(1, 1, -1)$ and three forms of dimension $4$ and $5$, each reflection lies in $\mathrm{O}(B)$, has the square $I$, sends $v$ to $-v$ and fixes $v^{\perp}$, and @lem:erl-reflection-moves-vector holds. For at least $300$ random elements of each group Decompose gives at most $n$ vectors whose reflections multiply back to the element, and $-I$ needs exactly $n$. For $1000$ random isometries of each plane the second Decompose gives at most three covectors, and the antipodal map needs three. KleinDist agrees with the distance of the package hyper on the lifts of the points, and $d_K(0, \tfrac12) = \tfrac12 \log 3$.

::: check chk:erl-compute
1. What does @alg:erl-three-reflections give for $\varepsilon = 0$ and the translation by $(0, 2)$?
2. Why must the negative entry of the form be last for the function Decompose of a Form?
3. For $p = (0, 0)$ and $q = (\tfrac12, 0)$, find the roots $a$ and $b$ that KleinDist computes.
:::
