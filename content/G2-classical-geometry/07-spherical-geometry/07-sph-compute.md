---
title: Spherical triangles by computer
---

The package examples/G2/sphere computes the sides, the angles and the area of a triangle from its corners, and stereographic projection. Its tests check the octant triangle, the laws of @sec:sph-trigonometry, and small triangles.

## Distances without arccos

The formula $d(x, y) = \arccos \langle x, y \rangle$ is exact, but it loses precision for points that are close together. For a small $d$, the inner product is $\cos d \approx 1 - d^2/2$. Near $1$, the numbers of type float64 have a spacing of about $10^{-16}$, so $d^2$ has an error of about $10^{-16}$, and $d$ has an error of about $10^{-8}$. On the Earth this is $6$ cm, and two points $1$ mm apart get the distance $0$.

For unit vectors, $|x \times y| = \sin d$ and $\langle x, y \rangle = \cos d$, so $d$ is the angle of the point $(\langle x, y \rangle, |x \times y|)$ of the plane. The function atan2 computes this angle with full precision for each $d$ in $[0, \pi]$. The angle at a corner uses the same function with the normals of @sec:sph-trigonometry.

::: algorithm alg:sph-solve (Solve a triangle from its corners)
1. for each side, compute its length as atan2 of the length of the cross product and the inner product of its two corners
2. for each corner $C$ with the other corners $A$ and $B$, compute the normals $C \times A$ and $C \times B$
3. compute the angle at $C$ as atan2 of the length of the cross product and the inner product of the two normals
:::

```go file=examples/G2/sphere/sphere.go region=solve
// Dist returns the spherical distance arccos <x, y> of two points. It uses
// atan2, which keeps its precision for points that are close together.
func Dist(x, y Vec) float64 {
    return math.Atan2(Norm(Cross(x, y)), Dot(x, y))
}

// Angle returns the angle at the vertex c of the triangle abc: the angle
// between the planes through 0, c, a and through 0, c, b.
func Angle(a, b, c Vec) float64 {
    n1, n2 := Cross(c, a), Cross(c, b)
    return math.Atan2(Norm(Cross(n1, n2)), Dot(n1, n2))
}
```

For the octant triangle, the function Solve of the package returns the three sides and the three angles as $\pi/2$, to $10^{-12}$. For a triangle with no symmetry, the test checks @thm:sph-law-cosines, @thm:sph-dual-law-cosines and @thm:sph-law-sines to $10^{-12}$.

::: example ex:sph-london-tokyo (From London to Tokyo)
London has the latitude $51.5074^\circ$ N and the longitude $0.1278^\circ$ W, and Tokyo has $35.6762^\circ$ N and $139.6503^\circ$ E. The point with the latitude $\varphi$ and the longitude $\lambda$ is $(\cos \varphi \cos \lambda, \cos \varphi \sin \lambda, \sin \varphi)$. The program gives the inner product $0.0704$ and the distance $1.5003$, which is $85.96^\circ$. On a sphere of radius $6371$ km this is $9559$ km.

The great circle route leaves London with the bearing $31.7^\circ$ and reaches the latitude $70.9^\circ$ N. A ship that keeps one compass bearing follows a rhumb line instead. From London to Tokyo the rhumb line is $11294$ km long, $18$ percent longer than the great circle. @fig:sph-navigation shows both routes.
:::

::: figure fig:sph-navigation {fig=g2-sph-navigation width=0.5}
The routes from London to Tokyo on a globe seen from above northern Asia. The great circle route, in colour, has the length $9559$ km and reaches the latitude $70.9^\circ$ N. The rhumb line, in black, keeps one compass bearing and has the length $11294$ km.
:::

## The area of a triangle

To test @thm:sph-girard, the package also computes the area without it. It cuts the triangle $k$ times into four, and adds the areas of the $4^k$ flat triangles in $\mathbb{R}^3$ with the same corners.

::: algorithm alg:sph-area (The area of a triangle in two ways)
1. by Girard: add the three angles from @alg:sph-solve and subtract $\pi$
2. by cutting: if $k = 0$, return half the length of $(B - A) \times (C - A)$
3. otherwise, cut the triangle into four by the midpoints of its sides, pushed out to the sphere, and return the sum of the four areas with $k - 1$
:::

```go file=examples/G2/sphere/sphere.go region=area
// FlatArea cuts the triangle ABC k times into four, with the midpoints of the
// sides pushed out to the sphere, and returns the sum of the areas of the
// 4^k flat triangles with the same corners.
func FlatArea(A, B, C Vec, k int) float64 {
    if k == 0 {
        return Norm(Cross(Vec{B[0] - A[0], B[1] - A[1], B[2] - A[2]},
            Vec{C[0] - A[0], C[1] - A[1], C[2] - A[2]})) / 2
    }
    mid := func(u, v Vec) Vec { return Unit(Vec{u[0] + v[0], u[1] + v[1], u[2] + v[2]}) }
    ab, bc, ca := mid(A, B), mid(B, C), mid(C, A)
    return FlatArea(A, ab, ca, k-1) + FlatArea(ab, B, bc, k-1) +
        FlatArea(ca, bc, C, k-1) + FlatArea(ab, bc, ca, k-1)
}
```

For the octant triangle, the flat areas for $k = 0, 1, \dots, 5$ are
$$0.8660, \quad 1.3022, \quad 1.4944, \quad 1.5510, \quad 1.5658, \quad 1.5695,$$
and Girard's theorem gives $\pi/2 = 1.5708$. The error falls by a factor of about $4$ at each step. The test checks this for $k$ up to $7$.

::: check chk:sph-compute
1. Why does the program not compute the angle at $C$ as $\arccos$ of the inner product of the tangent vectors?
2. Two cities lie on the equator at the longitudes $0^\circ$ and $90^\circ$ E. Find the great circle distance and the rhumb line distance on a sphere of radius $6371$ km.
3. The octant triangle is cut once by @alg:sph-area. Show that the middle flat triangle is equilateral, and find its side.
:::
