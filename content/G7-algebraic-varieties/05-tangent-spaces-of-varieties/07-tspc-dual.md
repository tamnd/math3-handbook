---
title: The dual curve and generic smoothness
---

## The curve of the tangent lines

When a point runs along a curve in $\mathbb{P}^2$, its tangent line runs along a curve in the dual plane $\check{\mathbb{P}}^2$.

::: definition def:tspc-dual (Dual variety)
Let $X \subsetneq \mathbb{P}^n$ be an irreducible projective variety. The **dual variety** $X^* \subseteq \check{\mathbb{P}}^n$ is the closure of the set of all hyperplanes that contain $\mathbb{T}_pX$ for some smooth point $p$ of $X$. If $X$ is a curve in $\mathbb{P}^2$, we call $X^*$ the **dual curve**.
:::

::: lean def:tspc-dual
:::

The bad hyperplanes in the proof of @thm:tspc-bertini are the points of $X^*$. For a conic we can find $X^*$ with a matrix. In characteristic not $2$, write the quadratic form as $v^{\mathsf{T}}Av$ with a symmetric matrix $A$. The derivatives of the form at $v$ are the entries of $2Av$. If they are $0$, then $v^{\mathsf{T}}Av = 0$ too. So the form is smooth exactly when $A$ is invertible, and then the conic is irreducible (@thm:pvar-quadrics).

::: proposition prop:tspc-dual-conic (The dual of a conic) {lean="none: the dual of a conic needs the tangent lines of a conic and the closure in the dual plane, a computation with Projectivization that Mathlib does not give as a short proof"}
Let $\operatorname{char} k \ne 2$, and let $C = \{ [v] \in \mathbb{P}^2 : v^{\mathsf{T}}Av = 0 \}$ with an invertible symmetric matrix $A$. Then
$$ C^* = \{ [w] \in \check{\mathbb{P}}^2 : w^{\mathsf{T}}A^{-1}w = 0 \} , $$
and $C^{**} = C$.
:::

::: proof
The vector $2Av$ of the partial derivatives at $v$ is not $0$. So the tangent line at $[v]$ has the coefficient vector $w = Av$. The map $[v] \mapsto [Av]$ is an isomorphism $\mathbb{P}^2 \to \check{\mathbb{P}}^2$, and $w^{\mathsf{T}}A^{-1}w = v^{\mathsf{T}}Av$. So the set of the tangent lines is the conic on the right side, and it is closed already. The matrix of $C^*$ is $A^{-1}$, so the matrix of $C^{**}$ is $A$.
:::

The equation $C^{**} = C$ has a geometric meaning (@fig:tspc-dual). The points $q$ of $\mathbb{P}^2$ are the lines of the dual plane. Such a line is tangent to $C^*$ exactly when $q$ lies on $C$. So a conic is determined by its tangent lines.

::: figure fig:tspc-dual {fig=g7-tspc-dual width=0.95}
The conic $x^2 + 4y^2 = 1$ and its dual $u^2 + v^2/4 = 1$, where $(u, v)$ is the line $ux + vy = 1$. Three tangent lines on the left are three points on the right. The two tangent lines through $q$ give two points on the line that belongs to $q$.
:::

To compute with integers or in a finite field we use the adjugate matrix $\operatorname{adj} A$ in place of $A^{-1} = \operatorname{adj} A/\det A$. It gives the same conic.

::: algorithm alg:tspc-dual (Dual conic)
*Input:* a symmetric $3 \times 3$ matrix $A$ over $\mathbb{F}_p$ with $p \ne 2$ and $\det A \ne 0$. *Output:* the matrix of the dual conic.

1. Compute the nine cofactors of $A$. The entry in row $i$ and column $j$ is the cofactor of $a_{ji}$.
:::

The function `mod` reduces modulo $p$.

```go file=examples/G7/tangent/tangent.go region=dual
var b [3][3]int
for i := range 3 {
    for j := range 3 {
        i1, i2 := (i+1)%3, (i+2)%3 // the other two rows
        j1, j2 := (j+1)%3, (j+2)%3 // the other two columns
        b[j][i] = mod(a[i1][j1]*a[i2][j2]-a[i1][j2]*a[i2][j1], p)
    }
}
return b
```

The indices modulo $3$ give the signs of the cofactors. If we apply the program twice, we get $\operatorname{adj}(\operatorname{adj} A) = \det(A) \cdot A$, which is the conic $C$ again.

