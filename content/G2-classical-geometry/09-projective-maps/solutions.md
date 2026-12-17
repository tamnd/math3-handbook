---
title: Solutions
---

## Check yourself

::: answer chk:pmap-transformations
1. $[2 : 3 : 1] \mapsto [2 : 3 : 3]$, the point $(2/3, 1)$ of the chart.
2. Yes, since $2I$ is a multiple of $I$. Yes again, since $\operatorname{diag}(-1, -1, 1) = -\operatorname{diag}(1, 1, -1)$.
3. $27 \cdot 26 \cdot 8 = 5616$.
:::

::: answer chk:pmap-frames
1. No. The first three points lie on the line $z = 0$.
2. $\operatorname{diag}(1, 2, 3)$. It maps $e_1$, $e_2$, $e_3$ to themselves and $(1, 1, 1)$ to $(1, 2, 3)$.
3. A collineation maps each line onto a line by definition, so $f(\ell_\infty)$ is a line.
:::

::: answer chk:pmap-cross-ratio
1. $(0, \infty; 1, 3) = (1 - 0)/(3 - 0) = 1/3$, and $(1, 2; 3, 4) = (2 \cdot 2)/(1 \cdot 3) = 4/3$.
2. $(A, C; B, D) = 1 - 3 = -2$ and $(B, A; C, D) = 1/3$.
3. $\infty$, by @ex:pmap-midpoint, since $0$ is the midpoint of $1$ and $-1$.
:::

::: answer chk:pmap-perspectivities
1. Yes, when $\ell \ne m$. This is @exr:pmap-perspectivity-fixed.
2. $x \mapsto 1/(1 - x)$.
3. Exactly one. By @thm:pmap-three-points there is one projective map with $A \mapsto A$, $B \mapsto B$, $C \mapsto D$. It sends $D$ to the point $D'$ with $(A, B; D, D') = (A, B; C, D) = -1$. Since $(A, B; D, C) = 1/(-1) = -1$ too, $D' = C$.
:::

::: answer chk:pmap-conics
1. $xz - y^2$ has the matrix with rows $(0, 0, \tfrac12)$, $(0, -1, 0)$, $(\tfrac12, 0, 0)$, and its determinant is $\tfrac14$.
2. No. The matrix $I$ is invertible, but $x^2 + y^2 + z^2 > 0$ for $(x, y, z) \ne 0$, so the set is empty.
3. Six points: $[0 : 1 : 1]$, $[0 : 4 : 1]$, $[1 : 0 : 1]$, $[4 : 0 : 1]$, $[1 : 2 : 0]$ and $[1 : 3 : 0]$.
:::

::: answer chk:pmap-pascal
1. The line $3y = 1$, that is $y = 1/3$.
2. For $xz - y^2$, $Sp = (p_3/2, -p_2, p_1/2)$. This is a multiple of $(0, 0, 1)$ only for $P = [1 : 0 : 0]$, the point at infinity of the parabola $x = y^2$.
3. The conic has $6$ points, so there are $6! = 720$ ordered hexagons.
:::

::: answer chk:pmap-compute
1. Here $d = 2$ and $a = b = c = 1$, so the matrix has the columns $(1, 1, 0)$, $(0, 1, 1)$, $(1, 0, 1)$. It maps $(1, 1, 1)$ to $(2, 2, 2)$, which is the point $[1 : 1 : 1]$.
2. The points are $0$, $\infty$, $1$, $3$, so the cross ratio is $(1 - 0)/(3 - 0) = 1/3$, which is $5$ in $\mathbb{F}_7$.
3. The conic over $\mathbb{F}_3$ has only $4$ points. Over $\mathbb{F}_5$ it has $6$, and the test would check $720$ hexagons.
:::

## Exercises

::: solution exr:pmap-cross-ratio-example
With $C = \infty$, leave out the factors with $c$: $(0, 1; \infty, 2) = (2 - 1)/(2 - 0) = 1/2$. The equation $(D - 1)/D = -1$ gives $D = 1/2$, the midpoint of $0$ and $1$.
:::

::: solution exr:pmap-diagonal
A fixed point is the class of an eigenvector. The eigenvalues $1$, $2$, $3$ are distinct, so the fixed points are $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[0 : 0 : 1]$. A map $[A]$ sends the line $[l]$ to $[A^{-\mathsf T} l]$, and $A^{-\mathsf T} = \operatorname{diag}(1, \tfrac12, \tfrac13)$. So the fixed lines are $x = 0$, $y = 0$ and $z = 0$, the sides of the triangle of fixed points.
:::

