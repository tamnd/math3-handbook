---
title: Solutions
---

## Check yourself

::: answer chk:rsys-opening
1. The mirror of $\varepsilon_1$ changes the sign of the first coordinate, so $\beta$ goes to $-\varepsilon_1 + \varepsilon_2$. The mirror of $\beta$ sends $\varepsilon_1$ to $\varepsilon_1 - (\varepsilon_1 + \varepsilon_2) = -\varepsilon_2$.
2. None for $A_2$: the angles between roots are multiples of $60^\circ$, so no root is orthogonal to a root. All for $B_2$: each root is orthogonal to another root of the same length.
3. By $2\cos45^\circ = \sqrt2$. This is not an integer.
:::

::: answer chk:rsys-axioms
1. The first set satisfies all axioms except (R2). In the second set (R1) and (R2) hold. (R4) holds: with $\alpha = \tfrac12(\varepsilon_1 + \varepsilon_2)$ we have $\langle\varepsilon_i, \alpha\rangle = 2$ and $\langle\alpha, \varepsilon_i\rangle = 1$. (R3) fails, since $s_{\varepsilon_1}(\alpha) = \tfrac12(-\varepsilon_1 + \varepsilon_2)$ is not in the set.
2. Yes. All six roots have the same length, and $f$ maps roots to roots. So $(f(\beta), f(\alpha)) = \tfrac12\langle\beta, \alpha\rangle(\alpha, \alpha) = (\beta, \alpha)$ for all roots $\alpha, \beta$. The roots span the plane, so $f$ keeps the inner product.
3. $\alpha^\vee = 2\alpha/2 = \alpha$, so $\Phi^\vee = \Phi$.
:::

::: answer chk:rsys-pairs
1. $s_\alpha(\beta) = \beta - 3\alpha$ is a root, and the string of $\beta$ along $\alpha$ has no gaps. So $\beta - \alpha$, $\beta - 2\alpha$ and $\beta - 3\alpha$ are roots. A fourth one is $\alpha - \beta$.
2. No. If the angle is not $90^\circ$, the squared ratio of the lengths is $1$, $2$ or $3$, and not $5$. For opposite roots it is $1$.
3. The string of $\beta$ along $\alpha$ has $r = 0$ and $q \geq 1$, since $\beta - \alpha \notin \Phi$. (Here $\beta \neq \pm\alpha$, because $2\alpha$ and $0$ are not roots.) So $\langle\beta, \alpha\rangle = -q < 0$, and the sign is negative.
:::

::: answer chk:rsys-rank-two
1. $B_2$. The angles in the others are multiples of $90^\circ$, $60^\circ$ or $30^\circ$.
2. In $A_1 \times A_1$, $B_2$ and $G_2$. In $A_2$ there are none.
3. The dimension is $2 + \lvert\Phi\rvert$, so it is $6$, $8$, $10$ or $14$.
:::

::: answer chk:rsys-bases
1. A base has two roots that form an obtuse or a right angle and are not opposite, so the angle is $120^\circ$. The roots with this angle to $\alpha$ are $\beta$ and $-(\alpha + \beta)$. Both $\{\alpha, \beta\}$ and $\{\alpha, -\alpha - \beta\}$ are bases. For the second one, $-\beta = \alpha + (-\alpha - \beta)$ is the third positive root.
2. It is not regular for $B_2$, since it is orthogonal to $\varepsilon_1 - \varepsilon_2$. It is regular for $A_1 \times A_1$, since $(\gamma, \pm\varepsilon_i) = \pm1$.
3. $-\Delta$ is a basis of $E$. With respect to $-\Delta$ the coefficients of a root change their signs, so they are still all $\geq 0$ or all $\leq 0$. The positive roots of $-\Delta$ are the elements of $\Phi^-$.
:::

::: answer chk:rsys-chambers
1. $v_1 > v_2 > 0$. This is the sector of $45^\circ$ between the positive first axis and the diagonal.
2. $-\Delta$: for $\gamma \in C(\Delta)$ the opposite chamber contains $-\gamma$, and $(-\gamma, -\alpha) > 0$ for $\alpha \in \Delta$.
3. Two. The mirror of $\pm\alpha$ is the point $0$ of the line $E$, and it leaves two half-lines.
:::

::: answer chk:rsys-heights
1. $A_2$: $\alpha_1$ and $\alpha_2$ of height $1$, $\alpha_1 + \alpha_2$ of height $2$. $B_2$ with the short root $\alpha_2$: $\alpha_1$ and $\alpha_2$ of height $1$, $\alpha_1 + \alpha_2$ of height $2$ and $\alpha_1 + 2\alpha_2$ of height $3$.
2. $\varepsilon_i - \varepsilon_j = \alpha_i + \alpha_{i+1} + \dots + \alpha_{j-1}$ has the height $j - i$.
3. It is in $Q$, since its coefficients are integers. It is not a root, by (R2), since $\alpha_1 + \alpha_2$ is a root.
:::

