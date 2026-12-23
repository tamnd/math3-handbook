---
title: The theorem
---

## A graded ring

The numbers $i_p(F, G)$ come from local rings. Their sum comes from one ring for the whole plane, the graded ring $S/(F, G)$ with $S = k[x, y, z]$. We write $S_m$ for the forms of degree $m$ together with $0$, and $S_m = 0$ for $m < 0$.

::: lemma lem:bzt-graded (The graded ring of two curves) {lean="none: the dimensions of the graded pieces of S/(F, G) need the Koszul exact sequence of two forms without a common factor, which Mathlib does not give for graded pieces"}
Let $F, G \in S$ be forms of degrees $d, e \ge 1$ without a common factor, and $A = S/(F, G)$.

1. $\dim_k A_m = de$ for all $m \ge d + e - 2$.
2. Let $L$ be a linear form such that $F$, $G$ and $L$ have no common zero in $\mathbb{P}^2$. If $H \in S$ and $LH \in (F, G)$, then $H \in (F, G)$.
:::

::: proof
*Part 1.* For $C \in S_{m - d - e}$ and $(P, Q) \in S_{m - d} \times S_{m - e}$ consider the maps
$$ 0 \longrightarrow S_{m - d - e} \xrightarrow{\ C \,\mapsto\, (CG, -CF)\ } S_{m - d} \times S_{m - e} \xrightarrow{\ (P, Q) \,\mapsto\, PF + QG\ } S_m \longrightarrow A_m \longrightarrow 0 . $$ {#eq:bzt-koszul}
This sequence is exact. If $PF + QG = 0$, then $G$ divides $PF$, and so $G$ divides $P$. With $P = CG$ we get $Q = -CF$. The other places follow from the definitions.

Put $D(j) = \frac{1}{2}(j + 1)(j + 2)$. Then $\dim S_j = D(j)$ for all $j \ge -2$, because $D(-1) = D(-2) = 0$. For $m \ge d + e - 2$ all four degrees are at least $-2$, so
$$ \dim A_m = D(m) - D(m - d) - D(m - e) + D(m - d - e) . $$
In this expression the constant and the linear part of $D$ cancel. The part $\frac{1}{2}j^2$ gives $\frac{1}{2}\bigl(m^2 - (m - d)^2 - (m - e)^2 + (m - d - e)^2\bigr) = de$.

*Part 2.* Choose coordinates with $L = z$, and write $P_0 = P(x, y, 0)$ for $P \in S$. Let $zH = PF + QG$. Then $P_0F_0 + Q_0G_0 = 0$ in $k[x, y]$. The forms $F_0$ and $G_0$ have no common zero in $\mathbb{P}^1$. So both are nonzero, since the other one has a zero, and they have no common factor. Hence $P_0 = CG_0$ and $Q_0 = -CF_0$ for some $C \in k[x, y]$. Put $P' = P - CG$ and $Q' = Q + CF$. Then $P'F + Q'G = zH$, and $P'_0 = Q'_0 = 0$. So $z$ divides $P'$ and $Q'$, and $H = (P'/z)F + (Q'/z)G$.
:::

For two cubics $\dim A_m$ is $1, 3, 6, 8, 9, 9, 9, \dots$ for $m = 0, 1, 2, \dots$ The number $9$ appears at $m = 4 = d + e - 2$ and stays.

## The count

The main result of this chapter is **Bézout's theorem for projective plane curves**.

::: theorem thm:bzt-bezout (Bézout) {lean="none: Mathlib has no intersection numbers of plane curves with their sum over the points of P^2, so Bezout's theorem has no statement there"}
Let $F, G \in k[x, y, z]$ be forms of degrees $d, e \ge 1$ without a common factor. Repeated factors are allowed, and the characteristic is arbitrary. Then $F$ and $G$ have only finitely many common points in $\mathbb{P}^2$, and
$$ \sum_{p \in \mathbb{P}^2} i_p(F, G) = de . $$
:::

For the proof we choose a line at infinity that misses all common points. Then the affine ring $k[x, y]/(f, g)$ sees all of them. We compare it with the pieces $A_m$ and split it into local rings.

::: proof
*The common points are finite in number.* The dehomogenizations $f$ and $g$ have no common factor (@lem:pvar-homogenization), so $V(f, g)$ is finite (@prop:avar-plane-closed). The same holds in the other two affine parts.

*A line that misses them.* The linear forms that vanish at a given point form a plane in the space $k^3$ of linear forms. The field $k$ is infinite, so finitely many planes do not cover $k^3$. Hence some linear form $L$ vanishes at no common point. The two sides of the formula do not depend on coordinates, so we may assume $L = z$.

*The affine ring.* Put $B = k[x, y]/(f, g)$. For $m \ge d + e - 2$ consider the linear map
$$ \varphi_m : A_m \to B , \qquad H \mapsto H(x, y, 1) . $$
It is injective. For if $H(x, y, 1) = af + bg$, then multiplication by a high power of $z$ gives $z^rH = PF + QG$ with $P, Q \in S$. By part 2 of @lem:bzt-graded, used $r$ times, $H \in (F, G)$. So the image $B_m$ of $\varphi_m$ has dimension $de$. Since $H$ and $zH$ have the same image, $B_m \subseteq B_{m + 1}$, and so all $B_m$ are equal. Every polynomial is $H(x, y, 1)$ for a form $H$ of high degree. So $B = B_m$ and $\dim_k B = de$.

*The local rings.* Since $\dim_k B$ is finite, $B$ is an Artinian ring (@prop:nart-finite-algebra), and it is the product of its localizations at its maximal ideals (@thm:nart-structure). The maximal ideals of $B$ belong to the points $p \in V(f, g)$ (@thm:avar-dictionary). Localization commutes with quotients, so
$$ k[x, y]/(f, g) \;\cong\; \prod_{p \in V(f, g)} \mathcal{O}_p/(f, g)\mathcal{O}_p . $$ {#eq:bzt-product}
The dimension on the left is $de$. On the right it is the sum of the numbers $i_p(F, G)$. At all other points the number is $0$.
:::

So two curves always meet, in at most $de$ points. Two curves of degrees $d$ and $e$ with more than $de$ common points have a common component.

The product @eq:bzt-product holds for every pair $f, g$ for which no common point lies on the line at infinity. It says more than a count: we may choose a value modulo $(f, g)$ at each common point, and one polynomial has all these values. We use this in @sec:bzt-noether.

::: pitfall pit:bzt-points (Fewer points than the product)
The theorem counts with multiplicity, and the points may lie at infinity. The curves $yz^3 = x^4$ and $yz^3 = x^4 + y^4$ have degree $4$. At a common point $y = 0$ and then $x = 0$. So there is only one common point, with the number $16$.
:::

## The proof by resultants

The older proofs eliminate a variable, and they show how to find the points. Let the point $[0 : 1 : 0]$ lie on neither $F$ nor $G$. We can reach this by a change of coordinates, since finitely many curves do not cover $\mathbb{P}^2$. Then
$$ F = \alpha y^d + a_1y^{d - 1} + \dots + a_d , \qquad G = \beta y^e + b_1y^{e - 1} + \dots + b_e , $$
with $\alpha, \beta \in k$ not $0$ and forms $a_i, b_i \in k[x, z]$ of degree $i$ or $0$. Let $R(x, z) = \operatorname{Res}_y(F, G)$ be the resultant with respect to $y$ (A5, @def:splf-resultant). It is the determinant of the Sylvester matrix (A5, @exr:splf-sylvester), and so a polynomial in the coefficients $a_i$ and $b_i$. The lines through $[0 : 1 : 0]$ are the lines $cx = az$ with $[a : c] \in \mathbb{P}^1$.

::: proposition prop:bzt-resultant (The roots of the resultant) {lean="none: Mathlib has the resultant of two polynomials, but not its homogeneous form in two variables with the orders of its zeros as sums of intersection numbers"}
Let $F, G \in k[x, y, z]$ be forms of degrees $d, e \ge 1$ without a common factor, and let $[0 : 1 : 0]$ lie on neither. Then $R = \operatorname{Res}_y(F, G)$ is a nonzero form of degree $de$ in $x$ and $z$. The order of its zero at $[a : c]$ is $\sum_p i_p(F, G)$, where $p$ runs through the points of the line $cx = az$.
:::

::: proof
*The degree.* A common factor over $k(x, z)$ of positive degree in $y$ can be taken primitive in $k[x, z][y]$. Then it divides $F$ and $G$ in $k[x, y, z]$ (A4, @lem:pring-divides-primitive), which is excluded. So $F$ and $G$ have no common root in $y$, and $R \ne 0$. Let $\xi_1, \dots, \xi_d$ be the roots of $F$ and $\eta_1, \dots, \eta_e$ those of $G$, in an extension field of $k(x, z)$. For a new variable $t$ we have $F(tx, y, tz) = t^dF(x, y/t, z)$. So the roots of $F(tx, y, tz)$ are the $t\xi_i$, and in the same way we get the $t\eta_j$. Therefore
$$ R(tx, tz) = \alpha^e\beta^d\prod_{i, j}(t\xi_i - t\eta_j) = t^{de}R(x, z) . $$

*The order.* Let $c \ne 0$; the case $a \ne 0$ is the same with $x$ and $z$ exchanged. We may take $c = 1$. The change of $x$ into $x + az$ fixes $[0 : 1 : 0]$ and moves the line to $x = 0$. So let $a = 0$, put $z = 1$, and let $f, g \in k[x][y]$ be the dehomogenizations. Let $\Lambda = k[x]_{(x)}$, a principal ideal domain with the prime $x$. Since $\alpha$ is a unit, $M = \Lambda[y]/(f)$ is a free $\Lambda$-module with the basis $1, y, \dots, y^{d - 1}$. Let $\mu : M \to M$ be multiplication by $g$. Multiplication by $y$ has the characteristic polynomial $f/\alpha$, with the roots $\xi_i$ at $z = 1$. So $\det \mu = \prod_i g(\xi_i)$ and
$$ R(x, 1) = \alpha^e \det \mu . $$

By the Smith normal form (A4, @thm:snf-smith) there are bases of $M$ in which $\mu$ is diagonal, with entries $u_ix^{n_i}$ and units $u_i$. No entry is $0$, since $\det \mu \ne 0$. So the order of $R(x, 1)$ at $0$ is $\sum n_i$. This is also the dimension of $M/gM$, a sum of the spaces $\Lambda/(x^{n_i})$.

The ring $M/gM = \Lambda[y]/(f, g)$ has finite dimension, and some power of $x$ is $0$ in it. So its maximal ideals belong to the common points $p$ of $f$ and $g$ on the line $x = 0$, and its localization there is $\mathcal{O}_p/(f, g)$. By @thm:nart-structure its dimension is the sum of the numbers $i_p(f, g)$ on this line.
:::

The orders of the zeros of a form of degree $de$ add up to $de$. This proves @thm:bzt-bezout a second time.

::: example ex:bzt-ellipses (Two ellipses)
Let $k = \mathbb{C}$, and take the conics $F = x^2 + 4y^2 - 4z^2$ and $G = 4x^2 + y^2 - 4z^2$ of @ex:pvar-two-ellipses. In $y$ they are $4y^2 + a$ and $y^2 + b$ with $a = x^2 - 4z^2$ and $b = 4x^2 - 4z^2$. The roots of the first are $\pm\eta$ with $\eta^2 = -a/4$. So the resultant is
$$ R = 4^2\,(\eta^2 + b)^2 = (4b - a)^2 = 9(5x^2 - 4z^2)^2 . $$
Its zeros at $x = \pm 2/\sqrt{5}$ have order $2$. Over each of them lie two common points, each with the number $1$ (@fig:bzt-resultant). In characteristic $5$ the resultant is $9 \cdot 16z^4$, and all common points lie on the line $z = 0$.
:::

::: figure fig:bzt-resultant {fig=g7-bzt-resultant width=0.66}
Two ellipses and, below them on its own axis, the graph of their resultant $9(5x^2 - 4)^2$. Each of its two double roots lies below two common points.
:::

::: check chk:bzt-theorem
1. Two quartics without a common factor have a node at the same point $p$, with four different tangents. In how many other points can they meet at most?
2. Where does the proof of @thm:bzt-bezout use that $F$ and $G$ have no common factor?
3. Compute $\operatorname{Res}_y$ of $y - x^2$ and $y^2 - x^3$. Why does its degree not give $2 \cdot 3$? Which point is missing?
:::
