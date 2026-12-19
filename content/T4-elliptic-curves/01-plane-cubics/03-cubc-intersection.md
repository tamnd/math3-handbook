---
title: Lines meeting curves
---

A line meets a cubic in three points, counted the right way. This section says how to count. The count rests on one fact from algebra: a polynomial of degree $d$ in one variable over an algebraically closed field is a constant times a product of $d$ linear factors. The tangent line at a point is the line that meets the curve there at least twice.

## Restricting a curve to a line

Let $C : F = 0$ be a curve of degree $d$ over $K$, and let $L$ be the line through two distinct points $[p]$ and $[q]$ of $\mathbb{P}^2(K)$. The points of $L$ are $[sp + tq]$ for $[s : t] \in \mathbb{P}^1(K)$. Put
$$ G(s, t) = F(sp + tq) . $$
Each monomial of $F$ of degree $d$ becomes a sum of products of $d$ linear forms in $s$ and $t$, so $G$ is either 0 or a homogeneous polynomial of degree $d$ in $s$ and $t$. If $G = 0$, every point of $L$ lies on $C$, even over an extension of $K$. Then we say that $L$ is contained in $C$.

A point $R = [s_0p + t_0q]$ of $L$ lies on $C$ exactly when $G(s_0, t_0) = 0$, that is when the linear form $t_0s - s_0t$ divides $G$. The factor theorem for one variable gives this: if $t_0 \neq 0$, then $G(s_0, t_0) = 0$ says that $s_0/t_0$ is a root of $G(s, 1)$.

::: definition def:cubc-multiplicity (Intersection multiplicity of a line)
Let $L$ be a line not contained in the curve $C : F = 0$, with points $[sp + tq]$, and let $G(s, t) = F(sp + tq)$. The **intersection multiplicity** $I_R(C, L)$ of $C$ and $L$ at the point $R = [s_0p + t_0q]$ is the exponent of the highest power of $t_0s - s_0t$ that divides $G$. The line $L$ is tangent to $C$ at $R$ when $I_R(C, L) \geq 2$.
:::

So $I_R(C, L) \geq 1$ exactly when $R$ lies on $C$. The multiplicity does not depend on the choice of $p$ and $q$. Another pair has the form $p' = \alpha p + \beta q$ and $q' = \gamma p + \delta q$ with $\alpha\delta - \beta\gamma \neq 0$. Then $F(sp' + tq') = G(\alpha s + \gamma t, \beta s + \delta t)$, and this invertible substitution maps each linear factor to a linear factor with the same exponent.

For an affine line $y = mx + k$ on the curve $f(x, y) = 0$, take $p = (0, k, 1)$ and $q = (1, m, 0)$. Then $sp + tq = (t, k s + m t, s)$, and $G(1, t) = f(t, mt + k)$. So at an affine point $(x_0, y_0)$ of the line, $I$ is the multiplicity of the root $x_0$ of $f(x, mx + k)$. This is the count of @sec:cubc-examples.

## The count over an algebraically closed field

::: theorem thm:cubc-line-cubic (A line meets a curve of degree d in d points)
Let $C$ be a curve of degree $d$ over $K$, and let $L$ be a line not contained in $C$. Then
$$ \sum_{R} I_R(C, L) \leq d , $$
the sum over the points $R$ of $L$ with coordinates in $K$. If $K$ is algebraically closed, equality holds. In particular a line meets a plane cubic over an algebraically closed field in three points, counted with multiplicity.
:::

::: proof
Let $G(s, t) = F(sp + tq)$, a nonzero homogeneous polynomial of degree $d$. Let $e$ be the exponent of the highest power of $t$ that divides $G$, and write $G = t^e H$. Then $g(s) = H(s, 1)$ has degree $d - e$, since the coefficient of $s^{d - e}$ in $H$ is not 0. Distinct points $R$ of $L$ give linear forms $t_0s - s_0t$ that are not multiples of each other. The point $[1 : 0]$, that is $[p]$, contributes $e$. Each other point $[s_0 : 1]$ contributes the multiplicity of $s_0$ as a root of $g$. These multiplicities add up to at most $\deg g = d - e$, so the sum is at most $d$. If $K$ is algebraically closed, then $g = c\prod_{i = 1}^{d - e}(s - a_i)$ and
$$ G(s, t) = c\, t^e \prod_{i = 1}^{d - e} (s - a_i t) , $$
so the sum is $e + (d - e) = d$.
:::

Over $\mathbb{Q}$ the sum can be smaller. The line $y = 0$ meets $y^2 = x^3 - 2$ only at $(\sqrt[3]{2}, 0)$, which is not a rational point. Over an algebraic closure the other two points are $(\omega\sqrt[3]{2}, 0)$ and $(\omega^2\sqrt[3]{2}, 0)$, with $\omega^2 + \omega + 1 = 0$. The theorem is the reason to pass to $\overline{K}$ when we count, and @sec:cubc-chord-tangent is the reason we can come back.

## The tangent line and the gradient

