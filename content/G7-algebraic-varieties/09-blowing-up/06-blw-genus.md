---
title: The genus of a singular curve
---

## Corrections to a formula

A smooth plane curve of degree $d$ has the genus $(d - 1)(d - 2)/2$ (@thm:cdiv-plane-genus).

::: definition def:blw-genus (Geometric genus) {lean="none: Mathlib has no smooth projective model of a plane curve with its genus, so the geometric genus has no statement there"}
The **geometric genus of a plane curve** that is irreducible is the genus of its smooth projective model.
:::

Each singular point lowers the genus, by an amount that the infinitely near points determine.

::: theorem thm:blw-genus (Genus of a singular plane curve) {lean="none: Mathlib has no geometric genus of a plane curve and no infinitely near points, so this genus formula has no statement there"}
Let $\operatorname{char} k = 0$, and let $F$ be an irreducible curve of degree $d$ in $\mathbb{P}^2$. Its geometric genus is
$$ g = \frac{(d - 1)(d - 2)}{2} - \sum_q \frac{m_q(m_q - 1)}{2} , $$ {#eq:blw-genus}
where $q$ runs through the singular points of $F$ and their infinitely near points, and $m_q = m_q(F)$.
:::

By @thm:blw-resolution the sum is $\sum_p\delta(p)$ over the singular points $p$.

::: proof
For $d = 1$ the curve is a line and $g = 0$. Let $d \ge 2$, and let $\nu : C' \to V(F)$ be the resolution. We choose the coordinates such that no singular point lies on the line $z = 0$. Let $f = F(x, y, 1)$. Since $F$ is irreducible of degree at least $2$ and $\operatorname{char} k = 0$, the derivatives $f_x$ and $f_y$ are not $0$ on the curve. So
$$ \omega = \frac{dx}{f_y} = -\frac{dy}{f_x} $$
is a nonzero rational differential on $C'$. We compute the degree of its divisor.

*Smooth points.* The proof of @prop:cdiv-plane-differentials uses only that the point in question is smooth on $F$. So $\omega$ has order $0$ at the smooth points in the affine plane. At a point $P$ with $z = 0$ its order is $(d - 3)i_P(F, z)$. By Bézout's theorem these orders have the sum $(d - 3)d$.

*Two rules.* Let $h$ be an irreducible equation of the curve in some plane with coordinates $x, y$, and write $\omega_h = dx/h_y = -dy/h_x$. An affine change of the coordinates multiplies $\omega_h$ by a constant: if $x = \alpha x' + \beta y'$ and $y = \gamma x' + \varepsilon y'$ with the determinant $D$, then
$$ D\,dx' = \varepsilon\,dx - \beta\,dy = (\varepsilon h_y + \beta h_x)\,\omega_h = h_{y'}\,\omega_h . $$
Now let the origin have multiplicity $m$, and let $h(x, xy_1) = x^mh_1(x, y_1)$. The derivative in $y_1$ gives $xh_y = x^m(h_1)_{y_1}$, and so
$$ \omega_h = \frac{dx}{h_y} = x^{-(m - 1)}\,\frac{dx}{(h_1)_{y_1}} = x^{-(m - 1)}\,\omega_{h_1} . $$ {#eq:blw-omega}

*Singular points.* Let $p$ be a singular point. We blow up $p$ and then the singular points $q$ over it, until the curve is smooth. At each $q$ we choose the coordinates such that $x_q = 0$ is no tangent line. At a point $P$ of $C'$ over $p$ the last differential has order $0$. So by @eq:blw-omega
$$ \operatorname{ord}_P\omega = -\sum_q (m_q - 1)\operatorname{ord}_Px_q , $$
where $q$ runs through the points of the chain below $P$ that were blown up. Now take the sum over all $P$ over $p$. By part 4 of @lem:blw-ring, used for $q$ and all later points, $\sum_P\operatorname{ord}_Px_q$ is the dimension of $\mathcal{O}_q/x_q\mathcal{O}_q$. This dimension is $m_q$, because $x_q = 0$ is no tangent line at $q$. So the points over $p$ contribute $-\sum_q m_q(m_q - 1)$.

*The degree.* In characteristic $0$ the divisor of $\omega$ is a canonical divisor (@prop:cdiv-canonical), and its degree is $2g - 2$ (@cor:cdiv-canonical-degree). Hence
$$ 2g - 2 = d(d - 3) - \sum_q m_q(m_q - 1) , $$
and $d(d - 3) + 2 = (d - 1)(d - 2)$ gives the formula.
:::

Characteristic $0$ is used for the derivatives and for the last step. A curve of genus $0$ is isomorphic to $\mathbb{P}^1$ (@prop:cdiv-low-genus). So $F$ is rational exactly when the sum in @eq:blw-genus is $(d - 1)(d - 2)/2$.

::: example ex:blw-genus (Three curves)
Let $\operatorname{char} k = 0$. The first two curves are irreducible, because $x^5$ and $x^5 - 1$ are not squares in $k(x)$.

1. $y^2z^3 = x^5$. At $[0 : 0 : 1]$ the equation is $y^2 = x^5$, with the multiplicities $2, 2$ and then $1$. At $[0 : 1 : 0]$ it is $z^3 = x^5$. This is the triple point of @ex:blw-e8, with the multiplicities $3, 2$ and then $1$ (@fig:blw-near). So $g = 6 - (1 + 1 + 3 + 1) = 0$. Indeed $t \mapsto [t^2 : t^5 : 1]$ describes the curve.
2. $y^2z^3 = x^5 - z^5$. The affine curve $y^2 = x^5 - 1$ is smooth. At $[0 : 1 : 0]$ we have $z^3 = x^5 - z^5$. The tangent line is $z = 0$, and $z = xz_1$ gives $z_1^3 = x^2 - x^2z_1^5$, a double point with the lowest part $-x^2$. The next step gives a smooth point. So $g = 6 - (3 + 1) = 2$.
3. $x^2y^2 + y^2z^2 + z^2x^2 = 0$. As a polynomial in $z$ this is $(x^2 + y^2)z^2 + x^2y^2$. It is irreducible, because $-(x^2 + y^2)$ is not a square in $k(x, y)$. The point $[0 : 0 : 1]$ has the lowest part $x^2 + y^2$, so it is a node, and by symmetry the other two coordinate points are nodes too. So $g \le 3 - 3 = 0$, and there are no other singular points.
:::

::: figure fig:blw-near {fig=g7-blw-near width=0.85}
The points of the curve $y^2z^3 = x^5$ that are singular, and their infinitely near points. The number in each circle is the multiplicity $m$, and the number above it is $m(m - 1)/2$. The sum is $6 = (5 - 1)(5 - 2)/2$.
:::

## The computation

The tree in @fig:blw-near can be computed. A simple root of $f_m(1, y_1)$ gives a smooth point (@prop:blw-strict), so only the multiple roots matter.

::: algorithm alg:blw-resolve (Multiplicities of the infinitely near points)
*Input:* $f \in k[x, y]$ without repeated factors, $f(0, 0) = 0$. *Output:* the multiplicity $m$ of the origin, and the same data for each infinitely near point that can be singular.

1. Find the multiplicity $m$ and the lowest part $f_m$. If $m = 1$, stop.
2. For each multiple root $c$ of $f_m(1, y_1)$ divide $f(x, x(c + v))$ by $x^m$, and apply the algorithm to the result, a polynomial in $x$ and $v$.
3. If $x^2$ divides $f_m$, divide $f(x_1y, y)$ by $y^m$, and apply the algorithm to the result.
:::

```go file=examples/G7/blowup/blowup.go region=resolve
m, low := f.Lowest()
node := &Node{Mult: m}
if m <= 1 {
    return node, nil
}
roots, err := low.MultipleRoots() // directions y = cx
if err != nil {
    return nil, err
}
for _, c := range roots {
    next, err := Resolve(f.Chart(c, m))
    if err != nil {
        return nil, err
    }
    node.Near = append(node.Near, next)
}
if low.VerticalOrder() >= 2 { // the direction x = 0
    next, err := Resolve(f.Swap().Chart(new(big.Rat), m))
    if err != nil {
        return nil, err
    }
    node.Near = append(node.Near, next)
}
return node, nil
```

The process stops by @thm:blw-resolution. The program works with rational numbers and stops with an error if a multiple root is not rational.

::: algorithm alg:blw-genus (Genus of an irreducible plane curve)
*Input:* an irreducible form $F$ of degree $d$ over a field of characteristic $0$, and the list of its singular points. *Output:* the geometric genus.

1. Start with $g = (d - 1)(d - 2)/2$.
2. For each singular point move it to the origin of an affine plane, and apply @alg:blw-resolve.
3. For each multiplicity $m$ in the result subtract $m(m - 1)/2$ from $g$.
:::

::: check chk:blw-genus
1. In all three questions let $\operatorname{char} k = 0$. An irreducible quartic has a point of type $A_3$ and no other singular point. What is its geometric genus?
2. Why can an irreducible quartic not have a triple point and a double point? Give two reasons.
3. Find the geometric genus of $y^2z = x^3$ with @eq:blw-genus.
:::
