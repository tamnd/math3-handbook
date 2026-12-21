---
title: A ring finer than groups
---

Cochains are functions, and functions can be multiplied. This section shows two pairs of spaces with the same groups, which the product tells apart.

## Two spaces with the same groups

Let $T^2 = S^1 \times S^1$ be the torus and let $W = S^1 \vee S^1 \vee S^2$ be the wedge of two circles and a sphere (@fig:cup-opening). Both are CW complexes with one $0$-cell, two $1$-cells and one $2$-cell. The torus is the square with the word $a b a^{-1} b^{-1}$, and its $2$-cell runs along $a$ and $b$ once in each direction. In $W$ the $2$-cell is attached by the constant map to the base point.

In both complexes each cellular boundary map is $0$. For the torus, @prop:cell-surfaces gives $d_2 = 0$, since each letter occurs once with each sign. For $W$ the attaching map of the $2$-cell is constant, so its degree on each circle is $0$. The $1$-cells are loops, so $d_1 = 0$ in both. Hence
$$ H_0 \cong \mathbb{Z} , \qquad H_1 \cong \mathbb{Z}^2 , \qquad H_2 \cong \mathbb{Z} $$
for both spaces, and $H_n = 0$ for $n \ge 3$. These groups are free, so @prop:coh-free-case gives the same cohomology groups $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ for both. With coefficients in any abelian group $G$ both have $G$, $G^2$, $G$.

Do $T^2$ and $W$ have the same homotopy type? Here the fundamental group answers. The group $\pi_1(T^2) \cong \mathbb{Z}^2$ is abelian (@cor:fgrp-torus). The group $\pi_1(W)$ is free on two generators, by @prop:svk-wedge and the simple connectivity of $S^2$. A free group of rank $2$ is not abelian, so the two spaces are not homotopy equivalent.

The fundamental group does not help for a second pair. The projective plane $\mathbb{C}P^2$ has one cell in each of the dimensions $0$, $2$ and $4$ (@prop:cell-cpn). So does $S^2 \vee S^4$, with the $4$-cell attached by a constant map. Both are simply connected, by @thm:cw-two-skeleton. Their cellular boundaries vanish for reasons of dimension, so both have the groups $\mathbb{Z}$, $0$, $\mathbb{Z}$, $0$, $\mathbb{Z}$ in homology and in cohomology. Section 10.5 shows that they are not homotopy equivalent. The tool is a product on cohomology.

## Functions multiply

A $0$-cochain on $X$ with values in a ring $R$ is a function from the points of $X$ to $R$, and two such functions have a pointwise product. A $1$-cochain is a function on the paths, the singular $1$-simplices. To multiply two of them we need a $2$-cochain, a function on the singular $2$-simplices. A $2$-simplex $\sigma$ has the vertices $v_0$, $v_1$, $v_2$ in order. Its edge $[v_0, v_1]$ comes first and its edge $[v_1, v_2]$ comes second. The rule of Section 10.2 multiplies the value of $\varphi$ on the first edge by the value of $\psi$ on the second.

On the torus this product has a picture. Cut the square of @fig:cup-torus-delta by a vertical segment $A'$ and a horizontal segment $B'$. On the torus they are two closed curves. The cocycle $\alpha$ counts the signed crossings of a path with $A'$, and $\beta$ counts the crossings with $B'$. Then $\alpha$ is $1$ on $a$ and $0$ on $b$, and $\beta$ is the other way round. The product $\alpha \smile \beta$ is a $2$-cocycle, and its value on the torus as a whole is $\pm 1$, the number of points where $A'$ meets $B'$ (@fig:cup-intersection). Section 10.3 proves this on the Delta complex of Chapter 6.

In $W$ each product of two classes of degree $1$ is $0$, as Section 10.3 proves. So the products tell the two spaces apart, with no reference to the fundamental group.

## The plan of the chapter

Section 10.2 defines the cup product of cochains and proves its rules: the Leibniz formula, associativity, the unit, the sign rule $\alpha \smile \beta = (-1)^{p q} \beta \smile \alpha$ and naturality. The cohomology of $X$ becomes a ring $H^*(X; R)$, and a homotopy equivalence induces an isomorphism of rings. Section 10.3 computes the rings of the surfaces and of wedge sums. Section 10.4 proves the Künneth formula for the ring of a product, and finds the ring of the torus $T^n$. Section 10.5 finds the rings of the projective spaces. Sections 10.6 and 10.7 use them for the Borsuk-Ulam theorem and for the Hopf invariant of a map $S^3 \to S^2$.

::: check chk:cup-examples
1. Write the cellular chain complexes of $T^2$, $W$, $\mathbb{C}P^2$ and $S^2 \vee S^4$, and check the groups above.
2. Show that the surface $M_2$ of genus $2$ and the wedge of four circles and one sphere have the same homology groups.
3. Let $\varphi$ and $\psi$ be $0$-cochains, functions on the points. Show that the rule of this section, with $p = q = 0$, gives the pointwise product.
:::
