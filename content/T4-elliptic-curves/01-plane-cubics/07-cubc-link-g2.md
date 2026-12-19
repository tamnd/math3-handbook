---
title: "Link: the projective plane in geometry"
---

G2 builds the projective plane from geometry, as the plane of a painter in which parallel lines meet. This chapter built it from algebra, as the lines through the origin of $K^3$. This section matches the two, and reads the conics of G2 as the curves of degree 2 of this chapter. The later chapters do not depend on it.

## Points at infinity, charts and conics {#sec:cubc-link-projective link=G2}

G2, Chapter 8, starts from perspective drawing. Each class of parallel lines of the real plane gets one new point, a [[point-at-infinity|point at infinity]] (@def:rpp-point-at-infinity), and the new points form one new line. G2 then defines the [[projective-space|projective space]] $\mathbf{P}(V)$ of a vector space $V$ over any field $F$ as the set of its subspaces of dimension 1 (@def:rpp-projective-space). For $V = F^3$ this is the plane $\mathbb{P}^2(K)$ of @def:cubc-projective-plane, with $F = K$; G2 writes $\mathbf{P}^2(F)$. The [[affine-chart|affine chart]] of G2 (@def:rpp-affine-chart) is the chart $z \neq 0$ of @sec:cubc-projective, and the completion of the affine plane by points at infinity is the same in both books. The direction $(b, -a)$ of the line $ax + by + c = 0$ names its point at infinity $[b : -a : 0]$ in both.

G2 also gives the plane axioms: two points lie on one line, two lines meet in one point, and there are four points with no three on a line. The [[fano-plane|Fano plane]] of G2 (@prop:rpp-fano) is the plane $\mathbb{P}^2(\mathbb{F}_2)$ of @prop:cubc-fp-plane, with its seven points and seven lines. The axioms are symmetric in points and lines, and G2 turns this into the principle of [[projective-duality|projective duality]] (@thm:rpp-duality). In coordinates, duality sends the point $[a : b : c]$ to the line $aX + bY + cZ = 0$. For curves of degree $d \geq 2$ duality is less simple: the tangent lines of a nonsingular conic form a conic in the dual plane, but over $\mathbb{C}$ those of a nonsingular cubic form a curve of degree 6.

G2, Chapter 9, studies the [[projective-conic|projective conic]] $x^{\mathsf T}Sx = 0$ with $S$ symmetric and invertible (@def:pmap-projective-conic). In the language of @def:cubc-projective-curve it is a projective plane curve of degree 2. G2 proves that every projective conic is the image of $xz = y^2$ under a projective transformation (@thm:pmap-conic-normal-form). This gives a second proof of @prop:cubc-bezout-conic, with a simpler map than the $\varphi$ of @sec:cubc-intersection. G2 parametrizes $xz = y^2$ by $[s : t] \mapsto [s^2 : st : t^2]$ (@prop:pmap-conic-parametrization), a bijection from $\mathbb{P}^1(K)$. A curve $H = 0$ of degree $d$ restricted to it becomes $H(s^2, st, t^2)$, a binary form of degree $2d$, and over an algebraically closed field it has $2d$ roots counted with multiplicity. @ex:cubc-parabola-e2 used the same map, with the coordinates in another order.

The parametrization shows the difference between degrees 2 and 3. A conic with one rational point is a copy of the line, and G2 counts $q + 1$ points on every projective conic over $\mathbb{F}_q$. A nonsingular cubic is not a copy of the line (@thm:cubc-not-rational). Its number of points over $\mathbb{F}_q$ varies: the cubic $y^2 = x^3 + 1$ has $6 = 5 + 1$ points over $\mathbb{F}_5$, but 12 points over $\mathbb{F}_7$.

::: check chk:cubc-link-g2
1. In the plane $\mathbb{P}^2(\mathbb{F}_2)$, list the three points of the line $X + Y + Z = 0$, and check that the third is the sum of the first two.
2. The conic $xz = y^2$ meets the cubic $y^3 = xz^2$. Substitute $[s^2 : st : t^2]$ and find the binary form of degree 6 and its roots.
:::
