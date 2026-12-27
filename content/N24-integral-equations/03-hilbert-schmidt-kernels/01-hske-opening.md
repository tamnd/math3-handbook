---
title: Two kernels, two speeds
---

Take two integral operators on $L^2[0, 1]$,
$$ (K f)(x) = \int_0^1 \min(x, y) \, f(y) \, dy , \qquad (G f)(x) = \int_0^1 e^{-(x - y)^2} f(y) \, dy . $$ {#eq:hske-two-kernels}
Both kernels are continuous and symmetric, and their values are between 0 and 1. For $K$ we know the eigenvalues from N7: they are $1/((n - \frac12)^2 \pi^2)$ (@prop:cst-min-kernel). For $G$ no simple formula is known to us, so a program must find them. The program is @alg:hske-singular below.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $\min(x, y)$ | 0.4053 | 0.0450 | 0.0162 | 0.0083 | 0.0050 | 0.0033 |
| $e^{-(x - y)^2}$ | 0.8648 | 0.1262 | 0.0086 | 0.00037 | 0.000012 | 0.0000003 |

What makes the second list fall so fast?

The function $\min(x, y)$ has a corner on the line $x = y$, and $e^{-(x - y)^2}$ has derivatives of every order. This is the reason. @sec:hske-smooth shows that each derivative of the kernel in $x$ gives one more factor $\frac1n$. @sec:hske-analytic shows that for a kernel like $e^{-(x - y)^2}$ the numbers fall faster than $\rho^{-n}$ for every $\rho$.

Both operators are positive, so the eigenvalues are also the singular values. For $K$ this is a part of @prop:cst-min-kernel. For $G$ write $e^{-(x-y)^2} = e^{-x^2} e^{-y^2} e^{2xy}$ and expand the last factor in powers of $xy$. Then
$$ \langle f, G f \rangle = \sum_{n=0}^\infty \frac{2^n}{n!} \, \Big| \int_0^1 y^n e^{-y^2} f(y) \, dy \Big|^2 \ge 0 . $$
A general kernel is not symmetric, and it can have no eigenvalues at all. But it always has singular values, so they are the numbers of this chapter.

The speed of the singular values decides two different questions.

1. *How many products are needed?* We want to replace $k(x, y)$ by a sum of products $a_1(x) b_1(y) + \dots + a_N(x) b_N(y)$, with an error of at most $10^{-6}$ in $L^2$ of the square. @thm:hske-schmidt shows that the best error is $\big( \sum_{n > N} s_n^2 \big)^{1/2}$. For $e^{-(x - y)^2}$ we need $N = 5$ products. For $\min(x, y)$ we need 1507.
2. *How well can we go back?* Suppose that we measure $g = Gf$ and want to find $f$. In the direction of the sixth eigenfunction $e_6$, the operator $G$ multiplies by $s_6 = 2.97 \cdot 10^{-7}$. So an error of $10^{-6}$ in $g$ in this direction becomes an error of $10^{-6}/s_6 = 3.4$ in $f$.

So a fast fall is good for computing with $G$ and bad for inverting $G$. The first half of the chapter is about the first question, and @sec:hske-picard and @sec:hske-tikhonov are about the second. The last section treats kernels with positive values. For them the largest eigenvalue is special: it has a positive eigenfunction, and all other eigenvalues have a smaller modulus.

::: check chk:hske-opening
1. For which $n$ is the eigenvalue $n$ of $\min(x, y)$ the first one below $\frac{1}{1000}$?
2. The data $g = Gf$ have an error of size $10^{-6}$ in the direction of $e_4$. How large is the error in $f$ that it causes?
3. What is the list of nonzero eigenvalues for the kernel $k(x, y) = xy$ on $[0, 1]^2$?
:::
