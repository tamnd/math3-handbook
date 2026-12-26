---
title: A determinant of infinite size
---

Take the kernel $k(x, y) = \min(x, y) - xy$ on $[0, 1]$. By @prop:cst-string the equation $u = \lambda K u$ is the same as $-u'' = \lambda u$ with $u(0) = u(1) = 0$: it describes the pure tones of a string. We want to solve $u - Ku = g$, that is
$$ u(x) - \int_0^1 k(x, y) \, u(y) \, dy = g(x) . $$ {#eq:fdet-opening}

A computer cannot store all values $u(x)$. It can store $n$ of them. Put $x_i = \frac in$ and replace the integral by a sum with the step $\frac1n$. This gives a system for the numbers $u_i \approx u(x_i)$:
$$ u_i - \frac1n \sum_{j=1}^n k(x_i, x_j) \, u_j = g(x_i) , \qquad i = 1, \dots, n . $$
Its matrix is $I - K_n$, where $K_n$ has the entries $\frac1n k(x_i, x_j)$. For $n = 2$ the nodes are $\frac12$ and $1$. The only entry of $K_2$ that is not 0 is $\frac12 k(\frac12, \frac12) = \frac18$, so $\det(I - K_2) = \frac78$. The table has more of these determinants.

| $n$ | 1 | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- |
| $\det(I - K_n)$ | 1 | .875 | .84955 | .84347 | .84197 |

::: figure fig:fdet-matrices {fig=n24-fdet-matrices width=0.86}
The matrices $K_n$ for $n = 4$ (left) and $n = 16$ (right). A darker square is a larger entry of $nK_n$, from 0 (white) to $\frac14$. The two pictures show the same function $k$, and the determinants of $I - K_n$ are close to each other.
:::

The matrices become larger and larger, and their entries become smaller. The determinants seem to have a limit. A product formula finds it.

::: example ex:fdet-opening (The limit is a sine)
The last row and the last column of $K_n$ are 0, since $k(x, 1) = k(1, y) = 0$. So we use only the indices $i, j < n$. Each function $x \mapsto k(x, x_j)$ is 0 at $0$ and at $1$. It is linear to the left and to the right of $x_j$, and its slope falls by 1 at $x_j$. So $-k(x_{i-1}, x_j) + 2k(x_i, x_j) - k(x_{i+1}, x_j)$ is $\frac1n$ for $i = j$ and 0 for $i \ne j$.

Let $T$ be the matrix of size $n - 1$ with 2 on the diagonal, $-1$ beside it and 0 elsewhere. The last sentence says that $T \cdot nK_n = \frac1n I$. So for each $\lambda$
$$ \det(I - \lambda K_n) = \det\big(I - \tfrac{\lambda}{n^2} T^{-1}\big) = \frac{\det\big(T - \frac{\lambda}{n^2} I\big)}{\det T} . $$
Write $2 - \frac{\lambda}{n^2} = 2 \cos s$. The determinant $d_m$ of size $m$ with $2 \cos s$ on the diagonal and $-1$ beside it satisfies $d_m = 2 \cos s \, d_{m-1} - d_{m-2}$, with $d_0 = 1$ and $d_1 = 2 \cos s$. So $d_m = \frac{\sin (m + 1) s}{\sin s}$, and for $s \to 0$ this is $m + 1$. Hence
$$ \det(I - \lambda K_n) = \frac{\sin ns}{n \sin s} , \qquad \sin \frac s2 = \frac{\sqrt\lambda}{2n} . $$ {#eq:fdet-opening-exact}
For $\lambda = 1$ this gives the numbers of the table. As $n \to \infty$ we have $ns \to \sqrt\lambda$ and $n \sin s \to \sqrt\lambda$, so the limit is
$$ D(\lambda) = \frac{\sin \sqrt\lambda}{\sqrt\lambda} , \qquad D(1) = \sin 1 = .84147\ldots $$
:::

The right side is an even function of $\sqrt\lambda$, so it is an entire function of $\lambda$. Its zeros are $\lambda = n^2 \pi^2$ for $n = 1, 2, \dots$ (@fig:fdet-sine). These are exactly the numbers for which $-u'' = \lambda u$, $u(0) = u(1) = 0$ has a solution $u \ne 0$. So the limit has kept the main property of a determinant: it is zero exactly when the homogeneous equation $u - \lambda K u = 0$ has a solution $u \neq 0$.

This chapter answers four questions. Does the limit exist for each kernel? Does it always vanish exactly at such $\lambda$? What does the order of a zero mean? And what remains when the kernel is not continuous, or when there is only an operator?

::: check chk:fdet-opening
1. Compute $\det(I - \lambda K_3)$ for the kernel of this section, and compare with @eq:fdet-opening-exact for $\lambda = 1$.
2. Take $k(x, y) = 1$ on $[0, 1]^2$. Find $\det(I - \lambda K_n)$ for each $n$, and the $\lambda$ for which $u = \lambda K u$ has a solution $u \ne 0$.
3. For which $\lambda < 0$ is $D(\lambda) = \frac{\sin\sqrt\lambda}{\sqrt\lambda}$ equal to 0?
:::
