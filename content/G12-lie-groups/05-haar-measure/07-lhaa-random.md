---
title: Random matrices
---

How do we choose a random element of $O(n)$ with the law $\mu_{O(n)}$? We cannot choose the $n^2$ entries one after the other without care, because they depend on each other. But we can start with a matrix that has no conditions.

A standard normal number has the density $\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ on $\mathbb{R}$. Let $M$ be a random real $n \times n$ matrix whose entries are independent standard normal numbers. The product of the densities is
$$ (2\pi)^{-n^2/2} \, e^{-|M|^2/2} , \qquad |M|^2 = \sum_{i,j} m_{ij}^2 . $$ {#eq:lhaa-normal}
It depends only on the length of $M$ in $\mathbb{R}^{n^2}$. The [[qr-factorization|factorization]] $M = QR$ of an invertible matrix, with $Q \in O(n)$ and $R$ upper triangular with *positive* diagonal, is the result of the [[gram-schmidt|Gram-Schmidt process]] on the columns.

::: proposition prop:lhaa-qr (Gram-Schmidt on normal entries)
Let $M$ be a random $n \times n$ matrix with independent standard normal entries. Then $M$ is invertible with probability $1$, and the factor $Q$ of $M = QR$ with $R$ upper triangular with positive diagonal has the law $\mu_{O(n)}$.
:::

::: proof
*Invertible.* Let the first $k - 1$ columns be fixed. They span a subspace of dimension less than $n$, a set of Lebesgue measure $0$ in $\mathbb{R}^n$. So the $k$-th column lies in it with probability $0$. By @thm:fub-tonelli the columns are dependent with probability $0$.

*Unique.* If $QR = Q'R'$, then $Q'^{-1}Q = R'R^{-1}$ is orthogonal and upper triangular with positive diagonal. Its inverse is its transpose, so it is diagonal, and hence it is $I$. The process of Gram and Schmidt gives $Q(M)$ by continuous formulas.

*Invariant.* Let $A \in O(n)$. The map $M \mapsto AM$ preserves the length of each column, so it is orthogonal on $\mathbb{R}^{n^2}$. It preserves the density @eq:lhaa-normal and Lebesgue measure. So $AM$ has the same law as $M$. But $AM = (AQ)R$, so $Q(AM) = AQ(M)$ by the uniqueness. Hence $AQ(M)$ has the same law as $Q(M)$. This law is a left-invariant measure of total mass $1$ on $O(n)$, so it is $\mu_{O(n)}$ by @thm:lhaa-haar.
:::

The same proof works for $U(n)$, with independent normal real and imaginary parts.

::: pitfall pit:lhaa-sign
Many programs return a factorization $M = QR$ in which $R$ has negative numbers on the diagonal. Then the law of $Q$ depends on the rule for the signs. For $n = 1$ a program can always return $Q = 1$ and $R = M$. But $\mu_{O(1)}$ gives $1$ and $-1$ the probability $\frac12$ each. The cure is to multiply the $j$-th column of $Q$ by the sign of $r_{jj}$.
:::

::: example ex:lhaa-moments (The first moments)
Let $g$ be random in $O(n)$ with the law $\mu_{O(n)}$. Its first column $u$ is uniform on $S^{n-1}$ (@ex:lhaa-quotients). The numbers $u_1^2, \dots, u_n^2$ have the sum $1$ and the same mean, so the mean of $g_{11}^2$ is $1/n$.

For the fourth power let $x \in \mathbb{R}^n$ have independent standard normal entries, and $r = |x|$. By @thm:cvar-polar the direction $x/r$ is uniform on the sphere and independent of $r$. So the mean of $x_1^4$ is the mean of $r^4$ times the mean of $u_1^4$. The mean of $x_i^2$ is $1$ and that of $x_i^4$ is $3$. So the mean of $r^4 = \sum_{i,j} x_i^2x_j^2$ is $3n + n(n - 1) = n(n + 2)$. We get
$$ \int_{O(n)} g_{11}^2 \, dg = \frac1n , \qquad \int_{O(n)} g_{11}^4 \, dg = \frac{3}{n(n + 2)} . $$ {#eq:lhaa-moments}
For $n = 3, 4, 5$ the second number is $\frac15$, $\frac18$, $\frac{3}{35}$. If $n \ge 2$, the first column of a random element of $SO(n)$ is uniform too, with the same moments.
:::

@fig:lhaa-random shows the group $SO(3)$ again, with the two laws of Section 5.1.

::: figure fig:lhaa-random {fig=g12-lhaa-random width=1.0}
500 random rotations as vectors $\theta\mathbf{n}$ in the ball of radius $\pi$, seen from one side. (a) With a uniform axis and a uniform angle the points crowd at the center. (b) With Haar measure they do not. The density of the points falls from the center to the boundary only as in @fig:lhaa-exp.
:::

::: check chk:lhaa-random
1. Find the mean of $g_{11}g_{12}$ over $O(n)$ for $n \ge 2$. Which element of $O(n)$ helps?
2. Let the entries of $M$ be uniform on $[-1, 1]$ in place of normal. Which step of the proof fails?
3. What is the mean of $(\operatorname{tr} g)^2$ over $O(n)$, from the products $g_{ii}g_{jj}$?
:::
