---
title: A shorter scan
---

The picture in @fig:cpsr-scan has $16\,384$ values, and the scanner measured $2049$ numbers. A count of equations says that the rest of the picture is free. But the picture has few edges, so its differences are nearly all $0$. The method knows only this, and not where the edges are. That is enough here to replace seven eighths of the data.

## The linear problem

We study the question for vectors. An unknown vector $x \in \mathbb{K}^N$ is $k$-sparse, and we can take $m$ linear measurements, with $m$ smaller than $N$. They are the entries of $y = Ax$, where the **measurement matrix** $A$ has $m$ rows. We may choose $A$, but before we know anything about $x$. **Compressed sensing** is the task to recover $x$ from $y$, for all sparse vectors $x$ with one matrix.

The system $Ax = y$ has infinitely many solutions, since the null space of $A$ has at least the dimension $N - m$. The solution of smallest Euclidean norm is easy to compute. For independent rows it is $w = A^* (AA^*)^{-1} y$. But it spreads the signal over all entries, as @fig:cpsr-vector will show. Basis pursuit takes the solution of smallest 1-norm instead (@def:sprs-basis-pursuit, now for any matrix $A$).

::: example ex:cpsr-one-entry (One nonzero entry)
Let $A$ have the rows $(1, 1, \dots, 1)$ and $(1, 2, \dots, N)$. If $x$ has one nonzero entry $c$ at the place $j$, then $y = (c, jc)$. So two measurements determine $x$, for every $N$: the first one is the value, and the quotient $\frac{y_2}{y_1}$ is the place.

Basis pursuit does not always find this vector. For $x = 2e_2$ the data are $(2, 4)$, and $e_1 + e_3$ has the same data and the same 1-norm. So two questions are different. Do the data determine the sparse vector? And does the method find it?
:::

::: example ex:cpsr-vector (The running vector)
Our signal has length $N = 256$ and $8$ nonzero entries. Their places are random, their signs are random, and their sizes are random numbers between $1$ and $2$. The matrix $A$ has $m = 64$ rows, and its entries are independent normal variables with the mean $0$ and the variance $\frac{1}{64}$. @fig:cpsr-vector shows the vector, the data $y = Ax$ and two solutions of the system.

The solution of smallest Euclidean norm has the relative error $\frac{\lVert w - x \rVert}{\lVert x \rVert} = 0.906$. Its largest entry has the size $0.46$, although no nonzero entry of $x$ is smaller than $1.22$. The solution of smallest 1-norm agrees with $x$ in all $256$ entries, up to an error of $10^{-12}$.
:::

::: figure fig:cpsr-vector {fig=c6-cpsr-vector width=0.95}
The running vector, its $64$ measurements, the solution of smallest Euclidean norm and the solution of smallest 1-norm.
:::

The $64$ data are a quarter of the length of $x$. If someone told us the $8$ places, then $8$ equations would be enough to find the $8$ values. So we pay with $56$ more equations for not knowing the places.

Nobody chose the matrix with care. This is the main point of the chapter: a random matrix is a good measurement matrix, and one does not have to adapt it to the signal. We need three steps. First we ask which matrices make basis pursuit work (Sections 10.2 to 10.4). Then we allow noise and vectors that are only nearly sparse (@sec:cpsr-stable). Then we prove that random matrices have the property when $m$ is large enough, and that no matrix has it when $m$ is too small (Sections 10.6 and 10.7).

::: check chk:cpsr-opening
1. A $64 \times 256$ matrix has rank $64$. What is the dimension of its null space?
2. Take $A$ with the rows $e_1, \dots, e_{64}$ of the unit matrix, so we measure the first $64$ entries. Which sparse vectors have the data $0$?
3. Why is the solution of smallest Euclidean norm orthogonal to the null space of $A$?
:::
