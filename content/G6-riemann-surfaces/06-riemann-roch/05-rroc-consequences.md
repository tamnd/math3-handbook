---
title: Consequences
---

The Riemann-Roch theorem has two unknown terms. In many cases one of them is known, and then it gives the other.

## Canonical divisors and large degree

::: proposition prop:rroc-canonical (The canonical divisor) {lean="none: the proof uses the Riemann-Roch theorem, which Mathlib does not have"}
Let $K$ be a canonical divisor on $X$. Then $l(K) = g$ and $\deg K = 2g - 2$. If $g \geq 1$, then $|K|$ is base point free. So for each $p \in X$ there is a holomorphic differential that is not $0$ at $p$.
:::

::: proof
The first statement collects the two checks after @thm:rroc-riemann-roch. Let $g \geq 1$ and $p \in X$. A nonconstant function in $L(p)$ would have exactly one pole, of order $1$, and then $X$ would be $\mathbb{P}^1$ by @cor:brc-simple-pole. So $l(p) = 1$. The theorem for $D = p$ gives $1 - l(K - p) = 2 - g$, so $l(K - p) = g - 1 = l(K) - 1$. This is @eq:divl-base-point-free. By @eq:rroc-omega-dimension it says that $\Omega(p) \neq \Omega(0)$.
:::

::: proposition prop:rroc-large-degree (Large degree) {lean="none: the proof uses the Riemann-Roch theorem, which Mathlib does not have"}
Let $D$ be a divisor on $X$.

1. If $\deg D > 2g - 2$, then $l(D) = \deg D + 1 - g$.
2. If $\deg D \geq 2g$, then $|D|$ is base point free.
3. If $\deg D \geq 2g + 1$, then $l(D - p - q) = l(D) - 2$ for all $p, q \in X$, where $p = q$ is allowed.
:::

::: proof
1. Here $\deg(K - D) < 0$, so $l(K - D) = 0$ by @thm:divl-dimension-bound.
2. By part 1 for $D$ and for $D - p$, $l(D) = \deg D + 1 - g \geq g + 1 \geq 1$ and $l(D - p) = l(D) - 1$. This is @eq:divl-base-point-free.
3. The degree of $D - p - q$ is at least $2g - 1$, so part 1 applies to it and to $D$.
:::

So the sequence $l(np) - (n + 1 - g)$ of Section 6.2 is $0$ for $n \geq 2g - 1$, for every point $p$. The bound $2g - 2$ in part 1 cannot be lowered for $g \geq 1$: $D = K$ has the degree $2g - 2$, and $l(K) = g$ is one more than $\deg K + 1 - g$.

## Genus 0

::: theorem thm:rroc-genus-zero (Surfaces of genus 0) {lean="none: the proof uses the Riemann-Roch theorem and the Riemann sphere as a complex manifold, which Mathlib does not have"}
For a compact Riemann surface $X$ these statements are equivalent.

1. $X$ has genus $0$.
2. There are two different points $p, q \in X$ with $p \sim q$.
3. There is a meromorphic function on $X$ with exactly one pole, of order $1$.
4. $X$ is biholomorphic to $\mathbb{P}^1$.
:::

::: proof
*1 gives 2.* Let $p \neq q$ and $D = p - q$. The degree $0$ is larger than $2g - 2 = -2$, so $l(p - q) = 1$. A nonzero $f \in L(p - q)$ has $\operatorname{div} f + p - q \geq 0$. This effective divisor has degree $0$, so it is $0$, and $p - q = \operatorname{div}(1/f)$. *2 gives 3.* A function with the divisor $q - p$ has its only pole at $p$, of order $1$. *3 gives 4.* This is @cor:brc-simple-pole. *4 gives 1.* A biholomorphic map is a homeomorphism, and $\mathbb{P}^1$ is a sphere.
:::

So the sphere has only one complex structure up to biholomorphic maps. This was a promise of Chapter 1, and Section 4.7 already found it from the inequality.

## Genus 1

