---
title: Notes
---

## History

For a long time a square table of numbers was only a way to compute a determinant. James Joseph Sylvester used the word matrix for such a table in 1850 [@oconnor1996]. Arthur Cayley made the table into an object with its own algebra in his memoir of 1858 [@cayley1858]. He defined the sum and the product of matrices, the matrix that acts as 1, and the inverse of a matrix. He also noted that the product depends on the order. He came to the product from the composition of two linear changes of variables, which is @thm:product-composition. Cayley worked mostly with $2 \times 2$ and $3 \times 3$ matrices, and he wrote that he had checked some of his results only for these sizes.

Elimination is much older than matrices, and @sec:lu shows that it is a factorization written in another form. In 1948 Alan Turing studied the errors of elimination on the first computers [@turing1948]. He described the method as the factorization of a matrix into a lower and an upper triangular matrix. The name LU and the modern view, in which an algorithm is a factorization, grew from that work. [@golubvanloan2013, Chapter 3] presents elimination in this way, with the details of pivoting and of the count of operations.

For more than a century everyone assumed that a product of two $n \times n$ matrices needs about $n^3$ multiplications. In 1969 Volker Strassen showed that seven products of blocks are enough for a product of $2 \times 2$ block matrices, so that about $n^{2.81}$ operations are enough [@strassen1969]. @exr:strassen goes through his formulas. Later methods lowered the exponent further, below $2.38$, but their constants are so large that programs do not use them. The tiled product of @sec:blocks, which keeps the $n^3$ count and uses the memory of the computer well, is what fast libraries use.

## Where it goes

Matrices are the language of the rest of this volume. Chapter 4 studies the column space and the null space of a matrix, the two subspaces that @fig:singular-collapse shows for a singular matrix. Chapter 6 shows that every linear map between spaces of finite dimension has a matrix, as @rem:every-linear-map promises, and that a change of basis is a product $P^{-1}AP$. Chapter 7 defines the determinant, which decides when a square matrix is invertible and gives the area factor of a map of the plane. Chapter 8 finds the directions that a matrix only stretches, and with them the powers $A^k$; Chapter 9 uses these powers for walks in graphs and for Markov chains. Chapter 11 solves least squares problems with $A^{\mathsf T}A$, and Chapter 12 proves that each symmetric matrix has a full set of perpendicular directions that it only stretches.

Outside this volume, every program that draws pictures in two or three dimensions uses $3 \times 3$ and $4 \times 4$ matrices, with the trick of @exr:translation-trick for moves. The LU factorization, with its many variants for band and sparse matrices, is the core of programs for circuits, structures and weather. The product of large matrices is the main computation of neural networks.

## Other books

[@strang2023, Chapter 2] treats the same material in the same order, from elimination to $A = LU$, transposes and permutations, with many numerical examples. [@axler2024, Chapter 3] starts from linear maps and defines the matrix of a map only after bases; read it after Chapter 6 of this volume. [@golubvanloan2013, Chapter 1] treats the product of matrices as a computation, with blocks and the memory of the computer, and Chapter 3 of the same book treats LU factorization.
