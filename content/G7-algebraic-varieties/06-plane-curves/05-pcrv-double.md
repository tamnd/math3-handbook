---
title: Double points
---

## Coordinates given by power series

The node $y^2 = x^2 + x^3$ and the pair of lines $y^2 = x^2$ should have the same singularity at the origin. If $\operatorname{char} k \ne 2$, then $1 + x$ has a square root in $k[[x]]$. With $X = x\sqrt{1 + x}$ the equation of the node becomes $y^2 = X^2$. So we allow power series as coordinates.

Let $M = (x, y)$ be the maximal ideal of $k[[x, y]]$. The units are the power series with a constant term different from $0$. Let $X, Y \in M$ have linearly independent linear parts. Then the substitution $\varphi(g) = g(X, Y)$ is an automorphism of the ring $k[[x, y]]$. Indeed, by @prop:pcrv-invariant, whose third part has the same proof for power series, $\varphi$ keeps the order of every $g$, so it is injective. It is surjective: given $h$ of order at least $j$, a linear combination $g$ of monomials of degree $j$ has $h - \varphi(g) \in M^{j + 1}$, because the linear parts of $X$ and $Y$ are independent. We repeat this and add up the terms $g$. The inverse keeps the order too, so it is also a substitution. We call $\varphi$ a *formal change of coordinates*.

::: definition def:pcrv-equivalent (Formal equivalence)
Let $f$ and $g$ be nonzero polynomials with $f(p) = 0$ and $g(q) = 0$. Move $p$ and $q$ to the origin. The points $p$ of $f$ and $q$ of $g$ are **formally equivalent singularities** if there are a formal change of coordinates $\varphi$ and a unit $u \in k[[x, y]]$ with $\varphi(f) = ug$.
:::

::: lean def:pcrv-equivalent
:::

This is an equivalence relation, since formal changes of coordinates can be composed and inverted. By @prop:pcrv-invariant formally equivalent points have the same multiplicity, and the lowest parts differ by a linear change and a constant factor. So they have equally many tangent lines.

## Completing the square

Let $\operatorname{char} k \ne 2$, and let $f$ have multiplicity $2$ at the origin. In $y^2 + by + c$ the substitution $y = u - b/2$ removes the linear term, and $-b/2$ is the zero of the derivative. We do the same with coefficients in $k[[x]]$.

