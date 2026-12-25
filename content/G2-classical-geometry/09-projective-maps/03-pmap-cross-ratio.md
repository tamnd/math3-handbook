---
title: The cross ratio
---

A projective map can move three points of a line to any three points of a line, as @sec:pmap-perspectivities shows. So three points have no invariant, but four points have one.

Let $L$ be a line of $\mathbf{P}^2(F)$, that is $L = \mathbf{P}(W)$ for a subspace $W$ of dimension $2$. Fix a basis of $W$. For vectors $x = (x_1, x_2)$ and $y = (y_1, y_2)$ of $W$ in this basis, write
$$|x\, y| = x_1 y_2 - x_2 y_1.$$
This is the [[determinant]] of the two coordinate columns. It is $0$ exactly when $[x] = [y]$.

::: definition def:pmap-cross-ratio (Cross ratio)
Let $A = [a]$, $B = [b]$, $C = [c]$ and $D = [d]$ be points of a line, with $A$, $B$, $C$ distinct and $D \ne A$. Their **cross ratio** is
$$(A, B; C, D) = \frac{|c\, a|\, |d\, b|}{|c\, b|\, |d\, a|}.$$
:::

::: lean def:pmap-cross-ratio
:::

::: lemma lem:pmap-cross-ratio-coordinates (The cross ratio in a coordinate)
The cross ratio does not depend on the vectors $a, b, c, d$ or on the basis of $W$. If a point of $L$ is $[t : 1]$ with $t \in F$, or $\infty = [1 : 0]$, then
$$(A, B; C, D) = \frac{(c - a)(d - b)}{(c - b)(d - a)},$$
where the factors that contain $\infty$ are left out.
:::

::: proof
Each of $a$, $b$, $c$, $d$ occurs once in the numerator and once in the denominator. So a factor $\lambda \ne 0$ on one vector cancels. A change of basis with matrix $M$ multiplies each $|x\, y|$ by $\det M$, and these factors cancel too. For $x = (s, 1)$ and $y = (t, 1)$ we get $|x\, y| = s - t$, which gives the formula. If $a = (1, 0)$, then $|c\, a| = |d\, a| = -1$, and these two factors cancel. The other cases are the same.
:::

::: lean lem:pmap-cross-ratio-coordinates
:::

With $A = \infty$, $B = 0$ and $C = 1$, the formula gives $(\infty, 0; 1, d) = d$. So the cross ratio is the coordinate of $D$ in the coordinate system that puts $A$, $B$, $C$ at $\infty$, $0$, $1$. In particular $(A, B; C, B) = 0$ and $(A, B; C, C) = 1$.

