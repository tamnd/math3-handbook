---
title: Polyhedra and meshes
---

A cube has eight corners, and at each corner three squares meet. Their angles add up to $\frac{3\pi}{2}$, which is $\frac{\pi}{2}$ less than the full turn. Chapter 6 called this missing angle the angle defect (@def:gcv-angle-defect). The eight defects of the cube add up to $8 \cdot \frac{\pi}{2} = 4\pi$, the total curvature of a sphere. The twelve corners of a regular icosahedron, where five triangles meet, have the defect $2\pi - \frac{5\pi}{3} = \frac{\pi}{3}$ each, and again $12 \cdot \frac{\pi}{3} = 4\pi$. @fig:ggb-descartes shows both. A polyhedron carries its curvature at its corners, and the total is the same as for a smooth surface.

::: figure fig:ggb-descartes {fig=g3-ggb-descartes width=1.0}
(a) A cube with the three squares at one corner. (b) The three squares laid flat: the gap is the angle defect $\frac{\pi}{2}$. (c) A regular icosahedron with the five triangles at one corner. (d) The five triangles laid flat, with the gap $\frac{\pi}{3}$. In both cases the defects add up to $4\pi$.
:::

## Descartes's theorem

For a convex polyhedron, the [[angle-defect|angle defect]] at a vertex $\mathbf{v}$ is $2\pi$ minus the sum of the angles at $\mathbf{v}$ of the faces that contain $\mathbf{v}$. The faces are convex polygons, not only triangles. For a triangle mesh this is @def:gcv-angle-defect. The next theorem, **Descartes's theorem**, is the oldest form of the Gauss-Bonnet theorem.

