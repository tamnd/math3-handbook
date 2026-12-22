---
title: Diagonal and nilpotent parts
---

Two observations about small modules lead to the two theorems of this chapter.

## The two types of elements in $\mathfrak{sl}_2$

By @eq:ssla-vm, $h$ has the eigenvalues $m, m - 2, \dots, -m$ on $V(m)$, and $e$ moves each $v_i$ to a multiple of $v_{i-1}$. So $h$ is diagonal and $e^{m+1} = 0$ on every $V(m)$. Other elements behave in the same way.

::: example ex:ssla-sl2-types (Every element of $\mathfrak{sl}_2$ has one type)
Let $x \in \mathfrak{sl}_2(\mathbb{C})$. Its characteristic polynomial is $t^2 + \det x$, so $x^2 = -(\det x) I$.

1. If $\det x \neq 0$, then $x$ has two different eigenvalues $\pm\lambda$. So $x = g(\lambda h)g^{-1}$ for an invertible matrix $g$, and $x$ is diagonalizable. For example, $e + f$ has the eigenvalues $\pm 1$.
2. If $\det x = 0$, then $x^2 = 0$, and $x$ is nilpotent.

So an element of $\mathfrak{sl}_2$ is diagonalizable or nilpotent, and only $0$ is both. Now take $x = e + h$ on $V(2)$. By @eq:ssla-vm its matrix is
$$ \begin{bmatrix} 2 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & -2 \end{bmatrix} . $$
It has three different eigenvalues $2, 0, -2$, so it is diagonalizable too. The type did not change from $V(1)$ to $V(2)$.
:::

In $\mathfrak{sl}_3$ an element can be of neither type. Then it has two parts.

::: example ex:ssla-sl3-parts (Two parts of a matrix in $\mathfrak{sl}_3$)
Let
$$ x = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & -2 \end{bmatrix} \in \mathfrak{sl}_3(\mathbb{C}) . $$
Its characteristic polynomial is $(t - 1)^2(t + 2)$. The [[jordan-chevalley-decomposition|Jordan-Chevalley decomposition]] (A2, @thm:minp-jordan-chevalley) writes $x = s + n$ with $s$ diagonalizable, $n$ nilpotent and $sn = ns$. The part $s$ is a polynomial in $x$. We need a polynomial $p$ with $p(t) - 1$ divisible by $(t - 1)^2$ and $p(-2) = -2$. The choice $p(t) = 1 - \tfrac13(t - 1)^2$ works, since $1 - \tfrac13 \cdot 9 = -2$. So
$$ s = I - \tfrac13(x - I)^2 = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad n = x - s = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} . $$
We check the claims. The product $(s - I)(s + 2I)$ is $0$, so $s$ is diagonalizable with the eigenvalues $1, 1, -2$. Also $n^2 = 0$ and $sn = E_{12} = ns$. The matrix $s$ is not the diagonal of $x$, a mistake that A2 warns against (@pit:minp-diagonal-part).
:::

Both parts have trace $0$, so both lie in $\mathfrak{sl}_3$ (@fig:ssla-jordan). This holds for every $x \in \mathfrak{sl}_n(\mathbb{C})$: $n$ is nilpotent, so $\operatorname{tr} n = 0$, and then $\operatorname{tr} s = \operatorname{tr} x = 0$.

::: figure fig:ssla-jordan {fig=a9-ssla-jordan width=0.9}
The matrix $x$ of @ex:ssla-sl3-parts as the sum of its diagonalizable part $s$ and its nilpotent part $n$. The nonzero entries are shaded. All three matrices have trace $0$, so the sum stays inside $\mathfrak{sl}_3$.
:::

## The parts can depend on the module

For a Lie algebra that is not semisimple, the type of an element is a property of the module and not of the element.

::: example ex:ssla-line-types (One line and three modules)
Let $L = \mathbb{C}x$ be the Lie algebra of dimension $1$. Every operator on a space $V$ makes $V$ an $L$-module: let $x$ act by this operator. On $V = \mathbb{C}^2$ take in turn
$$ \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} . $$
The same $x$ acts by a diagonalizable operator, then by a nilpotent one. In the third module the parts of the operator are $I$ and $E_{12}$. Neither is a multiple of the operator, so the image of $L$ does not contain them.
:::

This gives the first question of the chapter. Let $L$ be semisimple and $x \in L$. Does $x$ have two parts inside $L$, defined with no module, that become the two parts of $x$ on every module?

## Does every module split?

The second question is about submodules.

::: example ex:ssla-v1-v1 (A tensor product that splits)
Let $V = V(1) \otimes V(1)$ over $\mathbb{C}$, with the action $x(v \otimes w) = xv \otimes w + v \otimes xw$. Put
$$ w = v_0 \otimes v_1 - v_1 \otimes v_0 . $$
From $ev_0 = 0$ and $ev_1 = v_0$ we get $ew = v_0 \otimes v_0 - v_0 \otimes v_0 = 0$, and $fw = v_1 \otimes v_1 - v_1 \otimes v_1 = 0$. So $hw = [e, f]w = 0$ too, and the line $\mathbb{C}w$ is a submodule isomorphic to $V(0)$.

The span $U$ of $v_0 \otimes v_0$, $v_0 \otimes v_1 + v_1 \otimes v_0$ and $v_1 \otimes v_1$ is also a submodule. The operator $f$ sends the first vector to the second, and the second to $2 v_1 \otimes v_1$. With the names $v_0, v_1, v_2$ for the three vectors, this is @eq:ssla-vm for $m = 2$. So $U \cong V(2)$, and
$$ V(1) \otimes V(1) \cong V(0) \oplus V(2) . $$
:::

The line $\mathbb{C}w$ has a complement here. In the second module of @ex:ssla-line-types, the line $\mathbb{C}e_1$ is a submodule with no complement, since it is the only eigenline of $E_{12}$. The second question is this. Does every submodule of a module of a semisimple algebra have a complement?

The answer to both questions is yes, over $\mathbb{C}$ and in finite dimension. We answer the first in Section 5.2 for $L$ itself and in Section 5.6 for its modules. Section 5.5 answers the second.

::: check chk:ssla-opening
1. Find the diagonalizable and the nilpotent part of $\begin{bmatrix} 2 & 0 & 0 \\ 0 & -1 & 5 \\ 0 & 0 & -1 \end{bmatrix}$.
2. Is $e - f$ diagonalizable over $\mathbb{C}$? Is it nilpotent?
3. Find a matrix $x \in \mathfrak{b}_2$ whose two parts both lie in $\mathfrak{b}_2$ and are both nonzero.
:::