The partial derivatives $F_X$, $F_Y$, $F_Z$ of a polynomial are taken formally, as A5 takes the derivative of a polynomial in one variable (@def:sepn-formal-derivative). So they make sense over every field. Write $\nabla F = (F_X, F_Y, F_Z)$.

::: lemma lem:cubc-taylor (Restriction to a line through a point)
Let $F$ be homogeneous of degree $d$ and let $p, q \in K^3$. Then
$$ F(sp + tq) = s^dF(p) + s^{d - 1}t\, \bigl(q \cdot \nabla F(p)\bigr) + t^2 H(s, t) $$
for a polynomial $H$. Moreover $p \cdot \nabla F(p) = d\, F(p)$.
:::

::: proof
Both sides are additive in $F$, so it is enough to take a monomial $X^iY^jZ^k$ with $i + j + k = d$. Expand $(sp_1 + tq_1)^i(sp_2 + tq_2)^j(sp_3 + tq_3)^k$. The terms without $t$ give $s^dp_1^ip_2^jp_3^k$. The terms with exactly one $t$ give
$$ s^{d - 1}t\, \bigl(i q_1 p_1^{i - 1}p_2^jp_3^k + j q_2 p_1^ip_2^{j - 1}p_3^k + k q_3 p_1^ip_2^jp_3^{k - 1}\bigr) , $$
which is $s^{d - 1}t\, (q \cdot \nabla F(p))$. For the second claim put $q = p$. Then $F(sp + tp) = (s + t)^dF(p)$, and the coefficient of $s^{d - 1}t$ is $d\, F(p)$. The second claim is Euler's identity for homogeneous polynomials.
:::

Now let $R = [p]$ be a point of $C$ and let $L$ be a line through $R$, spanned by $p$ and $q$. Since $F(p) = 0$, the lemma says that $t$ divides $G$, and $t^2$ divides $G$ exactly when $q \cdot \nabla F(p) = 0$. Two cases arise.

1. If $\nabla F(p) \neq 0$, the vectors $q$ with $q \cdot \nabla F(p) = 0$ form a plane in $K^3$. It contains $p$ by Euler's identity. So exactly one line through $R$ is tangent to $C$ there, the line $F_X(p)X + F_Y(p)Y + F_Z(p)Z = 0$.
2. If $\nabla F(p) = 0$, every line through $R$ meets $C$ at least twice at $R$.

@sec:cubc-singular names the points of the second kind. At a point of the first kind the tangent line can meet the curve three times.

::: definition def:cubc-flex (Flex)
Let $R$ be a point of the curve $C : F = 0$ with $\nabla F(R) \neq 0$, and let $T$ be the tangent line to $C$ at $R$. If $T$ is not contained in $C$ and $I_R(C, T) \geq 3$, then $R$ is a **flex** of $C$.
:::

A flex is the projective form of an inflection point of a graph ([[inflection-point]]). On a cubic, a flex has $I_R(C, T) = 3$ by @thm:cubc-line-cubic, and the tangent meets the curve nowhere else.

::: example ex:cubc-tangent-e1 (The tangent at the point 3, 5 of the first curve)
The first curve has $F = Y^2Z - X^3 + 2Z^3$, with
$$ \nabla F = (-3X^2,\ 2YZ,\ Y^2 + 6Z^2) . $$
At $p = (3, 5, 1)$ the gradient is $(-27, 10, 31)$. The tangent line is $-27X + 10Y + 31Z = 0$, which is $y = (27x - 31)/10$ in the chart. This is the tangent of @prop:cubc-fermat-tangent, found without slopes. Euler's identity checks the arithmetic: $3 \cdot (-27) + 5 \cdot 10 + 31 = 0$.
:::

::: example ex:cubc-o-flex (The point at infinity is a flex)
Let $F = Y^2Z + a_1XYZ + a_3YZ^2 - X^3 - a_2X^2Z - a_4XZ^2 - a_6Z^3$, the homogeneous form of a Weierstrass equation. At $O = [0 : 1 : 0]$ the partial derivatives are $F_X = 0$, $F_Y = 0$ and $F_Z = 1$. So the tangent line at $O$ is $Z = 0$, the line at infinity. On it $F(X, Y, 0) = -X^3$. Take $p = (0, 1, 0)$ and $q = (1, 0, 0)$: then $G(s, t) = -t^3$, so $I_O(C, T) = 3$. The point $O$ is a flex of every Weierstrass cubic, and the line at infinity meets the curve only at $O$.
:::

@fig:cubc-multiplicity shows the three cases on the second curve $y^2 = x^3 + 1$. On the line $y = x + 1$ we get $x^3 + 1 - (x + 1)^2 = x(x + 1)(x - 2)$, three simple roots. On the tangent $y = 2x - 1$ at $(2, 3)$ we get $x^3 + 1 - (2x - 1)^2 = x(x - 2)^2$. On $y = 1$ we get $x^3$, so $(0, 1)$ is a flex.

