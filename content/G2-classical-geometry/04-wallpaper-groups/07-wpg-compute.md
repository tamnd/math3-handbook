---
title: Wallpaper groups by computer
---

A program can build a wallpaper group from a few generators, draw its patterns and name it. The package `examples/G2/wallpaper` stores a group as a basis `U`, `V` of its lattice and a list `Reps` with one element $(A, \mathbf{b}_A)$ for each matrix of the point group, as in the proof of @thm:wpg-seventeen. The function `New` closes the list under the generators and takes each translation part modulo the lattice. It reports an error when two elements with the same matrix differ by a vector outside the lattice, so it also checks that the rows of @thm:wpg-seventeen are groups. The numbers are floating point, and each test of equality allows an error of $10^{-9}$.

The first algorithm is the proof of @prop:wpg-reduced-basis. It goes back to the reduction of binary quadratic forms by Lagrange and Gauss [@gauss1801].

::: algorithm alg:wpg-lattice-reduce (Reduce a basis of a plane lattice)
Input: a basis $\mathbf{u}, \mathbf{v}$ of a plane lattice. Output: a reduced basis of the same lattice.

1. If $\lVert \mathbf{v} \rVert < \lVert \mathbf{u} \rVert$, swap $\mathbf{u}$ and $\mathbf{v}$.
2. Let $k$ be an integer nearest to $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2$, and replace $\mathbf{v}$ by $\mathbf{v} - k\mathbf{u}$.
3. If $\lVert \mathbf{v} \rVert \ge \lVert \mathbf{u} \rVert$, return $\mathbf{u}, \mathbf{v}$. Otherwise swap $\mathbf{u}$ and $\mathbf{v}$ and go to step 2.
:::

```go file=examples/G2/wallpaper/wallpaper.go region=lattice-reduce
// Reduce returns a reduced basis of the lattice with the basis u, v: a basis
// with |u| <= |v| and |<u, v>| <= |u|^2/2. Each step subtracts from v the
// multiple of u that makes v shortest, and swaps u and v if v is now shorter.
func Reduce(u, v Vec) (Vec, Vec) {
    if Norm2(v) < Norm2(u) {
        u, v = v, u
    }
    for {
        k := math.Round(Dot(u, v) / Norm2(u))
        v = Sub(v, Scale(k, u))
        if Norm2(v) >= Norm2(u)*(1-eps) {
            return u, v
        }
        u, v = v, u
    }
}
```

Each swap in step 3 makes $\lVert \mathbf{u} \rVert$ smaller, and only finitely many vectors of the lattice are shorter than the first $\mathbf{u}$, so the algorithm stops. The test file runs it on bases such as $(101, 37)$, $(30, 11)$ and checks that the result is reduced and spans the same lattice. The function `LatticeType` then reads the type from the table of @thm:wpg-five-lattices.

The second algorithm is the chart of @fig:wpg-flowchart.

::: algorithm alg:wpg-identify (Name a wallpaper group)
Input: a wallpaper group, given by a basis of its lattice and one element for each matrix of its point group. Output: its name.

1. Find the largest order $n$ of a rotation matrix in $G_0$, and whether $G_0$ has a reflection matrix.
2. For each reflection matrix $S$, decide whether some element with the matrix $S$ is a reflection. Count these matrices: they are the directions of the mirrors.
3. Decide whether some element $(S, \mathbf{b}_S + \boldsymbol{\lambda})$ is a glide reflection whose axis is not a mirror.
4. For $n \ge 2$, decide whether each centre $(I - R)^{-1}(\mathbf{b}_R + \boldsymbol{\lambda})$ of a rotation of order $n$ lies on a mirror.
5. Follow the chart with these answers.
:::

```go file=examples/G2/wallpaper/wallpaper.go region=identify
// Identify returns the name of a wallpaper group in the international
// notation. It asks the questions of the recognition chart: the largest order
// of a rotation, whether the point group has reflections, the directions of
// the mirrors, the glide axes that are not mirrors, and whether the centres of
// the largest rotations lie on mirrors.
func Identify(g *Group) string {
    refl := len(g.reflections()) > 0
    switch g.Order() {
    case 1:
        switch {
        case !refl:
            return "p1"
        case g.MirrorDirections() == 0:
            return "pg"
        case g.GlideOffMirror():
            return "cm"
        }
        return "pm"
    case 2:
        switch {
        case !refl:
            return "p2"
        case g.MirrorDirections() == 0:
            return "pgg"
        case g.MirrorDirections() == 1:
            return "pmg"
        case g.CentresOnMirrors(2):
            return "pmm"
        }
        return "cmm"
    case 3:
        switch {
        case !refl:
            return "p3"
        case g.CentresOnMirrors(3):
            return "p3m1"
        }
        return "p31m"
    case 4:
        switch {
        case !refl:
            return "p4"
        case g.CentresOnMirrors(4):
            return "p4m"
        }
        return "p4g"
    }
    if !refl {
        return "p6"
    }
    return "p6m"
}
```

Steps 2 to 4 need only finitely many $\boldsymbol{\lambda}$. If we replace $\boldsymbol{\lambda}$ by $\boldsymbol{\lambda} + 2\boldsymbol{\mu}$ with $\boldsymbol{\mu} \in \Lambda$, the axis of $(S, \mathbf{b}_S + \boldsymbol{\lambda})$ moves by the translation $\tau_{\boldsymbol{\mu}}$ of the group, which maps mirrors to mirrors. So it is enough to try $\boldsymbol{\lambda}$ in $\{0, \mathbf{u}, \mathbf{v}, \mathbf{u} + \mathbf{v}\}$, and to test for each axis whether some element of $G$ with the matrix $S$ fixes it pointwise. In step 4 the centres modulo $\Lambda$ form at most $\lvert\det(I - R)\rvert \le 4$ classes, and $\boldsymbol{\lambda} = i\mathbf{u} + j\mathbf{v}$ with $0 \le i, j \le 3$ meets all of them.

The test file builds each group of the catalogue, the seventeen rows of @thm:wpg-seventeen. It conjugates each group by a similarity with a rotation by $37^\circ$, a scaling and a shift, and by a change of the basis of the lattice, and checks that `Identify` still gives the same name. It also checks that `New` refuses rotations of order $5$, $7$, $8$, $10$ and $12$, as @thm:wpg-crystallographic says, and that each signature of @sec:wpg-recognize has the cost $2$.

::: check chk:wpg-compute
1. Run @alg:wpg-lattice-reduce by hand on $\mathbf{u} = (1, 0)$, $\mathbf{v} = (7, 1)$.
2. Why does `New` fail for the generators $R_{\pi/2}$ and the lattice $\Lambda_6$?
:::
