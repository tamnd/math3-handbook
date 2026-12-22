---
title: A small element in each ideal
---

An ideal $\mathfrak{a}$ of $\mathcal{O}_K$ is principal exactly when it contains an element of norm $\pm\operatorname{N}\mathfrak{a}$ (@prop:idfn-norm-principal). Every other nonzero element of $\mathfrak{a}$ has a norm of larger absolute value, a multiple of $\operatorname{N}\mathfrak{a}$. So the smallest norm in $\mathfrak{a}$ tells how far $\mathfrak{a}$ is from a principal ideal. In this section we look for an upper bound of it with a drawing.

## An ideal is a lattice

Take $K = \mathbb{Q}(\sqrt{-5})$ and the ideal $\mathfrak{a} = (7, 3 + \sqrt{-5})$ of norm $7$. As an abelian group it has the basis $7$, $3 + \sqrt{-5}$. In the complex plane its elements are the points of a regular pattern, the dots of @fig:geon-opening. The parallelogram with the sides $7$ and $3 + \sqrt{-5}$ has the area $7\sqrt5 = 15.65\ldots$, and copies of it tile the plane, with one dot for each copy.

The norm of $\alpha \in K$ is $\alpha\bar\alpha = \lvert\alpha\rvert^2$, the square of the distance from $0$. So an element of small norm is a dot near $0$, and the question is: how large can a disc around $0$ be, if it contains no dot other than $0$?

Put a disc of radius $\rho$ around each dot. There is one disc for each parallelogram. If the area $\pi\rho^2$ of a disc is more than the area $7\sqrt5$ of a parallelogram, then there is not enough room, and two discs must overlap. Their centers $\alpha$ and $\beta$ are at a distance less than $2\rho$. The difference $\alpha - \beta$ is again in $\mathfrak{a}$, because $\mathfrak{a}$ is a group. So $\mathfrak{a}$ contains an element that is not $0$ with
$$ \lvert\alpha - \beta\rvert^2 < 4\rho^2, \qquad \text{for each } \rho \text{ with } \pi\rho^2 > 7\sqrt5 . $$
There are finitely many dots in a disc, so one of them satisfies $\lvert\alpha\rvert^2 \leq \frac{4}{\pi} \cdot 7\sqrt5 = 19.92\ldots$. The norm of an element of $\mathfrak{a}$ is a multiple of $7$, so there is an element of norm $7$ or $14$. The drawing shows it. The nearest dots are $\pm(3 + \sqrt{-5})$ with the norm $14$. So $\mathfrak{a}$ is not principal, but it misses this by a factor $2$ only.

The argument did not use the number $7$. An ideal $\mathfrak{a}$ of $\mathbb{Z}[\sqrt{-5}]$ gives a pattern with cells of area $\operatorname{N}\mathfrak{a} \cdot \sqrt5$, and it contains $\alpha \neq 0$ with
$$ \operatorname{N}(\alpha) \leq \frac{4}{\pi}\sqrt5 \cdot \operatorname{N}\mathfrak{a} = 2.847\ldots \cdot \operatorname{N}\mathfrak{a} . $$ {#eq:geon-opening-bound}
So every ideal of this ring contains an element whose norm is $1$ or $2$ times the norm of the ideal. One number serves for infinitely many ideals.

## What the drawing leaves open

A7 and @prop:idfn-class-bound treat imaginary quadratic fields in another way, with a shortest vector of a plane lattice. That proof has the better constant $\frac{2}{\sqrt3} = 1.15\ldots$ in place of $\frac{4}{\pi} = 1.27\ldots$. But it is a proof about two dimensions. The argument with the discs compares two volumes, and we shall see that it works in $\mathbb{R}^n$ for every $n$. Three points need care.

1. The words "there is not enough room" need a proof. We must also say which sets have a volume, and which rules for volumes we use (@sec:geon-lattices and @sec:geon-minkowski).
2. For $K = \mathbb{Q}(\sqrt2)$ one embedding makes no pattern, because the numbers $a + b\sqrt2$ are dense in the line. All embeddings together give a lattice in $\mathbb{R}^n$ (@sec:geon-embedding).
3. The norm is then no longer the square of a distance. We need a convex body on which the norm is small, and its volume (@sec:geon-bodies).

The result is @thm:geon-small-element, a bound like @eq:geon-opening-bound for every number field. Its first consequence is about the field and not about its ideals. The ideal $\mathcal{O}_K$ has the norm $1$, and the norm of $\alpha \neq 0$ in it is at least $1$ in absolute value. So the constant of the field cannot be less than $1$, and this forces the discriminant to be large.

::: check chk:geon-opening
1. The ideal $(3, 1 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$ has norm $3$. Find an element of smallest norm in it that is not $0$.
2. In $\mathbb{Z}[i]$ the cells of an ideal $\mathfrak{a}$ have the area $\operatorname{N}\mathfrak{a}$. What does the argument with the discs say about $\mathfrak{a}$?
3. Why does the argument need that $\mathfrak{a}$ is a group? Give a set of points in the plane, one for each unit square, in which no two points are at a distance less than $\frac12$ and no difference of two points is in the set.
:::
