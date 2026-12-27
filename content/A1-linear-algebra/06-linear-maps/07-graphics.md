---
title: Linear maps in computer graphics
---

A program that draws a three-dimensional scene moves each object to its place, turns the scene to face the camera, and projects it onto the screen. The turns and the changes of size are linear maps. The moves are translations, which are not linear, and the projection divides by the depth, which is not linear either. Yet each graphics card does all of these steps as products of $4 \times 4$ matrices. This section shows the idea that makes this possible: one more coordinate. Chapter 3 met it in @exr:translation-trick.

## Homogeneous coordinates

::: definition def:homogeneous-coordinates (Homogeneous coordinates)
The **homogeneous coordinates** of a point $\mathbf{x} = (x_1, \dots, x_n)$ of $\mathbb{R}^n$ are the $n + 1$ numbers $(x_1, \dots, x_n, 1)$. More generally, each vector $(y_1, \dots, y_n, w)$ of $\mathbb{R}^{n+1}$ with $w \neq 0$ gives the point $(y_1/w, \dots, y_n/w)$ of $\mathbb{R}^n$.
:::

::: lean def:homogeneous-coordinates
:::

So a point has many homogeneous coordinates: $(1, 2, 1)$, $(2, 4, 2)$ and $(-3, -6, -3)$ all give the point $(1, 2)$ of the plane. We divide by the last entry to find the point. This freedom is what the perspective projection uses below. In the plane we write the extra entry as the third coordinate, and in space as the fourth coordinate $w$.

A translation of the plane by $(a, b)$ now becomes a matrix product:
$$ \begin{bmatrix} 1 & 0 & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + a \\ y + b \\ 1 \end{bmatrix} . $$
The matrix is a linear map of $\mathbb{R}^3$. It is a shear that keeps each horizontal plane $z = c$ and slides it by $c(a, b)$. On the plane $z = 1$, where the points of the plane live, it slides by $(a, b)$, as @fig:homogeneous-translation shows. A map that is not linear in $\mathbb{R}^2$ becomes the trace of a linear map of $\mathbb{R}^3$.

::: figure fig:homogeneous-translation {fig=a1-homogeneous-translation width=0.7}
A translation as a linear map. The plane $z = 1$ holds a copy of $\mathbb{R}^2$, with the point $(x, y)$ at $(x, y, 1)$. The shear of $\mathbb{R}^3$ with the matrix above keeps the origin and the plane $z = 0$ fixed, and it slides the plane $z = 1$ by $(a, b)$. The square on the plane $z = 1$ moves to the translated square.
:::

The vectors with $w = 0$ get a meaning too. The translation matrix sends $(x, y, 0)$ to $(x, y, 0)$: a translation moves points, but it does not change directions. So graphics programs use $w = 1$ for points and $w = 0$ for directions, such as the direction of the light or of a surface normal.

## Affine maps

A linear map followed by a translation, $\mathbf{v} \mapsto A\mathbf{v} + \mathbf{t}$, is an affine map. Rotations about a point other than the origin, reflections across lines that miss the origin, and all moves of rigid bodies are affine maps. In homogeneous coordinates they are all matrices.

::: proposition prop:affine-matrix (Affine maps as matrices)
Let $A$ be an $n \times n$ matrix and $\mathbf{t}$ a vector of $\mathbb{R}^n$, and let $M$ be the $(n + 1) \times (n + 1)$ matrix
$$ M = \begin{bmatrix} A & \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix} . $$
Then $M$ sends the homogeneous coordinates of $\mathbf{v}$ to those of $A\mathbf{v} + \mathbf{t}$. For a second affine map $\mathbf{v} \mapsto B\mathbf{v} + \mathbf{s}$ with the matrix $N$, the product $MN$ is the matrix of the composition, $\mathbf{v} \mapsto A(B\mathbf{v} + \mathbf{s}) + \mathbf{t}$.
:::

::: proof
We multiply in blocks, as in @sec:blocks. First,
$$ \begin{bmatrix} A & \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix}\begin{bmatrix} \mathbf{v} \\ 1 \end{bmatrix} = \begin{bmatrix} A\mathbf{v} + \mathbf{t} \\ 1 \end{bmatrix} . $$
Second,
$$ \begin{bmatrix} A & \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix}\begin{bmatrix} B & \mathbf{s} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix} = \begin{bmatrix} AB & A\mathbf{s} + \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix} , $$
which is the matrix of $\mathbf{v} \mapsto AB\mathbf{v} + (A\mathbf{s} + \mathbf{t}) = A(B\mathbf{v} + \mathbf{s}) + \mathbf{t}$.
:::

