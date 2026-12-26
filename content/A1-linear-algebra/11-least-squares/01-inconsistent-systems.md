---
title: When Ax = b has no solution
---

A student measures the length of a table three times and reads 5.1, 4.9 and 5.3 decimeters. The unknown length $x$ must satisfy three equations, $x = 5.1$, $x = 4.9$ and $x = 5.3$, and no number satisfies all of them. Yet the student has a good answer in mind: the mean $5.1$. This section says in which sense the mean is the best answer, and it makes the same idea work for any system $A\mathbf{x} = \mathbf{b}$.

## Too many equations

The four points $(0, 1)$, $(1, 2)$, $(2, 2)$ and $(3, 4)$ of the plane lie almost on a line. A line $y = c + dt$ through all of them would satisfy four equations in the two unknowns $c$ and $d$:
$$ \begin{aligned} c &= 1 \\ c + d &= 2 \\ c + 2d &= 2 \\ c + 3d &= 4 \end{aligned} \qquad\text{or}\qquad \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} c \\ d \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 2 \\ 4 \end{bmatrix} . $$ {#eq:lsq-four-points}
The first two equations give $c = 1$ and $d = 1$, and then the third says $1 + 2 = 2$, which is false. So the system has no solution: the vector $\mathbf{b} = (1, 2, 2, 4)$ is not in the column space of the $4 \times 2$ matrix. This is the usual case. A matrix with more rows than columns has a column space of dimension at most $n$ in $\mathbb{R}^m$ with $m > n$. A vector $\mathbf{b}$ of measured data, with its small errors, almost never lies in it.

When there is no solution we can still ask for an $\mathbf{x}$ that makes $A\mathbf{x}$ as close to $\mathbf{b}$ as possible. "Close" needs a way to measure the gap, and we take the length of Chapter 1.

::: definition def:residual (Residual)
Let $A$ be an $m \times n$ matrix, $\mathbf{b}$ a vector of $\mathbb{R}^m$ and $\mathbf{x}$ a vector of $\mathbb{R}^n$. The **residual** of $\mathbf{x}$ is the vector $\mathbf{r} = \mathbf{b} - A\mathbf{x}$ of $\mathbb{R}^m$.
:::

::: lean def:residual
:::

::: definition def:least-squares-solution (Least squares solution)
A vector $\hat{\mathbf{x}}$ of $\mathbb{R}^n$ is a **least squares solution** of $A\mathbf{x} = \mathbf{b}$ when its residual is as short as possible:
$$ \lVert \mathbf{b} - A\hat{\mathbf{x}} \rVert \le \lVert \mathbf{b} - A\mathbf{x} \rVert \qquad\text{for every } \mathbf{x} \text{ in } \mathbb{R}^n . $$
:::

::: lean def:least-squares-solution
:::

The name comes from the square of the length. Entry $i$ of the residual is the error $r_i = b_i - (A\mathbf{x})_i$ of equation $i$, and $\lVert \mathbf{r} \rVert^2 = r_1^2 + \dots + r_m^2$. So a least squares solution makes the sum of the squares of the errors least. The length and its square are least at the same $\mathbf{x}$.

::: example ex:lsq-mean (Three measurements)
For the table, $A$ is the column $(1, 1, 1)$ and $\mathbf{b} = (5.1, 4.9, 5.3)$. The sum of the squared errors is
$$ (5.1 - x)^2 + (4.9 - x)^2 + (5.3 - x)^2 = 3(x - 5.1)^2 + 0.08 . $$
To check this, write each term as $((b_i - 5.1) - (x - 5.1))^2$ and expand. The cross terms are $-2(x - 5.1)$ times $(0 + (-0.2) + 0.2) = 0$, and the squares $0^2 + 0.2^2 + 0.2^2 = 0.08$ are left. The sum is least when $x = 5.1$, the mean. The least sum is $0.08$, and the residual is $(0, -0.2, 0.2)$.
:::

The same computation works for any $m$ numbers $b_1, \dots, b_m$: the least squares solution of $x = b_1, \dots, x = b_m$ is their mean. @exr:lsq-mean-minimizes asks you to prove this.

::: example ex:lsq-not-unique (A solution that is not unique)
Let $A$ have the two equal columns $(1, 1)$ and $(1, 1)$, and let $\mathbf{b} = (1, 3)$. Then $A\mathbf{x} = (x_1 + x_2)(1, 1)$, and the squared error $(1 - s)^2 + (3 - s)^2$ with $s = x_1 + x_2$ is least for $s = 2$. Each $\mathbf{x}$ with $x_1 + x_2 = 2$ is a least squares solution, for example $(2, 0)$, $(1, 1)$ and $(0, 2)$. They all have the same residual $(-1, 1)$.
:::

::: example ex:lsq-other-measures (Other ways to measure the gap)
Least squares is one choice among several.

1. The sum of the absolute values $|r_1| + \dots + |r_m|$ gives the method of least absolute deviations. For the numbers $1$, $2$ and $9$ it picks the median $2$, while least squares picks the mean $4$. The large value $9$ pulls the mean much more than the median.
2. The largest error $\max |r_i|$ gives the minimax fit. For $1$, $2$ and $9$ it picks $5$, the middle of the range.
3. Neither of these is the length of an inner product, so the geometry of Chapter 10 does not apply, and the best $\mathbf{x}$ does not come from linear equations.
:::

Least squares wins in most of science for the third reason. The squared length comes from the dot product, so the best $\mathbf{x}$ is given by a projection, and a projection is the solution of linear equations.

## The picture

As $\mathbf{x}$ runs through $\mathbb{R}^n$, the vector $A\mathbf{x}$ runs through the column space $C(A)$. So a least squares solution makes $A\hat{\mathbf{x}}$ the point of $C(A)$ nearest to $\mathbf{b}$. Chapter 10 found that point.

::: proposition prop:lsq-projection (Least squares and projection)
Let $\mathbf{p}$ be the orthogonal projection of $\mathbf{b}$ on $C(A)$. A vector $\hat{\mathbf{x}}$ is a least squares solution of $A\mathbf{x} = \mathbf{b}$ exactly when $A\hat{\mathbf{x}} = \mathbf{p}$. Least squares solutions exist, and all of them have the same residual $\mathbf{b} - \mathbf{p}$, which lies in $C(A)^{\perp}$.
:::

::: proof
The column space is a finite-dimensional subspace of $\mathbb{R}^m$, so it has an orthonormal basis by @cor:orth-basis-exists, and the projection $\mathbf{p}$ exists by @prop:orth-projection-formula. Since $\mathbf{p}$ lies in $C(A)$, there is an $\hat{\mathbf{x}}$ with $A\hat{\mathbf{x}} = \mathbf{p}$. By @thm:best-approximation, $\lVert \mathbf{b} - \mathbf{w} \rVert > \lVert \mathbf{b} - \mathbf{p} \rVert$ for each $\mathbf{w} \neq \mathbf{p}$ in $C(A)$. With $\mathbf{w} = A\mathbf{x}$ this says two things. If $A\hat{\mathbf{x}} = \mathbf{p}$, then $\hat{\mathbf{x}}$ is a least squares solution. If $A\hat{\mathbf{x}} \neq \mathbf{p}$, then the residual of $\hat{\mathbf{x}}$ is longer than that of a vector $\mathbf{x}$ with $A\mathbf{x} = \mathbf{p}$, so $\hat{\mathbf{x}}$ is not a least squares solution. The residual $\mathbf{b} - \mathbf{p}$ lies in $C(A)^{\perp}$ by @def:orthogonal-projection.
:::

::: lean prop:lsq-projection
:::

If $\mathbf{b}$ lies in $C(A)$, then $\mathbf{p} = \mathbf{b}$, and the least squares solutions are the ordinary solutions, with residual $\mathbf{0}$. So least squares does not change the answer when there is one. It only gives an answer when there is none.

::: example ex:lsq-opening (The opening example)
For the columns $\mathbf{a}_1 = (1, 1, 0)$ and $\mathbf{a}_2 = (0, 1, 1)$ and $\mathbf{b} = (1, 0, 0)$ of @fig:least-squares-opening, the plane $C(A)$ has the normal vector $\mathbf{n} = (1, -1, 1)$, since $\mathbf{n} \cdot \mathbf{a}_1 = \mathbf{n} \cdot \mathbf{a}_2 = 0$. So $C(A)^{\perp}$ is the line through $\mathbf{n}$, and the residual is the projection of $\mathbf{b}$ on that line:
$$ \mathbf{b} - \mathbf{p} = \frac{\mathbf{b} \cdot \mathbf{n}}{\mathbf{n} \cdot \mathbf{n}}\,\mathbf{n} = \tfrac13(1, -1, 1), \qquad \mathbf{p} = (1, 0, 0) - \tfrac13(1, -1, 1) = (\tfrac23, \tfrac13, -\tfrac13) . $$
Then $\hat x_1\mathbf{a}_1 + \hat x_2\mathbf{a}_2 = (\hat x_1, \hat x_1 + \hat x_2, \hat x_2) = \mathbf{p}$ gives $\hat x_1 = \tfrac23$ and $\hat x_2 = -\tfrac13$. The least squared error is $\lVert \mathbf{b} - \mathbf{p} \rVert^2 = \tfrac13$.
:::

This route through the normal vector works only when $C(A)^{\perp}$ is a line that we know. @sec:normal-equations gives a route that always works.

::: pitfall pit:lsq-scaling
Multiplying one equation by a number does not change the solutions of a system that has solutions, but it changes the least squares solution. The system $x = 1$, $x = 3$ has the least squares solution $2$. Write the second equation as $2x = 6$: the sum $(1 - x)^2 + (6 - 2x)^2$ is least at $x = 2.6$, since its derivative $-2(1 - x) - 4(6 - 2x) = 10x - 26$ is 0 there. The second equation now counts four times as much. Choose the scale of each equation on purpose, as @exr:lsq-weighted does.
:::

::: pitfall pit:lsq-vertical
For a line $y = c + dt$ the errors $r_i = y_i - (c + dt_i)$ are vertical gaps between the points and the line, not distances from the points to the line. Fitting $t$ as a function of $y$ uses horizontal gaps and gives another line, unless all the points lie on one line.
:::

::: check chk:inconsistent-systems
1. Find the least squares solution of $x = 1$, $x = 2$, $x = 6$, and the least sum of squared errors.
2. Show that the system $c + dt_i = y_i$ for the points $(0, 0)$, $(1, 1)$ and $(2, 1)$ has no solution.
3. If $\mathbf{b}$ is orthogonal to each column of $A$, what are the least squares solutions of $A\mathbf{x} = \mathbf{b}$?
:::
