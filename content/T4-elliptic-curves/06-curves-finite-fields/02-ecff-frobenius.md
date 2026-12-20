---
title: The Frobenius endomorphism
---

The points over $\mathbb{F}_q$ are hard to single out by counting. A better idea is to put all the finite fields of characteristic $p$ into one field and to find $E(\mathbb{F}_q)$ there as the fixed points of a map.

## The points over the closure

Fix an algebraic closure $\overline{\mathbb{F}}_q$ of $\mathbb{F}_q$ (@def:aclo-closure). It is also an algebraic closure of $\mathbb{F}_p$. By @prop:aclo-fpbar it contains exactly one field with $q^n$ elements for each $n \ge 1$, namely the set of roots of $x^{q^n} - x$. We call it $\mathbb{F}_{q^n}$, and $\mathbb{F}_{q^m} \subseteq \mathbb{F}_{q^n}$ when $m \mid n$. Every element of $\overline{\mathbb{F}}_q$ lies in some $\mathbb{F}_{q^n}$. So $E(\overline{\mathbb{F}}_q)$ is the union of the finite groups $E(\mathbb{F}_{q^n})$, and every point of it has finite order.

::: definition def:ecff-frobenius (Frobenius endomorphism)
Let $E$ be an elliptic curve over $\mathbb{F}_q$. The **Frobenius endomorphism** of $E$ is the map $\varphi : E(\overline{\mathbb{F}}_q) \to E(\overline{\mathbb{F}}_q)$ given by
$$ \varphi(x, y) = (x^q, y^q) , \qquad \varphi(O) = O . $$
:::

For $q = p$ the map raises each coordinate to the power $p$, which is the Frobenius automorphism $\operatorname{Fr}$ of @def:ffld-frobenius. For $q = p^k$ it is $\operatorname{Fr}^k$ on each coordinate.

::: proposition prop:ecff-frobenius-hom (Frobenius is a homomorphism)
Let $E$ be an elliptic curve over $\mathbb{F}_q$.

(a) $\varphi$ maps $E(\overline{\mathbb{F}}_q)$ to itself, and it is a bijection.

(b) $\varphi(P + Q) = \varphi(P) + \varphi(Q)$ for all points $P$ and $Q$.

(c) For every $n \ge 1$, a point $P$ lies in $E(\mathbb{F}_{q^n})$ exactly when $\varphi^n(P) = P$. So $E(\mathbb{F}_{q^n})$ is the kernel of the homomorphism $\varphi^n - 1 : P \mapsto \varphi^n(P) - P$.
:::

::: proof
Let $\sigma(a) = a^q$ on $\overline{\mathbb{F}}_q$. It is a ring homomorphism, as a power of the Frobenius map (@prop:idom-frobenius-hom), and it is one to one since its domain is a field. It maps each finite field $\mathbb{F}_{q^n}$ to itself, one to one, so onto. As every element lies in some $\mathbb{F}_{q^n}$, $\sigma$ is an automorphism of $\overline{\mathbb{F}}_q$. By @prop:ffld-roots-xq, $\sigma(a) = a$ for each $a \in \mathbb{F}_q$, so $\sigma$ fixes the coefficients $a_i$ of $E$.

*Part (a).* Apply $\sigma$ to the equation $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$. Since $\sigma$ respects sums and products and fixes each $a_i$, the pair $(\sigma(x), \sigma(y))$ satisfies the same equation. So $\varphi(P)$ lies on $E$. The inverse map applies $\sigma^{-1}$ to both coordinates, so $\varphi$ is a bijection.

*Part (b).* By @prop:glaw-formulas, $P + Q$ is computed from the coordinates of $P$ and $Q$ by rational expressions with coefficients in $\mathbb{F}_q$. The choice among the cases $P = O$, $Q = -P$, $P = Q$ and the general case depends on equalities between such expressions, as $x_1 = x_2$ or $y_1 + y_2 + a_1x_2 + a_3 = 0$. The automorphism $\sigma$ keeps every equality and commutes with every rational expression whose coefficients it fixes. So applying $\sigma$ to the coordinates of $P + Q$ gives the coordinates of $\varphi(P) + \varphi(Q)$. In the cases with $O$ the equality holds since $\varphi(O) = O$.

