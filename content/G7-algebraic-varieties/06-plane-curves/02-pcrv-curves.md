---
title: Curves with multiplicity
---

## A conic that becomes a line

The curves $x(x - tz) = 0$ in $\mathbb{P}^2$ are pairs of lines for $t \ne 0$. For $t = 0$ the two lines coincide, and the set $V(x^2)$ has forgotten that it was a conic. So we do not define a curve as a set. We define it as an equation.

We write $[x : y : z]$ for the points of $\mathbb{P}^2$ and $S = k[x, y, z]$. The affine plane is the part $z \ne 0$, with $(x, y) = [x : y : 1]$, and $z = 0$ is the line at infinity. So $z$ plays the part of the variable $x_0$ of Chapter 2.

::: definition def:pcrv-curve (Algebraic plane curve)
Let $d \ge 1$. An **algebraic plane curve** of degree $d$ is a nonzero form $F \in S_d$ up to a constant factor: $F$ and $cF$ with $c \ne 0$ in $k$ are the same curve. Its *points* are the points of $V(F) \subseteq \mathbb{P}^2$. Let $F = cF_1^{e_1} \cdots F_r^{e_r}$ with irreducible forms $F_i$, no two of them proportional. The curves $F_i$ are the *components* of the curve, and $e_i$ is the *multiplicity of the component* $F_i$. If $e_i \ge 2$, we call $F_i$ a *repeated component* and also a repeated factor.
:::

::: lean def:pcrv-curve
:::

We say "the curve $F$" or "the curve $y^2z = x^3$". An affine equation $f(x, y) = 0$ with $f$ not constant stands for the curve given by the homogenization $f^{\mathrm{h}}$. In the other direction $f(x, y) = F(x, y, 1)$ is the dehomogenization. It loses only the factors $z$ of $F$ (@lem:pvar-homogenization). A curve of degree $1$, $2$, $3$, $4$ is a line, a conic, a cubic, a quartic.

When does the set $V(F)$ determine the curve? By @prop:avar-hypersurface, applied in $\mathbb{A}^3$ to the affine cone, the ideal of $V(F)$ is
$$ I(V(F)) = (F_1F_2 \cdots F_r) . $$ {#eq:pcrv-ideal}
So a curve without repeated factors is determined by its points, and $V(F)$ has the components $V(F_1), \dots, V(F_r)$. Each of them has dimension $1$ (@thm:vdim-hypersurface).

::: proposition prop:pcrv-finite-singular (Few singular points) {lean="none: Mathlib has no finiteness of the common zeros of two coprime plane curves, which needs resultants or Bezout's theorem"}
Let $F$ be a curve without repeated factors. Then $V(F)$ has only finitely many singular points.
:::

::: proof
The smooth points of the variety $V(F)$ are open and dense (@thm:tspc-smooth-dense). So $\operatorname{Sing} V(F)$ is closed and contains none of the components. Its intersection with a component is a proper closed subset of an irreducible curve. Such a set has dimension at most $0$ and is finite.
:::

## The space of all curves of degree d

There are $\binom{d + 2}{2}$ monomials $x^iy^jz^l$ with $i + j + l = d$. The coefficients of $F$ are therefore coordinates of a point in a projective space of dimension
$$ \binom{d + 2}{2} - 1 = \frac{d(d + 3)}{2} . $$ {#eq:pcrv-dimension}
Lines form a $\mathbb{P}^2$, conics a $\mathbb{P}^5$, cubics a $\mathbb{P}^9$.

For example, let $\operatorname{char} k \ne 2$. A conic is a nonzero symmetric matrix $A$ of size $3$ up to a factor, and by @thm:pvar-quadrics it is irreducible exactly when $\det A \ne 0$. The other conics form a cubic hypersurface in $\mathbb{P}^5$.

A line $L$ is given by a linear form, and the restriction of $F$ to $L$ is a form in two variables of degree $d$ or $0$. If it is not $0$, then it has exactly $d$ zeros when we count each linear factor (@prop:pvar-line-hypersurface).

::: check chk:pcrv-curves
1. Find the components and their multiplicities for the curve $x^2y^2z - x^2z^3$, where $\operatorname{char} k \ne 2$. How does the answer change in characteristic $2$?
2. What is the dimension of the projective space of the curves of degree $5$?
3. Which points at infinity has the curve $x^3 + y^3 = 3xy$ for $k = \mathbb{C}$?
:::