::: solution exr:pmap-polar-example
With $S = \operatorname{diag}(1, 1, -1)$ and $p = (2, 0, 1)$, the polar is $2x - 1 = 0$, the line $x = 1/2$. It meets the circle at $T_{\pm} = (1/2, \pm\sqrt3/2)$. The tangent line at $T_+$ is the polar of $T_+$, which is $x/2 + (\sqrt3/2)y = 1$. The point $(2, 0)$ satisfies it, and $T_-$ is the same.
:::

::: solution exr:pmap-six-values-example
If two of the six values agree, then applying one of the six maps shows that $\lambda$ equals one of the other five. The equations are $\lambda = 1/\lambda$, $\lambda = 1 - \lambda$, $\lambda = \lambda/(\lambda - 1)$, $\lambda = 1/(1 - \lambda)$ and $\lambda = (\lambda - 1)/\lambda$. With $\lambda \ne 0, 1$ they give $\lambda = -1$, $\tfrac12$, $2$, and the roots of $\lambda^2 - \lambda + 1 = 0$, which are $(1 \pm i\sqrt3)/2$. The first three are the harmonic values, and each gives the three values $-1$, $\tfrac12$, $2$. The two complex roots give only the two values $\lambda$ and $\bar\lambda$. The real values are $-1$, $\tfrac12$ and $2$.
:::

::: solution exr:pmap-fourth-harmonic
The points $P$ and $R$ are off $\ell$, and $Q$ and $S$ are off $\ell$ too, since $PA$ and $RB$ meet $\ell$ at different points. No three of $P$, $Q$, $R$, $S$ are collinear: for example, if $P$, $Q$, $R$ were collinear, then $R$ would lie on $PQ = PA$ and on $PC$, so $R = P$. The other cases are the same. Now $PQ \cap RS = PA \cap RA = A$, $PS \cap QR = PB \cap RB = B$, $PR \cap \ell = C$ and $QS \cap \ell = D$. So @prop:pmap-complete-quadrilateral gives $(A, B; C, D) = -1$. The cross ratio is a coordinate on $\ell$, so $D$ is the same for all choices.
:::

::: solution exr:pmap-three-fixed
The three points are classes of eigenvectors $u$, $v$, $w$, and $u$, $v$ are independent with eigenvalues $\lambda$, $\mu$. Write $w = \alpha u + \beta v$ with $\alpha, \beta \ne 0$. Then $Aw = \alpha\lambda u + \beta\mu v = \nu w$ gives $\lambda = \nu = \mu$, so $A = \lambda I$. With $t = [t : 1]$ and $\infty = [1 : 0]$, a map that fixes $\infty$ has a matrix with lower left entry $0$, so it is $x \mapsto ax + b$ with $a \ne 0$. It fixes $0$ when $b = 0$: the maps $x \mapsto ax$. It fixes no finite point when $ax + b = x$ has no solution, that is $a = 1$ and $b \ne 0$: the translations.
:::

::: solution exr:pmap-affine-types
The map $[x : y : z] \mapsto [z : y : x]$ sends the circle to $z^2 + y^2 = x^2$, that is $x^2 - y^2 = z^2$. It sends the line $x = 0$ to the line at infinity, and $x = 0$ meets the circle at the $2$ points $(0, \pm 1)$. The map $[x : y : z] \mapsto [z - x : y : z + x]$ sends the circle to $xz = y^2$, since $(z - x)(z + x) = y^2$. It sends the line $x + z = 0$ to the line at infinity. In the chart this line is $x = -1$, the tangent line at $(-1, 0)$, and it meets the circle in $1$ point.
:::

::: solution exr:pmap-pappus
For $A = [0 : a_2 : a_3]$ with $a_3 \ne 0$ take $A_\varepsilon = [\varepsilon a_2^2/a_3 : a_2 : a_3]$, and for $B = [b_1 : b_2 : 0]$ with $b_1 \ne 0$ take $B_\varepsilon = [b_1 : b_2 : \varepsilon b_2^2/b_1]$. The same for the others. They lie on $xz = \varepsilon y^2$, whose matrix has the determinant $\varepsilon/4 \ne 0$, and for small $\varepsilon$ they are distinct. By @thm:pmap-pascal, $\det(X_\varepsilon, Y_\varepsilon, Z_\varepsilon) = 0$, where $X_\varepsilon = (A_\varepsilon \times B_\varepsilon) \times (D_\varepsilon \times E_\varepsilon)$ and so on. These vectors are polynomials in $\varepsilon$. At $\varepsilon = 0$ they are the vectors of $X = AB \cap DE$, $Y$, $Z$, which are not zero since the opposite sides are distinct lines. So $\det(X, Y, Z) = 0$. This is @thm:rpp-pappus with $A_1, A_2, A_3 = A, C, E$ and $B_1, B_2, B_3 = D, F, B$, since then $X = C_{13}$, $Y = C_{23}$ and $Z = C_{12}$.
:::