::: answer chk:rsys-irreducible
1. The rank is $2 + 2 = 4$, and there are $6 + 8 = 14$ roots. A vector $v = v_1 + v_2$ is regular exactly when $v_1$ and $v_2$ are regular for the two parts, and the signs for the two parts are independent. So there are $6 \cdot 8 = 48$ chambers.
2. Not in rank $2$, by @thm:rsys-rank-two. In rank $3$ the orthogonal union of $A_1$ and $B_2$ has $2 + 8 = 10$ roots.
3. The rank of $\Phi$ is $1$, so $\Phi = \{\alpha, -\alpha\}$. These two roots are not orthogonal, so $\Phi$ is irreducible, and $L$ is simple by @thm:rsys-simple-irreducible.
:::

::: answer chk:rsys-classical
1. They are $\varepsilon_1, \varepsilon_2, \varepsilon_3$ and $\varepsilon_i \pm \varepsilon_j$ for $i < j$, nine in all. With $\varepsilon_1 = \alpha_1 + \alpha_2 + \alpha_3$ and $\varepsilon_2 = \alpha_2 + \alpha_3$ we get $\varepsilon_1 + \varepsilon_2 = \alpha_1 + 2\alpha_2 + 2\alpha_3$, of height $5$.
2. $B_4$ and $C_4$ have $32$ roots, and $D_4$ has $24$. The long roots of $C_4$ are the $8$ vectors $\pm2\varepsilon_i$.
3. $\varepsilon_1$ is in $B_n$ and not in $B_n^\vee = C_n$. For the second question count the roots $\alpha$ for which some root $\beta \neq \pm\alpha$ has $\langle\beta, \alpha\rangle = \pm2$. An isomorphism keeps this number. By @prop:rsys-pairs such an $\alpha$ is shorter than $\beta$, so it is a short root, and every short root is of this kind. $B_3$ has $6$ short roots and $C_3$ has $12$.
:::

## Exercises

::: solution exr:rsys-b2-axioms
The set has $8$ elements, it contains the basis $\varepsilon_1, \varepsilon_2$, and it does not contain $0$. This is (R1). The multiples $c\alpha$ of a root have to have coordinates in $\{0, 1, -1\}$ again, so $c = \pm1$. This is (R2). The reflections are

| $\alpha$ | $s_\alpha(x, y)$ | $\langle(x, y), \alpha\rangle$ |
| --- | --- | --- |
| $\varepsilon_1$ | $(-x, y)$ | $2x$ |
| $\varepsilon_2$ | $(x, -y)$ | $2y$ |
| $\varepsilon_1 + \varepsilon_2$ | $(-y, -x)$ | $x + y$ |
| $\varepsilon_1 - \varepsilon_2$ | $(y, x)$ | $x - y$ |

$\Phi$ consists of the nonzero vectors with coordinates in $\{0, 1, -1\}$. Each $s_\alpha$ changes signs or exchanges the coordinates, so it maps $\Phi$ to itself. This is (R3). The last column has integer values on $\Phi$, so (R4) holds. The values are $0, \pm2$ for the short $\alpha$, and $0, \pm1, \pm2$ for the long $\alpha$.
:::

::: solution exr:rsys-g2-positive
1. The positive roots are in the table. The short ones have $(\beta, \beta) = 2$, and the long ones have $(\beta, \beta) = 6$.

| Root | Coordinates | Length | $(\beta, \gamma)$ |
| --- | --- | --- | --- |
| $\alpha_1$ | $(1, -1, 0)$ | short | $1$ |
| $\alpha_2$ | $(-2, 1, 1)$ | long | $1$ |
| $\alpha_1 + \alpha_2$ | $(-1, 0, 1)$ | short | $2$ |
| $2\alpha_1 + \alpha_2$ | $(0, -1, 1)$ | short | $3$ |
| $3\alpha_1 + \alpha_2$ | $(1, -2, 1)$ | long | $4$ |
| $3\alpha_1 + 2\alpha_2$ | $(-1, -1, 2)$ | long | $5$ |

2. Let $\gamma = (x, y, z)$. From $x + y + z = 0$ the second condition is $-3x = 1$, so $x = -\tfrac13$. The first one gives $y = -\tfrac43$, and so $z = \tfrac53$. Since $(\gamma, \alpha_i) = 1$, the number $(\beta, \gamma)$ is the sum of the coefficients of $\beta$, its height.
:::

