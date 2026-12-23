---
title: Multiplicity and tangents
---

## The lowest part

The curve $y^2 = x^3 - 3x + 2$ contains the point $(1, 0)$. We move this point to the origin. With $f = y^2 - x^3 + 3x - 2$ we get
$$ f(1 + x, y) = y^2 - (1 + x)^3 + 3(1 + x) - 2 = y^2 - 3x^2 - x^3 . $$
The terms of lowest degree are $y^2 - 3x^2$. So if $\operatorname{char} k \ne 2, 3$, we expect two tangent lines with the slopes $\pm\sqrt{3}$.

::: definition def:pcrv-multiplicity (Multiplicity and tangent lines)
Let $f \in k[x, y]$ be nonzero and $p = (a, b) \in \mathbb{A}^2$. Sort the terms of $f(a + x, b + y)$ by degree:
$$ f(a + x, b + y) = f_m(x, y) + f_{m + 1}(x, y) + \cdots , \qquad f_m \ne 0 , $$
where $f_j$ is $0$ or a form of degree $j$. The number $m_p(f) = m$ is the **multiplicity of a point** $p$ on the curve $f = 0$, and $f_m$ is the *lowest part* of $f$ at $p$. If $m \ge 1$, then $f_m$ is a product of $m$ linear forms $\ell_1, \dots, \ell_m$. Each line $\ell_i(x - a, y - b) = 0$ is a **tangent line to a curve**, here to $f = 0$ at $p$. The number of the $\ell_i$ that define this line is the *multiplicity of the tangent line*.

Let $F$ be a nonzero form in $k[x, y, z]$ and $p \in \mathbb{P}^2$. Then $m_p(F)$ and the tangent lines of $F$ at $p$ are those of a dehomogenization of $F$ in an affine part that contains $p$.
:::

::: lean def:pcrv-multiplicity
:::

The factorization of $f_m$ exists because $k$ is algebraically closed (@prop:pvar-line-hypersurface). The definition holds for every nonzero $f$, also with repeated factors. We have $m_p(f) = 0$ exactly when $f(p) \ne 0$. The second part needs a proof, since $p$ lies in more than one affine part (@prop:pcrv-invariant).

A point with $m_p(F) = 1$, $2$, $3$ is called a *simple*, a *double*, a *triple* point. A simple point has one tangent line.

::: definition def:pcrv-ordinary (Ordinary multiple point)
Let $m \ge 2$. A point $p$ with $m_p(F) = m$ is an **ordinary multiple point** of $F$ if $F$ has $m$ different tangent lines at $p$. An ordinary double point is also called a *node*.
:::

::: lean def:pcrv-ordinary
:::

::: example ex:pcrv-lemniscate (The lemniscate)
Let $\operatorname{char} k \ne 2$ and $f = (x^2 + y^2)^2 - x^2 + y^2$. The lowest part at the origin is $y^2 - x^2 = (y - x)(y + x)$. So the origin is a node with the tangents $y = x$ and $y = -x$.

On the line $z = 0$ of $F = (x^2 + y^2)^2 - x^2z^2 + y^2z^2$ we have $x^2 + y^2 = 0$. In the affine part $x = 1$ put $y = i + u$ with $i^2 = -1$. Then $1 + y^2 = 2iu + u^2$, and the lowest part is $-4u^2 - 2z^2$. So $[1 : i : 0]$ is a node too, and in the same way $[1 : -i : 0]$. The real picture shows one node out of three.
:::

::: example ex:pcrv-trefoil (Three tangents)
Let $\operatorname{char} k \ne 2, 3$ and $f = (x^2 + y^2)^2 + 3x^2y - y^3$. The lowest part at the origin is
$$ 3x^2y - y^3 = y\,(\sqrt{3}\,x - y)(\sqrt{3}\,x + y) . $$
The origin is an ordinary triple point with the tangents $y = 0$, $y = \sqrt{3}\,x$ and $y = -\sqrt{3}\,x$ (@fig:pcrv-trefoil).
:::

::: figure fig:pcrv-trefoil {fig=g7-pcrv-trefoil width=0.55}
The curve $(x^2 + y^2)^2 + 3x^2y = y^3$ and its three tangent lines at the triple point.
:::

## Independence of the coordinates

