---
title: Exercises
---

::: exercise exr:two-by-two {level=1}
Solve each system by elimination and back substitution, and check your answer in both equations.

(a) $x + 3y = 5$, $2x - y = 3$.

(b) $2x + 4y = 6$, $3x + 5y = 7$.

(c) For the system of (a), draw the row picture and the column picture, as in @fig:row-picture-2d and @fig:column-picture-2d.
:::

::: exercise exr:three-by-three {level=1}
Solve by elimination and back substitution:

$$ \begin{aligned} x + 2y + z &= 3 \\ 2x + 5y + 3z &= 8 \\ -x + y + 4z &= 9 \end{aligned} $$

Write down each row operation you use.
:::

::: exercise exr:which-echelon {level=1}
For each matrix, say whether it is in echelon form, in reduced echelon form, or neither. For those in echelon form, give the pivot columns.

$$ \text{(a)} \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \end{bmatrix} \quad \text{(b)} \begin{bmatrix} 1 & 4 & 2 \\ 0 & 2 & 1 \\ 0 & 0 & 0 \end{bmatrix} \quad \text{(c)} \begin{bmatrix} 0 & 1 & 2 \\ 1 & 0 & 3 \end{bmatrix} \quad \text{(d)} \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix} \quad \text{(e)} \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix} \quad \text{(f)} \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} $$
:::

::: exercise exr:reduce-and-solve {level=1}
Bring the augmented matrix of the system $x_1 + 2x_2 - x_3 = 1$, $2x_1 + 4x_2 + x_3 = 5$ to reduced echelon form. Name the pivot variables and the free variables, and write all the solutions.
:::

::: exercise exr:read-solution-sets {level=1}
Each matrix is the reduced echelon form of the augmented matrix of a system. Say whether the system has no solution, exactly one, or infinitely many, and write the general solution when there is one.

$$ \begin{gathered} \text{(a)} \left[\begin{array}{rrr|r} 1 & 0 & 0 & 3 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & 2 \end{array}\right] \quad \text{(b)} \left[\begin{array}{rrr|r} 1 & 0 & 2 & 1 \\ 0 & 1 & -1 & 4 \\ 0 & 0 & 0 & 1 \end{array}\right] \\[6pt] \text{(c)} \left[\begin{array}{rrrr|r} 1 & -3 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 & 5 \\ 0 & 0 & 0 & 1 & -1 \end{array}\right] \quad \text{(d)} \left[\begin{array}{rrr|r} 1 & 0 & -1 & 0 \\ 0 & 1 & 2 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right] \end{gathered} $$
:::

::: exercise exr:special-solutions {level=1}
Find the reduced echelon form, the rank and the special solutions of

$$ A = \begin{bmatrix} 1 & 2 & 0 & -1 \\ 2 & 4 & 1 & 1 \end{bmatrix}. $$

Check each special solution $\mathbf{s}$ by computing $A\mathbf{s}$ as a combination of the columns of $A$.
:::

::: exercise exr:parameter-two {level=2}
For which numbers $h$ and $k$ does the system $x + hy = 2$, $4x + 8y = k$ have no solution, exactly one solution, or infinitely many? Describe each case in the row picture.
:::

::: exercise exr:parameter-three {level=2}
For which numbers $a$ does the system

$$ \begin{aligned} x + y + az &= 1 \\ x + ay + z &= 1 \\ ax + y + z &= 1 \end{aligned} $$

have no solution, exactly one, or infinitely many? Give the solution when there is exactly one.
:::

::: exercise exr:balance {level=2}
Balance each chemical equation with the smallest positive whole numbers, by setting up a homogeneous system and solving it.

(a) $x_1\,\mathrm{Fe} + x_2\,\mathrm{O_2} \to x_3\,\mathrm{Fe_2O_3}$ (iron rusts).

(b) $x_1\,\mathrm{C_2H_6} + x_2\,\mathrm{O_2} \to x_3\,\mathrm{CO_2} + x_4\,\mathrm{H_2O}$ (ethane burns).
:::

::: exercise exr:interpolation {level=2 compute=true}
A parabola $y = a + bx + cx^2$ passes through the points $(1, 2)$, $(2, 3)$ and $(3, 6)$.

(a) Write the three conditions as a linear system in the unknowns $a$, $b$, $c$, and solve it.

(b) Let $x_1$, $x_2$, $x_3$ be three different numbers. Show that the homogeneous system for a parabola through $(x_1, 0)$, $(x_2, 0)$ and $(x_3, 0)$ has only the trivial solution. Conclude that through any three points with different first coordinates there passes exactly one curve $y = a + bx + cx^2$.

(c) Check (a) with `RREFRat` from the examples, or with any program that row reduces fractions.
:::

