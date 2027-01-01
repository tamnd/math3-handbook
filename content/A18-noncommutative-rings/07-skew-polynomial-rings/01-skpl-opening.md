---
title: A variable that does not commute
---

An operator on polynomials does not commute with multiplication by a polynomial. Three operators show one rule, and this rule defines the rings of the chapter.

## Three operators

Let $k$ be a field, and let $V = k[s]$ be the polynomials in one variable $s$. Each $r \in k[s]$ acts on $V$ by multiplication, $f \mapsto r f$, and we write this operator as $r$ too. We compare three more operators on $V$: $D f = f'$, $E f(s) = f(s + 1)$ and $H f(s) = f(q s)$. Here $f'$ is the formal derivative, and $q \in k$ is fixed with $q \neq 0$. Now we let each operator act on a product $r f$. The product rule gives $D(r f) = r D f + r' f$. The other two give $E(r f) = r(s + 1) \, E f$ and $H(r f) = r(q s) \, H f$.

So in the ring of operators on $V$ each of the three rules has the form
$$ x \, r = \sigma(r) \, x + \delta(r) \qquad (r \in k[s]) , $$ {#eq:skpl-opening-rule}
with $x$ one of $D$, $E$, $H$. The table gives $\sigma$ and $\delta$.

| $x$ | $\sigma(r)$ | $\delta(r)$ |
| --- | --- | --- |
| $D$ | $r$ | $r'$ |
| $E$ | $r(s + 1)$ | $0$ |
| $H$ | $r(q s)$ | $0$ |

In each case $\sigma$ is a ring homomorphism from $k[s]$ to $k[s]$, and $\delta$ satisfies the twisted product rule $\delta(r u) = \sigma(r) \delta(u) + \delta(r) u$. In @sec:skpl-construction we show that these two properties are all that a ring with the rule @eq:skpl-opening-rule needs. @fig:skpl-opening draws the rule.

::: figure fig:skpl-opening {fig=a18-skpl-opening width=0.8}
The variable $x$ moves past $r$ to the right and leaves $\sigma(r) x$ and a correction term $\delta(r)$.
:::

## A plane with a twist

Let $x$ now be the operator of multiplication by $s$, and let $y = H$. Then $y x f = H(s f) = q s \, f(q s) = q x y f$ for every $f$, so $y x = q x y$. With this rule, $(x + y)^2 = x^2 + x y + y x + y^2 = x^2 + (1 + q) \, x y + y^2$. For $q = -1$ the middle term is $0$, and $(x + y)^2 = x^2 + y^2$. For $q = 1$ we get the usual binomial formula.

In @sec:skpl-quantum-plane we build the ring in which $y x = q x y$ is the only rule, the quantum plane. Its center depends on whether some positive power of $q$ is $1$, and so does the binomial formula of @sec:skpl-binomial.

::: check chk:skpl-opening

1. Find $\sigma$ and $\delta$ for the operators $2 D$ and $E^2$.
2. Expand $(x + y)^2$ when $y x = q x y + 1$.
:::
