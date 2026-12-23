---
title: Undecidable problems in mathematics
---

Words turn up in many parts of mathematics, and undecidable problems with them. This section names two of them and then asks what an undecidable problem says about a single question.

## Matrices

Given a finite set of square matrices with integer entries, is some product of them, with repetitions allowed, equal to the zero matrix? Such a set is called *mortal*. The pair
$$ A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix} $$
is mortal: $B A B B A B = 0$, and no shorter product is $0$ (@fig:rice-mortality). The matrix $A$ has determinant $-1$, so its powers are never $0$. $B$ is singular, but $B^4 = -B$, so every power of $B$ is $\pm B$, $\pm B^2$ or $\pm B^3$, and none of these is $0$. The zero needs both matrices.

::: figure fig:rice-mortality {fig=f5-rice-mortality width=1.0}
The products $B$, $B A$, $B A B$, up to $B A B B A B$, one more factor on the right at each step. The rank of the product drops from $2$ to $1$ and then to $0$. Each matrix is drawn as a grid of its entries, with zeros left blank.
:::

::: theorem thm:rice-mortality (Paterson; stated) {lean="none: the book states this result without a proof"}
No algorithm decides, for each finite set of $3 \times 3$ matrices with integer entries, whether it is mortal.
:::

Paterson proved this in 1970 by a reduction from the Post correspondence problem. For finite sets of $2 \times 2$ matrices the question is open.

## Equations in integers

Hilbert's tenth problem of 1900 asked for a method that decides whether a polynomial equation with integer coefficients, such as $x^2 - 2 y^2 = 1$, has a solution in integers. Matiyasevich proved in 1970, completing work of Davis, Putnam and Robinson, that no such method exists. The proof shows that every listable set is the set of $a$ for which some fixed polynomial $p(a, x_1, \dots, x_k) = 0$ has a solution in natural numbers [@matiyasevich1970]. Taking $K$ for the set gives a reduction from $K$ to the problem, once each unknown $x$ is replaced by $a^2 + b^2 + c^2 + d^2$, since by Lagrange the sums of four squares are the natural numbers. Chapter 13 proves it.

## One question at a time

An undecidable problem is a family of questions with no single method that answers them all. Each question has an answer. For each fixed $e$, either $e \in K$ or $e \notin K$, so one of the two programs "answer $1$" and "answer $0$" answers the question "is $e \in K$?" correctly, though we may not know which. What fails is a uniform method.

A single question can still be beyond reach. Take a consistent theory that a program can list and that contains enough arithmetic. Chapter 9 shows that there are programs $P_e$ such that $P_e$ does not halt on $e$, but the theory cannot prove it.

::: check chk:rice-mathematics
1. Is the set $\{ A \}$, with $A$ the matrix above, mortal? Is $\{ B \}$?
2. For each $e$, a program with a constant output answers "is $e \in K$?". Why does this not contradict @thm:halt-halting?
3. Is the question "does $x^2 - 2y^2 = 1$ have a solution in integers?" decidable?
:::
