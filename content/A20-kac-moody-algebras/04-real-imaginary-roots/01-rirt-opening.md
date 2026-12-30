---
title: A root of length zero
---

For the matrix $(2, -2; -2, 2)$ the roots lie on three lines. Two reflections move the roots along two of the lines, but no reflection reaches the third line.

Take $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ with the indices $0$ and $1$, the matrix of type $A_1^{(1)}$. Write $(x, y)$ for $x\alpha_0 + y\alpha_1$, and put $\delta = \alpha_0 + \alpha_1$. Up to height $12$, the program of Chapter 2 finds nonzero root spaces in the degrees $(k, k)$ and $(k, k \pm 1)$, and in no other degree (@sec:kmal-examples). In this chapter we prove that the roots are exactly
$$ \pm\alpha_1 + n\delta \quad (n \in \mathbb{Z}) \qquad \text{and} \qquad n\delta \quad (n \in \mathbb{Z},\ n \neq 0) . $$
The roots of the first kind lie on the two lines $y - x = \pm 1$. The multiples of $\delta$ lie on the diagonal between them (@fig:rirt-opening).

For each index $i$ let $r_i(\lambda) = \lambda - \langle \lambda, \alpha_i^\vee \rangle \alpha_i$. Here $\langle x\alpha_0 + y\alpha_1, \alpha_0^\vee \rangle = 2x - 2y$ and $\langle x\alpha_0 + y\alpha_1, \alpha_1^\vee \rangle = 2y - 2x$, so
$$ r_0(x, y) = (2y - x,\ y), \qquad r_1(x, y) = (x,\ 2x - y) . $$ {#eq:rirt-a11-reflections}
Both maps change the sign of $y - x$. So each of them exchanges the two outer lines, and fixes each point of the diagonal. The product is $r_0r_1(x, y) = (3x - 2y,\ 2x - y)$. It sends $\alpha_1 + n\delta = (n, n + 1)$ to $(n - 2, n - 1) = \alpha_1 + (n - 2)\delta$, and $-\alpha_1 + n\delta$ to $-\alpha_1 + (n + 2)\delta$. Since $\alpha_0 = -\alpha_1 + \delta$ and $r_1(\alpha_0) = \alpha_1 + \delta$, products of $r_0$ and $r_1$ send $\alpha_0$ and $\alpha_1$ to every point of the two outer lines.

No product of reflections sends $\alpha_0$ or $\alpha_1$ to $n\delta$, since $y - x = \pm 1$ for the simple roots and $y - x = 0$ on the diagonal. So the roots fall into two kinds: the images of simple roots, and roots such as $n\delta$ that no reflection reaches. The form of Chapter 3 tells them apart. For this matrix it is $(x\alpha_0 + y\alpha_1 \mid x\alpha_0 + y\alpha_1) = 2(x - y)^2$ (@ex:ivbf-cartan-affine). The outer lines have the squared length $2$, and $\delta$ has the squared length $0$.

For every generalized Cartan matrix the reflections $r_i$ generate a group $W$, which permutes the roots and keeps their multiplicities. The images of simple roots have multiplicity $1$. The other positive roots are the images under $W$ of the lattice points with connected support in one cone, which linear inequalities from the matrix describe.

::: check chk:rirt-opening
Compute $r_1r_0r_1(\alpha_0)$ with @eq:rirt-a11-reflections, and decide on which of the three lines it lies.
:::
