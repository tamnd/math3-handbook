---
title: The algebras of this book
---

The algebras of this page run through the book. Each chapter meets them before it states a theorem, and each theorem is checked on them. This page gives each algebra with its dimension, its brackets, its center $Z(L)$, its derived algebra $[L, L]$, its Killing form $\kappa$ and the chapters that use it. The Go package `examples/A9/algebras` computes every number of this page again from the matrices. @fig:a9-root-systems draws the three root systems of rank 2 that the book uses most.

| Algebra | Dimension | $Z(L)$ | $[L, L]$ | $\kappa$ |
| --- | --- | --- | --- | --- |
| $[x, y] = y$ | 2 | 0 | $\langle y \rangle$ | degenerate |
| $\mathfrak{b}_2$ | 3 | scalars | $\langle E_{12} \rangle$ | degenerate |
| Heisenberg | 3 | $\langle z \rangle$ | $\langle z \rangle$ | 0 |
| $\mathfrak{so}_3$ | 3 | 0 | $\mathfrak{so}_3$ | $-2\, u \cdot v$ |
| $\mathfrak{sl}_2$ | 3 | 0 | $\mathfrak{sl}_2$ | $4 \operatorname{tr}(xy)$ |
| $\mathfrak{gl}_n$ | $n^2$ | scalars | $\mathfrak{sl}_n$ | $2n \operatorname{tr}(xy) - 2 \operatorname{tr} x \operatorname{tr} y$ |
| $\mathfrak{sl}_3$ | 8 | 0 | $\mathfrak{sl}_3$ | $6 \operatorname{tr}(xy)$ |
| $\mathfrak{so}_4$ | 6 | 0 | $\mathfrak{so}_4$ | $2 \operatorname{tr}(xy)$ |
| $\mathfrak{sp}_4$ | 10 | 0 | $\mathfrak{sp}_4$ | $6 \operatorname{tr}(xy)$ |
| $\mathfrak{so}_5$ | 10 | 0 | $\mathfrak{so}_5$ | $3 \operatorname{tr}(xy)$ |

## The two-dimensional algebra with $[x, y] = y$

The algebra has the basis $x, y$ and the one bracket $[x, y] = y$. It is the algebra of the matrices $\begin{pmatrix} a & b \\ 0 & 0 \end{pmatrix}$, with $x = E_{11}$ and $y = E_{12}$. Its center is 0 and its derived algebra is the line of $y$. In the basis $x, y$ the map $\operatorname{ad} x$ is $\operatorname{diag}(0, 1)$, so $\kappa(x, x) = 1$, and $\kappa$ vanishes on every pair with $y$. Chapter 1 shows that every Lie algebra of dimension 2 that is not abelian is this one. It is solvable and not nilpotent, and Chapters 1, 3 and 4 use it.

## The upper triangular algebra $\mathfrak{b}_2$

$\mathfrak{b}_2$ is the algebra of upper triangular $2 \times 2$ matrices, with the basis $E_{11}$, $E_{22}$ and $E_{12}$. Its brackets are $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{12}] = -E_{12}$ and $[E_{11}, E_{22}] = 0$. Its center is the line of the identity matrix, and its derived algebra is the line of $E_{12}$. Its Killing form is $\kappa(x, y) = (x_{11} - x_{22})(y_{11} - y_{22})$. It is the direct sum of its center and the ideal spanned by $E_{11}$ and $E_{12}$, which is the algebra of the previous section. Chapters 1, 3, 4 and 5 use it.

## The Heisenberg algebra

The Heisenberg algebra $\mathfrak{n}_3$ is the algebra of strictly upper triangular $3 \times 3$ matrices. With $x = E_{12}$, $y = E_{23}$ and $z = E_{13}$, its only bracket is $[x, y] = z$. Its center and its derived algebra are both the line of $z$. It is nilpotent, and its Killing form is 0. Its derivations form a space of dimension 6, and the inner derivations a subspace of dimension 2. Chapters 1, 3, 4 and 6 use it.

## The algebra $\mathfrak{so}_3$ and the cross product

$\mathbb{R}^3$ with the cross product is a Lie algebra, with $[e_1, e_2] = e_3$, $[e_2, e_3] = e_1$ and $[e_3, e_1] = e_2$. The map that sends $u$ to the matrix of $v \mapsto u \times v$ makes it the algebra $\mathfrak{so}_3$ of real skew-symmetric $3 \times 3$ matrices. Its center is 0, and it equals its derived algebra. Its Killing form is $-2$ times the dot product, with determinant $-8$, so it is negative definite. Over $\mathbb{C}$ the algebra becomes $\mathfrak{sl}_2$. Chapters 1, 4 and 5 use it.

## The algebra $\mathfrak{sl}_2$

