---
title: Divisors and degree
---

## Divisors

We write all zeros and poles of a function in one formal sum.

::: definition def:cdiv-divisor (Divisor, degree, divisor of a function)
A **divisor on a curve** $C$ is a finite formal sum $D = \sum_p n_p \, p$ of points of $C$ with integers $n_p$. The *degree* of $D$ is $\deg D = \sum_p n_p$. The divisor $D$ is *effective* if all $n_p \ge 0$. We write $D \ge E$ if $D - E$ is effective. The *divisor of a function* $f \in k(C)$, $f \ne 0$, is
$$ \operatorname{div} f = \sum_{p \in C} (\operatorname{ord}_p f) \, p . $$ {#eq:cdiv-div}
A divisor of this form is *principal*.
:::

::: lean def:cdiv-divisor
:::

The sum in @eq:cdiv-div is finite by @lem:cdiv-finite. The divisors form a free abelian group with the points as a basis, and the degree is a homomorphism to $\mathbb{Z}$. We write $n_p(D)$ for the coefficient of $p$ in $D$. For points of $\mathbb{P}^1$ that are given by numbers we use brackets: $2[0] - [\infty]$ is a divisor on the line, not a number. By @eq:cdiv-order-rules
$$ \operatorname{div}(fg) = \operatorname{div} f + \operatorname{div} g , \qquad \operatorname{div}(1/f) = -\operatorname{div} f . $$ {#eq:cdiv-div-product}
If $\operatorname{div} f \ge 0$, then $f$ is regular everywhere, so $f$ is constant (@cor:mrat-constant). Hence two functions with the same divisor differ by a constant factor.

::: example ex:cdiv-cubic-divisors (Divisors on the cubic)
On $y^2 = x^3 - x$ with $\operatorname{char} k \ne 2$, @ex:cdiv-cubic-orders gives
$$ \operatorname{div} x = 2 \, (0, 0) - 2 \, O , \qquad \operatorname{div} y = (0, 0) + (1, 0) + (-1, 0) - 3 \, O . $$ {#eq:cdiv-cubic-divisors}
There are no other zeros, since $x = 0$ only at $(0, 0)$ and $y = 0$ only at three points.
:::

## The degree of a morphism

Let $\varphi : C \to C'$ be a morphism of curves that is not constant. It is surjective, and $\varphi^*$ makes $k(C)$ an extension of $k(C')$ (@cor:cdiv-fields). Both fields are finitely generated with transcendence degree $1$ over $k$, so this extension is finite.

::: definition def:cdiv-morphism-degree (Degree and ramification index) {lean="none: Mathlib has no morphisms of smooth projective curves with pullbacks of functions, so their degree and ramification indices have no statement there"}
The **degree of a morphism of curves** $\varphi : C \to C'$ that is not constant is $\deg \varphi = [k(C) : \varphi^*k(C')]$. The *ramification index* of $\varphi$ at $p \in C$ is $e_p = \operatorname{ord}_p(\varphi^*u)$, where $u$ is a uniformizer at $\varphi(p)$. If $e_p > 1$, then $\varphi$ is *ramified* at $p$, and $\varphi(p)$ is a *branch point*.
:::