::: proposition prop:pcrv-invariant (Multiplicity and coordinates) {lean="none: the Lean files state the multiplicity in one affine piece, but the independence of the piece and of the coordinates needs the multiplicity under linear changes of variables, which Mathlib does not have"}
Let $F \in S$ be a nonzero form and $p \in \mathbb{P}^2$.

1. The number $m_p(F)$ and the tangent lines at $p$ with their multiplicities do not depend on the affine part that is used to compute them.
2. Let $T$ be a change of coordinates of $\mathbb{P}^2$, given by a matrix $A$. Then $m_p(F \circ A) = m_{T(p)}(F)$, and $T$ carries the tangent lines of $F \circ A$ at $p$ to the tangent lines of $F$ at $T(p)$, with their multiplicities.
3. Let $f \in k[x, y]$ be nonzero with lowest part $f_m$ at the origin. Let $X, Y \in k[[x, y]]$ be power series without constant term whose linear parts $X_1, Y_1$ are linearly independent. Then the lowest part of the power series $f(X, Y)$ is $f_m(X_1, Y_1)$. In particular $f(X, Y)$ has order $m$.
:::

::: proof
We prove the first two parts here and leave the third to @exr:pcrv-invariant.

Let $p = [a]$ with $a \in k^3$. We describe an affine part with coordinates in which $p$ is the origin by a plane $W \subset k^3$ through $0$ with $a \notin W$ and a basis of $W$. The vector $w \in W$ stands for the point $[a + w]$. The dehomogenization is the polynomial function $w \mapsto F(a + w)$ on $W$. Let $f_m$ be its lowest part.

Another vector for $p$ is $\mu a$ with $\mu \ne 0$. Let $d$ be the degree of $F$. Then $F(\mu a + w) = \mu^d F(a + \mu^{-1}w)$, so the lowest part $f_m$ is only multiplied by the constant $\mu^{d - m}$. The multiplicity and the tangent lines stay the same, and we may use one $a$ for all affine parts.

