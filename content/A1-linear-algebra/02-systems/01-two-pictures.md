---
title: Two pictures
---

Here are two equations in two unknowns:

$$ \begin{aligned} x - 2y &= 1 \\ 3x + 2y &= 11 \end{aligned} $$ {#eq:two-by-two}

You may have solved such a pair in school by substitution. The first equation gives $x = 1 + 2y$; put that into the second and you get $3 + 6y + 2y = 11$, so $y = 1$ and then $x = 3$. Substitution works for two equations, but it gets lost in the bookkeeping for five. Before we build a method that does not get lost, we look at this small system in two ways. Each way is a picture, and each picture explains something that the other one hides.

## The row picture

Take one equation at a time. The pairs $(x, y)$ with $x - 2y = 1$ form a [[line>]] in the plane; $(1, 0)$, $(3, 1)$ and $(5, 2)$ are three of its points. The pairs with $3x + 2y = 11$ form a second line, through $(1, 4)$ and $(3, 1)$. A solution of the system has to satisfy both equations, so it is a point on both lines. @fig:row-picture-2d draws the two lines. They cross at $(3, 1)$, and you can check that point in both equations: $3 - 2 = 1$ and $9 + 2 = 11$.

::: figure fig:row-picture-2d {fig=a1-row-picture-2d width=0.55}
The row picture of @eq:two-by-two. Each equation is a line, and the solution $(3, 1)$ is the one point that lies on both lines.
:::

This way of looking is the **row picture**. Draw each equation of the system on its own, as a line in the plane or a [[plane>]] in space, and look for the points that lie on all of them. It is the picture of school algebra, and it works well for two unknowns. For three unknowns you have to draw planes in space, which is harder, and for four unknowns you cannot draw it at all.

## The column picture

Now read the same system down the columns instead of along the rows. The numbers that multiply $x$ form one [[vector>]], the numbers that multiply $y$ form a second vector, and the right sides form a third:

$$ x \begin{bmatrix} 1 \\ 3 \end{bmatrix} + y \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$ {#eq:two-by-two-columns}

This one equation between vectors says the same as the two equations of @eq:two-by-two. Its first entries say $x - 2y = 1$, and its second entries say $3x + 2y = 11$. But the question now sounds different. It asks: which [[linear-combination>|linear combination]] of the vectors $\mathbf{a}_1 = (1, 3)$ and $\mathbf{a}_2 = (-2, 2)$ is the vector $\mathbf{b} = (1, 11)$? The answer is the same pair of numbers, $x = 3$ and $y = 1$:

$$ 3 \begin{bmatrix} 1 \\ 3 \end{bmatrix} + 1 \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 - 2 \\ 9 + 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$

@fig:column-picture-2d draws this sum. Three copies of $\mathbf{a}_1$ and one copy of $\mathbf{a}_2$, put head to tail, end at the point $\mathbf{b}$.

::: figure fig:column-picture-2d {fig=a1-column-picture-2d width=0.55}
The column picture of the same system. The columns $\mathbf{a}_1$ and $\mathbf{a}_2$ are vectors, and $3\mathbf{a}_1 + \mathbf{a}_2 = \mathbf{b}$: the solution $x = 3$, $y = 1$ says how many of each column to add.
:::

This is the **column picture**: the columns of the system are vectors, the unknowns are the weights, and a solution is a choice of weights that makes the combination of the columns reach the right side. The two pictures show different things. In the row picture the solution is a point where lines cross. In the column picture the solution is a list of weights, and the point you look at is $\mathbf{b}$. The row picture explains why a system can have no solution or a whole line of solutions. The column picture turns the question into a question about combinations of vectors, and from Chapter 4 on that question leads the book. A system can be solved exactly when $\mathbf{b}$ lies in the [[span>]] of the columns.

## Linear systems and their matrices

We now say in general what a system is. The pattern of @eq:two-by-two is: each equation adds up numbers times unknowns and sets the sum equal to a number.

::: definition def:linear-system (Linear system)
Let $m$ and $n$ be positive integers. A **linear system** of $m$ equations in the $n$ unknowns $x_1, \dots, x_n$ is a list of equations

$$ \begin{aligned} a_{11}x_1 + a_{12}x_2 + \dots + a_{1n}x_n &= b_1 \\ a_{21}x_1 + a_{22}x_2 + \dots + a_{2n}x_n &= b_2 \\ &\;\;\vdots \\ a_{m1}x_1 + a_{m2}x_2 + \dots + a_{mn}x_n &= b_m \end{aligned} $$

<!-- mhb:allow C006 S11 is a prerequisite of S24 through S12 to S23, which are not written yet -->
where the coefficients $a_{ij}$ and the right sides $b_i$ are given real numbers. A solution of the system is a vector $\mathbf{x} = (x_1, \dots, x_n)$ in $\mathbb{R}^n$ that satisfies all $m$ equations. The [[solution-set|solution set]] of the system is the set of all its solutions.
:::

The word "linear" says what may appear: each unknown is multiplied by a number, and the products are added. An equation such as $x^2 + y = 1$ is not linear, and neither is $xy = 2$ or $\sin x = y$. The first index of $a_{ij}$ names the equation and the second names the unknown, so $a_{23}$ is the coefficient of $x_3$ in the second equation.

The coefficients fill a table with $m$ rows and $n$ columns, the **coefficient matrix** $A$ of the system. Its entry in row $i$ and column $j$ is $a_{ij}$. Row $i$ holds the coefficients of equation $i$, and column $j$ holds the coefficients of the unknown $x_j$ in all the equations. For @eq:two-by-two,

$$ A = \begin{bmatrix} 1 & -2 \\ 3 & 2 \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$

Chapter 3 studies matrices for their own sake. Here a matrix is a way to write a system without writing the unknowns again and again. The column picture tells us how a matrix should act on a vector. Let $A$ be a matrix with $m$ rows and $n$ columns $\mathbf{a}_1, \dots, \mathbf{a}_n$, which are vectors in $\mathbb{R}^m$, and let $\mathbf{x}$ be in $\mathbb{R}^n$. The **matrix-vector product** of $A$ and $\mathbf{x}$ is the combination of the columns with the entries of $\mathbf{x}$ as weights:

$$ A\mathbf{x} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 + \dots + x_n \mathbf{a}_n. $$ {#eq:matrix-vector}

The product is a vector in $\mathbb{R}^m$, and it is defined only when the number of entries of $\mathbf{x}$ is the number of columns of $A$. With this product, the whole system of @def:linear-system is one equation:

$$ A\mathbf{x} = \mathbf{b}. $$ {#eq:system}

There is a second way to compute $A\mathbf{x}$, by rows. Entry $i$ of $x_1 \mathbf{a}_1 + \dots + x_n \mathbf{a}_n$ is $a_{i1}x_1 + \dots + a_{in}x_n$, which is the [[dot-product>|dot product]] of row $i$ of $A$ with $\mathbf{x}$. So @eq:system says two things at once. By columns, it says that a combination of the columns is $\mathbf{b}$. By rows, it says that the dot product of each row with $\mathbf{x}$ is the matching entry of $\mathbf{b}$, and these are the $m$ equations of the row picture.

::: example ex:matrix-vector (Two ways to multiply)
Let $A$ be the matrix of @eq:two-by-two and $\mathbf{x} = (3, 1)$. By columns,

$$ A\mathbf{x} = 3 \begin{bmatrix} 1 \\ 3 \end{bmatrix} + 1 \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$

By rows, the first entry is $(1, -2) \cdot (3, 1) = 3 - 2 = 1$ and the second is $(3, 2) \cdot (3, 1) = 9 + 2 = 11$. Both ways give $\mathbf{b}$, so $\mathbf{x} = (3, 1)$ solves $A\mathbf{x} = \mathbf{b}$. For a hand computation the rows are faster; for understanding, the columns tell you more.
:::

The product has two rules that we use again and again. They say that $A$ treats sums and multiples of vectors the way a number treats them.

::: proposition prop:mulvec-linear (The product is linear)
For a matrix $A$, vectors $\mathbf{x}$, $\mathbf{y}$ and a number $c$: $A(\mathbf{x} + \mathbf{y}) = A\mathbf{x} + A\mathbf{y}$ and $A(c\mathbf{x}) = c(A\mathbf{x})$.
:::

::: proof
Let $A$ have the columns $\mathbf{a}_1, \dots, \mathbf{a}_n$. By @eq:matrix-vector, $A(\mathbf{x} + \mathbf{y}) = (x_1 + y_1)\mathbf{a}_1 + \dots + (x_n + y_n)\mathbf{a}_n$. Multiply out each term and collect the terms with $x$ and the terms with $y$; the result is $(x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n) + (y_1\mathbf{a}_1 + \dots + y_n\mathbf{a}_n) = A\mathbf{x} + A\mathbf{y}$. In the same way, $A(c\mathbf{x}) = (cx_1)\mathbf{a}_1 + \dots + (cx_n)\mathbf{a}_n = c(x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n) = c(A\mathbf{x})$. Both steps use only the rules for sums and multiples of vectors from Chapter 1.
:::

Lean states the two rules as one statement, joined by the sign $\land$ for "and":

::: lean prop:mulvec-linear
:::

One kind of system comes up so often that it gets its own name.

::: definition def:homogeneous-system (Homogeneous system)
A linear system $A\mathbf{x} = \mathbf{b}$ is **homogeneous** if all its right sides are zero, that is, if $\mathbf{b} = \mathbf{0}$.
:::

A homogeneous system $A\mathbf{x} = \mathbf{0}$ always has at least one solution, the [[zero-vector>|zero vector]], because $A\mathbf{0}$ is a combination of the columns with all weights zero. In the row picture its lines or planes all pass through the origin. @sec:homogeneous asks when it has other solutions.

## Three equations in three unknowns

The running example of this chapter is

$$ \begin{aligned} x + y + z &= 6 \\ 2x + y - z &= 1 \\ x - y + 2z &= 5 \end{aligned} $$ {#eq:three-by-three}

In the row picture each equation is a plane in space, with the [[normal-vector>|normal vector]] $(1, 1, 1)$, $(2, 1, -1)$ or $(1, -1, 2)$ as in Chapter 1. Two of the planes meet in a line, and the third plane cuts that line in one point. The opening figure of the chapter, @fig:systems-opening, draws the three planes and the point $(1, 2, 3)$ where they meet. Check it: $1 + 2 + 3 = 6$, $2 + 2 - 3 = 1$ and $1 - 2 + 6 = 5$.

In the column picture there are three columns in $\mathbb{R}^3$, and the same three numbers are their weights:

$$ 1 \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} + 2 \begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix} + 3 \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 + 2 + 3 \\ 2 + 2 - 3 \\ 1 - 2 + 6 \end{bmatrix} = \begin{bmatrix} 6 \\ 1 \\ 5 \end{bmatrix}. $$

The row picture in space is hard to draw by hand, and three planes can meet in ways that are hard to see. The column picture is still three arrows and a sum. With four unknowns neither picture can be drawn, but the column picture still makes sense: a combination of four vectors in $\mathbb{R}^4$.

## How many solutions

The row picture shows at once that a system need not have exactly one solution. @fig:lines-three-cases shows the three things that can happen to two lines in the plane.

::: figure fig:lines-three-cases {fig=a1-lines-three-cases width=0.85}
Two equations in two unknowns. (a) $x + y = 3$ and $x - y = 1$ cross in the one point $(2, 1)$. (b) $x + y = 3$ and $x + y = 1$ are parallel: no point lies on both. (c) $x + y = 3$ and $2x + 2y = 6$ are the same line, and every point of it is a solution.
:::

In (b) the left sides are equal and the right sides are not, so a solution would make $3 = 1$. In (c) the second equation is twice the first, so it adds nothing, and the solution set is a whole line. In space there are more ways for three planes to meet. @fig:planes-meet shows the three outcomes. Case (c) is worth a second look: no two of the three planes are parallel, yet no point lies on all three. The first two equations, $z = 3$ and $x = 1$, force $x + z = 4$, and the third asks for $x + z = 5$.

::: figure fig:planes-meet {fig=a1-planes-meet width=0.9}
Three planes in space. (a) The planes of @eq:three-by-three meet in one point. (b) The planes $z = 3$, $x = 1$ and $x + z = 4$ share a whole line. (c) The planes $z = 3$, $x = 1$ and $x + z = 5$ meet two at a time in three parallel lines, and no point lies on all three.
:::

In every picture so far the solution set is empty, a single point, or infinite. It is never two points or five. @sec:general-solution proves that this holds for every linear system, with any number of equations and unknowns.

::: pitfall pit:rows-and-columns
A row of $A$ holds the coefficients of one equation; a column holds the coefficients of one unknown in all the equations. For @eq:two-by-two the first column is $(1, 3)$, not $(1, -2)$. If you write the rows as the vectors of the column picture, you solve a different system.
:::

::: pitfall pit:counting-equations
The numbers of equations and unknowns do not decide the number of solutions. Three equations in three unknowns can have no solution, as in @fig:planes-meet (c), and two equations in two unknowns can have infinitely many, as in @fig:lines-three-cases (c).
:::

::: check chk:two-pictures
1. Write the system $2x + y = 5$, $x - y = 1$ as a combination of two columns, and find the weights that reach the right side.
2. Draw the row picture of $x + 2y = 3$, $2x + 4y = 5$. How many solutions are there?
3. Compute $A\mathbf{x}$ by columns and by rows for $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \end{bmatrix}$ and $\mathbf{x} = (1, 1, 1)$.
4. Which of these equations are linear in $x$ and $y$: $3x - y = 0$, $xy = 1$, $x + 2 = y$, $x + 1/y = 2$?
:::
