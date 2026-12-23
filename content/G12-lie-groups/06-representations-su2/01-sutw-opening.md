---
title: Six numbers that split into one and five
---

Write a quadratic form on $\mathbb{R}^3$ as $Q(v) = v^{\mathsf{T}}Sv$ with a real symmetric $3 \times 3$ matrix $S$. A rotation $R \in SO(3)$ moves the form with the body: the new form is $v \mapsto Q(R^{-1}v)$, with the matrix
$$ R S R^{\mathsf{T}} . $$ {#eq:sutw-turn-form}
The symmetric matrices form a space of dimension $6$. It contains two subspaces that every rotation keeps: the line of the matrices $cI$, and the space $S_0$ of the symmetric matrices with trace $0$, of dimension $5$. Each symmetric matrix is in a unique way a sum
$$ S = \tfrac13(\operatorname{tr} S) I + \big( S - \tfrac13(\operatorname{tr} S) I \big) . $$ {#eq:sutw-trace-part}

::: proposition prop:sutw-five (The five numbers do not split)
The only subspaces of $S_0$ that all rotations keep are $0$ and $S_0$.
:::

::: proof
Let $W \ne 0$ be such a subspace, and let $S \ne 0$ be in $W$. There is an orthonormal basis of eigenvectors of $S$, and we can change the sign of one of them. So there is a rotation $R$ such that $RSR^{\mathsf{T}} = \operatorname{diag}(a, b, c)$ is in $W$. As $a + b + c = 0$ and $S \ne 0$, the three numbers are not all equal.

A turn by $90^\circ$ about a coordinate axis exchanges two entries of a diagonal matrix. So we can assume that $a \ne b$. Then $W$ contains $\operatorname{diag}(a, b, c) - \operatorname{diag}(b, a, c) = (a - b)\operatorname{diag}(1, -1, 0)$, which means that it contains the form $x^2 - y^2$. Turns by $90^\circ$ lead to $y^2 - z^2$ too. The turn by $45^\circ$ about the $z$-axis takes $x^2 - y^2$ to $2xy$ or to $-2xy$. In the same way $W$ contains $yz$ and $zx$. The forms $x^2 - y^2$, $y^2 - z^2$, $xy$, $yz$, $zx$ are linearly independent, so $\dim W \ge 5$.
:::

This proof needs a trick for each space. We want a method that works for all spaces on which rotations act.

::: example ex:sutw-elastic (The elastic law)
In an elastic solid the energy of a small deformation is a quadratic form on the space of the symmetric matrices, which has dimension $6$. A quadratic form in $6$ variables has $6 \cdot 7/2 = 21$ coefficients. So a crystal can need $21$ numbers. A material without a preferred direction has a law that all rotations keep. How many numbers does it need? The $21$ coefficients split under $SO(3)$ into pieces of the dimensions $1, 1, 5, 5, 9$ (@exr:sutw-elastic-law). The rotations fix only the pieces of dimension $1$. So two numbers are enough.
:::

The dimensions $1, 5, 9$ are odd, and this is no accident. We shall see that an irreducible complex representation of $SO(3)$ has the dimension $1, 3, 5, 7, \dots$, and that each of these numbers occurs once.

::: check chk:sutw-opening
1. Split the form $3x^2 + 2xy$ into a multiple of $x^2 + y^2 + z^2$ and a form with trace $0$.
2. Which rotations keep the form $x^2 + y^2 - 2z^2$?
3. The group $O(3)$ acts on the quadratic forms by @eq:sutw-turn-form too. Does the space $S_0$ split under a smaller group, the turns about the $z$-axis?
:::
