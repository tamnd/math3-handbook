---
title: Curves with a corner
---

Let $A \subseteq \mathbb{C}^2$ be the set $w^2 = z^3$. We know all its points. The map

$$ F : \mathbb{C} \to A , \qquad F(t) = (t^2, t^3) $$ {#eq:aset-cusp}

is onto: for $(z, w) \in A$ with $z \ne 0$ put $t = w/z$. Then $t^2 = w^2/z^2 = z$ and $t^3 = t \cdot t^2 = w$. The only point with $z = 0$ is $F(0)$. The formula $t = w/z$ also shows that $F$ is injective.

The inverse is continuous. For $z \ne 0$ it is $w/z$, and near $0$ we have $|t| = |z|^{1/2}$. So as a topological space $A$ is the plane.

Is the inverse holomorphic? This would mean a holomorphic function $g$ near $0 \in \mathbb{C}^2$ with $g(t^2, t^3) = t$ for small $t$. We write $g = \sum g_{ij}z^iw^j$. Then

$$ g(t^2, t^3) = g_{00} + g_{10}t^2 + g_{01}t^3 + g_{20}t^4 + g_{11}t^5 + \cdots . $$ {#eq:aset-cusp-pullback}

There is no term with $t$. So no such $g$ exists. The map $F$ is a holomorphic bijection, its inverse is continuous, and yet the inverse is not the restriction of a holomorphic function.

The same computation shows that $A$ has a corner at $0$. Suppose that $A$ is near $0$ a complex submanifold of dimension 1 (@def:hsev-submanifold). By @prop:hsev-equations there is a holomorphic $g$ near $0$ with $g = 0$ on $A$ and $g'(0) \ne 0$. But then the series @eq:aset-cusp-pullback is $0$. Its coefficients of $t^2$ and $t^3$ are $g_{10}$ and $g_{01}$, so both are $0$, and $g'(0) = 0$. This is a contradiction. At each other point $A$ is the image of $F$ near a point with $F'(t) \ne 0$, and it is a submanifold there.

Three questions come from this example.

1. *Can this happen to a map between open sets of the same dimension?* The derivative $F'(0)$ is $0$, and $F$ is injective. In one variable an injective function has no zero of the derivative (@prop:argp-univalent-derivative). In @sec:aset-hypersurface we prove this for maps from an open set of $\mathbb{C}^n$ to $\mathbb{C}^n$.
2. *What does a general zero set look like near a bad point?* The map $F$ is a good description of $A$. For the zeros of functions of three or more variables there is in general no such map. In @sec:aset-parametrization we describe a zero set in another way: over an open set of some $\mathbb{C}^d$ it has finitely many sheets.
3. *How many equations do we need?* One equation gives a curve in $\mathbb{C}^2$, and two equations often give a curve in $\mathbb{C}^3$. The image of $t \mapsto (t^3, t^4, t^5)$ is a curve in $\mathbb{C}^3$. We shall see that no two functions generate the ideal of all functions that vanish on it.

One warning about pictures. We can draw only the real points of a zero set. @fig:aset-three shows the set $x^2 = y^2z$ on the right. For $z < 0$ the picture has nothing but a line. The complex set has two sheets there, $x = iy\sqrt{\lvert z \rvert}$ and $x = -iy\sqrt{\lvert z \rvert}$, and they meet in this line.

::: check chk:aset-opening
1. Which powers $t^m$ are of the form $g(t^2, t^3)$ with a holomorphic $g$ near $0$? Give a $g$ for $t^7$.
2. Is there a holomorphic $g$ near $0 \in \mathbb{C}^2$ with $g(t^2, t^3) = \sin t - t$?
:::