$\mathfrak{sl}_2$ is the algebra of $2 \times 2$ matrices of trace 0, with the basis $e = E_{12}$, $h = E_{11} - E_{22}$ and $f = E_{21}$. Its brackets are $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$. Its center is 0, it equals its derived algebra, and over a field of characteristic not 2 it is simple. In the basis $e, h, f$ the matrix of $\kappa$ is $\begin{pmatrix} 0 & 0 & 4 \\ 0 & 8 & 0 \\ 4 & 0 & 0 \end{pmatrix}$, with determinant $-128$, and $\kappa(x, y) = 4 \operatorname{tr}(xy)$. Every chapter uses it.

## The algebras $\mathfrak{gl}_n$ and $\mathfrak{sl}_n$

$\mathfrak{gl}_n$ is the algebra of all $n \times n$ matrices, of dimension $n^2$. Its center is the line of scalar matrices, and its derived algebra is $\mathfrak{sl}_n$, of dimension $n^2 - 1$. Its Killing form is $2n \operatorname{tr}(xy) - 2 \operatorname{tr} x \operatorname{tr} y$, which vanishes when $x$ is the identity. The classical algebras $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$ have the dimensions $n^2 - 1$, $n(n - 1)/2$ and $n(2n + 1)$. Their Killing forms are $2n \operatorname{tr}(xy)$, $(n - 2) \operatorname{tr}(xy)$ and $(2n + 2) \operatorname{tr}(xy)$. Chapters 1, 4, 5 and 6 use them.

## The algebra $\mathfrak{sl}_3$

$\mathfrak{sl}_3$ has dimension 8, center 0, and it equals its derived algebra. Its Killing form is $6 \operatorname{tr}(xy)$. In the basis of the six $E_{ij}$ with $i \neq j$, then $E_{11} - E_{22}$ and $E_{22} - E_{33}$, the matrix of $\kappa$ has determinant $-5038848 = -3 \cdot 6^8$. Every derivation of $\mathfrak{sl}_3$ is inner. The diagonal matrices of trace 0 act on $E_{ij}$ by the six roots $\varepsilon_i - \varepsilon_j$, which form the root system $A_2$. Chapters 1, 2, 4, 5, 6, 7, 9, 11 and 12 use $\mathfrak{sl}_3$ and its modules.

::: figure fig:a9-root-systems {fig=a9-front-root-systems width=0.95}
The root systems of rank 2 in the plane, at one scale: (a) $A_2$, (b) $B_2$ and (c) $G_2$. The simple roots $\alpha_1$ and $\alpha_2$ are drawn in color, the other positive roots in black and the negative roots in gray. The short roots have length 1, and the long roots have length $\sqrt{2}$ in $B_2$ and $\sqrt{3}$ in $G_2$.
:::

## The algebras $\mathfrak{so}_4$, $\mathfrak{so}_5$ and $\mathfrak{sp}_4$

Over $\mathbb{C}$ the algebra $\mathfrak{so}_4$ of dimension 6 is $\mathfrak{sl}_2 \times \mathfrak{sl}_2$. Its four roots $\pm(\varepsilon_1 - \varepsilon_2)$ and $\pm(\varepsilon_1 + \varepsilon_2)$ form two orthogonal pairs, the root system $A_1 \times A_1$. So $\mathfrak{so}_4$ is semisimple and not simple. The algebras $\mathfrak{sp}_4$ and $\mathfrak{so}_5$ both have dimension $10 = 2 + 8$ and eight roots. The roots of $\mathfrak{sp}_4$ are $\pm 2\varepsilon_1$ and $\pm 2\varepsilon_2$, which are long, and $\pm \varepsilon_1 \pm \varepsilon_2$, which are short. The roots of $\mathfrak{so}_5$ are $\pm \varepsilon_1$ and $\pm \varepsilon_2$, which are short, and $\pm \varepsilon_1 \pm \varepsilon_2$, which are long. A turn by 45 degrees and a change of scale carry one set to the other. So the types $B_2$ and $C_2$ agree, and by the isomorphism theorem of Chapter 9 the algebras $\mathfrak{sp}_4$ and $\mathfrak{so}_5$ are isomorphic. Chapters 1, 4, 5, 6, 7, 9, 11 and 12 use one or more of these algebras.

## The root systems of rank 2, $G_2$ and $E_8$

In the numbering of Bourbaki, the Cartan matrices of $A_2$, $B_2$ and $G_2$ are $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, $\begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix}$ and $\begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix}$, with determinants 3, 2 and 1. The three systems have 6, 8 and 12 roots. Their Weyl groups are the dihedral groups of orders 6, 8 and 12. The highest roots are $\alpha_1 + \alpha_2$, $\alpha_1 + 2\alpha_2$ and $3\alpha_1 + 2\alpha_2$.

The simple Lie algebra of type $G_2$ has a Cartan subalgebra of dimension 2 and twelve roots, so its dimension is $2 + 12 = 14$. The root system $E_8$ in $\mathbb{R}^8$ has 240 roots, and the simple algebra of type $E_8$ has dimension $8 + 240 = 248$. The Weyl group of $E_8$ has order 696729600. Chapter 9 obtains both algebras from Serre's theorem, and Chapters 6, 7, 8, 9, 11 and 12 use $G_2$ as their hardest example in the plane.
