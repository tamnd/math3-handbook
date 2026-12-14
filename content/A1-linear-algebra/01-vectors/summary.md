---
title: Summary
---

- A vector in $\mathbb{R}^n$ is a list of $n$ real numbers. In $\mathbb{R}^2$ and $\mathbb{R}^3$ it is also an arrow, and both views give the same sums and multiples.
- Vectors add and are multiplied by numbers entry by entry. The sum of two arrows is the diagonal of their parallelogram, and the eight rules of @prop:vector-arithmetic follow from the rules of numbers.
- A linear combination is a sum of multiples of vectors. The span of one vector is a line, the span of two vectors is a plane or a line, and three vectors in $\mathbb{R}^3$ span all of space or less.
- The robot of the opening reaches $(8, 9)$ with 3 moves $\mathbf{u}$ and 2 moves $\mathbf{v}$, and every point of the plane with parts of moves.
- The dot product $\mathbf{u} \cdot \mathbf{v} = u_1 v_1 + \dots + u_n v_n$ gives the length $\lVert \mathbf{v} \rVert = \sqrt{\mathbf{v} \cdot \mathbf{v}}$, the angle by $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$, and the test $\mathbf{u} \cdot \mathbf{v} = 0$ for right angles.
- The Cauchy-Schwarz inequality $|\mathbf{u} \cdot \mathbf{v}| \leq \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$ holds in every $\mathbb{R}^n$, with equality exactly when one vector is a multiple of the other. It gives the triangle inequality, and it makes the angle formula a definition in $\mathbb{R}^n$.
- A line is $\mathbf{p} + t\mathbf{d}$. A plane in $\mathbb{R}^3$ is $\mathbf{n} \cdot \mathbf{x} = \mathbf{n} \cdot \mathbf{p}$, fixed by a point and a normal vector, and the distance from a point to it is a shadow on the normal.
- The cross product $\mathbf{u} \times \mathbf{v}$ in $\mathbb{R}^3$ is orthogonal to $\mathbf{u}$ and $\mathbf{v}$, and its length is the area of their parallelogram. The triple product $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$ is a signed volume.
- Everything except the cross product works in $\mathbb{R}^n$ for every $n$, where the proofs replace the pictures.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{v}$ | a vector, in bold type | @sec:arrows-and-lists |
| $\mathbb{R}^n$ | the vectors with $n$ real entries | @sec:arrows-and-lists |
| $\mathbf{0}$ | the zero vector | @sec:sums-and-multiples |
| $\operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k)$ | the span of a list of vectors | @sec:linear-combinations |
| $\mathbf{e}_i$ | the standard unit vector with entry 1 in place $i$ | @sec:linear-combinations |
| $\mathbf{u} \cdot \mathbf{v}$ | the dot product | @sec:dot-length-angle |
| $\lVert \mathbf{v} \rVert$ | the length of a vector | @sec:dot-length-angle |
| $\mathbf{u} \times \mathbf{v}$ | the cross product in $\mathbb{R}^3$ | @sec:cross-product |
