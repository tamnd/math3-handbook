---
title: One circle for every ring
---

## Solutions in a ring

For a ring $A$ let
$$ C(A) = \{ (x, y) \in A^2 : x^2 + y^2 = 1 \} . $$ {#eq:fop-circle}
The set $C(\mathbb{R})$ is the unit circle, and $C(\mathbb{Z})$ has only the four elements $(\pm 1, 0)$ and $(0, \pm 1)$. The sets $C(\mathbb{F}_{13})$ and $C(\mathbb{Z}/8)$ of @fig:fop-opening are finite. A homomorphism $\varphi : A \to B$ gives a map $C(A) \to C(B)$, $(x, y) \mapsto (\varphi(x), \varphi(y))$, because $\varphi$ respects sums and products. So the sets $C(A)$ are not isolated. For example, the reduction $\mathbb{Z} \to \mathbb{F}_{13}$ sends the four integer points to four of the twelve points.

On the real circle we can add angles. The addition formulas for cosine and sine say that the point $(x, y)$ with the angle $s$ and the point $(u, v)$ with the angle $t$ have the sum
$$ (x, y) \cdot (u, v) = (xu - yv,\ xv + yu) . $$ {#eq:fop-circle-law}
This formula needs no angles. In every ring we have the identity
$$ (xu - yv)^2 + (xv + yu)^2 = (x^2 + y^2)(u^2 + v^2) , $$ {#eq:fop-two-squares}
as you see by multiplying out. So @eq:fop-circle-law is an operation on $C(A)$ for every $A$. It is the multiplication of the elements $x + yt$ and $u + vt$ in the ring $A[t]/(t^2 + 1)$. Hence it is associative and commutative. The neutral element is $(1, 0)$, and by @eq:fop-circle-law
$$ (x, y) \cdot (x, -y) = (x^2 + y^2,\ 0) = (1, 0) . $$
So each $C(A)$ is an abelian group, and each map $C(A) \to C(B)$ is a homomorphism of groups.

::: example ex:fop-circle-13 (The circle over two finite rings)
1. In $\mathbb{F}_{13}$ we have $5^2 = -1$. So $x^2 + y^2 = (x + 5y)(x - 5y)$, and $u = x + 5y$ is a unit for each point of the circle, with the inverse $x - 5y$. We get back $x = (u + u^{-1})/2$ and $y = (u - u^{-1})/10$. The map $(x, y) \mapsto x + 5y$ respects the products, since $5$ plays the role of $t$. Hence it is an isomorphism of groups
$$ C(\mathbb{F}_{13}) \to \mathbb{F}_{13}^\times , $$
and $C(\mathbb{F}_{13})$ is cyclic with $12$ elements. The number $2$ generates $\mathbb{F}_{13}^\times$. It belongs to the point $(11, 6)$, and the powers of this point run through all twelve.
2. In $\mathbb{Z}/8$ the squares are $0, 1, 4$. The only sums of two squares equal to $1$ are $1 + 0$ and $0 + 1$. An odd number has the square $1$, and $0$ and $4$ have the square $0$. So $C(\mathbb{Z}/8)$ consists of $4 \cdot 2 + 2 \cdot 4 = 16$ points. The reduction to $C(\mathbb{Z}/2) = \{ (1, 0), (0, 1) \}$ sends eight points to each of the two.
:::

## The solution from which all others come

By @ex:schm-solutions the points of $C(A)$ are the $A$-valued points of the scheme $X = \operatorname{Spec} B$ with
$$ B = \mathbb{Z}[x, y]/(x^2 + y^2 - 1) . $$
The pair $(x, y)$ of the two variables is itself a solution: it is an element of $C(B)$. It is the most general one. For each ring $A$ and each solution $(a, b) \in C(A)$ there is exactly one homomorphism $B \to A$ that sends $(x, y)$ to $(a, b)$. In the language of F6 it is a [[universal-element|universal element]] of the functor $C$.

This explains why one formula works in all rings. The law @eq:fop-circle-law is a rule for the two universal solutions $(x, y)$ and $(u, v)$ in the ring
$$ B \otimes_{\mathbb{Z}} B = \mathbb{Z}[x, y, u, v]/(x^2 + y^2 - 1,\ u^2 + v^2 - 1) , $$
and every pair of solutions in every ring is an image of this one pair. An identity between polynomials has to be checked only once, in this ring.

The scheme $X$ is a space with infinitely many points, with curves and closed points over each prime number. The functor $C$ is a rule from rings to sets. The first aim of this chapter is to see that both contain the same information. The second aim is to start with a rule. For example, let $P(A)$ be the set of the submodules of $A^4$ that are planes in a suitable sense. Is there a scheme whose $A$-valued points are $P(A)$? No equation is given, so we need a method.

::: check chk:fop-opening
1. List $C(\mathbb{F}_3)$ and show that it is a cyclic group. Which element generates it?
2. How many elements has $C(\mathbb{F}_5)$?
3. Which elements of $C(\mathbb{Z}/8)$ go to $(1, 0)$ in $C(\mathbb{Z}/4)$? Check that they form a subgroup.
4. The formula $(x, y) \mapsto (x^2 - y^2, 2xy)$ is a map $C(A) \to C(A)$ for every ring $A$. Which map is it on angles?
:::
