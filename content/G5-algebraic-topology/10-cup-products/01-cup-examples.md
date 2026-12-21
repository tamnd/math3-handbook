---
title: A ring finer than groups
---

Cochains are functions, and functions can be multiplied. This section shows two spaces with the same groups, which the product tells apart.

## Two spaces with the same groups

Let $T^2 = S^1 \times S^1$ be the torus and let $W = S^1 \vee S^1 \vee S^2$ be the wedge of two circles and a sphere (@fig:cup-opening). Both are CW complexes with one $0$-cell, two $1$-cells and one $2$-cell. The torus is the square with the word $a b a^{-1} b^{-1}$, and its $2$-cell runs along $a$ and $b$ once in each direction. In $W$ the $2$-cell is attached by the constant map to the base point.

In both complexes each cellular boundary map is $0$. For the torus, @prop:cell-surfaces gives $d_2 = 0$, since each letter occurs once with each sign. For $W$ the attaching map of the $2$-cell is constant, so its degree on each circle is $0$. The $1$-cells are loops, so $d_1 = 0$ in both. Hence
$$ H_0 \cong \mathbb{Z} , \qquad H_1 \cong \mathbb{Z}^2 , \qquad H_2 \cong \mathbb{Z} $$
for both spaces, and $H_n = 0$ for $n \ge 3$. These groups are free, so @prop:coh-free-case gives the same cohomology groups $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ for both.

The fundamental group tells them apart. The group $\pi_1(T^2) \cong \mathbb{Z}^2$ is abelian (@cor:fgrp-torus). The group $\pi_1(W)$ is free on two generators, by @prop:svk-wedge and the simple connectivity of $S^2$. A free group of rank $2$ is not abelian, so the two spaces are not homotopy equivalent.

## Functions multiply

A $0$-cochain on $X$ with values in a ring $R$ is a function from the points of $X$ to $R$, and two such functions have a pointwise product. A $1$-cochain is a function on the paths, the singular $1$-simplices. To multiply two of them we need a $2$-cochain, a function on the singular $2$-simplices. A $2$-simplex $\sigma$ has the vertices $v_0$, $v_1$, $v_2$ in order. Its edge $[v_0, v_1]$ comes first and its edge $[v_1, v_2]$ comes second. The rule of Section 10.2 multiplies the value of $\varphi$ on the first edge by the value of $\psi$ on the second.

On the torus this product has a picture. Let $A'$ and $B'$ be the vertical and the horizontal closed curve of @fig:cup-torus-delta. The cocycle $\alpha$ counts the signed crossings of a path with $A'$, and $\beta$ counts those with $B'$. Section 10.3 shows that $\alpha \smile \beta$ has the value $\pm 1$ on the torus, the number of points where $A'$ meets $B'$.

In $W$ each product of two classes of degree $1$ is $0$, as Section 10.3 proves. So the products tell the two spaces apart.

::: check chk:cup-examples
1. Write the cellular chain complexes of $T^2$ and $W$, and check the groups above.
2. Show that the surface $M_2$ of genus $2$ and the wedge of four circles and one sphere have the same homology groups.
3. Let $\varphi$ and $\psi$ be $0$-cochains, functions on the points. Show that the rule of this section, with $p = q = 0$, gives the pointwise product.
:::