::: solution exr:rsys-b2-dual
The coroots are $\pm2\varepsilon_1$, $\pm2\varepsilon_2$ and $\pm\varepsilon_1 \pm \varepsilon_2$. Let $f(\varepsilon_1) = \tfrac12(\varepsilon_1 + \varepsilon_2)$ and $f(\varepsilon_2) = \tfrac12(\varepsilon_1 - \varepsilon_2)$. Then $f$ sends the long elements $2\varepsilon_1$, $2\varepsilon_2$ to the long roots $\varepsilon_1 + \varepsilon_2$, $\varepsilon_1 - \varepsilon_2$, and the short elements $\varepsilon_1 + \varepsilon_2$, $\varepsilon_1 - \varepsilon_2$ to the short roots $\varepsilon_1$, $\varepsilon_2$. With the negatives, $f(\Phi^\vee) = \Phi$. The vectors $f(\varepsilon_1)$ and $f(\varepsilon_2)$ are orthogonal with the squared length $\tfrac12$. So $(f(v), f(w)) = \tfrac12(v, w)$, and $f$ keeps the pairings.

A long element of $\Phi^\vee$ is the coroot of a short root. So $\alpha \mapsto f(\alpha^\vee)$ maps $\Phi$ to itself and exchanges long and short roots.
:::

::: solution exr:rsys-regular
1. The values on $\varepsilon_1, \varepsilon_2, \varepsilon_3$ are $1, 3, 2$. The sums and differences of two of these numbers are not $0$, so $\gamma$ is regular. The positive roots with their values are

| Value | Roots |
| --- | --- |
| $1$ | $\varepsilon_1$, $\varepsilon_3 - \varepsilon_1$, $\varepsilon_2 - \varepsilon_3$ |
| $2$ | $\varepsilon_3$, $\varepsilon_2 - \varepsilon_1$ |
| $3$ | $\varepsilon_2$, $\varepsilon_1 + \varepsilon_3$ |
| $4$ | $\varepsilon_1 + \varepsilon_2$ |
| $5$ | $\varepsilon_2 + \varepsilon_3$ |

All values are integers, so the roots of value $1$ are not sums of two positive roots. A base of $B_3$ has three elements. So $\Delta(\gamma) = \{\varepsilon_2 - \varepsilon_3, \varepsilon_3 - \varepsilon_1, \varepsilon_1\}$.

2. The chamber is $C(\Delta(\gamma))$, so it is given by $v_2 > v_3$, $v_3 > v_1$ and $v_1 > 0$. A vector is regular for $B_3$ exactly when its coordinates are not $0$ and have different absolute values. The signs of $v_i$ and $v_i \pm v_j$ depend only on the signs of the coordinates and on the order of $\lvert v_1\rvert, \lvert v_2\rvert, \lvert v_3\rvert$, and they determine both. So there are $2^3 \cdot 3! = 48$ chambers.
:::

::: solution exr:rsys-a3-d3
Let $\alpha_i = \varepsilon_i - \varepsilon_{i+1}$ for $i = 1, 2, 3$ be the base of $A_3$. Define $f$ by
$$ f(\alpha_1) = \varepsilon_2 - \varepsilon_3, \qquad f(\alpha_2) = \varepsilon_1 - \varepsilon_2, \qquad f(\alpha_3) = \varepsilon_2 + \varepsilon_3 . $$
On both sides the three vectors have $(\alpha, \alpha) = 2$, the first and the third are orthogonal, and the other two inner products are $-1$. So $f$ keeps the inner products of a basis, and it is a linear isomorphism that keeps the inner product. The other positive roots of $A_3$ go to
$$ f(\alpha_1 + \alpha_2) = \varepsilon_1 - \varepsilon_3, \qquad f(\alpha_2 + \alpha_3) = \varepsilon_1 + \varepsilon_3, \qquad f(\alpha_1 + \alpha_2 + \alpha_3) = \varepsilon_1 + \varepsilon_2 . $$
The six images are the vectors $\varepsilon_i \pm \varepsilon_j$ with $i < j$. With their negatives they are all roots of $D_3$. So $f(A_3) = D_3$, and $f$ is an isomorphism.
:::

