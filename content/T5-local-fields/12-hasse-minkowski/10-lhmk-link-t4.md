---
title: "Link: curves of genus one"
---

This section looks ahead to T4 Elliptic Curves. No later section of this book depends on it.

## Curves of genus one {#sec:lhmk-t4-link link=T4}

The curve of Lind and Reichardt belongs to the subject of T4. In the plane with the coordinates $x$ and $y$ it is
$$ C : \quad 2y^2 = x^4 - 17 . $$
Its smooth projective model is a [[genus-one-curve|curve of genus one]]. T4 says that a family of equations satisfies the [[hasse-principle]] if points at all places give a rational point. For conics this is true, as T4 shows with Legendre's theorem. This chapter shows it for quadrics in all dimensions. The curve $C$ shows that it is false for curves of genus one.

T4 meets such curves when it computes the rational points of an elliptic curve. There is a direct way to see the elliptic curve that belongs to $C$.

::: proposition prop:lhmk-covering (A map to an elliptic curve) {lean="none: Mathlib has elliptic curves, but not the map from this curve to the elliptic curve"}
Let $E$ be the elliptic curve $Y^2 = X^3 - 68X$. The formulas $X = 2x^2$, $Y = 4xy$ define a map from $C$ to $E$. Let $K$ be a field of characteristic $0$, and let $(X, Y) \in E(K)$ with $X \neq 0$. The point is the image of a point of $C(K)$ if and only if $X$ is twice a square in $K$.
:::

::: proof
On $C$ we have
$$ (4xy)^2 = 8x^2 \cdot 2y^2 = 8x^2(x^4 - 17) = (2x^2)^3 - 68 \cdot 2x^2 , $$
so the image is on $E$. If $X = 2x^2$ with $x \in K^\times$, we put $y = \frac Y{4x}$. The same computation, read backwards, gives $2y^2 = x^4 - 17$.
:::

So @thm:lhmk-lind-reichardt is a statement on $E$. The curve $E$ has no rational point with $X = 2x^2$ and $x \neq 0$. But over $\mathbb{R}$ and over each $\mathbb{Q}_p$ the class of $2$ causes no problem. The descent of T4 lists the square classes that $X$ can have. The local tests cannot remove the class of $2$, and still no point has it.

T4 gives names to the two sides. The classes that pass all local tests form a [[selmer-group]]. The classes of rational points form a subgroup of it. The quotient is a part of the [[tate-shafarevich-group]]. Its nonzero elements correspond to curves such as $C$ that have points at each place and no rational point (@sec:tdsc-selmer). For a conic the group with this meaning is trivial, and this is the theorem of the present chapter for rank $3$. For elliptic curves the group can be large. It is a famous open question if it is always finite.

Selmer's cubic of @eq:lhmk-selmer is the second example of T4 (@prop:tdsc-selmer-cubic). In both cases the local conditions can be checked in finitely many steps, as in @alg:lhmk-decide. What is missing is a theorem that says when they are enough.
