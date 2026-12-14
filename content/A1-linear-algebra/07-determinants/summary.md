---
title: Summary
---

- The signed area of the parallelogram on $(a, b)$ and $(c, d)$ is $ad - bc$. Its sign tells whether the second side comes after the first in the counterclockwise order. The triple product gives the signed volume of a parallelepiped in the same way.
- A determinant function is linear in each row, gives 0 when two rows are equal, and gives 1 on $I$. There is exactly one such function for each size $n$ (@thm:det-unique), and it is $\det$.
- An exchange of two rows changes the sign of $\det A$. Multiplication of a row by $c$ multiplies $\det A$ by $c$. The addition of a multiple of one row to another does not change $\det A$.
- The determinant of a triangular matrix is the product of its diagonal entries. So elimination computes $\det A$ as $\pm$ the product of the pivots, with the sign of the number of exchanges, in about $\tfrac13 n^3$ multiplications.
- The determinant is a sum of $n!$ terms, one for each permutation, each with the sign of its permutation (@thm:det-formula). From this formula, $\det A^{\mathsf T} = \det A$, so each rule about rows holds for columns too.
- Expansion by cofactors writes $\det A$ along any row or column with determinants of size $n - 1$, with the checkerboard of signs. It is good for matrices with many zeros and for proofs, but its cost grows like $n!$.
- A square matrix is invertible exactly when $\det A \neq 0$. The product rule $\det AB = \det A \det B$ holds for all square matrices of the same size, and $\det A^{-1} = 1/\det A$.
- The adjugate gives $A^{-1} = \operatorname{adj} A / \det A$, and Cramer's rule gives each unknown as a quotient of two determinants. Both are formulas for proofs and for small systems; elimination is faster and more accurate for large ones.
- A matrix $A$ multiplies all areas or volumes by $|\det A|$, and it keeps the orientation exactly when $\det A > 0$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\det A$ | the determinant of the square matrix $A$ | @sec:three-rules |
| $\operatorname{sgn} \sigma$ | the sign of the permutation $\sigma$ | @sec:permutations |
| $M_{ij}$ | the minor of $A$ for row $i$ and column $j$ | @sec:cofactors |
| $C_{ij}$ | the cofactor $(-1)^{i+j} M_{ij}$ | @sec:cofactors |
| $\operatorname{adj} A$ | the adjugate of $A$, the transpose of the matrix of cofactors | @sec:cramer |
| $\operatorname{vol} S$ | the volume of a region $S$, or its area in the plane | @sec:volume-scaling |
