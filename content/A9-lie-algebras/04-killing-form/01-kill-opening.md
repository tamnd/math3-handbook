---
title: A form from traces
---

## The form on sl_2

In $\mathfrak{sl}_2$ over a field $k$ we use the basis $e = E_{12}$, $h = E_{11} - E_{22}$, $f = E_{21}$ with $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$. In this basis, in this order, column $j$ of $\operatorname{ad} x$ holds the bracket of $x$ with the $j$-th basis vector:
$$ \operatorname{ad} e = \begin{bmatrix} 0 & -2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}, \qquad \operatorname{ad} h = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad \operatorname{ad} f = \begin{bmatrix} 0 & 0 & 0 \\ -1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} . $$
Put $\kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$. The trace is linear and $\operatorname{tr}(ab) = \operatorname{tr}(ba)$, so $\kappa$ is a symmetric bilinear form. We find
$$ \operatorname{ad} e \operatorname{ad} f = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \qquad (\operatorname{ad} h)^2 = \begin{bmatrix} 4 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 4 \end{bmatrix} . $$
So $\kappa(e, f) = 4$ and $\kappa(h, h) = 8$. The products $(\operatorname{ad} e)^2$, $(\operatorname{ad} f)^2$, $\operatorname{ad} e \operatorname{ad} h$ and $\operatorname{ad} h \operatorname{ad} f$ have zero diagonal, so the other values are $0$. The matrix of $\kappa$ is the one of @fig:kill-opening, with determinant $-4 \cdot 8 \cdot 4 = -128$.

The $2 \times 2$ matrices themselves give a second form, $\operatorname{tr}(xy)$. It has $\operatorname{tr}(ef) = 1$ and $\operatorname{tr}(h^2) = 2$, and its other values on the basis are $0$. So $\kappa(x, y) = 4\operatorname{tr}(xy)$ on all of $\mathfrak{sl}_2$. The two traces come from two different modules, of dimensions $3$ and $2$, and still they agree up to the factor $4$. For the element with rows $(a, b)$ and $(c, -a)$ we get $\kappa(x, x) = 8(a^2 + bc)$.

## The same form on solvable algebras

::: example ex:kill-b2 (The form on b_2)
Let $\mathfrak{b}_2$ have the basis $E_{11}$, $E_{22}$, $E_{12}$ over a field $k$. For $x = x_{11}E_{11} + x_{22}E_{22} + x_{12}E_{12}$,
$$ [x, E_{11}] = -x_{12}E_{12}, \qquad [x, E_{22}] = x_{12}E_{12}, \qquad [x, E_{12}] = (x_{11} - x_{22})E_{12} . $$
So the image of $\operatorname{ad} x$ lies in the line of $E_{12}$, and $\operatorname{ad} x \operatorname{ad} y$ multiplies $E_{12}$ by $(x_{11} - x_{22})(y_{11} - y_{22})$. This number is the trace:
$$ \kappa(x, y) = (x_{11} - x_{22})(y_{11} - y_{22}) . $$
The matrix of $\kappa$ has rank $1$. Its radical is the plane $x_{11} = x_{22}$, spanned by $I$ and $E_{12}$ (@fig:kill-b2).
:::

::: figure fig:kill-b2 {fig=a9-kill-b2 width=0.9}
Left: the matrix of $\kappa$ on $\mathfrak{b}_2$ in the basis $E_{11}$, $E_{22}$, $E_{12}$, with four nonzero entries. Right: the plane of the coordinates $x_{11}$ and $x_{22}$. On the line $x_{11} = x_{22}$, the radical, $\kappa(x, x) = (x_{11} - x_{22})^2$ is $0$. On each of the two thin lines on the two sides it is $1$.
:::

In the Heisenberg algebra $\mathfrak{n}_3$, with $x = E_{12}$, $y = E_{23}$, $z = E_{13}$ and the one bracket $[x, y] = z$, every map $\operatorname{ad} u$ sends the algebra into the line of $z$ and sends $z$ to $0$. So $\operatorname{ad} u \operatorname{ad} v = 0$ for all $u$ and $v$, and $\kappa = 0$.

| Algebra over $\mathbb{C}$ | dimension | rank of $\kappa$ | solvable | semisimple |
| --- | --- | --- | --- | --- |
| $\mathfrak{n}_3$ | $3$ | $0$ | yes | no |
| $\mathfrak{b}_2$ | $3$ | $1$ | yes | no |
| $\mathfrak{sl}_2$ | $3$ | $3$ | no | yes |

The three algebras have the same dimension, and $\kappa$ tells them apart. The form has the largest rank on the semisimple one. This leads to the question of the chapter: does $\kappa$ see whether an algebra is semisimple? Section 4.5 answers it with yes in characteristic $0$. The answer needs the solvable case first, and there the radical of $\kappa$ also has a meaning.

::: check chk:kill-opening
1. Check that $(\operatorname{ad} e)^2$ has trace $0$ on $\mathfrak{sl}_2$, and give its one nonzero entry.
2. Find $\kappa(x, x)$ for $x = e + f$ and for $x = e - f$ in $\mathfrak{sl}_2$.
3. The algebra with the basis $x$, $y$ and the bracket $[x, y] = y$ has dimension $2$. Find the matrix of $\kappa$.
:::