::: solution exr:pmap-conjugation
The map $\sigma$ fixes the four points of the standard frame, since their coordinates are real. If $\sigma$ were projective, @thm:pmap-frame would make it the identity. But $\sigma([i : 0 : 1]) = [-i : 0 : 1]$, and this is a different point.
:::

::: solution exr:pmap-pgl-count
The plane has $q^2 + q + 1$ points. The first point is any of them, the second any other, the third any point off the line of the first two, which leaves $q^2$ choices. The fourth must avoid the three lines through pairs of the first three. These lines cover $3(q + 1) - 3 = 3q$ points, so $(q - 1)^2$ points are left. The product is $(q^2 + q + 1)(q^2 + q)\,q^2 (q - 1)^2 = q^3(q^3 - 1)(q^2 - 1)$. For $\mathrm{GL}_3(\mathbb{F}_q)$, the columns are any nonzero vector, then any vector off its span, then any vector off the plane of the first two: $(q^3 - 1)(q^3 - q)(q^3 - q^2)$. The kernel of @prop:pmap-pgl-kernel is the $q - 1$ scalar matrices, and the quotient is $q^3(q^3 - 1)(q^2 - 1)$.
:::

::: solution exr:pmap-perspectivity-fixed
Choose distinct points $A$, $B$ of $\ell$ other than $X_0$, and let $A' = \varphi(A)$, $B' = \varphi(B)$. These are not $X_0$, so they are off $\ell$. The lines $AA'$ and $BB'$ are distinct, since a line through $A$ and $B$ is $\ell$. Let $O = AA' \cap BB'$. Then $O$ is not on $\ell$: otherwise $O = A$ and $O = B$. In the same way $O$ is not on $m$. The perspectivity $\pi$ from $\ell$ to $m$ with centre $O$ maps $A \mapsto A'$, $B \mapsto B'$ and $X_0 \mapsto X_0$, as $\varphi$ does. By @thm:pmap-three-points, $\varphi = \pi$.
:::

::: solution exr:pmap-five-points
Call the points $P$, $Q$, $A$, $B$, $C$. The lines $PA$, $PB$, $PC$ are distinct and different from $PQ$, and the same holds at $Q$. A pencil is a line of the dual plane, so by @thm:pmap-three-points there is one projective map $\varphi$ of pencils with $PA \mapsto QA$, $PB \mapsto QB$ and $PC \mapsto QC$. If $\varphi(PQ) = PQ$, the dual of @exr:pmap-perspectivity-fixed says that the points $\ell \cap \varphi(\ell)$ lie on one line. Then $A$, $B$, $C$ are collinear, which is false. So @thm:pmap-steiner gives a conic through the five points. Let $C'$ be any conic through them. By the converse in @thm:pmap-steiner, $C'$ comes from a map $\varphi'$. For $X = A$, the line $\varphi'(PA)$ passes through $A$ and $Q$, so it is $QA$. The same holds for $B$ and $C$. So $\varphi' = \varphi$, and $C' = C$.
:::

::: solution exr:pmap-polar-ruler
Write $A = [a]$, $B = [b]$ and $P = [a + tb]$ with $t \ne 0$. Then $a^{\mathsf T} S b \ne 0$, since otherwise $A$ lies on the tangent line at $B$. A point $[a + sb]$ is on the polar of $P$ when $(a + tb)^{\mathsf T} S (a + sb) = (s + t)\, a^{\mathsf T} S b = 0$, that is $s = -t$. In the basis $a$, $b$ the points are $(1, 0)$, $(0, 1)$, $(1, t)$, $(1, -t)$, and the cross ratio is $(-t \cdot 1)/(1 \cdot t) = -1$. So the polar meets $AB$ at the harmonic conjugate $H$ of $P$, and $C'D'$ at the harmonic conjugate $K$ of $P$.