In characteristic $2$ the proposition fails. Let $F$ be a smooth quadratic form in three variables and $C = V(F)$. The derivatives of $F$ at $v$ form a vector $Bv$, where $B$ is symmetric with zeros on the diagonal, since the derivative of $x^2$ is $0$. Such a matrix of size $3$ has $\det B = 2b_{12}b_{13}b_{23} = 0$. So there is a vector $u \ne 0$ with $Bu = 0$. Then $u^{\mathsf{T}}(Bv) = (Bu)^{\mathsf{T}}v = 0$ for all $v$: all tangent lines go through the point $[u]$. So $C^*$ lies in a line of $\check{\mathbb{P}}^2$, and $C$ cannot be found from it. For $xz = y^2$ the tangent line at $[a : b : c]$ is $cx + az = 0$, and the common point is $[0 : 1 : 0]$ (@fig:tspc-char2).

::: figure fig:tspc-char2 {fig=g7-tspc-char2 width=0.62}
The conic $xz = y^2$ over the field $\mathbb{F}_4 = \{ 0, 1, \omega, \omega^2 \}$, in the chart $z = 1$, with the line at infinity on top. It has five points. Their five tangent lines go through one common point, which is not on the conic.
:::

In characteristic $0$ the equality $X^{**} = X$ holds for every irreducible projective variety $X \subsetneq \mathbb{P}^n$ with $X \ne \emptyset$. This is the theorem of biduality (@exr:tspc-biduality).

## General fibres

Let $\varphi : X \to Y$ be a morphism with a smooth $X$. Are general fibres smooth?

::: example ex:tspc-cusp-family (A family of cusps)
Let $\varphi : \mathbb{A}^2 \to \mathbb{A}^1$, $\varphi(x, y) = y^2 - x^3$. The fibre over $t$ is the curve $y^2 = x^3 + t$, and its ideal is generated by $y^2 - x^3 - t$. The derivatives are $-3x^2$ and $2y$.

- If $\operatorname{char} k \ne 2, 3$, a singular point has $x = y = 0$, and then $t = 0$. So only the fibre over $0$ is singular.
- Let $\operatorname{char} k = 3$ and $\tau^3 = t$. Then $x^3 + t = (x + \tau)^3$. The fibre is the cusp $y^2 = (x + \tau)^3$ with the singular point $(-\tau, 0)$, for every $t$.
- Let $\operatorname{char} k = 2$ and $\tau^2 = t$. Then $y^2 - t = (y - \tau)^2$. The fibre is the cusp $(y - \tau)^2 = x^3$ with the singular point $(0, \tau)$, for every $t$.

So in the characteristics $2$ and $3$ every fibre is singular, although the plane is smooth.
:::

::: lemma lem:tspc-generic-surjective (Surjective at a general point) {lean="none: Mathlib has no separable function fields of varieties and no differentials of morphisms of varieties, so this lemma has no statement there"}
Let $\operatorname{char} k = 0$, and let $\varphi : X \to Y$ be a dominant morphism of irreducible quasi-projective varieties. There is a nonempty open set of smooth points $p$ of $X$ such that $\varphi(p)$ is a smooth point of $Y$ and $d_p\varphi$ is surjective.
:::

::: proof
Let $r = \dim X$ and $s = \dim Y$. We may replace $Y$ by a nonempty affine open set of smooth points, and $X$ by a nonempty affine open set of smooth points in its preimage. We regard $k(Y)$ as a subfield of $k(X)$ by $\varphi^*$. Among the generators of $k[Y]$ there is a transcendence basis $t_1, \dots, t_s$ of $k(Y)$. With some elements $t_{s + 1}, \dots, t_r$ of $k[X]$ it becomes a transcendence basis of $k(X)$. Let $x_1, \dots, x_m$ be the coordinates on $X$. Each $x_j$ is algebraic over $k(t_1, \dots, t_r)$. Let $P_j(T_1, \dots, T_r, U)$ be a polynomial with $P_j(t_1, \dots, t_r, x_j) = 0$ in $k(X)$ that has positive degree in $U$, and let this degree be as small as possible. Since $\operatorname{char} k = 0$, the derivative $\partial P_j/\partial U$ is not the zero polynomial. Let $e_j = \partial P_j/\partial U(t_1, \dots, t_r, x_j)$. If $\partial P_j/\partial U$ has positive degree in $U$, then $e_j \ne 0$ in $k(X)$, because the degree of $P_j$ was as small as possible. Otherwise it is a nonzero polynomial in $T_1, \dots, T_r$. Then $e_j \ne 0$, because $t_1, \dots, t_r$ are algebraically independent.

The points $p \in X$ with $e_j(p) \ne 0$ for all $j$ form a nonempty open set. Let $p$ be one of them, and let $v \in T_pX$ be a vector with $d_pt_i(v) = 0$ for all $i$. We apply $d_p$ to $P_j(t_1, \dots, t_r, x_j) = 0$ and get $e_j(p) \, d_px_j(v) = 0$. So all coordinates of $v$ are $0$. Hence the $r$ linear forms $d_pt_1, \dots, d_pt_r$ on the $r$-dimensional space $T_pX$ have no common zero except $0$, and they are linearly independent. For $i \le s$ we have $d_pt_i = d_{\varphi(p)}t_i \circ d_p\varphi$ by the chain rule. So $d_p\varphi$ has rank at least $s$. And $s = \dim T_{\varphi(p)}Y$, since $\varphi(p)$ is smooth.
:::