::: figure fig:cubc-multiplicity {fig=t4-cubc-multiplicity width=1}
Three lines meet $y^2 = x^3 + 1$. Left: $y = x + 1$ meets it at $(-1, 0)$, $(0, 1)$ and $(2, 3)$, each once. Middle: the tangent $y = 2x - 1$ meets it twice at $(2, 3)$ and once at $(0, -1)$. Right: the tangent $y = 1$ meets it three times at the flex $(0, 1)$.
:::

## A conic meets a curve of degree d in 2d points

A line meets a curve of degree $d$ in $d$ points. A conic should meet it in $2d$ points, and this follows from the line case once the conic is drawn as a copy of a line. We work over an algebraically closed field $K$ with $2 \neq 0$, and we take the conic $Q : G = 0$ with $G(v) = v^{\mathsf T}Sv$ for a symmetric invertible $3 \times 3$ matrix $S$.

Choose a point $[p_0]$ of $Q$ and a plane $W$ of $K^3$ not containing $p_0$, with basis $w_1$, $w_2$. For $v = sw_1 + tw_2$ put
$$ \varphi(s, t) = G(v)\, p_0 - 2\,(p_0^{\mathsf T}Sv)\, v . $$
The line through $[p_0]$ and $[v]$ has the points $[ap_0 + bv]$, and $G(ap_0 + bv) = b\bigl(2a\, p_0^{\mathsf T}Sv + b\, G(v)\bigr)$. The second root is $[a : b] = [G(v) : -2p_0^{\mathsf T}Sv]$, so $\varphi(s, t)$ is the second point in which the line meets $Q$. Each line through $[p_0]$ meets $W$ in one point. So $[s : t] \mapsto [\varphi(s, t)]$ is a bijection from $\mathbb{P}^1(K)$ onto $Q(K)$, and its coordinates are homogeneous of degree 2 in $s$ and $t$. The point where the tangent line at $[p_0]$ meets $W$ is sent to $[p_0]$ itself. These claims use that no line lies inside $Q$, which holds since $S$ is invertible (@exr:cubc-bezout-conic-param).

For a curve $C : F = 0$ of degree $d$, the polynomial $F(\varphi(s, t))$ is 0 or homogeneous of degree $2d$. Define $I_R(C, Q)$ as the multiplicity of the root $[s_0 : t_0]$ of $F \circ \varphi$, where $R = [\varphi(s_0, t_0)]$.

::: proposition prop:cubc-bezout-conic (A conic meets a curve of degree d in 2d points)
Let $K$ be algebraically closed with $2 \neq 0$, let $Q$ be a conic $v^{\mathsf T}Sv = 0$ with $S$ invertible, and let $C$ be a curve of degree $d$ with $Q(K) \not\subseteq C(K)$. Then
$$ \sum_{R \in Q(K)} I_R(C, Q) = 2d . $$
:::

::: proof
The polynomial $F \circ \varphi$ is not 0, since some point of $Q(K)$ is not on $C$ and $\varphi$ is onto $Q(K)$. So it is homogeneous of degree $2d$ in $s$ and $t$. As in the proof of @thm:cubc-line-cubic, it is a constant times a product of $2d$ linear factors. Since $\varphi$ is a bijection, distinct points $R$ give distinct roots $[s_0 : t_0]$, and the multiplicities add up to $2d$.
:::

::: example ex:cubc-parabola-e2 (A parabola and the second curve)
The parabola $YZ = X^2$ has $p_0 = [0 : 1 : 0]$. A simpler bijection than $\varphi$ is $[s : t] \mapsto [st : s^2 : t^2]$, which hits $[0 : 1 : 0]$ at $t = 0$. Put it into $F = Y^2Z - X^3 - Z^3$, the second curve:
$$ F(st, s^2, t^2) = s^4t^2 - s^3t^3 - t^6 = t^2\,(s^4 - s^3t - t^4) . $$
The degree is $6 = 2 \cdot 3$. The factor $t^2$ says that the parabola and the cubic meet twice at $O$: both have the tangent $Z = 0$ there. The factor $s^4 - s^3t - t^4$ gives the four affine points $(x, x^2)$ with $x^4 - x^3 - 1 = 0$.
:::

::: remark rem:cubc-bezout (Bézout's theorem)
Lines and conics are the first two cases of **Bézout's theorem for curves**. Two projective plane curves of degrees $d$ and $e$ over an algebraically closed field, without a common component, meet in exactly $de$ points counted with a suitable multiplicity. The definition of that multiplicity in general and the proof take more algebra than this chapter needs; see [@silvermantate2015, Appendix A]. Chapter 2 uses the case $d = e = 3$: two cubics meet in nine points.
:::

::: check chk:cubc-intersection
1. Find the intersection multiplicity of the line $y = 0$ and the curve $y^2 = x^3 - x$ at each point where they meet.
2. Find the tangent line to $Y^2Z = X^3 + Z^3$ at $[2 : 3 : 1]$ from the gradient.
3. Is $(0, 0)$ a flex of $y^2 + y = x^3 - x$? Find the tangent there and the other point in which it meets the curve.
:::