::: theorem thm:ggb-descartes (Descartes's theorem)
The angle defects of a convex polyhedron add up to $4\pi$.
:::

::: proof
A face with $n_f$ sides is a convex polygon, so its angles add up to $(n_f - 2)\pi$. Add over all faces. With $\sum_f n_f = 2E$, the sum of all face angles is $2\pi E - 2\pi F$. The angle defects add up to $2\pi V$ minus this sum, which is $2\pi(V - E + F) = 4\pi$ by @thm:ggb-euler-polyhedra.
:::

The theorem is older than Euler's formula. It is in a manuscript of Descartes from about 1630, which is known only from a copy that Leibniz made, and which was published two centuries later [@federico1982]. @exr:ggb-euler-from-descartes runs the proof backward: a direct proof of Descartes's theorem gives a proof of Euler's formula.

The defects need not be positive. A polyhedron that is not convex can have a corner where the faces have more than $2\pi$ of angle, a saddle corner with a negative defect, like the corners on the inside of the hole of a picture frame. Each convex corner of a convex polyhedron has a positive defect, since the face angles at a convex corner add up to less than $2\pi$.

## The discrete Gauss-Bonnet theorem

A closed mesh is a finite set of triangles in $\mathbb{R}^3$, given by their vertices, such that each edge lies in exactly two triangles. The angle defect $D_i$ at its vertex $\mathbf{x}_i$ is $2\pi$ minus the sum of the angles of the triangles at $\mathbf{x}_i$.

::: theorem thm:ggb-discrete-gauss-bonnet (The discrete Gauss-Bonnet theorem)
Let $M$ be a closed mesh with $V$ vertices, $E$ edges and $F$ triangles, and let $D_1, \dots, D_V$ be its angle defects. Then
$$ \sum_{i=1}^{V} D_i = 2\pi(V - E + F) . $$ {#eq:ggb-discrete-gauss-bonnet}
:::

::: proof
The angles of each triangle add up to $\pi$, so the angles at all vertices add up to $\pi F$, and $\sum_i D_i = 2\pi V - \pi F$. Each triangle has three edges and each edge lies in two triangles, so $3F = 2E$, and $\pi F = 2\pi E - 2\pi F$. Hence $\sum_i D_i = 2\pi V - 2\pi E + 2\pi F$.
:::

The proof is three lines, and it uses no limits. It is the discrete twin of the proof of @thm:ggb-gauss-bonnet-region: there too the angles were sorted by vertex, and the count $3F = 2E_i + E_b$ did the rest. For the meshes of the surfaces of solids with $g$ holes below, the count gives $\chi = 2 - 2g$, as for a smooth surface of genus $g$, and the sum is $4\pi(1 - g)$.

The theorem shows something that Chapter 6 found by experiment. The quotient $D_i/A_i$ approximates $K$ at a vertex only on meshes with a regular pattern, but the sum of the $D_i$ is exact on every closed mesh, however coarse or irregular. The total curvature of a surface is a property of its shape as a whole, and a mesh keeps it.

## A check by computer

::: algorithm alg:ggb-discrete (Euler characteristic and total defect of a mesh)
Input: a mesh, with the vertices $\mathbf{x}_i$ and the triangles.

1. For each triangle and each of its three edges $\{i, j\}$, written with $i < j$, add $1$ to a count for $\{i, j\}$.
2. The mesh is closed if every count is $2$. The number $E$ is the number of edges with a count.
3. Return $\chi = V - E + F$, and the sum of the angle defects $D_i$ of @alg:gcv-discrete.
4. For a closed mesh, check that $\lvert \sum_i D_i - 2\pi\chi \rvert$ is $0$ up to rounding.
:::

The count of step 1 is a map from pairs of indices to integers. Each edge is found once from each of its two triangles.

```go file=examples/G3/mesh/topology.go region=euler
// EdgeCounts returns each edge {i, j} of m, written with i < j, with the number of triangles that contain it.
func (m Mesh) EdgeCounts() map[[2]int]int {
    c := make(map[[2]int]int)
    for _, t := range m.T {
        for k := 0; k < 3; k++ {
            i, j := t[k], t[(k+1)%3]
            if i > j {
                i, j = j, i
            }
            c[[2]int{i, j}]++
        }
    }
    return c
}

// Closed reports whether every edge of m lies in exactly two triangles.
func (m Mesh) Closed() bool {
    for _, n := range m.EdgeCounts() {
        if n != 2 {
            return false
        }
    }
    return true
}

// EulerCharacteristic returns V - E + F for the vertices, edges and triangles of m.
func (m Mesh) EulerCharacteristic() int {
    return len(m.V) - len(m.EdgeCounts()) + len(m.T)
}

// DefectSum returns the sum of the angle defects of the vertices of m.
func (m Mesh) DefectSum() float64 {
    _, d, _ := m.Curvatures()
    s := 0.0
    for _, x := range d {
        s += x
    }
    return s
}
```

For test meshes of each genus we take the surface of a solid made of unit cubes. The solid has three rows of $2g + 1$ cubes, and the middle row lacks every second cube, which leaves $g$ square holes. Each square on the surface becomes two triangles, oriented by the outer normal.

```go file=examples/G3/mesh/topology.go region=genus
// Slab returns the closed mesh of the boundary of a solid made of unit cubes: the cells (i, j, 0) with
// 0 <= i < 3 and 0 <= j < 2g + 1, without the g cells (1, 2k + 1). The solid has g holes, so its boundary
// has the genus g. Each square of the boundary is cut into two triangles, oriented by the outer normal.
func Slab(g int) Mesh {
    full := func(i, j, k int) bool {
        if i < 0 || i >= 3 || j < 0 || j >= 2*g+1 || k != 0 {
            return false
        }
        return !(i == 1 && j%2 == 1)
    }
    var m Mesh
    index := make(map[[3]int]int)
    vertex := func(p [3]int) int {
        if n, ok := index[p]; ok {
            return n
        }
        index[p] = len(m.V)
        m.V = append(m.V, Vec{float64(p[0]), float64(p[1]), float64(p[2])})
        return index[p]
    }
    for i := 0; i < 3; i++ {
        for j := 0; j < 2*g+1; j++ {
            if !full(i, j, 0) {
                continue
            }
            cell := [3]int{i, j, 0}
            for a := 0; a < 3; a++ {
                for _, s := range []int{1, -1} {
                    nb := cell
                    nb[a] += s
                    if full(nb[0], nb[1], nb[2]) {
                        continue
                    }
                    // The face of the cell across the axis a, with b, c the next axes in cyclic order.
                    b, c := (a+1)%3, (a+2)%3
                    corner := func(db, dc int) int {
                        p := cell
                        if s > 0 {
                            p[a]++
                        }
                        p[b] += db
                        p[c] += dc
                        return vertex(p)
                    }
                    q := [4]int{corner(0, 0), corner(1, 0), corner(1, 1), corner(0, 1)}
                    if s < 0 {
                        q[1], q[3] = q[3], q[1]
                    }
                    m.T = append(m.T, [3]int{q[0], q[1], q[2]}, [3]int{q[0], q[2], q[3]})
                }
            }
        }
    }
    return m
}
```

The tests of the package check that each mesh is closed, that each edge is run once in each direction by its two triangles, that $\chi = 2 - 2g$, and that the defects add up to $2\pi\chi$. The results:

| $g$ | $V$ | $E$ | $F$ | $\chi$ | $\sum_i D_i$ | $2\pi\chi$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 16 | 42 | 28 | 2 | 12.566370614359 | 12.566370614359 |
| 1 | 32 | 96 | 64 | 0 | 0.000000000000 | 0 |
| 2 | 48 | 150 | 100 | -2 | -12.566370614359 | -12.566370614359 |
| 3 | 64 | 204 | 136 | -4 | -25.132741228718 | -25.132741228718 |

Each hole adds $16$ vertices, $54$ edges and $36$ triangles, and $16 - 54 + 36 = -2$. @fig:ggb-mesh-check shows the four meshes with their sums. The tests also check the torus meshes of Chapter 6, where $\chi = 0$ and the defects add up to $0$ for both patterns of diagonals, and the regular icosahedron, with twelve defects of $\frac{\pi}{3}$.

::: figure fig:ggb-mesh-check {fig=g3-ggb-mesh-check width=1.0}
The meshes of the surfaces of solids made of unit cubes with $g = 0, 1, 2, 3$ holes. Corners with a positive angle defect are marked with dark dots, and corners with a negative defect with light dots. Under each mesh are $V - E + F$ and the sum of its defects, $\chi = 2 - 2g$ and $2\pi\chi$.
:::

::: pitfall pit:ggb-mesh-not-closed
The discrete theorem needs every edge in exactly two triangles. A mesh with a hole in it, or a mesh in which two copies of a vertex are not merged, breaks the count $3F = 2E$, and then the sum of the defects tells nothing. If a file stores each triangle with its own three vertices, merge equal vertices first. Step 2 of @alg:ggb-discrete detects both faults.
:::

::: check chk:ggb-discrete
1. Find the angle defect at a corner of a regular octahedron and of a regular dodecahedron, whose faces are regular pentagons, and check @thm:ggb-descartes.
2. A closed mesh has only vertices where six triangles meet, each an equilateral triangle. What is its Euler characteristic?
3. Why does each hole of the solid in the table add $16$ vertices?
:::