Take a second plane $W'$ with $a \notin W'$. Since $k^3 = W \oplus ka$, each $w' \in W'$ is $w' = \varphi(w') + \lambda(w')a$ with linear maps $\varphi : W' \to W$ and $\lambda : W' \to k$. The map $\varphi$ is injective because $a \notin W'$, so it is an isomorphism. Then $F(a + w) = \sum_{j = m}^{d} f_j(w)$, and
$$ F(a + w') = F\bigl((1 + \lambda(w'))a + \varphi(w')\bigr) = \sum_{j = m}^{d} (1 + \lambda(w'))^{d - j} f_j(\varphi(w')) . $$ {#eq:pcrv-two-charts}
The last step uses $F(sa + w) = \sum_j s^{d - j} f_j(w)$, which holds because $F$ is a form of degree $d$. The terms of lowest degree on the right of @eq:pcrv-two-charts are $f_m(\varphi(w'))$, and this is not $0$. So the multiplicity is $m$ in both parts. A zero $w'$ of $f_m \circ \varphi$ belongs to the tangent line through $a$ and $w'$. The vectors $a$ and $\varphi(w')$ span the same plane in $k^3$ as $a$ and $w'$. So the tangent lines agree, with their multiplicities.

For the second part, $w \mapsto F(Aa + Aw)$ is the function of $F$ at $T(p) = [Aa]$ on the plane $AW$. In the coordinates that $A$ carries from $W$ to $AW$, it is the same polynomial as the function of $F \circ A$ at $p$ on $W$.
:::

The local ring gives a second proof that the multiplicity does not depend on coordinates.

::: proposition prop:pcrv-local-ring (The multiplicity of the local ring) {lean="none: Mathlib has no Hilbert-Samuel multiplicity of a local ring, so the multiplicity e(A) has no statement there"}
Let $f \in k[x, y]$ be nonzero with $f(p) = 0$. Then $m_p(f)$ is the multiplicity $e(A)$ of the local ring $A = \mathcal{O}_{\mathbb{A}^2, p}/(f)$. If $f$ has no repeated factors, then $A$ is the local ring of the variety $V(f)$ at $p$.
:::

::: proof
Move $p$ to the origin. By @prop:mrat-local-ring $\mathcal{O}_{\mathbb{A}^2, p}$ is $R = k[x, y]_{(x, y)}$, and the first claim is @prop:hsam-plane-curve for two variables. If $f$ has no repeated factors, then $I(V(f)) = (f)$, so $k[V(f)] = k[x, y]/(f)$, and localization at the point gives $R/(f)$.
:::

By @lem:hsam-lowest-form the associated graded ring of $A$ is $k[x, y]/(f_m)$. So the local ring also knows the tangent lines.

::: proposition prop:pcrv-simple (Simple and smooth points) {lean="none: Mathlib has no local ring of a plane curve at a point and no components through a point, so the equivalence of the three conditions has no statement there"}
Let $F$ be a curve of degree $d$ and $p \in V(F)$. The following are equivalent.

1. $m_p(F) = 1$.
2. Not all of $\partial F/\partial x$, $\partial F/\partial y$, $\partial F/\partial z$ vanish at $p$.
3. $p$ lies on only one component, this component is not repeated, and $p$ is a smooth point of the variety $V(F)$.
:::

::: proof
We may assume $p = [a : b : 1]$. Let $f = F(x, y, 1)$. The linear part of $f$ at $p$ has the coefficients $\partial f/\partial x$ and $\partial f/\partial y$ at $(a, b)$. These are the values of $\partial F/\partial x$ and $\partial F/\partial y$ at $(a, b, 1)$. If both are $0$, then Euler's identity $x\,\partial F/\partial x + y\,\partial F/\partial y + z\,\partial F/\partial z = dF$ and $F(p) = 0$ give $\partial F/\partial z = 0$ at $p$. So 1 and 2 are equivalent.

Multiplicities add, $m_p(GH) = m_p(G) + m_p(H)$, because the product of the lowest parts is not $0$ (@exr:pcrv-product). So 1 holds exactly when one irreducible factor $F_i$ has multiplicity $1$ at $p$, its exponent is $1$, and no other factor vanishes at $p$. Then near $p$ the variety $V(F)$ is $V(F_i)$, and its ideal is generated by $F_i$. It is smooth at $p$ exactly when the linear part of $F_i$ is not $0$, by @def:tspc-smooth, since $\dim V(F_i) = 1$.
:::

We call $p$ a *smooth point of the curve* $F$ if $m_p(F) = 1$, and a *singular point* if $m_p(F) \ge 2$. A curve is *smooth* if all its points are smooth. So all points of a repeated component are singular. At a smooth point the tangent line is the projective tangent space of $V(F)$ from @def:tspc-projective.

## A program

::: algorithm alg:pcrv-multiplicity (Multiplicity and lowest part)
*Input:* the coefficients of a nonzero $f \in k[x, y]$ and a point $(a, b)$. *Output:* the multiplicity $m$ and the lowest part $f_m$.

1. Compute the coefficients of $f(a + x, b + y)$.
2. For $m = 0, 1, 2, \dots$ look at the coefficients of $x^iy^{m - i}$ for $0 \le i \le m$. Stop at the first $m$ for which one of them is not $0$.
:::

```go file=examples/G7/curves/curves.go region=multiplicity
g := f.Shift(a, b, p) // f(a + x, b + y)
for m := 0; ; m++ {
    low := make([]int, m+1) // low[i] is the coefficient of x^i y^(m-i)
    found := false
    for i := range low {
        low[i] = g.at(i, m-i)
        found = found || low[i] != 0
    }
    if found {
        return m, low
    }
}
```

The program works over $\mathbb{F}_p$. For the curve of @ex:pcrv-trefoil over $\mathbb{F}_{11}$ it returns $m = 3$ and the coefficients of $3x^2y - y^3$. Here $5^2 = 3$, so the tangent lines have the slopes $0$, $5$ and $6$.

::: check chk:pcrv-multiplicity
1. Find the multiplicity and the tangent lines of $x^2y^2 + x^3 - xy^2$ at the origin, where $\operatorname{char} k \ne 2$. Is the origin an ordinary triple point?
2. What is $m_p(L^3)$ for a line $L$ and a point $p$ on it? Which tangent lines does the curve $L^3$ have at $p$?
3. Show that a curve of degree $d$ has $m_p(F) \le d$ at every point. When is $m_p(F) = d$?
:::
