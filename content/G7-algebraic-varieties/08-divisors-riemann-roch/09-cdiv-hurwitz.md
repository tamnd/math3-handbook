---
title: Coverings
---

## Pulling back a differential

Let $\varphi : C \to C'$ be a nonconstant morphism of curves. To compare the two genera we take a differential on $C'$, pull it back to $C$, and count its zeros and poles.

In this section $\operatorname{char} k = 0$. Let $\omega = f \, ds$ be a rational differential on $C'$. We put $\varphi^*\omega = \varphi^*f \cdot d(\varphi^*s)$. This does not depend on $f$ and $s$. To see this, regard $k(C')$ as a subfield of $k(C)$. If $s \in k(C')$ is not constant and $g \in k(C')$, then $g$ is algebraic over $k(s)$. The minimal polynomial of $g$ gives $dg = h \, ds$ with $h \in k(C')$, and this is the same calculation on $C'$ and on $C$.

::: lemma lem:cdiv-pullback-order (Order of a pullback) {lean="none: Mathlib has no pullbacks of rational differentials along morphisms of curves, so this formula for the order has no statement there"}
Let $\operatorname{char} k = 0$, and let $\varphi : C \to C'$ be a nonconstant morphism of curves. Let $p \in C$, $q = \varphi(p)$, and let $\omega \ne 0$ be a rational differential on $C'$. Then
$$ \operatorname{ord}_p(\varphi^*\omega) = e_p \cdot \operatorname{ord}_q\omega + e_p - 1 . $$ {#eq:cdiv-pullback-order}
:::

::: proof
Let $s$ be a uniformizer at $q$ and $\omega = f \, ds$. Let $t$ be a uniformizer at $p$ and $e = e_p$. Then $\varphi^*s = ct^e + \dots$ with $c \ne 0$, and $d(\varphi^*s) = (ect^{e - 1} + \dots)dt$ by @lem:cdiv-uniformizer-differential. Since $e \ne 0$ in $k$, this differential has order $e - 1$. And $\operatorname{ord}_p\varphi^*f = e \operatorname{ord}_qf$ by @eq:cdiv-order-pullback.
:::

::: theorem thm:cdiv-hurwitz (Hurwitz formula) {lean="none: Mathlib has no ramification of morphisms of smooth projective curves and no degree of canonical divisors, so the Hurwitz formula has no statement there"}
Let $\operatorname{char} k = 0$, and let $\varphi : C \to C'$ be a nonconstant morphism of degree $n$ of smooth projective curves. Then $\varphi$ is ramified at only finitely many points, and
$$ 2g(C) - 2 = n \, (2g(C') - 2) + \sum_{p \in C}(e_p - 1) . $$ {#eq:cdiv-hurwitz}
:::

::: proof
Let $\omega \ne 0$ be a rational differential on $C'$. By @lem:cdiv-pullback-order
$$ \operatorname{div}(\varphi^*\omega) = \varphi^*(\operatorname{div}\omega) + \sum_{p \in C}(e_p - 1) \, p . $$ {#eq:cdiv-ramification-divisor}
The two divisors of differentials have finitely many terms, so the last sum is finite too. We take degrees. By @prop:cdiv-canonical and @cor:cdiv-canonical-degree the left side has degree $2g(C) - 2$, and $\operatorname{div}\omega$ has degree $2g(C') - 2$. The pullback multiplies the degree by $n$ (@eq:cdiv-pullback).
:::

Since $2g(C) - 2$ and $2g(C') - 2$ are even, the sum of the $e_p - 1$ is always even.

## Double coverings of the line

::: example ex:cdiv-double-covering (The curves $y^2 = h(x)$ again)
Let $h$ have degree $2m + 1$ or $2m + 2$ and only simple roots, and let $C$ be the smooth model of $y^2 = h(x)$. The function $x : C \to \mathbb{P}^1$ has degree $2$. A fibre has two points with $e_p = 1$, or one point with $e_p = 2$. Over $a \in k$ there is one point if and only if $h(a) = 0$. By @ex:cdiv-hyperelliptic-model there is one point over $\infty$ if $\deg h = 2m + 1$, and there are two if $\deg h = 2m + 2$. So in both cases there are $2m + 2$ branch points (@fig:cdiv-hurwitz), and
$$ 2g - 2 = 2 \cdot (-2) + (2m + 2) , \qquad g = m . $$ {#eq:cdiv-double-genus}
For odd degree we found this number in Section 8.5 by counting monomials.
:::

::: figure fig:cdiv-hurwitz {fig=g7-cdiv-hurwitz width=0.9}
The real points of $y^2 = x(x^2 - 1)(x^2 - 4)$ over the line. Six fibres have one point: those over the five roots and the one over $\infty$. Over some intervals there are no real points. Over $k$ every other fibre has exactly two points.
:::

::: example ex:cdiv-fermat-covering (Fermat curves)
Let $d \ge 1$ and $C : x^d + y^d + z^d = 0$. The point $[0 : 0 : 1]$ is not on $C$, so $\varphi = [x : y]$ is a morphism to $\mathbb{P}^1$. For given $[x : y]$ the equation $z^d = -(x^d + y^d)$ has $d$ solutions if $x^d + y^d \ne 0$. There are $d$ points $[x : y]$ with $x^d + y^d = 0$. Over each of them there is one point, with $e_p = d$. So $\deg\varphi = d$, and
$$ 2g - 2 = -2d + d(d - 1) = d(d - 3) , \qquad g = \frac{(d - 1)(d - 2)}{2} . $$ {#eq:cdiv-fermat-genus}
This agrees with @thm:cdiv-plane-genus.
:::

In the second example we found the degree and the ramification index from the fibres. A general fibre has $n = \deg\varphi$ points, since $\varphi$ is ramified at finitely many points only. A fibre with one point has $e_p = n$ (@thm:cdiv-degree).

## Characteristic p

The formula is false in characteristic $p > 0$ without a further condition. The proof divides by $e_p$, or more exactly it uses $e_p \ne 0$ in $k$.

- For the Frobenius map $t \mapsto t^p$ on $\mathbb{P}^1$ every point is ramified with $e = p$ (@ex:cdiv-frobenius). The sum in the formula is not finite. The reason is $d(t^p) = 0$.
- For $\varphi(t) = t^p - t$ on $\mathbb{P}^1$ we have $d\varphi = -dt \ne 0$. At $a \in k$ the function $\varphi - \varphi(a) = (t - a)^p - (t - a)$ has order $1$. So only $\infty$ is ramified, with $e = p$. The formula would say $-2 = -2p + p - 1$, which is false. Here $\varphi^*$ of the uniformizer $u = 1/t$ is $u^p/(1 - u^{p - 1})$. Its Taylor series begins $u^p + u^{2p - 1} + \dots$, and the differential has order $2p - 2$ and not $p - 1$.

If the extension $k(C)/k(C')$ is separable and no ramification index is divisible by $p$, then the same proof works, once @prop:cdiv-canonical is known in characteristic $p$.

::: check chk:cdiv-hurwitz
1. Let $\varphi : C \to C'$ have degree $2$, let $C'$ have genus $1$, and let $\varphi$ have $4$ ramification points, $\operatorname{char} k = 0$. What is the genus of $C$?
2. Let $\operatorname{char} k = 0$. Show that a morphism $C \to \mathbb{P}^1$ without ramification points has degree $1$.
3. Check the formula for $t \mapsto t^3 - 3t$ from @fig:cdiv-fibres.
:::