::: exercise exr:consistency-condition {level=2}
Let $A = \begin{bmatrix} 1 & 2 \\ 2 & 5 \\ 3 & 7 \end{bmatrix}$. Find the condition on $\mathbf{b} = (b_1, b_2, b_3)$ for $A\mathbf{x} = \mathbf{b}$ to have a solution. Is there a solution for $\mathbf{b} = (1, 1, 2)$? For $\mathbf{b} = (1, 1, 1)$? What does the condition say in the column picture?
:::

::: exercise exr:roundabout {level=2}
Three one-way streets form a triangle with junctions $A$, $B$, $C$. Street 1 runs from $A$ to $B$, street 2 from $B$ to $C$, street 3 from $C$ to $A$. Each hour 300 cars enter the triangle at $A$, 100 leave at $B$ and 200 leave at $C$. Write one equation for each junction, find the general solution for the flows $x_1$, $x_2$, $x_3$, and find the smallest possible flow on each street.
:::

::: exercise exr:reversible {level=3}
(a) Show that if one row operation turns a matrix $A$ into $B$, then a row operation of the same kind turns $B$ into $A$. Write the entries of the rows before and after each step.

(b) Show that $\sim$ is an equivalence relation on the matrices of one size.

(c) The definition of $R_i \to R_i + cR_j$ asks for $i \ne j$. Show by an example that "$R_i \to R_i + cR_i$" can change the solution set of a system.
:::

::: exercise exr:more-unknowns-induction {level=3 lean=true}
Prove @cor:more-unknowns without the reduced echelon form, by induction on the number $m$ of equations. If no equation contains $x_1$, find a nonzero solution at once. Otherwise use one equation to remove $x_1$ from the others.
:::

::: exercise exr:all-rref-2x3 {level=3}
Find all $2 \times 3$ matrices in reduced echelon form. Sort them by their pivot columns, and use letters for entries that can be any number.
:::

::: exercise exr:one-for-all {level=3}
Let $A$ be an $n \times n$ matrix. Prove that if $A\mathbf{x} = \mathbf{b}$ has exactly one solution for one right side $\mathbf{b}$, then $A\mathbf{x} = \mathbf{c}$ has exactly one solution for every right side $\mathbf{c}$. Is the same true for a $3 \times 2$ matrix?
:::

::: exercise exr:lights-out {level=4 compute=true source=anderson1998}
The game Lights Out is played on a $5 \times 5$ board of lights. Pressing a light switches it and its neighbours above, below, left and right (on or off), as in @fig:lights-out. The aim is to switch all lights off.

(a) Show that the order of the presses does not matter, and that pressing a light twice does nothing. So a solution is a set of lights to press, a vector $\mathbf{x}$ with 25 entries 0 or 1.

(b) Write the game as a linear system $A\mathbf{x} = \mathbf{b}$ with 25 equations in the field with two elements, where $1 + 1 = 0$. Here $\mathbf{b}$ is the starting board.

(c) Row reduce $A$ by a program, working modulo 2, and find its rank. Which boards can be switched off? Is the board of @fig:lights-out (a) one of them, and how many presses does the shortest solution need?

(d) What fraction of all $2^{25}$ boards can be switched off?

Anderson and Feil [@anderson1998] solve the game in this way.
:::

::: figure fig:lights-out {fig=a1-lights-out width=0.5}
Lights Out on a $5 \times 5$ board. Pressing the marked square in (a) switches it and its four neighbours, which gives the board (b).
:::

::: exercise exr:gauss-jordan-count {level=4 compute=true source=trefethenbau1997}
@prop:elimination-count counts elimination followed by back substitution. Count the operations of @alg:gauss-jordan on an $n \times (n + 1)$ augmented matrix with nonzero pivots and no swaps, when it does no arithmetic on the entries it knows will become 0 or 1. Show that the count is $n^3$ plus terms of lower degree in $n$, against $\frac{2}{3}n^3$ plus lower terms for elimination with back substitution, and explain where the extra half comes from. Then time both on random systems with a program and compare with your counts. Trefethen and Bau [@trefethenbau1997, Lecture 20] discuss the count.
:::

## Talk about it

1. Explain to a friend why a system with more unknowns than equations never has exactly one solution. Then find together a system with more equations than unknowns that has exactly one, and one that has infinitely many.
2. For two equations in two unknowns, which picture do you find more helpful, the row picture or the column picture? For five equations in five unknowns? Discuss with a partner what each picture can show that the other cannot.
3. A computer program returns a solution of a system with 1000 unknowns. Discuss how you would check it. What does it tell you if $A\mathbf{x}$ is close to $\mathbf{b}$, and what does it not tell you? Use @fig:roundoff.
4. Teach the main idea of @sec:elimination to someone who knows school algebra: why does replacing an equation by its sum with a multiple of another keep the same solutions? Use the two lines of @fig:row-op-pencil, and no more than one formula.
5. Project: write a short program, in any language or in a spreadsheet, that row reduces a matrix of fractions. Test it on the grain problem of the chapter opening and on two systems of your own, then use it, working modulo 2, to solve a Lights Out board that a friend sets up. Show your friend the presses and how the program found them.