::: solution exr:rsys-pairs
1. $s_\beta(\alpha) = \alpha - a\beta$ and $s_\alpha(\beta) = \beta - b\alpha$. So $s_\alpha s_\beta(\alpha) = -\alpha - a(\beta - b\alpha) = (ab - 1)\alpha - a\beta$ and $s_\alpha s_\beta(\beta) = -s_\alpha(\beta) = b\alpha - \beta$. The matrix is
$$ \begin{bmatrix} ab - 1 & b \\ -a & -1 \end{bmatrix} , $$
with the trace $ab - 2$.
2. Both reflections map the plane to itself and have the determinant $-1$ on it. So the product is orthogonal with determinant $1$, and by @prop:orth-two-by-two it is a rotation by an angle $\varphi$, with the trace $2\cos\varphi$. It is not the identity: otherwise $s_\alpha = s_\beta$ on the plane, so $s_\beta(\alpha) = -\alpha$, and $\alpha$ would be a multiple of $\beta$, against (R2). So $-2 \leq 2\cos\varphi < 2$, and $0 \leq ab < 4$. By (R4), $ab$ is an integer.
3. $\cos\varphi = \tfrac12(ab - 2)$ is $-1, -\tfrac12, 0, \tfrac12$ for $ab = 0, 1, 2, 3$. So $\varphi$ is $180^\circ$, $120^\circ$, $90^\circ$ or $60^\circ$ up to the sign, and the orders are $2, 3, 4, 6$.
:::

::: solution exr:rsys-difference
Let $(\alpha, \beta) > 0$. If $\alpha - \beta$ is a root, so is $\beta - \alpha$. So we may exchange the two roots and assume $(\alpha, \alpha) \leq (\beta, \beta)$. By (R2) the roots are not proportional, so the inequality of Cauchy and Schwarz is strict:
$$ (\alpha, \beta)^2 < (\alpha, \alpha)(\beta, \beta) \leq (\beta, \beta)^2 . $$
So $0 < (\alpha, \beta) < (\beta, \beta)$ and $0 < \langle\alpha, \beta\rangle < 2$. By (R4) this number is $1$. So $s_\beta(\alpha) = \alpha - \beta$ is a root by (R3).
:::

::: solution exr:rsys-obtuse
1. Let $\alpha \neq \beta$ be in the base. By (R3), $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ is a root. Its coefficients in the base are $1$ at $\beta$, $-\langle\beta, \alpha\rangle$ at $\alpha$ and $0$ elsewhere. By (B2) they are all $\geq 0$, since one of them is $1$. So $\langle\beta, \alpha\rangle \leq 0$ and $(\alpha, \beta) \leq 0$.
2. By @prop:rsys-pairs the angles are $90^\circ$, $120^\circ$, $135^\circ$ and $150^\circ$. They occur in the bases of $A_1 \times A_1$, $A_2$, $B_2$ and $G_2$.
:::

::: solution exr:rsys-dual
By @thm:rsys-base-exists there is a regular $\gamma$ with $\Delta = \Delta(\gamma)$. The numbers $(\alpha^\vee, \gamma)$ and $(\alpha, \gamma)$ have the same sign, since $\alpha^\vee$ is a positive multiple of $\alpha$. So $\gamma$ is regular for $\Phi^\vee$, and $(\Phi^\vee)^+(\gamma)$ is the set of the $\beta^\vee$ with $\beta \in \Phi^+$. Let $\Delta'$ be the base of $\Phi^\vee$ that belongs to $\gamma$.