Let $E = AC' \cap BD'$ and $F = AD' \cap BC'$, and let $H' = EF \cap AB$ and $K' = EF \cap C'D'$. The perspectivity from $E$ maps $A, B, P, H'$ on $AB$ to $C', D', P, K'$. The perspectivity from $F$ maps $C', D', P, K'$ to $B, A, P, H'$. So $x = (A, B; P, H')$ satisfies $x = (B, A; P, H') = 1/x$. The point $P$ is not on $EF$, because the three diagonal points of the quadrangle $AC'BD'$ are not collinear when $1 + 1 \ne 0$, as the proof of @prop:pmap-complete-quadrilateral shows. So $x \ne 1$, and $x = -1$. Thus $H' = H$, and in the same way $K' = K$. The line $EF$ is $HK$, the polar of $P$.
:::

::: solution exr:pmap-rectify
For the sheet, step 1 gives $(a, b, c, d) = (2, -2, 2, 2)$, and for the photograph $(4, -4, 8, 8)$. Step 4 gives a multiple of
$$H = \begin{pmatrix} 2 & 2 & 0 \\ 0 & 4 & 0 \\ 0 & 1 & 1 \end{pmatrix}, \qquad (x, y) \mapsto \Big(\frac{2x + 2y}{y + 1}, \frac{4y}{y + 1}\Big).$$
The inverse is a multiple of the adjugate, $(u, v) \mapsto \big((2u - v)/(4 - v), v/(4 - v)\big)$. The centre $(1, \tfrac12)$ goes to $(2, \tfrac43)$. The diagonal from $(0, 0)$ to $(3, 2)$ and the diagonal from $(4, 0)$ to $(1, 2)$ both pass through $(2, \tfrac43)$, at $\tfrac23$ of their length. The point $[x : y : 0]$ goes to $[2x + 2y : 4y : y]$, so the horizon is the line $v = 4$. It passes through $(2, 4)$, where the images of the sides $x = 0$ and $x = 2$ meet.
:::

::: solution exr:pmap-pascal-hexagram
The $720$ orders fall into classes of $12$, the $6$ rotations and their reversals, so there are $60$ hexagons. Our program, with six points in general position, found $45$ points on four lines and $80$ points on exactly three. The $45$ points are the meets $AB \cap DE$ of two chords with no common end: each such point is a meet of opposite sides in four hexagons. The $80$ points split into two families, of $20$ and of $60$ points, which were found in the nineteenth century. All other meets of two Pascal lines lie on only two lines.
:::

::: solution exr:pmap-von-staudt
Since $f(\infty) = \infty$ and $(x, y; m, \infty) = -1$ for the midpoint $m$, the point $f(m)$ is the midpoint of $f(x)$ and $f(y)$. With $y = 0$ this gives $f(x/2) = f(x)/2$, and then $f(x + y) = 2f((x + y)/2) = f(x) + f(y)$. So $f(-x) = -f(x)$. For $x > 0$, $x \ne 1$, the quadruple $(x, -x; 1, x^2)$ is harmonic, and so is $(f(x), -f(x); 1, f(x^2))$. Since $(f(x), -f(x); 1, f(x)^2) = -1$ too, $f(x^2) = f(x)^2$. So $f$ maps squares to squares, and $f(y) - f(x) = f(y - x) \ge 0$ for $y > x$. An additive map that keeps the order and fixes $1$ fixes each rational, and so each real number.
:::

::: solution exr:pmap-poncelet-reciprocal
Let $S = \operatorname{diag}(1, 1, -1)$, and let $T$ be the matrix of $K$, with rows $(1, 0, -c)$, $(0, 1, 0)$, $(-c, 0, c^2 - r^2)$. The polar of $[p]$ is $[l]$ with $l = Sp$, so $p = Sl$, and $[p] \in K$ means $l^{\mathsf T} STS\, l = 0$. So the polars form the conic $C_M$ of the dual plane, with $M = STS$. Its rows are $(1, 0, c)$, $(0, 1, 0)$, $(c, 0, c^2 - r^2)$, and $\det M = -r^2$. By the text before @thm:pmap-brianchon, these lines are the tangent lines of the conic $C_N$ with $N = M^{-1} = \operatorname{adj}(M)/\det M$. The upper left block of $\operatorname{adj}(M)$ is $\operatorname{diag}(c^2 - r^2, -r^2)$. So $C_N$ meets $z = 0$ where $(r^2 - c^2)x^2 + r^2 y^2 = 0$. This has $0$, $1$ or $2$ solutions $[x : y]$ when $|c| < r$, $|c| = r$ or $|c| > r$. So $C_N$ is an ellipse, a parabola or a hyperbola.
:::
