---
title: Three modules of affine sl2
---

We compute the first weight spaces of $L(\Lambda_0)$, $L(2\Lambda_0)$ and $L(\Lambda_0 + \Lambda_1)$ for $\widehat{\mathfrak{sl}}_2$: a few by hand, and more with a program.

As in @sec:ihwm-opening, $A$ has the indices $0, 1$, and $\Lambda_1 = \Lambda_0 + \tfrac12\alpha_1$. The degree $(a, b)$ of $L(\Lambda)$ is its weight space $\Lambda - a\alpha_0 - b\alpha_1$. For $\Lambda$ of level $k$ this weight is $\Lambda + (a - b)\alpha_1 - a\delta$.

## The method

The program `examples/A20/hwmodule` builds $L(\Lambda)$ degree by degree, in the order of the height $a + b$. It uses the rule of @sec:ihwm-opening: a vector of a weight $\lambda \ne \Lambda$ is $0$ exactly when all $e_i$ kill it (@prop:ihwm-schur). So it stores a vector by the vectors $e_0 u$ and $e_1 u$, one degree higher. By @lem:ivbf-generated the degree $(a, b)$ is spanned by the $f_0 u$ with $u$ in the degree $(a - 1, b)$ and the $f_1 u$ with $u$ in $(a, b - 1)$. The rule $e_i f_j = f_j e_i + \delta_{ij}\alpha_i^\vee$ gives their images, and linear algebra over $\mathbb{Q}$ gives a basis. The same data give the form $H$ of @prop:ihwm-contravariant, by $H(f_j u, w) = H(u, e_j w)$. The tests check the tables below, the symmetry of @cor:ihwm-dominant-orbit, and that all Gram matrices are positive definite, as @thm:ihwm-unitary says.

## The module of the weight Lambda zero

The weights are the $\Lambda_0 + m\alpha_1 - n\delta$ with $n \ge m^2$ (@ex:ihwm-weights-affine). The program gives these multiplicities:

| $n$ | $m = -2$ | $m = -1$ | $m = 0$ | $m = 1$ | $m = 2$ |
|---|---|---|---|---|---|
| 0 | | | 1 | | |
| 1 | | 1 | 1 | 1 | |
| 2 | | 1 | 2 | 1 | |
| 3 | | 2 | 3 | 2 | |
| 4 | 1 | 3 | 5 | 3 | 1 |

The rows are symmetric under $m \mapsto -m$, which is $r_1$. The entries for $n \le 1$ were found by hand in @sec:ihwm-opening.

::: example ex:ihwm-gram (The weight two levels down)
We find $L(\Lambda_0)_{\Lambda_0 - 2\delta}$, the degree $(2, 2)$, by hand. Recall $f_1 v = 0$ and $f_0^2 v = 0$. So a nonzero word of degree $(2, 2)$ ends with $f_1 f_0 v$, and there are two of them:
$$ u_1 = f_0 f_1 f_1 f_0 v, \qquad u_2 = f_1 f_0 f_1 f_0 v . $$
With $z = f_1^2 f_0 v$ and $x = f_0 f_1 f_0 v$, the commutation rule and the values $\langle \Lambda_0 - \alpha_0 - 2\alpha_1, \alpha_0^\vee \rangle = 3$ and $\langle \Lambda_0 - 2\alpha_0 - \alpha_1, \alpha_1^\vee \rangle = 2$ give
$$ e_0 u_1 = 3z, \quad e_1 u_1 = 2x, \quad e_0 u_2 = z, \quad e_1 u_2 = 2x . $$
From @sec:ihwm-opening, $H(z, z) = 2 H(f_1 f_0 v, f_1 f_0 v) = 4$, and in the same way $H(x, x) = 2$. With $H(f_j u, w) = H(u, e_j w)$ we get $H(u_1, u_1) = 3H(z, z) = 12$, $H(u_1, u_2) = H(z, z) = 4$ and $H(u_2, u_2) = 2H(x, x) = 4$. So the Gram matrix is
$$ \begin{pmatrix} 12 & 4 \\ 4 & 4 \end{pmatrix}, \qquad \det = 32 > 0 . $$
The form is nondegenerate on the span of $u_1, u_2$, so they are independent, and the multiplicity is $2$. The form is positive definite here, as @thm:ihwm-unitary says.
:::

On the line $m = 0$ the program finds the multiplicities
$$ 1, 1, 2, 3, 5, 7, 11, 15 \qquad (n = 0, 1, \dots, 7) . $$
These are the numbers of ways to write $n$ as a sum of positive integers, with no regard to the order. Nothing in this chapter explains this. Chapter 7 proves the character formula that gives it. For $A_2^{(1)}$ the same program gives $1, 2, 5, 10$ on the string of $\Lambda_0$.

## Two modules of level two

For $2\Lambda_0$ the dominant maximal weights are $2\Lambda_0$ and $2\Lambda_1 - \delta$ (@ex:ihwm-weights-affine). For $\Lambda_0 + \Lambda_1$ there is one, $\Lambda_0 + \Lambda_1$. Each dominant weight lies on a string below a dominant maximal weight. So by part 1 of @cor:ihwm-dominant-orbit these strings give all multiplicities. The program finds:

| string | $n = 0$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $\Lambda_0 - n\delta$ | 1 | 1 | 2 | 3 | 5 | 7 |
| $2\Lambda_0 - n\delta$ | 1 | 1 | 3 | 5 | 10 | 16 |
| $2\Lambda_1 - \delta - n\delta$ | 1 | 2 | 4 | 7 | 13 | 21 |
| $\Lambda_0 + \Lambda_1 - n\delta$ | 1 | 2 | 4 | 8 | 14 | 24 |

The second entry of the third row is the degree $(2, 1)$ of $L(2\Lambda_0)$. The second entry of the last row is the degree $(1, 1)$ of $L(\Lambda_0 + \Lambda_1)$. There $f_0 v$ and $f_1 v$ are both nonzero, and $f_0 f_1 v$, $f_1 f_0 v$ have the Gram matrix with the rows $(3, 1)$ and $(1, 3)$, of determinant $8$. @fig:ihwm-levels shows the three modules.

::: figure fig:ihwm-levels {fig=a20-ihwm-levels width=0.95}
The weights $\Lambda + x\alpha_1 - n\delta$ with $n \le 4$, at the points $(x, -n)$, with their multiplicities. Left: $L(\Lambda_0)$, level $1$. Middle: $L(2\Lambda_0)$, level $2$. Right: $L(\Lambda_0 + \Lambda_1)$, level $2$, symmetric under $x \mapsto -1 - x$, which is $r_1$. The curve is the boundary $|\lambda|^2 = |\Lambda|^2$ of @prop:ihwm-weights.
:::

At level $2$ the region of weights is wider: the condition $|\lambda|^2 \le |\Lambda|^2$ reads $n \ge x^2/2$ for $2\Lambda_0$, by @eq:ivbf-light-cone. The multiplicities also grow faster than at level $1$.

::: check chk:ihwm-examples

1. Compute $\dim L(2\Lambda_0)$ in the degrees $(1, 0)$, $(2, 0)$ and $(1, 1)$ by hand.
2. Which degree $(a, b)$ of $L(\Lambda_0 + \Lambda_1)$ is the weight $\Lambda_0 + \Lambda_1 - \alpha_1 - \delta$, and why is it a weight?
:::
