---
title: Computing with rough coefficients
---

## Where four grains meet

The proof of @thm:edg-holder gives an exponent, but not a useful number. What is the exponent in the plate of @fig:edg-opening? There the matrix is $A = k(x) I$ with a scalar $k$, and this is less freedom than @prop:edg-sharp-exponent used. The worst points are those where four grains meet and the two materials alternate.

::: example ex:edg-quadrants (Four quadrants)
Divide the plane by two orthogonal lines through $0$. Let $k = a$ in two opposite quadrants and $k = b$ in the other two, with $a > b > 0$. Measure $\theta$ from the middle of one of the quadrants with $k = a$. We look for a solution $u = r^\alpha s(\theta)$ with $0 < \alpha < 1$ that is even in $\theta$ and odd under the reflection at the line $\theta = \frac\pi2$. It is harmonic in each quadrant if
$$ s = \cos \alpha\theta \ \text{ for } |\theta| \le \tfrac\pi4 , \qquad s = \cot \tfrac{\alpha\pi}{4} \, \sin \alpha \big( \tfrac\pi2 - \theta \big) \ \text{ for } \tfrac\pi4 \le \theta \le \tfrac{3\pi}{4} . $$
The factor makes $s$ continuous at $\theta = \frac\pi4$. The flux through the line is continuous if $a \sin \frac{\alpha\pi}{4} = b \cot \frac{\alpha\pi}{4} \cos \frac{\alpha\pi}{4}$, which means
$$ \tan^2 \frac{\alpha\pi}{4} = \frac ba , \qquad \alpha = \frac4\pi \arctan \sqrt{\frac ba} . $$ {#eq:edg-quadrant-exponent}
As in @prop:edg-sharp-exponent $u$ is a weak solution near $0$ too. The contrast $a / b = 4$ gives $\alpha = 0.5903$, and $a / b = 9$ gives $0.4097$. For $a = b$ we get $\alpha = 1$, and $u$ is linear.
:::

These numbers are above $\sqrt{b/a}$, which is $\frac12$ and $\frac13$. Piccinini and Spagnolo proved that @eq:edg-quadrant-exponent with $b = a_0$ and $a = a_1$ is the worst exponent of all *scalar* conductivities in the plane [@piccininispagnolo1972]. So four grains at a point are as bad as any pattern can be.

## A solver for grains

A finite difference scheme that differentiates $k$ is useless here. We use the balance of heat instead. Divide the unit square into $N \times N$ cells of side $h = \frac1N$, and let each cell $i$ have one conductivity $k_i$ and one unknown temperature $u_i$ at its center. The heat that enters a cell through its four faces adds up to $0$. This is a *finite volume* method.

What is the flux through the face between two cells $i$ and $j$? Between the two centers the heat crosses a layer of thickness $\frac h2$ of each material. By @prop:ewk-harmonic-mean the two layers act as one with the harmonic mean. So the flux through the face of length $h$ is
$$ h \, k_{ij} \, \frac{u_j - u_i}{h} = k_{ij} (u_j - u_i) , \qquad k_{ij} = \frac{2 k_i k_j}{k_i + k_j} . $$ {#eq:edg-face}
At a wall with a given temperature only half a cell lies between, so the factor is $2 k_i$. The matrix of the system is symmetric and has the signs of @prop:emx-discrete. So the discrete temperature has its maximum on the walls, for every pattern.

::: algorithm alg:edg-oscillation (The exponent of a solution with rough coefficients)
Input: the conductivities of the $N^2$ cells, the temperature on a part of the boundary, a point $x_0$ and radii $r, \frac r2, \dots, \frac{r}{2^m}$. Output: the measured exponent at $x_0$.
1. Solve the balance equations with the fluxes @eq:edg-face by conjugate gradients.
2. For each radius compute the difference $\omega$ of the largest and the smallest value in the cells whose centers are in the ball.
3. Fit a line through the points $(\log r, \log \omega)$. Its slope is the exponent.
:::

```go file=examples/N11/rough/rough.go region=solve
// Edge gives the temperature at a boundary point, or false if no heat flows
// there.
type Edge func(x, y float64) (float64, bool)

// Solve computes the temperature in the cells. The flux through the face
// between two cells is the difference of their temperatures times the harmonic
// mean of their conductivities.
func (p Plate) Solve(g Edge) []float64 {
    n, s := p.N, newSystem(p.N)
    h := 1 / float64(n)
    wall := func(k int, x, y float64) { // half a cell lies before the wall
        if t, ok := g(x, y); ok {
            s.d[k] += 2 * p.A[k]
            s.b[k] += 2 * p.A[k] * t
        }
    }
    for k := range p.A {
        i, j := k%n, k/n
        x, y := (float64(i)+0.5)*h, (float64(j)+0.5)*h
        r, t := s.near(k)
        if i < n-1 {
            s.join(k, r, &s.e[k], harmonic(p.A[k], p.A[r]))
        } else {
            wall(k, 1, y)
        }
        if j < n-1 {
            s.join(k, t, &s.u[k], harmonic(p.A[k], p.A[t]))
        } else {
            wall(k, x, 1)
        }
        if i == 0 {
            wall(k, 0, y)
        }
        if j == 0 {
            wall(k, x, 0)
        }
    }
    return s.solve()
}
```

The line fit is a few lines more (`Exponent` in the same file). The ball must be large compared with $h$. In a ball of a few cells the measured oscillation says more about the grid than about $u$.

::: example ex:edg-measured (The exponent, measured)
Take $N = 256$, the four quadrants of @ex:edg-quadrants with the center in the middle of the square, the exact values of $u$ on the boundary, and $r = \frac14$ with $m = 3$. The last ball has a radius of $8$ cells.

| Contrast | Exact exponent | Measured | $\sqrt{a_0 / a_1}$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $1.013$ | $1$ |
| $4$ | $0.5903$ | $0.592$ | $0.500$ |
| $9$ | $0.4097$ | $0.396$ | $0.333$ |

@fig:edg-measured shows the oscillations. In a square of $8 \times 8$ random grains with $N = 128$ the program measured the exponent at all $49$ inner corners of the grains. The smallest values were $0.70$ for the contrast $4$ and $0.44$ for the contrast $9$. They belong to a grid that is not fine and to balls of at most half a grain. But they agree with the theory, which allows nothing below $0.59$ and $0.41$.
:::

::: figure fig:edg-measured {fig=n11-edg-measured width=0.75}
The oscillation of the computed solution in the balls around the center of four quadrants, for three contrasts. Both axes are logarithmic. The points are measured, and the lines have the exact slopes @eq:edg-quadrant-exponent.
:::

## The cell problem

The same balance gives the homogenized coefficient. For $e = e_1$ write $u = x_1 + \chi$ with a periodic $\chi$. The first and the last column of cells are now neighbors, and so are the first and the last row.

::: algorithm alg:edg-cell (The homogenized coefficient)
Input: the conductivities of the $N^2$ cells of one period. Output: the entry $\bar A_{11}$ of the matrix @eq:edg-homogenized.
1. The jump of $x_1$ over a vertical face is $h$. Its flux is known, and it goes to the right side of the balance equations for $\chi$.
2. Solve for $\chi$ by conjugate gradients. The matrix has the constants as its kernel, and the right side has the sum $0$, so the method converges.
3. Add the fluxes $k_{ij} ( h + \chi_j - \chi_i )$ over all vertical faces, and multiply by $h$.
:::

```go file=examples/N11/rough/rough.go region=cell
// Cell solves the periodic cell problem for the direction (1, 0). The result is
// the mean flux in this direction, which is the first entry of the homogenized
// matrix.
func (p Plate) Cell() float64 {
    s := newSystem(p.N)
    for k := range p.A {
        r, t := s.near(k)
        c := harmonic(p.A[k], p.A[r])
        s.join(k, r, &s.e[k], c)
        s.join(k, t, &s.u[k], harmonic(p.A[k], p.A[t]))
        s.b[k] += c // the flux of the function x through the face
        s.b[r] -= c
    }
    v, flux := s.solve(), 0.0
    for k := range p.A {
        r, _ := s.near(k)
        flux += s.e[k] * (1 + v[r] - v[k])
    }
    return flux / float64(len(p.A))
}
```

The program measures $x_1$ in cells, so its jump is $1$.

::: example ex:edg-cell (The checkerboard, computed)
For horizontal heat flow through vertical layers of $1$ and $4$ the program returns $1.6$ up to rounding. For the checkerboard it gives

| $N$ | $16$ | $32$ | $64$ | $128$ | exact |
| --- | --- | --- | --- | --- | --- |
| $1$ and $4$ | $1.9450$ | $1.9754$ | $1.9891$ | $1.9952$ | $2$ |
| $1$ and $9$ | $2.6796$ | $2.8138$ | $2.8930$ | $2.9389$ | $3$ |

If we halve $h$, the error falls by the factors $2.2$, $2.3$ and $2.3$ in the first row and by about $1.7$ in the second. Smooth problems give the factor $4$. The corners are the reason. Near a corner $\nabla \chi$ has the size $r^{\alpha - 1}$, the error of the energy is about $h^{2\alpha}$, and $2^{2\alpha}$ is $2.27$ for $\alpha = 0.5903$ and $1.76$ for $\alpha = 0.4097$. So the exponent of this chapter is visible in an error table.
:::

::: check chk:edg-computing
1. What does @eq:edg-quadrant-exponent give for $\frac ab \to \infty$? Compare it with $\sqrt{b/a}$.
2. Why does the solver use the harmonic mean on a face, and not the arithmetic mean? Test both for layers.
3. In @ex:edg-measured the contrast $1$ gives $1.013$, and not $1$. Where does the difference come from?
4. How can we find $\bar A_{12}$ with a small change of @alg:edg-cell?
:::