Characteristic $0$ enters in one place: the derivative $\partial P_j/\partial U$ is not $0$. For the Frobenius map $x \mapsto t = x^p$ the relation is $P(T, U) = U^p - T$, and $\partial P/\partial U = 0$.

::: theorem thm:tspc-generic-smooth (Generic smoothness) {lean="none: Mathlib has no morphisms of varieties with differentials and no theorem on the dimension of fibres, so generic smoothness has no statement there"}
Let $\operatorname{char} k = 0$. Let $\varphi : X \to Y$ be a dominant morphism of irreducible quasi-projective varieties, with $X$ smooth, $r = \dim X$ and $s = \dim Y$. There is a nonempty open set $V \subseteq Y$ of smooth points of $Y$ such that for every $q \in V$ the fibre $\varphi^{-1}(q)$ is nonempty and smooth, of pure dimension $r - s$. At each point $p$ of such a fibre $d_p\varphi$ is surjective, with the kernel $T_p\varphi^{-1}(q)$.
:::

::: proof
We may replace $Y$ by its open set of smooth points and $X$ by the preimage. Let $W \subseteq X$ be the set of the points $p$ where the rank of $d_p\varphi$ is smaller than $s$.

*$W$ is closed.* This can be checked in affine open sets, with $X \subseteq \mathbb{A}^m$ and $\varphi$ given by polynomials. Let $J(p)$ be the matrix of @eq:tspc-kernel for $X$, and let $M(p)$ be the matrix @eq:tspc-jacobian of $\varphi$. The kernel of $d_p\varphi$ is the common kernel of $J(p)$ and $M(p)$. So $d_p\varphi$ has rank smaller than $s$ exactly when the matrix with the rows of $J(p)$ and $M(p)$ has rank smaller than $m - r + s$. This is a condition on minors.

*No component of $W$ dominates $Y$.* Let $W'$ be a component of $W$, and suppose that $\varphi(W')$ is dense in $Y$. By @lem:tspc-generic-surjective for $W' \to Y$ there is a point $p \in W'$ such that $T_pW' \to T_{\varphi(p)}Y$ is surjective. This map is the restriction of $d_p\varphi$ to $T_pW' \subseteq T_pX$. So $d_p\varphi$ is surjective, and its rank is $s$. This contradicts $p \in W$.

*The set $V$.* By @thm:vdim-fibres there is a nonempty open set over which the fibres are nonempty of pure dimension $r - s$. We remove the closures of the images of the finitely many components of $W$ from it, and call the rest $V$. Let $q \in V$, $F = \varphi^{-1}(q)$ and $p \in F$. Then $p \notin W$, so $d_p\varphi$ is surjective and its kernel has dimension $r - s$. By @eq:tspc-dim-bound and @prop:tspc-fibre,
$$ r - s = \dim_p F \le \dim T_pF \le \dim \ker d_p\varphi = r - s . $$
So $F$ is smooth at $p$, and $T_pF$ is the kernel.
:::

@fig:tspc-generic compares characteristic $0$ with @ex:tspc-cusp-family.

::: figure fig:tspc-generic {fig=g7-tspc-generic width=0.95}
Left: the fibres $x^2 + y^2 = t$ in characteristic $0$. Only the fibre over $0$ is singular. Right: over $\overline{\mathbb{F}}_2$ all fibres of $y^2 - x^3$ are cusps, drawn as a sketch. The set $W$ is the line $x = 0$, and it dominates the base.
:::

In the example with characteristic $2$ the differential of $\varphi$ is $(x^2, 0)$. It is surjective at a general point, so the conclusion of the lemma is true for the plane. But $W$ is the line $x = 0$, and $\varphi$ is the Frobenius map $y \mapsto y^2$ on it. So the lemma fails for $W$.

In characteristic $0$ we can use @thm:tspc-generic-smooth to move varieties into a transversal position. Let $X$ and $Y$ be smooth subvarieties of $\mathbb{P}^n$ and $g$ a general matrix in $\mathrm{GL}_{n + 1}(k)$. Then $gX$ and $Y$ meet transversally. This theorem of Kleiman is @exr:tspc-kleiman.

::: check chk:tspc-dual
1. Find the dual curve of the conic $xz = y^2$ in characteristic $\ne 2$, and check that the tangent line at $[1 : 1 : 1]$ gives a point on it.
2. What is the dual variety of a point of $\mathbb{P}^n$, and what is the dual variety of a line in $\mathbb{P}^2$?
3. Let $\varphi : \mathbb{A}^2 \to \mathbb{A}^1$, $\varphi(x, y) = xy$. Find the set $W$ of the proof and the largest possible $V$, in every characteristic.
:::