On a surface of genus $1$, part 1 of @prop:rroc-large-degree says that $l(D) = \deg D$ for $\deg D \geq 1$, as on a torus. This is enough to find a cubic equation, with no lattice and no $\wp$-function.

::: proposition prop:rroc-genus-one-cubic (Genus 1 and plane cubics) {lean="none: the proof uses the Riemann-Roch theorem and the map of a linear system to projective space, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $1$ and $p \in X$. There are $x \in L(2p)$ and $y \in L(3p)$, with poles of order $2$ and $3$ at $p$, and numbers $A, B \in \mathbb{C}$ with
$$ y^2 = x^3 + A x + B , $$ {#eq:rroc-cubic}
where the polynomial on the right has distinct roots. The functions $x, y, 1$ form a basis of $L(3p)$, and $\varphi = (x : y : 1)$ is an embedding of $X$ into $\mathbb{P}^2$. Its image is the smooth projective plane curve $C$ with the equation $Y^2 Z = X^3 + A X Z^2 + B Z^3$, and $\varphi \colon X \to C$ is biholomorphic.
:::

::: proof
*Step 1. The equation.* We have $l(np) = n$ for $n \geq 1$. So $L(p) = \mathbb{C}$, there is $x \in L(2p)$ with a pole of order exactly $2$, and there is $y \in L(3p)$ with a pole of order exactly $3$. The functions
$$ 1, \ x, \ y, \ x^2, \ xy, \ x^3, \ y^2 $$ {#eq:rroc-seven}
have poles of the orders $0, 2, 3, 4, 5, 6, 6$ at $p$ and no other poles. They are seven elements of $L(6p)$, which has dimension $6$, so there is a nontrivial linear relation. The first five and one of the last two have different orders, so they are independent. Hence $y^2$ and $x^3$ both occur in the relation, say with the coefficients $a \neq 0$ and $b \neq 0$. Put $x = -ab \, x_1$ and $y = a b^2 \, y_1$. Then $a y^2 + b x^3 = a^3 b^4 (y_1^2 - x_1^3)$. After division by $a^3 b^4$ the relation is
$$ y_1^2 + (c x_1 + e) \, y_1 = x_1^3 + (\text{a polynomial of degree at most } 2 \text{ in } x_1) . $$
The function $y_2 = y_1 + \frac{1}{2}(c x_1 + e)$ removes the second term on the left, and then a constant added to $x_1$ removes the term with $x_1^2$. The new functions have poles of order $2$ and $3$ as before. We call them $x$ and $y$ again, and this is @eq:rroc-cubic. The orders show that $1, x, y$ are independent, so they form a basis of $L(3p)$.

*Step 2. The roots are distinct.* Suppose that the right side is $(x - a)^2 (x - b)$, and let $w = y/(x - a)$. Then $w^2 = x - b$ has its only pole at $p$, of order $2$. So $w$ has its only pole at $p$, of order $1$. This contradicts $L(p) = \mathbb{C}$.

*Step 3. The curve is smooth.* Let $F = Y^2 Z - X^3 - A X Z^2 - B Z^3$. If $Z = 0$ on $C$, then $X = 0$, and at $(0 : 1 : 0)$ we have $F_Z = Y^2 \neq 0$. At a point with $Z = 1$ and $F_X = F_Y = 0$ we would have $Y = 0$, and $X$ would be a multiple root of $X^3 + A X + B$. So $C$ is smooth. By @prop:brc-plane-curve-genus it is connected.

*Step 4. The map is an embedding.* Since $\deg 3p = 3 = 2g + 1$, $|3p|$ is base point free, and $l(3p - q) = 2$ and $l(3p - q - r) = 1$ for all $q, r \in X$. Let $q \neq r$. Choose $f = a_0 x + a_1 y + a_2$ in $L(3p - q)$ but not in $L(3p - q - r)$. The divisor $\operatorname{div} f + 3p$ contains $q$ and does not contain $r$. By part 3 of @thm:divl-linear-system-map the line $a_0 X + a_1 Y + a_2 Z = 0$ contains $\varphi(q)$ and not $\varphi(r)$. So $\varphi$ is injective. For $r = q$ choose $f$ in $L(3p - q)$ but not in $L(3p - 2q)$. Near $q$ write $\varphi = (F_0 : F_1 : F_2)$ as in @thm:divl-linear-system-map. Then $a_0 F_0 + a_1 F_1 + a_2 F_2$ has a simple zero at $q$. Let $F_k(q) \neq 0$. If all quotients $F_j/F_k$ had the derivative $0$ at $q$, then $\sum_j a_j F_j/F_k$ would have the derivative $0$ too, against the simple zero. So $\varphi$ is an immersion.

*Step 5. The image is $C$.* By @eq:rroc-cubic and continuity $\varphi(X) \subseteq C$. Near each point of $C$ a quotient of two coordinates is a chart, so $\varphi \colon X \to C$ is holomorphic. It is not constant, so it is onto by @prop:rsurf-onto. A bijective holomorphic map has a holomorphic inverse by @thm:rsurf-local-normal-form.
:::

@fig:rroc-cubic shows the map. Chapter 7 proves more: every compact surface of genus $1$ is a torus $\mathbb{C}/\Lambda$. For a torus the proposition gives the equation of $\wp$ and $\wp'$ again, up to constant factors.

::: figure fig:rroc-cubic {fig=g6-rroc-cubic width=0.95}
The map $\varphi$ of @prop:rroc-genus-one-cubic for the square torus, with $p = 0$. (a) The two closed curves on which $x$ and $y$ are real, in a fundamental square. The solid one goes through $p$ and is both the lower and the upper side. The dashed one is halfway up. (b) Their images in $y^2 = x^3 - x$. The solid curve is the unbounded branch, with $\varphi(p) = (0 : 1 : 0)$ at infinity, and the dashed one is the oval.
:::

## Plane curves

::: proposition prop:rroc-cubic-genus (Plane cubics are not the sphere) {lean="none: the proof uses the description of the surfaces of genus 0, which rests on the Riemann-Roch theorem that Mathlib does not have"}
Each smooth projective plane cubic has genus $1$. Let $C$ be a smooth projective plane curve of degree $d \geq 3$. Then $C$ is not biholomorphic to $\mathbb{P}^1$, and each holomorphic map $\mathbb{P}^1 \to C$ is constant.
:::

::: proof
By @prop:brc-plane-curve-genus the genus of $C$ is $g = (d - 1)(d - 2)/2$. For $d = 3$ it is $1$, and for $d \geq 3$ it is at least $1$. Suppose that $f \colon \mathbb{P}^1 \to C$ is holomorphic and not constant, of degree $n \geq 1$. The Riemann-Hurwitz formula @eq:brc-riemann-hurwitz says that $-2 = n(2g - 2) + b$ with $b \geq 0$. The right side is at least $0$, a contradiction. A biholomorphic map would be such an $f$.
:::

::: proposition prop:rroc-plane-differentials (All differentials on a plane curve) {lean="none: the proof uses the differentials on a smooth plane curve and the Riemann-Roch theorem, which Mathlib does not have"}
Let $C$ be a smooth projective plane curve of degree $d \geq 3$, with the affine equation $f(x, y) = 0$. Each holomorphic differential on $C$ is $P \, dx/f_y$ for exactly one polynomial $P(x, y)$ of degree at most $d - 3$.
:::

::: proof
By @thm:sdf-plane-curve-differentials these differentials form a space of dimension $(d - 1)(d - 2)/2$ in $\Omega(C)$. By @prop:brc-plane-curve-genus this number is the genus of $C$, and $\dim \Omega(C) = g$ by @thm:hodg-dimension.
:::

## Clifford's theorem

In the range $0 \leq \deg D \leq 2g - 2$ both terms $l(D)$ and $l(K - D)$ can be positive. The theorem gives only their difference. A bound for each of them comes from products of functions.

::: lemma lem:rroc-products (Products) {lean="none: the proof needs that l(D) is finite, which rests on the degree of a holomorphic map that Mathlib does not have"}
Let $A$ and $B$ be divisors on $X$ with $l(A) > 0$ and $l(B) > 0$. Then $l(A) + l(B) \leq l(A + B) + 1$.
:::

::: proof
Let $p \in X$. The nonzero elements of a space of dimension $a$ of meromorphic functions have exactly $a$ different orders at $p$. For if two elements have the same order, a combination of them has a higher order or is $0$. So the elements of order at least $m + 1$ have codimension at most $1$ in those of order at least $m$. Let $a_1 < \dots < a_s$ be the orders at $p$ in $L(A)$ and $b_1 < \dots < b_t$ those in $L(B)$, with $s = l(A)$ and $t = l(B)$. Products of elements of $L(A)$ and $L(B)$ lie in $L(A + B)$. Their orders include
$$ a_1 + b_1 < a_1 + b_2 < \dots < a_1 + b_t < a_2 + b_t < \dots < a_s + b_t , $$
which are $s + t - 1$ different numbers. Functions of different orders are independent, so $l(A + B) \geq s + t - 1$.
:::

::: proposition prop:rroc-clifford (Clifford's theorem) {lean="none: the proof uses the Riemann-Roch theorem, which Mathlib does not have"}
Let $D$ be a divisor on $X$ with $l(D) > 0$ and $l(K - D) > 0$. Then
$$ 2 (l(D) - 1) \leq \deg D . $$ {#eq:rroc-clifford}
:::

::: proof
By @lem:rroc-products for $D$ and $K - D$, $l(D) + l(K - D) \leq l(K) + 1 = g + 1$. By @thm:rroc-riemann-roch, $l(D) - l(K - D) = \deg D + 1 - g$. The sum of the two is $2 l(D) \leq \deg D + 2$.
:::

This is **Clifford's theorem on special divisors**. An effective divisor $D$ is called *special* if $l(K - D) > 0$. Both hypotheses are needed: for large degree $l(D)$ is close to $\deg D$, not to half of it. For $g = 0$ there is no $D$ that satisfies both, since $l(D) > 0$ needs $\deg D \geq 0$ and $l(K - D) > 0$ needs $\deg D \leq -2$. For $D = 0$ and for $D = K$ with $g \geq 1$ both sides of @eq:rroc-clifford are equal. Equality also holds for $D = 2k \infty$ with $0 \leq k \leq g - 1$ on the surface $y^2 = h(x)$, where $h$ has distinct roots and $\deg h = 2g + 1$, since $1, x, \dots, x^k$ is a basis of $L(2k \infty)$ (@prop:divl-hyperelliptic-basis). It is a fact, which we do not prove or use, that for $D \not\sim 0$ and $D \not\sim K$ equality occurs only on hyperelliptic surfaces. @fig:rroc-clifford shows the values that the theorems allow.

::: figure fig:rroc-clifford {fig=g6-rroc-clifford width=0.8}
The pairs $(\deg D, l(D))$ allowed by the theorems in genus $4$. Filled dots satisfy $l(D) \geq 1$, $l(K - D) \geq 1$ and @eq:rroc-clifford, whose bound is the upper solid line. Hollow dots are the pairs with $l(K - D) = 0$, on the dashed line $l = \deg D + 1 - g$, and the pairs with $l(D) = 0$.
:::

::: check chk:rroc-consequences
1. Let $p \neq q$ in $X$. Find $l(K + p + q)$ and $l(K + p)$, and deduce that there is a differential with simple poles at $p$ and $q$ and no other poles.
2. In genus $2$, for which degrees $d$ is $l(D)$ the same for all $D$ of degree $d$, and what is it?
3. Let $g \geq 2$ and $l(D) \geq 2$ with $\deg D = 2$. What does Clifford's theorem say about $l(D)$?
:::
