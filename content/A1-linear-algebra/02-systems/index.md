---
title: Systems of linear equations
---

About two thousand years ago, a Chinese book of problems, the *Nine Chapters on the Mathematical Art*, asked this question. Three bundles of a good crop, two bundles of a middling crop and one bundle of a poor crop yield 39 measures of grain. Two good, three middling and one poor yield 34 measures. One good, two middling and three poor yield 26 measures. How much grain does one bundle of each crop yield? The book solved it with rods on a counting board, by a method that we still use and still teach [@hart2011, Chapter 1]. In our notation the question is a system of three equations in three unknowns:

$$ \begin{aligned} 3x + 2y + z &= 39 \\ 2x + 3y + z &= 34 \\ x + 2y + 3z &= 26 \end{aligned} $$

Guessing does not get far here; the answer is not in whole numbers. This chapter gives the method, which works the same way for three equations or for three thousand. It also gives two pictures that show what the method finds. @fig:systems-opening draws both pictures for a system that we use all through the chapter. On the left, each equation is a plane in space, and the solution is the one point on all three planes. On the right, the columns of the system are arrows, and the solution says how many of each arrow to add to reach the right side.

::: figure fig:systems-opening {fig=a1-systems-opening width=1.0}
The two pictures of the system $x + y + z = 6$, $2x + y - z = 1$, $x - y + 2z = 5$. (a) Each equation is a plane; the three planes meet in the one point $(1, 2, 3)$, and each pair meets in a grey line through it. (b) The same numbers $1, 2, 3$ are the weights of the columns: $\mathbf{a}_1 + 2\mathbf{a}_2 + 3\mathbf{a}_3$ ends at the right side $\mathbf{b}$.
:::

The method is elimination. You will use it in every chapter that follows: to decide whether vectors are independent, to invert a matrix, to find eigenvectors, to fit a line to data. So we take it slowly, prove that it is correct, and count what it costs.

## Goals

After this chapter you can:

- draw a small system in two ways, as lines or planes that meet and as a combination of columns that reaches the right side;
- solve a system by elimination and back substitution, and reduce any matrix to its reduced echelon form by hand and with the Go listings;
- decide from the reduced echelon form whether a system has no solution, one solution or infinitely many, and write all the solutions as one particular solution plus the solutions of the homogeneous system;
- prove that row operations do not change the solutions, and that the reduced echelon form of a matrix is unique;
- set up a system for currents in a circuit, flows in a road network and the atoms of a chemical reaction;
- count the operations of elimination, and explain why a computer chooses its pivots and loses digits.

## Prerequisites

<!-- mhb:allow C006 S11 is a prerequisite of S24 through S12 to S23, which are not written yet -->
You need the [[vector>|vectors]], [[linear-combination>|linear combinations]], [[line>|lines]] and [[plane>|planes]] of Chapter 1, and the [[linear-equation|linear equations]] and [[solution-set|solution sets]] of school algebra (S11). @sec:networks uses Ohm's law for a resistor, which the section states again.