::: example ex:rotation-about-point (Rotation about a point)
Find the matrix of the rotation of the plane by $90^\circ$ counterclockwise about the point $\mathbf{c} = (2, 1)$. We move $\mathbf{c}$ to the origin, rotate, and move it back. With $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, the map is $\mathbf{v} \mapsto R(\mathbf{v} - \mathbf{c}) + \mathbf{c} = R\mathbf{v} + (\mathbf{c} - R\mathbf{c})$. Since $R\mathbf{c} = (-1, 2)$, the translation part is $(3, -1)$, and
$$ M = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 3 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix} . $$
As a test, $M(2, 1, 1) = (2, 1, 1)$: the center does not move.
:::

The product is written from right to left, in the order opposite to the steps, as for each composition of maps. The first step stands on the right.

## The pipeline of a renderer

In space the matrices are $4 \times 4$. A renderer, the part of a program that draws a scene, takes each object through three steps, as @fig:graphics-pipeline shows. The [model matrix]{.idx} places the object in the world, by a scaling, a rotation and a translation. The [view matrix]{.idx} moves the world so that the camera sits at the origin and looks along the negative $z$-axis. The [projection matrix]{.idx} maps the view onto the screen.

::: figure fig:graphics-pipeline {fig=a1-graphics-pipeline width=0.95}
The steps of a renderer. (a) A cube in its own model coordinates, with one corner at the origin. (b) The model matrix places it in the world, and the camera, drawn as a dot at the origin of its view coordinates, looks at it; rays run from the corners to the camera. (c) The projection draws the cube on the screen, where the far face looks smaller than the near face.
:::

A scene can have millions of corners, which are called vertices. By @prop:affine-matrix and the rule for perspective below, each step is a $4 \times 4$ matrix, and the whole chain is one product. The renderer forms $M = P\,V\,M_{\text{model}}$ once per object and then does one matrix-vector product per vertex.

## Perspective

