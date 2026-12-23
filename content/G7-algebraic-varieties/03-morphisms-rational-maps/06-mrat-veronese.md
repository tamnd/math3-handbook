---
title: The Veronese embedding
---

A hyperplane section is easier to understand than a section with a hypersurface of degree $d$. The Veronese embedding turns the second into the first: it uses all monomials of degree $d$ as new coordinates.

Write $x^\alpha = x_0^{\alpha_0} \cdots x_n^{\alpha_n}$ for an exponent vector $\alpha = (\alpha_0, \dots, \alpha_n)$, and let $|\alpha|$ be the sum of its entries. There are $\binom{n + d}{n}$ monomials with $|\alpha| = d$. Let $N = \binom{n + d}{n} - 1$, and let the coordinates $z_\alpha$ of $\mathbb{P}^N$ have the vectors with $|\alpha| = d$ as indices.

::: proposition prop:mrat-veronese (Veronese embedding) {lean="none: Mathlib has no Veronese map of projective spaces, and the isomorphism onto its image needs morphisms of quasi-projective varieties that Mathlib does not have"}
Let $d \ge 1$. The map
$$ \nu_d : \mathbb{P}^n \to \mathbb{P}^N , \qquad \nu_d([x]) = [x^\alpha]_{|\alpha| = d} $$ {#eq:mrat-veronese}
is an isomorphism from $\mathbb{P}^n$ onto the projective variety $V$ with the equations
$$ z_\alpha z_\beta = z_\gamma z_\delta \quad \text{for all } \alpha, \beta, \gamma, \delta \text{ with } \alpha + \beta = \gamma + \delta . $$ {#eq:mrat-veronese-equations}
:::

::: proof
The powers $x_i^d$ have no common zero, so $\nu_d$ is a morphism by @prop:mrat-forms. Its image lies in $V$, since $x^\alpha x^\beta = x^\gamma x^\delta$ if $\alpha + \beta = \gamma + \delta$. Let $e_i$ be the exponent vector of $x_i$.

*Some coordinate $z_{de_i}$ is not $0$.* Let $z \in V$. Among all $\alpha$ with $z_\alpha \ne 0$ choose one with the largest possible entry $\alpha_i$, so $\alpha_i \ge 1$. Suppose that $\alpha \ne de_i$. Then $\alpha_j \ge 1$ for some $j \ne i$. The equation
$$ z_\alpha^2 = z_{\alpha + e_i - e_j}\, z_{\alpha - e_i + e_j} $$
shows that $z_{\alpha + e_i - e_j} \ne 0$. This index has the larger entry $\alpha_i + 1$, a contradiction.

*The inverse.* On the open set $V_i = \{ z \in V : z_{de_i} \ne 0 \}$ define
$$ \psi_i(z) = [\, z_{(d - 1)e_i + e_0} : \dots : z_{(d - 1)e_i + e_n} \,] \in \mathbb{P}^n . $$
It is a morphism, since the coordinate with the index $(d - 1)e_i + e_i$ is not $0$. If $z = \nu_d([x])$ with $x_i \ne 0$, then $\psi_i(z) = [x_i^{d - 1}x_0 : \dots : x_i^{d - 1}x_n] = [x]$.

It remains to show $\nu_d(\psi_i(z)) = z$ for $z \in V_i$. Put $c = z_{de_i}$ and $x_j = z_{(d - 1)e_i + e_j}$. Let $|\beta| = m < d$. By @eq:mrat-veronese-equations
$$ z_{(d - m)e_i + \beta}\, x_j = c\, z_{(d - m - 1)e_i + \beta + e_j} , $$
because the sums of the indices agree. We use this once for each factor of a monomial $x^\alpha$ with $|\alpha| = d$ after the first one, and get $x^\alpha = c^{d - 1}z_\alpha$. So $\nu_d(\psi_i(z)) = z$. Hence $\nu_d$ is a bijection onto $V$, and its inverse is the morphism $\psi_i$ on each $V_i$.
:::

The map $\nu_d$ is the **Veronese embedding** of degree $d$. For $n = 2$ and $d = 2$ the six coordinates are the monomials in @fig:mrat-veronese, and the image is the *Veronese surface* in $\mathbb{P}^5$.

::: figure fig:mrat-veronese {fig=g7-mrat-veronese width=0.6}
The six monomials of degree $2$ in $x, y, z$, placed by their exponents. Two pairs with the same middle point have the same product. The marked pairs give $x^2 \cdot y^2 = (xy)^2$ and $xz \cdot yz = xy \cdot z^2$. There are six such equations, and they define the Veronese surface.
:::

## Hypersurfaces become hyperplanes

Let $F = \sum c_\alpha x^\alpha$ be a nonzero form of degree $d$, and let $H_F$ be the hyperplane $\sum c_\alpha z_\alpha = 0$ of $\mathbb{P}^N$. Then
$$ \nu_d(V(F)) = \nu_d(\mathbb{P}^n) \cap H_F . $$ {#eq:mrat-hyperplane-section}
So $\nu_d$ carries $\mathbb{P}^n \setminus V(F)$ to a closed subset of $\mathbb{P}^N \setminus H_F$. The complement of a hyperplane is a copy of $\mathbb{A}^N$. Therefore the complement of a hypersurface in $\mathbb{P}^n$ is affine. This is not visible in the coordinates of $\mathbb{P}^n$, where the set is usually not contained in one standard piece. @exr:mrat-complement finds its regular functions.

::: example ex:mrat-veronese-degree (Conics and the degree of the Veronese surface)
Every conic in $\mathbb{P}^2$ is a hyperplane section of the Veronese surface, by @eq:mrat-hyperplane-section. Two hyperplanes $H_F$ and $H_G$ cut the surface in the points $\nu_2(p)$ for the common points $p$ of the conics $F = 0$ and $G = 0$. The *degree* of a surface in $\mathbb{P}^5$ is the number of its common points with two hyperplanes in general position. Over $\mathbb{C}$ the ellipses $x^2 + 4y^2 = 4z^2$ and $4x^2 + y^2 = 4z^2$ of @ex:pvar-two-ellipses have exactly four common points, the points $[x : y : z]$ with $x^2 = y^2 = \tfrac45z^2$. Chapter 7 proves that two conics without a common component always have four, if we count with multiplicities. So the Veronese surface has degree $4$.
:::

The Segre and the Veronese embedding fit together. Let $\delta : \mathbb{P}^n \to \mathbb{P}^n \times \mathbb{P}^n$ be the diagonal map $p \mapsto (p, p)$. Then $\sigma(\delta([x]))$ is the symmetric matrix $(x_ix_j)$. Its entries are the monomials of degree $2$. So we get the square of @fig:mrat-square, in which $\iota$ writes the coordinates $z_\alpha$ into a symmetric matrix. The image $\nu_2(\mathbb{P}^n)$ is thus the set of the symmetric matrices of rank $1$ up to a factor, and the equations @eq:mrat-veronese-equations for $d = 2$ are its $2 \times 2$ minors.

::: figure fig:mrat-square {fig=g7-mrat-square width=0.72}
The Segre and Veronese embeddings in one square, with $M = (n + 1)^2 - 1$. Both ways from $\mathbb{P}^n$ to $\mathbb{P}^M$ send $[x]$ to the matrix $(x_ix_j)$. For $n = 1$ this is the matrix with the rows $(x^2, xy)$ and $(xy, y^2)$.
:::

## Rational normal curves

For $n = 1$ the image of $\nu_d$ is the curve
$$ \{ [s^d : s^{d - 1}t : s^{d - 2}t^2 : \dots : t^d] : [s : t] \in \mathbb{P}^1 \} \subseteq \mathbb{P}^d . $$ {#eq:mrat-normal-curve}
A **rational normal curve** in $\mathbb{P}^d$ is a curve that arises from this one by a projective map. By @prop:mrat-veronese it is isomorphic to $\mathbb{P}^1$. For $d = 2$ it is a conic, $xz = y^2$, and for $d = 3$ it is the twisted cubic (@def:pvar-twisted-cubic). The equations of $V$ say that all $2 \times 2$ minors of the matrix
$$ \begin{pmatrix} z_0 & z_1 & \dots & z_{d - 1} \\ z_1 & z_2 & \dots & z_d \end{pmatrix} $$
are $0$, where $z_i$ is the coordinate for $s^{d - i}t^i$. A hyperplane $\sum c_iz_i = 0$ meets the curve where the binary form $\sum c_is^{d - i}t^i$ is $0$. So it meets the curve in at least one and at most $d$ points.

::: check chk:mrat-veronese
1. What is $N$ for $\nu_3 : \mathbb{P}^2 \to \mathbb{P}^N$, and which hypersurfaces become hyperplane sections?
2. Which hyperplane of $\mathbb{P}^5$ cuts the Veronese surface in $\nu_2$ of the line $x = 0$?
3. How many different points of the twisted cubic lie in the plane $z_0 = z_3$ over $\mathbb{C}$?
:::
