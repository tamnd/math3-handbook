---
title: Homogeneous systems
---

A homogeneous system $A\mathbf{x} = \mathbf{0}$ always has a solution: $\mathbf{x} = \mathbf{0}$, since $A\mathbf{0} = \mathbf{0}$. This is the **trivial solution**. So the question for a homogeneous system is never whether it is consistent. The question is whether it has a solution other than $\mathbf{0}$, and Chapters 4 and 5 are built on that question. A nonzero solution of $A\mathbf{x} = \mathbf{0}$ is a combination of the columns of $A$, with weights not all zero, that adds up to nothing; it says that some column can be built from the others. Chemists meet the question when they balance a reaction (@sec:networks), and Chapter 5 builds the idea of dimension on it.

Look first at one equation in three unknowns, $x + 2y - z = 0$. Its solutions form a plane through the origin. Row reduction has nothing to do: the matrix $[1 \;\; 2 \;\; {-1}]$ is in reduced echelon form already, $x$ is the pivot variable, and $y$ and $z$ are free. The special solutions are

$$ \mathbf{s}_1 = \begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix} \ (y = 1, z = 0), \qquad \mathbf{s}_2 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} \ (y = 0, z = 1), $$

and by @thm:rank-nullity the solutions are the combinations $c_1\mathbf{s}_1 + c_2\mathbf{s}_2$. @fig:null-plane draws the plane with the two special solutions in it. Their sum $(-1, 1, 1)$ lies in the same plane, and so does every multiple of either: you can check $-1 + 2 - 1 = 0$.

::: figure fig:null-plane {fig=a1-null-plane width=0.5}
The solutions of $x + 2y - z = 0$ form a plane through the origin. The special solutions $\mathbf{s}_1 = (-2, 1, 0)$ and $\mathbf{s}_2 = (1, 0, 1)$ lie in it, and so does their sum: the plane is closed under addition and under multiples.
:::

## Sums and multiples of solutions

What the figure shows for one plane holds for every homogeneous system.

::: proposition prop:homogeneous-closed (Solutions of a homogeneous system)
If $\mathbf{x}$ and $\mathbf{y}$ solve $A\mathbf{x} = \mathbf{0}$, then so do $\mathbf{x} + \mathbf{y}$ and $c\mathbf{x}$ for each number $c$.
:::

::: proof
By @prop:mulvec-linear, $A(\mathbf{x} + \mathbf{y}) = A\mathbf{x} + A\mathbf{y} = \mathbf{0} + \mathbf{0} = \mathbf{0}$ and $A(c\mathbf{x}) = c(A\mathbf{x}) = c\mathbf{0} = \mathbf{0}$.
:::

::: lean prop:homogeneous-closed
:::

So the solutions of a homogeneous system form a set that contains $\mathbf{0}$ and is closed under sums and multiples. Chapter 4 calls such a set a subspace, and this one the null space of $A$. A system with a nonzero right side has no such property. The solutions of $x + 2y = 4$ in @fig:particular-plus-null do not contain $\mathbf{0}$, and the sum of the solutions $(4, 0)$ and $(0, 2)$ is $(4, 2)$, which is not a solution.

## More unknowns than equations

When does a homogeneous system have a nonzero solution? Exactly when it has a free variable. If there is a free variable, its special solution has an entry 1 and is not $\mathbf{0}$. If there is none, @thm:rank-nullity says that the only solution is the empty combination, $\mathbf{0}$. So $A\mathbf{x} = \mathbf{0}$ has only the trivial solution if and only if $\operatorname{rank} A = n$, the number of unknowns. Since the rank is at most the number of rows, a short wide matrix cannot reach that.

::: corollary cor:more-unknowns (More unknowns than equations)
A homogeneous system with more unknowns than equations has a solution other than $\mathbf{0}$.
:::

::: proof
Let the system be $A\mathbf{x} = \mathbf{0}$ with $m$ equations and $n > m$ unknowns. Each pivot of $\operatorname{rref}(A)$ lies in its own row, so $\operatorname{rank} A \le m < n$. At least one column has no pivot, so there is a free variable, and its special solution is a solution with an entry 1.
:::