The number $e_p$ does not depend on $u$, since $\varphi^*$ maps units of $\mathcal{O}_{C',\varphi(p)}$ to units of $\mathcal{O}_{C,p}$. We have $e_p \ge 1$, and
$$ \operatorname{ord}_p(\varphi^*f) = e_p \cdot \operatorname{ord}_{\varphi(p)} f \qquad \text{for } f \in k(C') . $$ {#eq:cdiv-order-pullback}

Look at the polynomial $t^3 - 3t$ as a morphism $\mathbb{P}^1 \to \mathbb{P}^1$ in @fig:cdiv-fibres. A fibre has three points in general. Over $2$ and over $\infty$ there are fewer points, but the ramification indices still add up to $3$.

::: figure fig:cdiv-fibres {fig=g7-cdiv-fibres width=0.85}
Four fibres of $\varphi(t) = t^3 - 3t$, with $\operatorname{char} k \ne 2, 3$. The large numbers are the ramification indices, and the small ones are the values of $t$. For example $t^3 - 3t - 2 = (t + 1)^2(t - 2)$. Every fibre has the sum $3$.
:::

::: theorem thm:cdiv-degree (Points in the fibres) {lean="none: Mathlib has the fundamental identity for Dedekind domains, but not for morphisms of smooth projective curves with the points of a fibre"}
Let $\varphi : C \to C'$ be a nonconstant morphism of smooth projective curves. For every $q \in C'$
$$ \sum_{p \in \varphi^{-1}(q)} e_p = \deg \varphi . $$ {#eq:cdiv-fibre-sum}
:::

::: proof
Let $n = \deg\varphi$, and let us identify $k(C')$ with its image in $k(C)$. Each fibre is a closed set and not all of $C$, so it is finite. By @prop:vdim-finite-fibres the morphism $\varphi$ is finite. So $q$ has an affine open neighbourhood $V$ such that $\varphi^{-1}(V)$ is affine and $B = k[\varphi^{-1}(V)]$ is a finitely generated module over $A = k[V]$.

*Localization.* Let $S \subseteq A$ be the set of the functions with $s(q) \ne 0$. Then $S^{-1}A = \mathcal{O}_{C',q}$ is a discrete valuation ring with uniformizer $u$. The ring $B_q = S^{-1}B$ is a finitely generated module over it, without torsion, since it lies in the field $k(C)$. So it is free (A4, @cor:snf-torsion-free). Let $r$ be its rank. If we invert $u$, we get a domain of dimension $r$ over the field $k(C')$. This domain is a field, and its field of fractions is $k(C)$. So it is $k(C)$, and $r = n$. Since $\mathcal{O}_{C',q}/(u) = k$,
$$ \dim_k B_q/uB_q = n . $$ {#eq:cdiv-fibre-dimension}

*The maximal ideals.* The maximal ideals of $B$ belong to the points $p$ of $\varphi^{-1}(V)$. The ideal of $p$ meets $\varphi^*(S)$ if and only if $\varphi(p) \ne q$. So the maximal ideals of $B_q$ belong to the points $p_1, \dots, p_s$ of the fibre $\varphi^{-1}(q)$, and the localization at the ideal $\mathfrak{m}_i$ of $p_i$ is $\mathcal{O}_{C,p_i}$. These are discrete valuation rings. So $B_q$ is a Dedekind domain (A7, @prop:dede-local), and
$$ uB_q = \mathfrak{m}_1^{e_1} \cdots \mathfrak{m}_s^{e_s} \quad \text{with } e_i = \operatorname{ord}_{p_i}(u) = e_{p_i} $$ {#eq:cdiv-fibre-ideal}
(A7, @thm:dede-factorization). By the Chinese remainder theorem (A4, @thm:rcrt-crt) $B_q/uB_q$ is the product of the rings $B_q/\mathfrak{m}_i^{e_i}$. Each of them is $\mathcal{O}_{C,p_i}/(t_i^{e_i})$ with a uniformizer $t_i$ at $p_i$. It has the basis $1, t_i, \dots, t_i^{e_i - 1}$ over $k$. So $\dim_k B_q/uB_q = e_1 + \dots + e_s$, and @eq:cdiv-fibre-dimension gives the claim.
:::

In the theorem $k(C)$ need not be separable over $k(C')$.

::: example ex:cdiv-frobenius (The Frobenius map)
Let $\operatorname{char} k = p > 0$, and let $\varphi : \mathbb{P}^1 \to \mathbb{P}^1$ be $t \mapsto t^p$. Then $\varphi^*k(t) = k(t^p)$, and $\deg\varphi = p$. An element of $k$ has exactly one $p$-th root, so $\varphi$ is bijective. Since $t^p - a^p = (t - a)^p$, each ramification index is $p$. So every fibre is one point that counts $p$ times. The map $\varphi$ is a bijective morphism that is no isomorphism.
:::

::: corollary cor:cdiv-degree-zero (As many zeros as poles) {lean="none: Mathlib has no morphism to P^1 from a function on a curve, so the count of zeros and poles by [k(C) : k(f)] has no statement there"}
Let $f \in k(C)$ be not constant. The number of zeros of $f$ and the number of poles of $f$, counted with their orders, are both equal to $[k(C) : k(f)]$. For every nonzero $f \in k(C)$ we have $\deg \operatorname{div} f = 0$.
:::

::: proof
Consider $f$ as a morphism $C \to \mathbb{P}^1$ (@prop:cdiv-extend). It has degree $[k(C) : k(f)]$. The coordinate $t$ of the line is a uniformizer at $0$, and its pullback is $f$. So at a zero $p$ of $f$ we have $e_p = \operatorname{ord}_p f$. At a pole we have $e_p = \operatorname{ord}_p(1/f) = -\operatorname{ord}_p f$. We apply @thm:cdiv-degree to the fibres of $0$ and $\infty$.
:::

::: corollary cor:cdiv-one-pole (One simple pole) {lean="none: Mathlib has no morphism to P^1 from a function on a curve and no degree of morphisms of curves, so this corollary has no statement there"}
If some $f \in k(C)$ has exactly one pole and this pole has order $1$, then $f : C \to \mathbb{P}^1$ is an isomorphism.
:::

::: proof
The degree of $f$ is $1$ by @cor:cdiv-degree-zero. So $k(C) = k(f)$, and $f$ is an isomorphism by @cor:cdiv-fields.
:::

This answers the opening question at every point of the cubic. For $\operatorname{char} k \ne 2$ the curve $y^2 = x^3 - x$ is not rational (@prop:mrat-cubic-not-rational). So no function on it has one simple pole and no other pole.

## Divisors of lines and of forms

Let $C \subseteq \mathbb{P}^n$, and let $G$ be a form of degree $e$ that does not vanish on all of $C$. At $p \in C$ we choose a linear form $L$ with $L(p) \ne 0$ and put $\operatorname{ord}_p G = \operatorname{ord}_p(G/L^e)$. This does not depend on $L$. For a smooth plane curve both the order of a function and the order of a form are those of Chapter 6 (@def:pcrv-order). The *divisor of a form* is $\operatorname{div} G = \sum_p (\operatorname{ord}_p G) \, p$. It is effective. If $G$ and $G'$ have the same degree, then
$$ \operatorname{div} G - \operatorname{div} G' = \operatorname{div}(G/G') . $$ {#eq:cdiv-form-quotient}
So the degree of $\operatorname{div} G$ depends only on $e$. We write $H$ for the divisor of a linear form and call it a *hyperplane section*, or a line section if $n = 2$. Then $\deg \operatorname{div} G = e \cdot \deg H$. For a smooth plane curve $C = V(F)$ of degree $d$ the order of $G$ at $p$ is the intersection number $i_p(F, G)$ (@prop:bzt-order). The theorem of Bézout (@thm:bzt-bezout) gives $\deg \operatorname{div} G = de$. In particular a line section of a smooth plane curve has degree $d$. In @fig:cdiv-divisor-line this gives the divisors of two functions.

::: figure fig:cdiv-divisor-line {fig=g7-cdiv-divisor-line width=0.95}
Three lines on the cubic $y^2 = x^3 - x$. The line $L$ meets it in $p$, $q$ and $r$. The line $T$ is the tangent at $p$, and it meets the curve again in $s$. The vertical line $M$ goes through $r$, $r'$ and the point $O$ at infinity. So $\operatorname{div}(L/M) = p + q - r' - O$ and $\operatorname{div}(T/L) = p + s - q - r$.
:::

On this cubic the line at infinity gives $3O$. So the affine equation $\lambda(x, y) = 0$ of a line through $p$, $q$ and $r$ is a function with
$$ \operatorname{div} \lambda = p + q + r - 3 \, O . $$ {#eq:cdiv-three-points}

## Classes of divisors

::: definition def:cdiv-class-group (Linear equivalence, class group)
Two divisors $D$ and $E$ on $C$ are *linearly equivalent*, $D \sim E$, if $D - E$ is principal. The **divisor class group of a curve** $C$ is the group $\operatorname{Cl}(C)$ of all divisors modulo the principal divisors. The classes of degree $0$ form the subgroup $\operatorname{Cl}^0(C)$.
:::

::: lean def:cdiv-class-group
:::

By @cor:cdiv-degree-zero equivalent divisors have the same degree. So the degree is a surjective homomorphism $\operatorname{Cl}(C) \to \mathbb{Z}$ with kernel $\operatorname{Cl}^0(C)$. By @eq:cdiv-form-quotient all hyperplane sections of $C \subseteq \mathbb{P}^n$ are in one class, and $\operatorname{div} G \sim eH$ for a form of degree $e$.

::: proposition prop:cdiv-line-classes (Classes on the line) {lean="none: Mathlib has no isomorphisms of smooth projective curves with P^1 and no degree map on the class group of P^1 as a curve"}
For a smooth projective curve $C$ we have $\operatorname{Cl}^0(C) = 0$ if and only if $C \cong \mathbb{P}^1$. So $\deg : \operatorname{Cl}(\mathbb{P}^1) \to \mathbb{Z}$ is an isomorphism.
:::

::: proof
By Section 8.1 every divisor of degree $0$ on $\mathbb{P}^1$ is principal. Conversely, let $\operatorname{Cl}^0(C) = 0$, and let $p \ne q$ be points of $C$. Then $q - p = \operatorname{div} f$ for some $f$. This function has one pole, of order $1$, and we apply @cor:cdiv-one-pole.
:::

On a smooth cubic the elements of $\operatorname{Cl}^0(C)$ correspond to the points (@exr:cdiv-cubic-classes).

A nonconstant morphism $\varphi : C \to C'$ also moves divisors. For a point $q \in C'$ let $\varphi^*q = \sum_{p \in \varphi^{-1}(q)} e_p \, p$, and extend this to all divisors by linearity. By @thm:cdiv-degree and @eq:cdiv-order-pullback
$$ \deg \varphi^*D = \deg\varphi \cdot \deg D , \qquad \varphi^*\operatorname{div} f = \operatorname{div} \varphi^*f . $$ {#eq:cdiv-pullback}
So $\varphi^*$ is a homomorphism $\operatorname{Cl}(C') \to \operatorname{Cl}(C)$.

## Computing a divisor

Let $C$ be the smooth model of $y^2 = h(x)$ over $k = \overline{\mathbb{F}}_p$, where $p$ is odd, $h$ has coefficients in $\mathbb{F}_p$, odd degree $e$, and only simple roots. A function without poles in the affine part is $f = A(x) + B(x)y$. Its *norm* is the polynomial
$$ N = (A + By)(A - By) = A^2 - B^2h . $$ {#eq:cdiv-norm}
The map $(x, y) \mapsto (x, -y)$ changes $f$ to $A - By$. So for each $a \in k$ the order of $N$ at $x = a$ is the sum of the orders of $f$ at the points with $x = a$. The polynomials $A$ and $B$ have coefficients in $\mathbb{F}_p$ here. The algorithm finds the orders at the points with coordinates in $\mathbb{F}_p$, and it adds up the orders at all other points.

::: algorithm alg:cdiv-divisor (Divisor of a function on $y^2 = h(x)$)
Input: $h$, and a nonzero function $f = A(x) + B(x)y$ with coefficients in $\mathbb{F}_p$. Output: the order of $f$ at $O$ and at each point with coordinates in $\mathbb{F}_p$, and the sum of its orders at the other points.

1. Put $\operatorname{ord}_O f = -\max(2\deg A, \ 2\deg B + e)$, without the term of a zero polynomial.
2. For a point $(a, 0)$ let $m$ and $n$ be the orders of $A$ and $B$ at $a$. The order of $f$ is $\min(2m, 2n + 1)$.
3. For a point $(a, b)$ with $b \ne 0$ take out the largest common power: $A = (x - a)^rA_1$ and $B = (x - a)^rB_1$. If $A_1(a) + B_1(a)b \ne 0$, then the order is $r$. Otherwise it is $r$ plus the order of $A_1^2 - B_1^2h$ at $a$.
4. The sum of the other orders is $\deg N$ minus the orders of $N$ at those $a \in \mathbb{F}_p$ for which $h(a)$ is a square in $\mathbb{F}_p$.
:::

```go file=examples/G7/divisors/divisors.go region=divisor
// Div returns the divisor of f, not 0.
func (c Curve) Div(f Func) Divisor {
    d := Divisor{Orders: map[Point]int{}, AtO: 2 - 2*len(f.A)} // the degree of A is len(f.A)-1
    if len(f.B) > 0 {
        d.AtO = min(d.AtO, 3-2*len(f.B)-len(c.H))
    }
    norm := c.Norm(f)
    for x := 0; x < c.P; x++ {
        var n int
        n, norm = c.split(norm, x)
        if points := c.Over(x); len(points) == 0 {
            d.Rest += n
        } else {
            for _, q := range points {
                if o := c.Order(f, q); o != 0 {
                    d.Orders[q] = o
                }
            }
        }
    }
    d.Rest += len(norm) - 1 // zeros over x outside F_p
    return d
}
```

Step 1 is @eq:cdiv-hyperelliptic-orders: the two pole orders are different, one even and one odd. In step 2 the function $y$ is a uniformizer, and $x - a$ has order $2$. So the two terms again have orders of different parity. In step 3 the function $x - a$ is a uniformizer. If $f_1 = A_1 + B_1y$ is $0$ at $(a, b)$, then $A_1 - B_1y$ is not $0$ there. Otherwise $A_1(a) = 0$ and $2bB_1(a) = 0$, and $A_1$ and $B_1$ would have a common root. So $f_1$ has the same order as its norm. The tests check that every divisor has degree $0$, that products give sums, and that lines give @eq:cdiv-three-points.

For $y - x$ on $y^2 = x^3 - x$ over $\mathbb{F}_7$ the program finds order $1$ at $(0, 0)$, order $-3$ at $O$, and the sum $2$ at other points. By hand: $N = x^2 - (x^3 - x) = -x(x^2 - x - 1)$, and $x^2 - x - 1$ has no root in $\mathbb{F}_7$, since its discriminant $5$ is not a square. Its two roots in $\overline{\mathbb{F}}_7$ give the other two points on the line $y = x$.

::: check chk:cdiv-degree
1. The function $x^2$ on $y^2 = x^3 - x$ gives a morphism to $\mathbb{P}^1$. What is its degree, and what are the ramification indices over $0$?
2. Let $p = (a, b)$ and $q = (a, -b)$ be points on $y^2 = x^3 - x$. Show that $p + q \sim 2O$.
3. Can a curve $C$ with $\operatorname{Cl}^0(C) \ne 0$ have a function whose only pole is one point of order $2$?
:::
