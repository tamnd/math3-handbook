---
title: What a matrix knows
---

A simple Lie algebra gives a Cartan matrix. We try to go back. Six generators and a few rules give $\mathfrak{sl}_3$, and the same rules for another matrix give brackets that never stop.

In $\mathfrak{sl}_3(\mathbb{C})$ we write $E_{ij}$ for the matrix with $1$ at the place $(i, j)$ and $0$ elsewhere. Put
$$ e_1 = E_{12}, \quad e_2 = E_{23}, \quad f_1 = E_{21}, \quad f_2 = E_{32}, \quad h_1 = E_{11} - E_{22}, \quad h_2 = E_{22} - E_{33} . $$
With the matrix $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ these six matrices satisfy
$$ [e_i, f_j] = \delta_{ij} h_i, \qquad [h_i, h_j] = 0, \qquad [h_i, e_j] = a_{ij} e_j, \qquad [h_i, f_j] = -a_{ij} f_j . $$ {#eq:kmal-rules}
For example $[h_1, e_2] = (E_{11} - E_{22})E_{23} - E_{23}(E_{11} - E_{22}) = -E_{23} = a_{12} e_2$. The brackets of the $e_i$ give one new element $[e_1, e_2] = E_{13}$, and then $[e_1, E_{13}] = [e_2, E_{13}] = 0$. So the brackets stop at height $2$, and the six generators with $E_{13}$ and $E_{31}$ span the eight dimensions of $\mathfrak{sl}_3$. The matrix $A$ is the transpose of the Cartan matrix of A9, as Chapter 1 explains.

Now keep the rules @eq:kmal-rules and change the matrix to $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$. Suppose that a Lie algebra contains elements $e_i, f_i, h_i$ with these rules, and $e_2 \neq 0$. Put $x_k = (\operatorname{ad} e_1)^k e_2$, an element of degree $(k, 1)$: it contains $e_1$ $k$ times and $e_2$ once. The Jacobi identity gives $[f_1, [e_1, y]] = -[h_1, y] + [e_1, [f_1, y]]$, and $[h_1, x_k] = (a_{12} + 2k) x_k$. Since $[f_1, e_2] = 0$, induction on $k$ gives
$$ [f_1, x_k] = -k(a_{12} + k - 1)\, x_{k-1} \qquad (k \ge 1) . $$ {#eq:kmal-string}
For $a_{12} = -2$ this reads $[f_1, x_1] = 2e_2$ and $[f_1, x_2] = 2x_1$. So $x_1 \neq 0$ and $x_2 = [e_1, [e_1, e_2]] \neq 0$: the degree $(2, 1)$ is not empty, while in $\mathfrak{sl}_3$ it was.

For $k = 3$ the factor in @eq:kmal-string is $0$, and the rules say nothing about $x_3$. We must decide which brackets vanish. This chapter kills an element exactly when it generates an ideal that misses the span of the $h_i$. With this choice $x_3 = 0$ (@sec:kmal-serre), but the brackets go on in other degrees, as @fig:kmal-opening shows. A computer finds a nonzero element in each degree $(k, k)$ and $(k, k \pm 1)$ up to height $12$ (@sec:kmal-examples), and Chapter 5 proves that the algebra has infinite dimension.

::: check chk:kmal-opening
In $\mathfrak{sl}_3$, compute $[f_2, [e_1, e_2]]$ in two ways: with matrices, and with the rules @eq:kmal-rules and the Jacobi identity.
:::
