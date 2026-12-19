---
title: Lines meeting curves
---

A line meets a cubic in three points, counted the right way. This section says how to count, using one fact: over an algebraically closed field a polynomial of degree $d$ in one variable is a product of $d$ linear factors.

## Restricting a curve to a line

Let $C : F = 0$ be a curve of degree $d$ over $K$, and let $L$ be the line through two distinct points $[p]$ and $[q]$ of $\mathbb{P}^2(K)$. The points of $L$ are $[sp + tq]$ for $[s : t] \in \mathbb{P}^1(K)$. Put $G(s, t) = F(sp + tq)$. Then $G$ is 0 or homogeneous of degree $d$ in $s$ and $t$. If $G = 0$, every point of $L$ lies on $C$, even over an extension of $K$, and we say that $L$ is contained in $C$. A point $R = [s_0p + t_0q]$ lies on $C$ exactly when $G(s_0, t_0) = 0$, that is, by the factor theorem, when the linear form $t_0s - s_0t$ divides $G$.

::: definition def:cubc-multiplicity (Intersection multiplicity of a line)
Let $L$ be a line not contained in the curve $C : F = 0$, with points $[sp + tq]$, and let $G(s, t) = F(sp + tq)$. The **intersection multiplicity** $I_R(C, L)$ of $C$ and $L$ at the point $R = [s_0p + t_0q]$ is the exponent of the highest power of $t_0s - s_0t$ that divides $G$. The line $L$ is tangent to $C$ at $R$ when $I_R(C, L) \geq 2$.
:::

So $I_R(C, L) \geq 1$ exactly when $R$ lies on $C$. Another pair $p' = \alpha p + \beta q$, $q' = \gamma p + \delta q$ gives $G(\alpha s + \gamma t, \beta s + \delta t)$, an invertible linear substitution, so the multiplicity does not depend on $p$ and $q$.

For an affine line $y = mx + k$ on the curve $f(x, y) = 0$, take $p = (0, k, 1)$ and $q = (1, m, 0)$. Then $G(1, t) = f(t, mt + k)$, so at an affine point $(x_0, y_0)$, $I$ is the multiplicity of the root $x_0$ of $f(x, mx + k)$, the count of @sec:cubc-examples.

## The count over an algebraically closed field

::: theorem thm:cubc-line-cubic (A line meets a curve of degree d in d points)
Let $C$ be a curve of degree $d$ over $K$, and let $L$ be a line not contained in $C$. Then $\sum_{R} I_R(C, L) \leq d$, the sum over the points $R$ of $L$ with coordinates in $K$. If $K$ is algebraically closed, equality holds. In particular a line meets a plane cubic over an algebraically closed field in three points, counted with multiplicity.
:::

::: proof
Write $G = t^e H$ with $t$ not dividing $H$. Then $g(s) = H(s, 1)$ has degree $d - e$. The point $[1 : 0]$, that is $[p]$, contributes $e$. Each other point $[s_0 : 1]$ contributes the multiplicity of the root $s_0$ of $g$, and these add up to at most $d - e$. If $K$ is algebraically closed, then $g = c\prod_{i = 1}^{d - e}(s - a_i)$ and
$$ G(s, t) = c\, t^e \prod_{i = 1}^{d - e} (s - a_i t) , $$
so the sum is $e + (d - e) = d$.
:::

Over $\mathbb{Q}$ the sum can be smaller: $y = 0$ meets $y^2 = x^3 - 2$ in no rational point.

## The tangent line and the gradient

The partial derivatives $F_X$, $F_Y$, $F_Z$ are formal derivatives (@def:sepn-formal-derivative), so they make sense over every field. Write $\nabla F = (F_X, F_Y, F_Z)$.

::: lemma lem:cubc-taylor (Restriction to a line through a point)
Let $F$ be homogeneous of degree $d$ and let $p, q \in K^3$. Then
$$ F(sp + tq) = s^dF(p) + s^{d - 1}t\, \bigl(q \cdot \nabla F(p)\bigr) + t^2 H(s, t) $$
for a polynomial $H$. Moreover $p \cdot \nabla F(p) = d\, F(p)$.
:::

::: proof
Both sides are additive in $F$, so take a monomial $X^iY^jZ^k$. In $(sp_1 + tq_1)^i(sp_2 + tq_2)^j(sp_3 + tq_3)^k$ the terms without $t$ give $s^dp_1^ip_2^jp_3^k$, and the terms with one $t$ give $s^{d - 1}t$ times $iq_1p_1^{i - 1}p_2^jp_3^k + jq_2p_1^ip_2^{j - 1}p_3^k + kq_3p_1^ip_2^jp_3^{k - 1}$, the derivative of the monomial at $p$ in the direction $q$. For the second claim put $q = p$: then $F(sp + tp) = (s + t)^dF(p)$, with the coefficient $d\,F(p)$ of $s^{d - 1}t$. This is Euler's identity.
:::

Let $R = [p]$ be a point of $C$ and $L$ the line through $[p]$ and $[q]$. By the lemma $t^2$ divides $G$ exactly when $q \cdot \nabla F(p) = 0$.

1. If $\nabla F(p) \neq 0$, these $q$ form a plane containing $p$, so exactly one line through $R$ is tangent there, $F_X(p)X + F_Y(p)Y + F_Z(p)Z = 0$.
2. If $\nabla F(p) = 0$, every line through $R$ meets $C$ at least twice at $R$.

@sec:cubc-singular names the points of the second kind.

::: definition def:cubc-flex (Flex)
Let $R$ be a point of the curve $C : F = 0$ with $\nabla F(R) \neq 0$, and let $T$ be the tangent line to $C$ at $R$. If $T$ is not contained in $C$ and $I_R(C, T) \geq 3$, then $R$ is a **flex** of $C$.
:::

