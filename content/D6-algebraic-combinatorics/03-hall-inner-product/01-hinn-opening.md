---
title: Tables with given sums
---

Two children share four pieces of fruit: two apples, one pear and one plum. Each child gets two pieces. In how many ways can they share? Write the share as a table with one row for each child and one column for each kind of fruit. The entry in row $i$ and column $j$ is the number of pieces of kind $j$ that child $i$ gets. The rows must have the sums $(2, 2)$, and the columns must have the sums $(2, 1, 1)$.

The first row is $(a, b, c)$ with $a + b + c = 2$. The second row is then $(2 - a, 1 - b, 1 - c)$, and its entries must not be negative. So $b$ and $c$ are $0$ or $1$, and $a = 2 - b - c$. Each of the four choices of $b$ and $c$ gives a table, and its second row has the sum $4 - 2 = 2$ by itself. So there are four tables:

$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & 1 \end{pmatrix} , \quad \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix} , \quad \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix} , \quad \begin{pmatrix} 0 & 1 & 1 \\ 2 & 0 & 0 \end{pmatrix} . $$

The top row of @fig:hinn-tables shows them. Now exchange the roles. Three children get the shares $2$, $1$ and $1$ from two kinds of fruit, two pieces of each kind. The tables now have the row sums $(2, 1, 1)$ and the column sums $(2, 2)$. There are four of them again, and the bottom row of the figure shows them.

The reason is the transpose. Take the second table above. Its transpose has the rows $(1, 1)$, $(1, 0)$ and $(0, 1)$, with the sums $2$, $1$ and $1$. Its columns have the sums $2$ and $2$. In general, the transpose of a table with row sums $r$ and column sums $c$ has row sums $c$ and column sums $r$. Transposing twice gives the table back, so the transpose is a bijection between the two sets of tables.

A table of integers $\ge 0$ with given row sums and column sums is a **contingency table**. The name comes from statistics, where such a table counts the objects with two properties. For partitions $\lambda$ and $\mu$ we write $N_{\lambda\mu}$ for the number of contingency tables with row sums $\lambda_1, \lambda_2, \dots$ and column sums $\mu_1, \mu_2, \dots$. A table with $\ell(\lambda)$ rows and $\ell(\mu)$ columns has the sum of all entries $\lvert \lambda \rvert$ and also $\lvert \mu \rvert$. So $N_{\lambda\mu} = 0$ if $\lvert \lambda \rvert \neq \lvert \mu \rvert$. The transpose gives

$$ N_{\lambda\mu} = N_{\mu\lambda} . $$ {#eq:hinn-n-symmetric}

The fruit problem says $N_{(2,2),(2,1,1)} = N_{(2,1,1),(2,2)} = 4$.

Chapter 2 counted the tables with entries $0$ and $1$. Their number $M_{\lambda\mu}$ is the coefficient of $m_\mu$ in $e_\lambda$, by @prop:symf-zero-one. @sec:hinn-transition shows in the same way that $N_{\lambda\mu}$ is the coefficient of $m_\mu$ in $h_\lambda$. So the matrix that writes the $h_\lambda$ in the basis $m_\mu$ is symmetric. A matrix of a change of basis has no reason to be symmetric. But the Gram matrix of a symmetric bilinear form is always symmetric. This suggests a form on $\Lambda$ with $\langle h_\lambda, h_\mu \rangle = N_{\lambda\mu}$. In such a form, the coefficient of $m_\mu$ in $h_\lambda$ is $\langle h_\lambda, h_\mu \rangle$. That is what we expect if the bases $h_\lambda$ and $m_\mu$ are dual to each other.

This chapter builds the form. Its main tool is one series in two sets of variables, the Cauchy kernel of @sec:hinn-kernel. With the form we can read off coefficients, find the adjoint of a product, and count graphs.

::: check chk:hinn-opening
1. Find all contingency tables with row sums $(3, 1)$ and column sums $(2, 2)$. Then find their transposes.
2. Show that $N_{(1,1,1),(1,1,1)} = 6$. Which tables are these?
3. Why is $N_{\lambda\mu} \ge 1$ whenever $\lvert \lambda \rvert = \lvert \mu \rvert$? Hint: fill the entries one at a time, from the top left, and put as much as the sums allow.
:::