::: lemma lem:pcrv-square (Completing the square) {lean="none: the solution a of f_y(x, a(x)) = 0 needs the implicit function theorem for formal power series, which Mathlib does not have"}
Let $\operatorname{char} k \ne 2$, and let $f \in k[x, y]$ have multiplicity $2$ at the origin, with a term $cy^2$, $c \ne 0$. There is exactly one $a \in k[[x]]$ with $a(0) = 0$ and $f_y(x, a(x)) = 0$, where $f_y = \partial f/\partial y$. With this $a$,
$$ f(x, a(x) + u) = g(x) + e(x, u)\,u^2 , \qquad g(x) = f(x, a(x)) , $$ {#eq:pcrv-square}
where $g \in k[[x]]$ is $0$ or has order at least $2$, and $e$ is a unit of $k[[x, u]]$.
:::

::: proof
The ring $A = k[[x]]$ is a complete local ring with maximal ideal $(x)$ (@prop:acmp-power-series and @prop:acmp-local). View $f_y$ as a polynomial in $y$ over $A$. Since $f$ has multiplicity $2$, its derivative $f_y$ has no constant term, so $f_y(x, 0) \in (x)$. The derivative of $f_y$ in $y$ has at the origin the value $2c \ne 0$. So @prop:acmp-hensel gives exactly one $a \in A$ with $f_y(x, a) = 0$ and $a \in (x)$.

Expand the polynomial $f(x, a + u) \in A[u]$ in powers of $u$. The constant term is $g = f(x, a)$ and the coefficient of $u$ is $f_y(x, a) = 0$. So @eq:pcrv-square holds with $e \in A[u]$. All terms of $f$ have degree at least $2$, and $a \in (x)$, so $g \in (x^2)$. Modulo $x$ we have $a = 0$, so $f(0, u) = g(0) + e(0, u)u^2$, and the coefficient of $u^2$ gives $e(0, 0) = c$. So $e$ is a unit.
:::

::: theorem thm:pcrv-double-points (Double points) {lean="none: Mathlib has no formal implicit function theorem and no Weierstrass preparation in two variables, which the normal forms of double points need"}
Let $\operatorname{char} k \ne 2$, let $f \in k[x, y]$ be nonzero, and let $p$ be a point with $m_p(f) = 2$.

1. If no repeated factor of $f$ vanishes at $p$, then there is exactly one $n \ge 1$ such that $p$ is formally equivalent to the origin on $y^2 = x^{n + 1}$.
2. If a repeated factor of $f$ vanishes at $p$, then $p$ is formally equivalent to the origin on $y^2 = 0$, and to the origin on none of the curves $y^2 = x^{n + 1}$ with $n \ge 1$.
:::

::: definition def:pcrv-type (The types $A_n$)
In the first case of the theorem $p$ is a **double point of type $A_n$**, or an $A_n$ point of $f$. A point of type $A_2$ is called a *cusp*, and a point of type $A_3$ a *tacnode*.
:::

::: lean def:pcrv-type
:::

@fig:pcrv-double shows the first four types.

::: figure fig:pcrv-double {fig=g7-pcrv-double width=0.95}
The curves $y^2 = x^{n + 1}$ for $n = 1, 2, 3, 4$. For odd $n$ there are two branches, $y = x^{(n + 1)/2}$ and $y = -x^{(n + 1)/2}$. For even $n$ there is one.
:::

::: proof
Move $p$ to the origin. The lowest part $f_2$ is a nonzero quadratic form. After a linear change of coordinates its coefficient at $y^2$ is not $0$. Take $a$, $g$ and $e$ from @lem:pcrv-square.

*Step 1: normal forms.* The substitution of $x$ and $a(x) + y$ is a formal change of coordinates, and it carries $f$ to $g(x) + e(x, y)y^2$. If $g = 0$, this is a unit times $y^2$. If $g \ne 0$, let $n + 1 \ge 2$ be its order and write $g = -wx^{n + 1}$ with a unit $w \in k[[x]]$. Then
$$ g + ey^2 = w\,(s^2y^2 - x^{n + 1}) , \qquad s^2 = \frac{e}{w} . $$ {#eq:pcrv-normal}
The unit $e/w$ has a square root $s$ in $k[[x, y]]$: its constant term has a square root in $k$, and @prop:acmp-hensel lifts this simple root of $T^2 - e/w$, because $2 \ne 0$. The substitution of $x$ and $sy$ is a formal change of coordinates that carries $y^2 - x^{n + 1}$ to $s^2y^2 - x^{n + 1}$. So $p$ is formally equivalent to the origin on $y^2 = x^{n + 1}$.

*Step 2: $n$ is determined.* Let $q = y^2 - x^r$ with $r \ge 2$. We show that $r$ is the largest number $j$ such that
$$ q \in (v^2) + M^j \qquad \text{for some } v \in M \setminus M^2 . $$ {#eq:pcrv-invariant-n}
This number is the same for formally equivalent points, since units and formal changes of coordinates keep the sets $M^j$ and $M \setminus M^2$. For $j = r$ take $v = y$. Now suppose that $q = cv^2 + h$ with $h \in M^{r + 1}$ and any $c \in k[[x, y]]$. The derivative in $y$ is
$$ 2y = v\,(2c\,v_y + c_y\,v) + h_y , \qquad h_y \in M^r . $$
So $y = bv + h'$ with $h' \in M^r$ and some $b$. Since $r \ge 2$, the linear part $y$ of the left side is $b(0)$ times the linear part of $v$. So $b$ is a unit and $v = b^{-1}(y - h')$. Then $v^2 - b^{-2}y^2 \in M^{r + 1}$, because $yh'$ and $h'^2$ lie there. It follows that $y^2 - x^r - cb^{-2}y^2 \in M^{r + 1}$. But the term $x^r$ of the left side cannot cancel. This is a contradiction.

*Step 3: repeated factors.* First let $h$ be a repeated factor of $f$ with $h(p) = 0$, and suppose that $g \ne 0$. By step 1 a formal change of coordinates and multiplication by a unit carry $f$ to $q = y^2 - x^r$ with $r \geq 2$. They carry $h$ to some $H \in M$ with $q = H^2t$. The derivative in $y$ shows that $H$ divides $2y$. So $2y = Hb$. The order of $y$ is $1$ and that of $H$ is at least $1$, so $b$ is a unit. Hence $y^2$ divides $q$, and $y = 0$ gives $x^r = 0$, a contradiction. So $g = 0$, and $p$ is formally equivalent to the origin on $y^2 = 0$. It is not equivalent to the origin on any $y^2 = x^r$: for $y^2$ the condition @eq:pcrv-invariant-n holds for all $j$.

Now suppose that no repeated factor of $f$ vanishes at $p$. We must show $g \ne 0$. Let $f_0$ be the product of the irreducible factors of $f$ that vanish at $p$. Then $f = f_0f_1$ with $f_1(p) \ne 0$, and $f_0$ has no repeated factors. By @prop:pcrv-finite-singular the polynomials $f_0$, $\partial f_0/\partial x$, $\partial f_0/\partial y$ have only finitely many common zeros. Let $J$ be the ideal that they generate. Choose a polynomial $c$ with $c(p) \ne 0$ that vanishes at the common zeros different from $p$. Then $cx$ and $cy$ vanish on $V(J)$. By the Nullstellensatz (@thm:nlst-strong) there is an $N$ with $(cx)^N, (cy)^N \in J$. Since $c$ is a unit of $k[[x, y]]$, $x^N$ and $y^N$ lie in $J\,k[[x, y]]$.

Suppose that $g = 0$. Then step 1 gives $f_0 = tv^2$ with a unit $t$ and an element $v \in M \setminus M^2$. So $v$ divides $f_0$ and its two derivatives, and therefore $x^N$ and $y^N$. A formal change of coordinates carries $y$ to $v$. So $k[[x, y]]/(v)$ is isomorphic to $k[[x, y]]/(y) \cong k[[x]]$, which is a domain. In this domain $x^N$ and $y^N$ are $0$, so $x$ and $y$ are $0$. This means $M = (v)$, but $M/M^2$ has dimension $2$. This contradiction proves $g \neq 0$.
:::

We needed a square root and no other root. So the theorem also holds when the characteristic divides $n + 1$.

## Reading the type

A node is a point of type $A_1$, because the number of tangents is an invariant. For $n \ge 2$ there is one tangent line, and $y^2 = x^{n + 1}$ has the tangent $y = 0$ twice.

::: example ex:pcrv-tacnode (A point of type $A_3$)
Let $\operatorname{char} k \ne 2$ and $f = y^2 - x^4 - x^5$. Here $f_y = 2y$, so $a = 0$ and $g = -x^4(1 + x)$ has order $4$. The origin is a point of type $A_3$, a tacnode. In $k[[x, y]]$ the equation splits into $(y - x^2\sqrt{1 + x})(y + x^2\sqrt{1 + x})$. These are two smooth branches with the same tangent, although $f$ is irreducible in $k[x, y]$.

For the polynomial $f = (y - x^2)^2 + y^3$ of @ex:pcrv-hidden we get $f_y = 2(y - x^2) + 3y^2$. The zero is $a = x^2 - \frac{3}{2}x^4 + \cdots$. Then $g = (a - x^2)^2 + a^3 = x^6 + \cdots$, and the type is $A_5$.
:::

Over $\mathbb{R}$ the unit $e/w$ can be negative, and then it has no square root. So there are two real forms for odd $n$: $y^2 = x^{n + 1}$ and $y^2 = -x^{n + 1}$. The second has an isolated real point, as in @fig:pcrv-real-node.

::: figure fig:pcrv-real-node {fig=g7-pcrv-real-node width=0.8}
The nodes of $y^2 = x^3 + x^2$ and $y^2 = x^3 - x^2$. The tangents of the second are $y = \pm ix$, and the real picture shows only an isolated point. Over $\mathbb{C}$ both points have type $A_1$.
:::

## A program for the type

The lemma is also an algorithm, if we compute modulo $x^N$. Let $\tilde{a} \in (x)$ agree with $a$ modulo $x^j$. Since $f_y(x, y) - f_y(x, a)$ is $y - a$ times a power series with the constant term $2c$, the series $\tilde{a} - f_y(x, \tilde{a})/(2c)$ agrees with $a$ modulo $x^{j + 1}$.

::: algorithm alg:pcrv-double-type (Type of a double point)
*Input:* $f \in k[x, y]$ with multiplicity $2$ at the origin, $\operatorname{char} k \ne 2$, and a number $N \geq 3$. *Output:* the number $n$ if $n + 1 < N$. Otherwise the answer is $0$, which means that $n + 1 \ge N$ or that a repeated factor vanishes at the origin.

1. If the coefficient of $y^2$ is $0$, replace $x$ by $x + ty$ for a $t \in k$ that makes it different from $0$. Let $c$ be this coefficient.
2. Start with $a = 0$ and replace $a$ by $a - f_y(x, a)/(2c)$ modulo $x^N$, in all $N$ times.
3. Compute $g = f(x, a)$ modulo $x^N$. If $g \ne 0$, return $\operatorname{ord}(g) - 1$, and otherwise $0$.
:::

```go file=examples/G7/curves/curves.go region=type
half := inverse(2*f.at(0, 2), p) // f has a term c y^2 with c != 0
fy := f.derivativeY(p)
a := make([]int, prec) // the power series a(x) modulo x^prec
for range prec {
    for i, c := range fy.series(a, p) { // the coefficients of f_y(x, a(x))
        a[i] = mod(a[i]-half*c, p)
    }
}
for i, c := range f.series(a, p) { // the coefficients of f(x, a(x))
    if c != 0 {
        return i - 1
    }
}
return 0
```

For $f = (y - x^2)^2 + y^3$ over $\mathbb{F}_7$ the program finds $a = x^2 + 2x^4 + \cdots$ and the type $A_5$. This agrees with the computation by hand, since $-\frac{3}{2} = 2$ in $\mathbb{F}_7$.

::: check chk:pcrv-double
1. Find the type of the origin on $y^2 = x^2y + x^3$ and on $y^2 = 2x^3y$, where $\operatorname{char} k \ne 2$.
2. Why is the unit $u$ in @def:pcrv-equivalent useful in the proof of the theorem?
3. Let $\operatorname{char} k = 2$. Show that the origin on $xy = 0$ is not formally equivalent to the origin on any curve $y^2 = x^{n + 1}$ with $n \ge 1$. Which step of the proof of the theorem fails?
:::