A flex is the projective form of an [[inflection-point|inflection point]]. On a cubic the tangent at a flex meets the curve nowhere else.

::: example ex:cubc-tangent-e1 (The tangent at the point 3, 5 of the first curve)
The first curve has $F = Y^2Z - X^3 + 2Z^3$, with $\nabla F = (-3X^2,\ 2YZ,\ Y^2 + 6Z^2)$. At $(3, 5, 1)$ it is $(-27, 10, 31)$, so the tangent is $-27X + 10Y + 31Z = 0$, the line $y = (27x - 31)/10$ of @prop:cubc-fermat-tangent.
:::

::: example ex:cubc-o-flex (The point at infinity is a flex)
Let $F = Y^2Z + a_1XYZ + a_3YZ^2 - X^3 - a_2X^2Z - a_4XZ^2 - a_6Z^3$, the homogeneous form of a Weierstrass equation. At $O = [0 : 1 : 0]$ the gradient is $(0, 0, 1)$, so the tangent is $Z = 0$. With $p = (0, 1, 0)$ and $q = (1, 0, 0)$, $G(s, t) = F(t, s, 0) = -t^3$, so $I_O(C, T) = 3$ and $O$ is a flex.
:::

@fig:cubc-multiplicity shows the three cases on $y^2 = x^3 + 1$. The lines $y = x + 1$, $y = 2x - 1$ and $y = 1$ give $x(x + 1)(x - 2)$, $x(x - 2)^2$ and $x^3$, so $(0, 1)$ is a flex.

::: figure fig:cubc-multiplicity {fig=t4-cubc-multiplicity width=1}
Three lines meet $y^2 = x^3 + 1$. Left: $y = x + 1$ meets it at $(-1, 0)$, $(0, 1)$ and $(2, 3)$, each once. Middle: the tangent $y = 2x - 1$ meets it twice at $(2, 3)$ and once at $(0, -1)$. Right: the tangent $y = 1$ meets it three times at the flex $(0, 1)$.
:::

## A conic meets a curve of degree d in 2d points

A conic is a copy of a line, so it meets a curve of degree $d$ in $2d$ points. Let $K$ be algebraically closed with $2 \neq 0$, and let $Q : G = 0$ with $G(v) = v^{\mathsf T}Sv$ for a symmetric invertible $3 \times 3$ matrix $S$. Choose a point $[p_0]$ of $Q$ and a plane $W$ of $K^3$ not containing $p_0$, with basis $w_1$, $w_2$. For $v = sw_1 + tw_2$ put
$$ \varphi(s, t) = G(v)\, p_0 - 2\,(p_0^{\mathsf T}Sv)\, v , $$
the second point in which the line through $[p_0]$ and $[v]$ meets $Q$. Then $[s : t] \mapsto [\varphi(s, t)]$ is a bijection from $\mathbb{P}^1(K)$ onto $Q(K)$, with coordinates homogeneous of degree 2 (@exr:cubc-bezout-conic-param). For a curve $C : F = 0$ of degree $d$, define $I_R(C, Q)$ as the multiplicity of the root $[s_0 : t_0]$ of $F \circ \varphi$, where $R = [\varphi(s_0, t_0)]$.

::: proposition prop:cubc-bezout-conic (A conic meets a curve of degree d in 2d points)
Let $K$ be algebraically closed with $2 \neq 0$, let $Q$ be a conic $v^{\mathsf T}Sv = 0$ with $S$ invertible, and let $C$ be a curve of degree $d$ with $Q(K) \not\subseteq C(K)$. Then
$$ \sum_{R \in Q(K)} I_R(C, Q) = 2d . $$
:::

::: proof
The polynomial $F \circ \varphi$ is not 0, since $\varphi$ is onto $Q(K)$, so it is homogeneous of degree $2d$. As in the proof of @thm:cubc-line-cubic it is a product of $2d$ linear factors. Since $\varphi$ is a bijection, the multiplicities add up to $2d$.
:::

::: example ex:cubc-parabola-e2 (A parabola and the second curve)
The parabola $YZ = X^2$ has the simpler bijection $[s : t] \mapsto [st : s^2 : t^2]$. Put it into $F = Y^2Z - X^3 - Z^3$:
$$ F(st, s^2, t^2) = s^4t^2 - s^3t^3 - t^6 = t^2\,(s^4 - s^3t - t^4) . $$
The factor $t^2$ says that they meet twice at $O$, where both have the tangent $Z = 0$. The factor $s^4 - s^3t - t^4$ gives the four affine points $(x, x^2)$ with $x^4 - x^3 - 1 = 0$.
:::

::: remark rem:cubc-bezout (Bézout's theorem)
Lines and conics are the first two cases of **Bézout's theorem for curves**. Two projective plane curves of degrees $d$ and $e$ over an algebraically closed field, without a common component, meet in exactly $de$ points counted with a suitable multiplicity. The general multiplicity and the proof need more algebra; see [@silvermantate2015, Appendix A]. Chapter 2 uses the case $d = e = 3$: two cubics meet in nine points.
:::

::: check chk:cubc-intersection
1. Find the intersection multiplicity of the line $y = 0$ and the curve $y^2 = x^3 - x$ at each point where they meet.
2. Find the tangent line to $Y^2Z = X^3 + Z^3$ at $[2 : 3 : 1]$ from the gradient.
3. Is $(0, 0)$ a flex of $y^2 + y = x^3 - x$? Find the tangent there and the other point in which it meets the curve.
:::
