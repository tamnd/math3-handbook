---
title: Isometries by computer
---

A program can store an isometry as the pair $(A, b)$ of @thm:ipl-affine. With floating point numbers, a test such as $A = I$ is spoilt by rounding. We use exact rational numbers instead, the type `big.Rat` of Go. Many isometries have rational data. The reflection that swaps two rational points has a rational matrix, by the formula of @def:ipl-reflection. So does the rotation matrix with $\cos\theta = 3/5$ and $\sin\theta = 4/5$, and each other one from a Pythagorean triple. A product of such maps is again rational.

The package `examples/G2/isom` has a type `Isometry` with fields `A` and `B`, and the functions `Compose`, `Reflect` and `Bisector`. The call `Reflect(p, n)` gives the reflection in the line through `p` with normal vector `n`, and `Bisector(p, q)` gives the reflection that swaps `p` and `q`.

::: algorithm alg:ipl-classify (The type of an isometry)
Input: an isometry $f(x) = Ax + b$ with $A$ in $O(2)$. Output: its type in @thm:ipl-chasles.

1. If $\det A = 1$: return the rotation if $A \ne I$, the identity if $b = 0$, and the translation otherwise.
2. If $\det A = -1$: return the reflection if $Ab + b = 0$, and the glide reflection otherwise.
:::

Step 2 uses the square of $f$. For an opposite $f$ the matrix $A$ is some $S_\varphi$, and $S_\varphi^2 = I$, so $f(f(x)) = x + (Ab + b)$. The square of a reflection is the identity, and the square of a glide reflection with vector $\mathbf{v}$ is $\tau_{2\mathbf{v}}$, which is not.

```go file=examples/G2/isom/isom.go region=classify
// Classify returns the type of the isometry f, by the theorem of Chasles.
func Classify(f Isometry) Kind {
    if f.A.Det().Sign() > 0 {
        switch {
        case !f.A.IsIdentity():
            return Rotation
        case f.B.IsZero():
            return Identity
        default:
            return Translation
        }
    }
    // f f is the translation by A B + B. It is the identity exactly
    // when f is a reflection.
    if f.A.Apply(f.B).Add(f.B).IsZero() {
        return Reflection
    }
    return Glide
}
```

The second algorithm follows the proof of @thm:ipl-three-reflections with the points $O$, $\mathbf{e}_1$ and $\mathbf{e}_2$.

::: algorithm alg:ipl-decompose (Reflections for an isometry)
Input: an isometry $f$. Output: reflections $r_1, \ldots, r_k$ with $k \le 3$ and $f = r_1 r_2 \cdots r_k$.

1. Let $g = f$ and the list be empty.
2. For $p = O$, $\mathbf{e}_1$, $\mathbf{e}_2$ in turn: if $g(p) \ne p$, let $r$ be the reflection that swaps $g(p)$ and $p$, append $r$ to the list, and replace $g$ by $rg$.
3. Return the list.
:::

```go file=examples/G2/isom/isom.go region=decompose
// Decompose returns reflections r1, ..., rk with k <= 3 and f = r1 r2 ... rk.
// Each step makes one more of the points O, E1, E2 fixed, as in the proof of
// the three reflections theorem.
func Decompose(f Isometry) []Isometry {
    var rs []Isometry
    g := f
    for _, p := range []Vec{V(0, 0), V(1, 0), V(0, 1)} {
        q := g.Apply(p)
        if !q.Equal(p) {
            r := Bisector(q, p)
            rs = append(rs, r)
            g = Compose(r, g)
        }
    }
    return rs
}
```

The list is as short as possible. If $f$ is a reflection and $f(O) \ne O$, the mirror of $f$ is the perpendicular bisector of $O$ and $f(O)$, so the first step finds $f$ itself and stops. The same holds at the later steps. A direct $f \ne \mathrm{id}$ gets an even number of reflections by @cor:ipl-orientation, so two. A glide reflection gets three, which is the least by the table of @sec:ipl-classification.

The test file of the package checks both algorithms on each type of @thm:ipl-chasles. It also builds $200$ random products of up to six reflections with small integer data. For each product it checks that the matrix is orthogonal, that the determinant has the sign of @cor:ipl-orientation, and that the reflections of `Decompose` multiply back to the map.

::: check chk:ipl-compute
1. Run @alg:ipl-classify by hand on $f(x, y) = (y + 1, x + 1)$.
2. Run @alg:ipl-decompose by hand on the translation $\tau_{(2, 0)}$. Which mirrors does it find?
3. Why does @alg:ipl-classify need no test of whether $A \ne I$ in step 2?
:::