A map $\varphi \colon \mathbf{P}(W) \to \mathbf{P}(W')$ of lines is projective when $\varphi([w]) = [Tw]$ for a linear bijection $T \colon W \to W'$. A projective transformation of the plane restricts to such a map on each line.

::: theorem thm:pmap-cross-ratio-invariant (Projective maps keep the cross ratio)
Let $\varphi$ be a projective map of lines. Then $(\varphi A, \varphi B; \varphi C, \varphi D) = (A, B; C, D)$.
:::

::: proof
Compute the cross ratio of $A$, $B$, $C$, $D$ in a basis $u_1, u_2$ of $W$, and that of the images in the basis $Tu_1, Tu_2$ of $W'$. The vector $Tx$ has the same coordinates in the second basis as $x$ in the first. So the four determinants are the same.
:::

::: lean thm:pmap-cross-ratio-invariant
:::

Since $D \mapsto (A, B; C, D)$ is a coordinate on $L$, two points $D$ and $D'$ with the same cross ratio are equal.

## The six values

There are $24$ orders of four points. They give at most six values.

::: theorem thm:pmap-six-values (Permutations of the cross ratio) {lean="none: this library has not stated it yet"}
Let $A$, $B$, $C$, $D$ be four distinct points of a line with $(A, B; C, D) = \lambda$. Then $\lambda \ne 0, 1$, and
$$(B, A; C, D) = \frac{1}{\lambda}, \qquad (A, C; B, D) = 1 - \lambda, \qquad (B, A; D, C) = (C, D; A, B) = \lambda.$$
The $24$ orders give the six values $\lambda$, $1/\lambda$, $1 - \lambda$, $1/(1 - \lambda)$, $(\lambda - 1)/\lambda$ and $\lambda/(\lambda - 1)$.
:::

::: proof
The values $0$ and $1$ occur only for $D = B$ and $D = C$. Exchanging $A$ and $B$ inverts the fraction of @def:pmap-cross-ratio. For $(C, D; A, B)$ each determinant changes sign, and the signs cancel. For the second formula we use the identity
$$|a\, b|\,|c\, d| - |a\, c|\,|b\, d| + |a\, d|\,|b\, c| = 0.$$
Its left side is linear in $d$. It is $0$ for $d = a$ and for $d = b$, so it is $0$ for all $d$. Divide it by $|c\, b|\,|d\, a|$ and use $|x\, y| = -|y\, x|$: this gives $(A, C; B, D) = 1 - \lambda$.

The exchanges $(A B)$ and $(B C)$ give $\lambda \mapsto 1/\lambda$ and $\lambda \mapsto 1 - \lambda$. They generate all orders of $A$, $B$, $C$. The orders that keep $\lambda$ include the double exchanges, and with them all $24$ orders are reached. The two maps generate a group of six maps, which gives the six values.
:::

## Harmonic quadruples

The value $-1$ is special, because it is its own inverse.

::: definition def:pmap-harmonic (Harmonic quadruple)
Four distinct points $A$, $B$, $C$, $D$ of a line form a **harmonic quadruple** when $(A, B; C, D) = -1$. Then $D$ is the harmonic conjugate of $C$ with respect to $A$ and $B$.
:::

::: lean def:pmap-harmonic
:::

By @thm:pmap-six-values, $(B, A; C, D) = -1$ too, so the pair $\{A, B\}$ matters, not its order. In the [[characteristic]] $2$ (@def:fld-characteristic), $-1 = 1$, and a harmonic quadruple would need $D = C$. So the definition is empty there.

::: example ex:pmap-midpoint (The midpoint and infinity)
Let $\operatorname{char} F \ne 2$. On the line of a chart, let $M$ be the midpoint of $A$ and $B$, so $m = (a + b)/2$. Then
$$(A, B; M, \infty) = \frac{m - a}{m - b} = \frac{(b - a)/2}{(a - b)/2} = -1.$$
So the midpoint is the harmonic conjugate of the point at infinity. A projective map keeps the harmonic quadruple, even when it moves the point at infinity.
:::

A **complete quadrangle** is a set of four points $P$, $Q$, $R$, $S$, no three on a line, with the six lines that join them. Its diagonal points are $PQ \cap RS$, $PR \cap QS$ and $PS \cap QR$.

::: proposition prop:pmap-complete-quadrilateral (The harmonic property of the quadrangle) {lean="none: this library has not stated it yet"}
Let $\operatorname{char} F \ne 2$, and let $PQRS$ be a complete quadrangle. Let $A = PQ \cap RS$ and $B = PS \cap QR$. The line $AB$ meets $PR$ at $C$ and $QS$ at $D$. Then $(A, B; C, D) = -1$.
:::

::: proof
The four points form a frame. By @thm:pmap-frame and @thm:pmap-cross-ratio-invariant, we may take $P = [1 : 0 : 0]$, $Q = [0 : 1 : 0]$, $R = [0 : 0 : 1]$ and $S = [1 : 1 : 1]$. The cross products of @thm:rpp-join-meet give $A = [1 : 1 : 0]$ and $B = [0 : 1 : 1]$. The line $AB$ is $x - y + z = 0$. It meets $PR$, the line $y = 0$, at $C = [1 : 0 : -1]$, and $QS$, the line $x = z$, at $D = [1 : 2 : 1]$. With $a = (1, 1, 0)$ and $b = (0, 1, 1)$ as the basis of the line, $c = a - b$ and $d = a + b$, with the coordinates $(1, -1)$ and $(1, 1)$. So
$$(A, B; C, D) = \frac{|c\, a|\,|d\, b|}{|c\, b|\,|d\, a|} = \frac{1 \cdot 1}{1 \cdot (-1)} = -1.$$
:::

@fig:pmap-harmonic gives a construction of $D$ from $A$, $B$, $C$ with a ruler and no compass. @exr:pmap-fourth-harmonic asks for the details. In characteristic $2$ the proof gives $C = D$, so the three diagonal points lie on one line. This is the Fano plane of @exr:rpp-fano-axiom.

::: figure fig:pmap-harmonic {fig=g2-pmap-harmonic width=0.75}
The complete quadrangle $PQRS$. Its sides meet at $A = PQ \cap RS$ and $B = PS \cap QR$. The diagonals $PR$ and $QS$ meet the line $AB$ at $C$ and $D$, and $(A, B; C, D) = -1$.
:::

::: check chk:pmap-cross-ratio
1. Compute $(0, \infty; 1, 3)$ and $(1, 2; 3, 4)$ on the real line.
2. If $(A, B; C, D) = 3$, find $(A, C; B, D)$ and $(B, A; C, D)$.
3. Find the harmonic conjugate of $0$ with respect to $1$ and $-1$.
:::