Let $\alpha \in \Delta$. Then $\alpha^\vee = \sum_{\delta \in \Delta'} m_\delta\delta$ with integers $m_\delta \geq 0$. Each $\delta$ is $\beta^\vee$ for a positive root $\beta$ of $\Phi$. So $\delta$ is a combination of $\Delta$ with coefficients $\geq 0$. For $\alpha' \in \Delta$ with $\alpha' \neq \alpha$ the coefficient of $\alpha'$ in $\alpha^\vee$ is $0$. So it is $0$ in each $\delta$ with $m_\delta > 0$, and these $\delta$ are multiples of $\alpha$. There is at least one such $\delta$. It is a positive root of $\Phi^\vee$ and a multiple of $\alpha^\vee$, so $\delta = \alpha^\vee$ by (R2). So $\alpha^\vee \in \Delta'$.

This gives $\Delta^\vee \subseteq \Delta'$. Both sets have as many elements as the rank, so $\Delta^\vee = \Delta'$ is a base.
:::

::: solution exr:rsys-rank-two-chambers
1. A base is $\Delta(\gamma)$ for a regular $\gamma$. The roots have the directions $j \cdot 180^\circ/m$, and none is orthogonal to $\gamma$. So the open half-plane $(v, \gamma) > 0$ contains $m$ neighboring roots $\beta_k, \dots, \beta_{k + m - 1}$. The base has two elements, and the other positive roots are combinations of them with coefficients $\geq 0$. So they lie in the sector between the two simple roots. So the simple roots are the outer ones, $\beta_k$ and $\beta_{k + m - 1}$. Conversely, let $\gamma$ be the vector in the middle between the directions of $\beta_k$ and $\beta_{k + m - 1}$. Its angles with these roots are $\tfrac12(m - 1) \cdot 180^\circ/m < 90^\circ$, and its angles with the $m$ remaining roots, which are the negatives, are greater than $90^\circ$. So $\gamma$ is regular, and its base is $\{\beta_k, \beta_{k + m - 1}\}$. The angle is $(m - 1) \cdot 180^\circ/m = 180^\circ - 180^\circ/m$.

2. The $2m$ sets are different: the half-plane of $\{\beta_k, \beta_{k+m-1}\}$ contains the roots $\beta_k, \dots, \beta_{k+m-1}$, and these sets are different for different $k$. So there are $2m$ bases, and by @prop:rsys-chambers-bases there are $2m$ chambers: $6$, $8$ and $12$ for $m = 3, 4, 6$. The root $\beta_j$ lies in the bases for $k = j$ and $k = j - m + 1$. These are different, since $1 \leq m - 1 < 2m$. So each root lies in two bases.
:::

::: solution exr:rsys-compute
`Closure` applied to `SimpleA(3)`, `SimpleB(3)`, `SimpleC(3)` and `SimpleD(4)` gives the roots. `Positive` with the vector of `HeightVector` gives the positive roots, and the inner products with this vector are the heights. The test `TestPrint` prints the numbers. Run it with `go test ./A9/rootsys -run TestPrint -v` in the folder `examples`.

| Type | Roots | Positive roots of height $1, 2, 3, \dots$ |
| --- | --- | --- |
| $A_3$ | $12$ | $3, 2, 1$ |
| $B_3$ | $18$ | $3, 2, 2, 1, 1$ |
| $C_3$ | $18$ | $3, 2, 2, 1, 1$ |
| $D_4$ | $24$ | $4, 3, 3, 1, 1$ |

The numbers of roots agree with @prop:rsys-classical.
:::

::: solution exr:rsys-lean
```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] [Module R N] (P : RootPairing ι R M N) (i : ι) :
    P.reflection i ^ 2 = 1 :=
  P.reflection_sq i
```

A `RootPairing` has roots in a module $M$ and coroots in a module $N$ over a commutative ring, with a perfect pairing between the modules. Its reflections are linear automorphisms of $M$, and $1$ is the identity.
:::

::: solution exr:rsys-rank-two
1. By @lem:rsys-obtuse, $(\alpha, \beta) \leq 0$. The rows of @prop:rsys-pairs with entries $\leq 0$ are the four pairs.

2. Let $f \colon E \to E'$ be the linear map with $f(\alpha) = \alpha'$ and $f(\beta) = \beta'$. The formulas for $s_\alpha$ and $s_\beta$ on $\alpha$ and $\beta$ contain only the two integers. So $f \circ s_\alpha = s_{\alpha'} \circ f$ and $f \circ s_\beta = s_{\beta'} \circ f$. By part 3 of @prop:rsys-add-simple, $\Phi$ consists of all images of $\alpha$ and $\beta$ under products of $s_\alpha$ and $s_\beta$, and the same holds for $\Phi'$. So $f(\Phi) = \Phi'$.

It remains to compare the pairings. Suppose that the integers are not $0$. Then $(\beta, \beta)/(\alpha, \alpha) = \langle\beta, \alpha\rangle/\langle\alpha, \beta\rangle$ and $(\alpha, \beta) = \tfrac12\langle\beta, \alpha\rangle(\alpha, \alpha)$. So with $c = (\alpha', \alpha')/(\alpha, \alpha)$ we get $(f(v), f(w)) = c(v, w)$ for $v, w \in \{\alpha, \beta\}$, and then for all $v, w \in E$. So $f$ keeps all pairings. If both integers are $0$, then $\Phi = \{\pm\alpha, \pm\beta\}$ and $\Phi' = \{\pm\alpha', \pm\beta'\}$, and all pairings are $0$ or $\pm2$ on both sides.

3. Every root system has a base, so by parts 1 and 2 there are at most four up to isomorphism. The four root systems of @ex:rsys-four have $4$, $6$, $8$ and $12$ roots, so no two of them are isomorphic, and there are exactly four.
:::

::: solution exr:rsys-base-exists
1. For a sum $v + w$ of positive vectors look at the first place where $v$ or $w$ is not $0$. Both entries there are $\geq 0$, and one is $> 0$, so $v + w > 0$. The claim for multiples is clear from the definition. For $v \neq w$ exactly one of $v - w$ and $w - v$ has a positive number at its first nonzero place.

2. Since $0 \notin \Phi$, part 1 with $w = 0$ shows that $\Phi$ is the disjoint union of $\Phi^+$ and $-\Phi^+$.

*Sums.* We show that each $\beta \in \Phi^+$ is a sum of elements of $\Delta$, with repetitions allowed. Otherwise let $\beta$ be the smallest element of the finite set $\Phi^+$ for which this is false. Then $\beta \notin \Delta$, so $\beta = \beta_1 + \beta_2$ with $\beta_i \in \Phi^+$. Since $\beta - \beta_1 = \beta_2 > 0$ and $\beta - \beta_2 = \beta_1 > 0$, both are smaller than $\beta$. So they are sums of elements of $\Delta$, and so is $\beta$, a contradiction.

*Angles.* Let $\alpha \neq \beta$ be in $\Delta$ with $(\alpha, \beta) > 0$. Then $\alpha \neq -\beta$, and $\alpha - \beta$ is a root by @cor:rsys-difference. One of $\alpha - \beta$ and $\beta - \alpha$ is in $\Phi^+$. So $\alpha = (\alpha - \beta) + \beta$ or $\beta = (\beta - \alpha) + \alpha$ is a sum of two elements of $\Phi^+$, a contradiction. So $(\alpha, \beta) \leq 0$.

*Independence.* Let $\sum_{\alpha \in \Delta} c_\alpha\alpha = 0$. Let $v$ be the sum of the $c_\alpha\alpha$ with $c_\alpha > 0$. Then $v$ is also the sum of the $-c_\beta\beta$ with $c_\beta < 0$. So $(v, v)$ is a sum of numbers $c_\alpha(-c_\beta)(\alpha, \beta) \leq 0$, and $v = 0$. If some $c_\alpha$ were positive, then $v$ would be positive by part 1. So there is none, and in the same way no $c_\beta$ is negative.

So $\Delta$ is independent. It spans $E$, since the roots do and they are combinations of $\Delta$. This gives (B1), and the first step gives (B2) with the positive roots $\Phi^+$.

3. The positive roots are $\varepsilon_i$ and $\varepsilon_i \pm \varepsilon_j$ for $i < j$. By @prop:rsys-classical these are the positive roots of the base $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, \varepsilon_n$. The set of positive roots determines the base (Section 7.5), so this is $\Delta$.
:::

::: solution exr:rsys-add-simple
1. By @thm:rsys-base-exists there is $\gamma$ with $(\gamma, \beta') > 0$ for all $\beta' \in \Phi^+$. Let $\beta \in \Phi^+$ with $(\beta, \alpha) \leq 0$ for all $\alpha \in \Delta$. Then $\beta \notin \Delta$, since $(\beta, \beta) > 0$. By @lem:rsys-obtuse the set $S = \Delta \cup \{\beta\}$ satisfies the conditions of @lem:rsys-independent. So $S$ is linearly independent. But $\Delta$ is a basis of $E$, a contradiction. So there is $\alpha \in \Delta$ with $(\beta, \alpha) > 0$.

2. Let $\beta \in \Phi^+$ with $\beta \neq \alpha$. By (R2), $\beta$ is not a multiple of $\alpha$, so it has a positive coefficient at some $\alpha' \in \Delta$ with $\alpha' \neq \alpha$. The root $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ has the same coefficient at $\alpha'$, so it is positive. It is not $\alpha$, since $s_\alpha(-\alpha) = \alpha$ and $\beta \neq -\alpha$. So $s_\alpha$ maps the set into itself. Since $s_\alpha^2 = 1$, it maps the set onto itself.

3. By part 2, $s_\alpha$ permutes the terms of $\sigma - \alpha$, so $s_\alpha(\sigma - \alpha) = \sigma - \alpha$. So $s_\alpha(\sigma) = \sigma - \alpha + s_\alpha(\alpha) = \sigma - 2\alpha$. By @eq:rsys-reflection, $\langle\sigma, \alpha\rangle = 2$. For $G_2$ the sum is $\sigma = 10\alpha_1 + 6\alpha_2$. So $\langle\sigma, \alpha_1\rangle = 20 - 18 = 2$ and $\langle\sigma, \alpha_2\rangle = -10 + 12 = 2$.
:::

::: solution exr:rsys-simple-irreducible
1. If $m = 1$, then $I_1 = L$, since the $t_\alpha$ span $H$. Let $m \geq 2$. Then $\Phi$ is the orthogonal union of $\Phi_i$ and the other parts, and $I_i$ is the ideal of @eq:rsys-ideal. Let $H_i$ be the span of the $t_\alpha$ with $\alpha \in \Phi_i$. The $H_i$ together span $H$. The set $\Phi_i$ lies in a real space of dimension $\ell_i$, the rank of $\Phi_i$, so $\dim_{\mathbb{C}} H_i \leq \ell_i$. The sum of the $\ell_i$ is the rank of $\Phi$, which is $\dim_{\mathbb{C}} H$. So $H = H_1 \oplus \dots \oplus H_m$. Each root space lies in exactly one $I_i$. So $L = I_1 \oplus \dots \oplus I_m$.

2. Let $I$ be a simple ideal of $L$. If $I = L$, then $\Phi$ is irreducible by @thm:rsys-simple-irreducible, and $I = I_1$. Let $I \neq L$. By the second half of the proof of this theorem, $\Phi$ is the orthogonal union of two nonempty sets $\Phi_I$ and $\Phi_J$. Here $\Phi_I$ is the set of the roots with $L_\alpha \subseteq I$. Each $\Phi_i$ is irreducible, and it is the union of the orthogonal sets $\Phi_i \cap \Phi_I$ and $\Phi_i \cap \Phi_J$. So it lies in one of $\Phi_I$ and $\Phi_J$. Choose $i$ with $\Phi_i \subseteq \Phi_I$. For $\alpha \in \Phi_i$ the element $t_\alpha$ is a multiple of $h_\alpha \in [L_\alpha, L_{-\alpha}] \subseteq I$. So $I_i \subseteq I$. Since $I$ is simple and $I_i$ is a nonzero ideal, $I_i = I$.

So every simple ideal of $L$ is one of the $I_i$. By @thm:kill-simple-ideals, $L$ is the direct sum of its simple ideals. If some $I_i$ were not simple, the simple ideals would be among the others, and their sum would not be $L$ by part 1. So all $I_i$ are simple.

3. There are $11 - 3 = 8$ roots, and the rank is $3$. The part $A_2$ has $6$ roots and rank $2$, so two roots and rank $1$ remain. This is a part $A_1$. The ideals have the dimensions $2 + 6 = 8$ and $1 + 2 = 3$. Their root systems are $A_2$ and $A_1$. The algebra $\mathfrak{sl}_3 \oplus \mathfrak{sl}_2$ is an example. The ideal of dimension $3$ is the span of $h_\alpha$, $e_\alpha$, $f_\alpha$, so it is isomorphic to $\mathfrak{sl}_2$. That the other one is isomorphic to $\mathfrak{sl}_3$ follows from the theorem that we quote from Chapter 9 in Section 7.4.
:::

::: solution exr:rsys-killing-g2
1. In the basis $\alpha_1, \alpha_2$ each $S_i$ is triangular with the diagonal entries $1, -1$. So $\det S_i = -1$ and $\det T = 1$. As in @exr:rsys-pairs, $T(\alpha_1) = S_1(\alpha_1 - a_{12}\alpha_2) = (a_{12}a_{21} - 1)\alpha_1 - a_{12}\alpha_2$ and $T(\alpha_2) = -S_1(\alpha_2) = a_{21}\alpha_1 - \alpha_2$. So the trace is $a_{12}a_{21} - 2$.

2. $T$ maps the finite set $\Psi$ into itself and is injective, so it permutes $\Psi$. So some power $T^k$ with $k \geq 1$ fixes all elements of $\Psi$. Since $\Psi$ spans $V$, $T^k = 1$. So $T$ is diagonalizable over $\mathbb{C}$, and its eigenvalues $\lambda, \lambda^{-1}$ have absolute value $1$. So $\lvert\operatorname{tr} T\rvert \leq 2$, and $a_{12}a_{21} \leq 4$. If the product is $4$, then $\lambda + \lambda^{-1} = 2$, so $\lambda = 1$ and $T = 1$. But then $S_1 = S_2$, since $S_2^2 = 1$. This is false, because $S_1(\alpha_1) = -\alpha_1$ and $S_2(\alpha_1) = \alpha_1 - a_{12}\alpha_2$. So the product is at most $3$.

3. Let $p = a_{12}a_{21}$. By the theorem of Cayley and Hamilton (@thm:minp-cayley-hamilton), $T^2 - (p - 2)T + 1 = 0$.

- $p = 0$: both integers are $0$, and $T = -1$ has order $2$.
- $p = 1$: $T^2 + T + 1 = 0$. So $T^3 - 1 = (T - 1)(T^2 + T + 1) = 0$. Also $T \neq 1$, since $3 \neq 0$. The order is $3$.
- $p = 2$: $T^2 = -1$, and the order is $4$.
- $p = 3$: $T^2 - T + 1 = 0$. So $T^3 + 1 = (T + 1)(T^2 - T + 1) = 0$ and $T^3 = -1$. The order divides $6$ and does not divide $3$. It is not $2$, since $T^2 = 1$ would give $T^3 = T = -1$ and $T^2 - T + 1 = 3$. So the order is $6$.

Since $S_i^2 = 1$, every product of the maps $S_1$ and $S_2$ can be written with alternating factors. We have $S_1S_2 = T$ and $S_2S_1 = T^{-1}$. Also $S_2 = T^{-1}S_1$. So each product is $T^k$ or $T^kS_1$. If $T$ has finite order, there are finitely many products, and $\Psi$ is finite.

4. $S_1(\alpha_2) = \alpha_2 + 3\alpha_1$ and $S_2(\alpha_1) = \alpha_1 + \alpha_2$. We follow the two vectors:
$$ \begin{gathered} \alpha_1 \xrightarrow{S_2} \alpha_1 + \alpha_2 \xrightarrow{S_1} 2\alpha_1 + \alpha_2, \\ \alpha_2 \xrightarrow{S_1} 3\alpha_1 + \alpha_2 \xrightarrow{S_2} 3\alpha_1 + 2\alpha_2 . \end{gathered} $$
Here $S_2$ fixes $2\alpha_1 + \alpha_2$, and $S_1$ fixes $3\alpha_1 + 2\alpha_2$. Also $S_i(\alpha_i) = -\alpha_i$. So these six vectors and their negatives form a set that both maps preserve, and it is $\Psi$. These are the roots of $G_2$ from @ex:rsys-g2-positive.
:::

::: solution exr:rsys-coxeter
1. By @prop:orth-two-by-two each element of $G$ is a rotation or a reflection. The product of two reflections in different lines is a rotation different from $1$, so $G$ contains one. Let $C$ be the group of the rotations in $G$. Let $\theta$ be the smallest angle with $0^\circ < \theta < 360^\circ$ of an element of $C$. If $C$ contains the rotation by $\varphi$, write $\varphi = q\theta + \theta'$ with an integer $q$ and $0 \leq \theta' < \theta$. The rotation by $\theta'$ is in $C$, so $\theta' = 0$. For $\varphi = 360^\circ$ we get $\theta = 360^\circ/m$ with $m \geq 2$. So $C$ consists of the $m$ rotations by multiples of $360^\circ/m$. Let $s \in G$ be a reflection. For a second reflection $s' \in G$ the product $s's$ is in $C$, so $s' \in Cs$. The elements of $Cs$ have determinant $-1$, so they are reflections. So $G = C \cup Cs$ has $m$ reflections and $2m$ elements.

Let $m \geq 3$, and let $p$ be a point on the line of $s$ with $p \neq 0$. The images of $p$ under $C$ are the corners of a regular $m$-gon with center $0$. The rotations in $C$ map this polygon to itself, and so does $s$, since $s$ sends the rotation of $p$ by $\varphi$ to that by $-\varphi$. So $G$ is contained in the group of symmetries of the polygon, which is $D_m$. This has $2m$ elements (@thm:grp-dihedral-elements), so $G$ is equal to it.

2. Let $r$ be the rotation by $360^\circ/m$. Since $r$ maps $\mathbb{Z}u + \mathbb{Z}v$ to itself, its matrix in the basis $u, v$ has integer entries. So its trace $2\cos(360^\circ/m)$ is an integer. It is in $\{-2, -1, 0, 1\}$, since the angle is not $0$. So $360^\circ/m$ is $180^\circ$, $120^\circ$, $90^\circ$ or $60^\circ$, and $m \in \{2, 3, 4, 6\}$. The order of $G$ is $2m$.

3. Let $G$ be the group that the reflections of $R_m$ generate. Its elements permute the finite set $R_m$, which spans the plane. So $G$ is finite. The mirrors of $\beta_j$ and $\beta_k$ form the angle $(j - k) \cdot 180^\circ/m$, so $s_{\beta_j}s_{\beta_k}$ is the rotation by twice this angle, a multiple of $360^\circ/m$. A rotation in $G$ is a product of an even number of reflections, so its angle is a multiple of $360^\circ/m$ too. For $j = 1$ and $k = 0$ the rotation by $360^\circ/m$ occurs. So part 1 holds with this $m$, and the order is $2m$: $4$, $6$, $8$, $12$. Each reflection sends $\mu \in Q$ to $\mu - \langle\mu, \alpha\rangle\alpha \in Q$ (Section 7.7), so $G$ maps the root lattice to itself. So the four root systems give all four orders of part 2.
:::