*Part (c).* We have $\varphi^n(x, y) = (x^{q^n}, y^{q^n})$. An element $a \in \overline{\mathbb{F}}_q$ satisfies $a^{q^n} = a$ exactly when it is a root of $x^{q^n} - x$, that is, when $a \in \mathbb{F}_{q^n}$. So $\varphi^n(P) = P$ exactly when both coordinates lie in $\mathbb{F}_{q^n}$, and $\varphi^n(O) = O$. The map $\varphi^n - 1$ is a homomorphism, as the difference of two homomorphisms into an abelian group.
:::

So $E(\mathbb{F}_q)$ is the set of fixed points of $\varphi$, and the points over $\mathbb{F}_{q^2}$ are those fixed by $\varphi^2$. Take $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$. A direct count over $\mathbb{F}_{25}$ gives 27 points. Nine of them are fixed by $\varphi$, and the other 18 are swapped in pairs, since $\varphi^2$ is the identity on $E(\mathbb{F}_{25})$ (@fig:ecff-frobenius).

::: figure fig:ecff-frobenius {fig=t4-ecff-frobenius width=0.85}
The 27 points of $y^2 = x^3 + x + 1$ over $\mathbb{F}_{25}$, with $\mathbb{F}_{25} = \mathbb{F}_5(t)$ and $t^2 = 2$. Top row: the 9 points of $E(\mathbb{F}_5)$, $O$ included, which $\varphi$ fixes. Below: the other 18 points in 9 pairs, and the arrows show $\varphi$ swapping the two points of each pair.
:::

## The trace

::: definition def:ecff-trace (Trace of Frobenius)
Let $E$ be an elliptic curve over $\mathbb{F}_q$. The **trace of Frobenius** of $E$ is the integer
$$ a = q + 1 - \#E(\mathbb{F}_q) . $$
For a prime $q = p$ we also write $a_p$.
:::

The name comes from @lem:ecff-char-poly: $\varphi$ satisfies $\varphi^2 - a\varphi + q = 0$. On $E[n]$ for $p \nmid n$, which is a free $\mathbb{Z}/n$-module of rank 2 (@prop:ecff-degree (d)), $\varphi$ acts by a $2 \times 2$ matrix with trace $a$ modulo $n$ [@silverman2009, Section V.2]. The curve $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ has $a_5 = 6 - 9 = -3$.

## Endomorphisms

The map $\varphi$ is one of a family. In this chapter an *endomorphism* of $E$ is a homomorphism $\psi : E(\overline{\mathbb{F}}_q) \to E(\overline{\mathbb{F}}_q)$ whose coordinates are given by rational functions of $x$ and $y$ with coefficients in $\overline{\mathbb{F}}_q$. Examples are $\varphi$, the zero map, and the multiplication $[m] : P \mapsto mP$ for $m \in \mathbb{Z}$. The formulas of @prop:glaw-formulas show that sums and composites of endomorphisms are again endomorphisms. So the endomorphisms form a ring, with addition of values and composition as product. Chapter 9 studies this ring. We write $m$ for $[m]$ and $\psi\chi$ for the composite $\psi \circ \chi$. Then $\varphi^n - 1$ is an endomorphism, and its kernel is $E(\mathbb{F}_{q^n})$.

::: check chk:ecff-frobenius
1. Show that $\varphi$ and $[m]$ commute for every integer $m$.
2. Is $(x, y) \mapsto (x^2, y^2)$ a map of $y^2 = x^3 + x + 1$ to itself over $\mathbb{F}_5$?
3. The curve $y^2 = x^3 - x$ has 8 points over $\mathbb{F}_7$. Find its trace of Frobenius.
:::