Put the eye at the origin, looking along the negative $z$-axis, and put the screen in the plane $z = -d$, at the distance $d$ in front of the eye. The ray from the eye to a point $(x, y, z)$ with $z < 0$ meets the screen at the point
$$ \left( \frac{d\,x}{-z},\ \frac{d\,y}{-z} \right) , $$ {#eq:perspective}
by similar triangles: the point is at the depth $-z$, the screen at the depth $d$, so all distances shrink by $d/(-z)$. @fig:perspective shows this from the side. The map divides by $z$, so it is not linear and not affine: a far object looks small. But in homogeneous coordinates the division is free. The matrix
$$ P = \begin{bmatrix} d & 0 & 0 & 0 \\ 0 & d & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & -1 & 0 \end{bmatrix} $$
sends $(x, y, z, 1)$ to $(d\,x,\ d\,y,\ 1,\ -z)$. This vector has $w = -z$, and division by $w$ gives the point $\bigl(d\,x/(-z),\ d\,y/(-z),\ 1/(-z)\bigr)$. Its first two entries are @eq:perspective. The third entry $1/(-z)$ is larger for points nearer to the eye, so the renderer can use it to decide which surface hides which.

::: figure fig:perspective {fig=a1-perspective width=0.95}
The perspective projection. (a) A side view: the eye at the origin, the screen at the depth $d$. The points at the depths 2 and 4 with the same height project to the heights in the ratio $2 : 1$. (b) The grid of a floor below the eye. The lines that run away from the eye are parallel in space, but their images meet at one point of the screen, the vanishing point.
:::

For example, with $d = 2$ the point $(1, 2, -4)$ goes to $(2, 4, 1, 4)$, and to the point $(0.5, 1)$ of the screen. The points $(1, 2, -4 - t)$ further away go to $\bigl(2/(4 + t),\ 4/(4 + t)\bigr)$, which tends to $(0, 0)$ as $t$ grows.

This explains the vanishing points of a drawing. A line $\mathbf{p} + t\mathbf{u}$ in space has the homogeneous coordinates $(\mathbf{p} + t\mathbf{u}, 1)$, and the same point is given by $(\mathbf{p}/t + \mathbf{u},\ 1/t)$. As $t$ grows this tends to $(\mathbf{u}, 0)$, the direction of the line. So all lines with the direction $\mathbf{u}$ have images that tend to one point, the projection of $(\mathbf{u}, 0)$. For $\mathbf{u} = (0, 0, -1)$ it is the center of the screen, as in @fig:perspective.

## The algorithm

::: algorithm alg:graphics-pipeline (Projecting a scene)
1. for each object, form its model matrix $M_{\text{model}}$ as a product of scalings, rotations and translations
2. form the view matrix $V$ of the camera and the projection matrix $P$
3. form the product $M = P\,V\,M_{\text{model}}$
4. for each vertex $\mathbf{p}$ of the object, set $\mathbf{q} = M(\mathbf{p}, 1)$
5. | if $q_w \le 0$, skip $\mathbf{p}$: it lies behind the eye
6. | draw the point $(q_x/q_w,\ q_y/q_w)$ of the screen
:::

In Go, a point gets the last coordinate 1, and translations and linear maps become $4 \times 4$ matrices:

```go file=examples/A1/graphics/transform.go region=homogeneous
// Point returns the homogeneous coordinates (x, y, z, 1) of a point.
func Point(x, y, z float64) Vec4 { return Vec4{x, y, z, 1} }

// Translate returns the matrix of the translation by (a, b, c): the
// identity with the vector of the translation in its last column.
func Translate(a, b, c float64) Mat4 {
    m := Identity()
    m[0][3], m[1][3], m[2][3] = a, b, c
    return m
}

// Linear returns the matrix that applies the 3 by 3 matrix l to the
// first three coordinates and keeps w.
func Linear(l [3][3]float64) Mat4 {
    m := Identity()
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            m[i][j] = l[i][j]
        }
    }
    return m
}

// Apply returns the product m p.
func (m Mat4) Apply(p Vec4) Vec4 {
    var q Vec4
    for i := 0; i < 4; i++ {
        for j := 0; j < 4; j++ {
            q[i] += m[i][j] * p[j]
        }
    }
    return q
}

```

The function `Compose` takes the steps in the order in which they act and multiplies each new step on the left:

```go file=examples/A1/graphics/transform.go region=compose
// Mul returns the product ab, the matrix of the map "first b, then a".
func Mul(a, b Mat4) Mat4 {
    var c Mat4
    for i := 0; i < 4; i++ {
        for k := 0; k < 4; k++ {
            for j := 0; j < 4; j++ {
                c[i][j] += a[i][k] * b[k][j]
            }
        }
    }
    return c
}

// Compose returns one matrix for the steps in the order in which they
// act: Compose(model, view, proj) is the product proj view model.
func Compose(steps ...Mat4) Mat4 {
    c := Identity()
    for _, s := range steps {
        c = Mul(s, c) // the new step acts after the steps before it
    }
    return c
}

```

The camera matrix and the division by $w$ of steps 5 and 6:

```go file=examples/A1/graphics/transform.go region=project
// Perspective returns the matrix of a camera at the origin that looks
// along the negative z-axis at the screen z = -d. It sends (x, y, z, 1)
// to (d x, d y, 1, -z), so the division by w = -z gives the point
// (d x / (-z), d y / (-z)) of the screen, and 1/(-z) for the depth.
func Perspective(d float64) Mat4 {
    return Mat4{{d, 0, 0, 0}, {0, d, 0, 0}, {0, 0, 0, 1}, {0, 0, -1, 0}}
}

// Project divides by w and returns the point (x/w, y/w) of the screen.
// It returns false for w <= 0: such a point lies behind the camera, or it
// is a direction, which has no place on the screen.
func Project(p Vec4) (x, y float64, ok bool) {
    if p[3] <= 0 {
        return 0, 0, false
    }
    return p[0] / p[3], p[1] / p[3], true
}

```

Real renderers use a projection matrix with two more numbers, the nearest and the farthest depth that they draw, and they scale the depth into a fixed range. Its shape is the same as $P$ here: the last row copies $-z$ into $w$. The tests of the file check the example above, the vanishing point and the order of the steps.

::: pitfall pit:transform-order
The order of the factors matters. Rotating about the origin and then translating is not the same as translating and then rotating: the second moves the object around the origin on a circle. Write the product with the first step on the right, or use a function such as `Compose` that takes the steps in their order.
:::

::: pitfall pit:w-zero
The division by $w$ is not a matrix product, so it comes last, after all products. A point with $w = 0$ is a direction and has no place on the screen. A point with $w < 0$ after the projection lies behind the eye. Its division by $w$ gives a point on the screen, but a wrong one, so a renderer must remove it first.
:::

The Lean library of this book writes homogeneous coordinates with the index type `Fin n ⊕ Unit`, so the extra coordinate has its own index, and it builds the matrix of @prop:affine-matrix from four blocks with Mathlib's `Matrix.fromBlocks`. The two statements of the proposition then follow from the rules for products of blocks.

::: lean prop:affine-matrix
:::

::: check chk:graphics
1. Write the $3 \times 3$ matrix of the translation of the plane by $(-1, 3)$, and apply it to the point $(2, 2)$.
2. Find the matrix of the rotation of the plane by $180^\circ$ about the point $(1, 1)$.
3. With $d = 1$, where does the point $(3, 0, -6)$ appear on the screen? And the point $(3, 0, -12)$?
:::