The corollary counts and does not compute: it tells us that a nonzero solution exists without finding it. It is the reason that three vectors in $\mathbb{R}^2$, or five vectors in $\mathbb{R}^4$, can never be independent. Chapter 5 uses it to prove that every basis of a space has the same number of vectors.

## What the special solutions say about the columns

Go back to the matrix of @eq:free-example, with columns $\mathbf{a}_1 = (1, 2, 1)$, $\mathbf{a}_2 = (3, 6, 3)$, $\mathbf{a}_3 = (0, 1, 2)$ and $\mathbf{a}_4 = (2, 7, 8)$. It has 3 rows and 4 columns, so @cor:more-unknowns promises a nonzero solution of $A\mathbf{x} = \mathbf{0}$, and @sec:row-reduction found two, the special solutions $\mathbf{s}_1 = (-3, 1, 0, 0)$ and $\mathbf{s}_2 = (-2, 0, -3, 1)$. Check them in the column picture. $A\mathbf{s}_1 = -3\mathbf{a}_1 + \mathbf{a}_2$, and

$$ -3 \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} + \begin{bmatrix} 3 \\ 6 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}, \qquad -2 \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} - 3 \begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix} + \begin{bmatrix} 2 \\ 7 \\ 8 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}. $$

Read as statements about the columns, the two special solutions say $\mathbf{a}_2 = 3\mathbf{a}_1$ and $\mathbf{a}_4 = 2\mathbf{a}_1 + 3\mathbf{a}_3$. Each free column is a combination of the pivot columns before it, and the special solution records the weights. The pivot columns $\mathbf{a}_1$ and $\mathbf{a}_3$ are the ones that cannot be built from earlier columns. Every combination of the four columns is already a combination of $\mathbf{a}_1$ and $\mathbf{a}_3$. So in the column picture of this system the four columns span only a plane in $\mathbb{R}^3$, which is why $\mathbf{b} = (1, 4, 6)$ in @sec:general-solution could miss it.

Chapter 5 turns this into a theorem: the pivot columns of $A$ are a basis of the span of the columns, and the rank is its dimension.

A square matrix is the case that comes up most. For an $n \times n$ matrix $A$ the following four statements say the same thing. First, $A\mathbf{x} = \mathbf{0}$ has only the trivial solution. Second, $\operatorname{rank} A = n$. Third, $\operatorname{rref}(A)$ is the matrix with 1 on the diagonal and 0 elsewhere. Fourth, $A\mathbf{x} = \mathbf{b}$ has exactly one solution for every $\mathbf{b}$. The first three are equal by what we have proved, and the fourth follows from @cor:consistency, since $[A \mid \mathbf{b}]$ has only $n$ rows and so cannot have more than $n$ pivots. Chapter 3 calls such a matrix invertible.

::: lean cor:more-unknowns
:::

::: pitfall pit:homogeneous-only
@cor:more-unknowns is about homogeneous systems. A system with more unknowns than equations and a nonzero right side can have no solution at all: $x + y + z = 1$, $x + y + z = 2$. What the corollary gives is that, if such a system has a solution, it has infinitely many.
:::

::: pitfall pit:more-equations
More equations than unknowns does not force the trivial solution to be the only one. The three equations $x + y = 0$, $2x + 2y = 0$, $3x + 3y = 0$ have the solution $(1, -1)$. Only the rank counts.
:::

::: check chk:homogeneous
1. Find the special solutions of $x_1 - x_2 + 2x_3 - x_4 = 0$.
2. Does $\left[\begin{smallmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{smallmatrix}\right]\mathbf{x} = \mathbf{0}$ have a nonzero solution? Answer without computing, then find one.
3. If $\mathbf{x}$ solves $A\mathbf{x} = \mathbf{0}$ and $\mathbf{y}$ solves $A\mathbf{y} = \mathbf{b}$, what does $\mathbf{x} + \mathbf{y}$ solve?
4. For which numbers $k$ does $x + ky = 0$, $kx + 4y = 0$ have a nonzero solution?
:::
