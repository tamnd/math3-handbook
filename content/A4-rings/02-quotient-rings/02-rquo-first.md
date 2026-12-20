---
title: The first isomorphism theorem
---

A quotient ring is defined by classes, and classes are hard to picture. The first isomorphism theorem names a quotient by a ring that we already know. The tool is a homomorphism whose kernel is the ideal.

## Maps out of a quotient

::: proposition prop:rquo-universal (Maps out of a quotient ring)
Let $I$ be an ideal of $R$, and let $\varphi : R \to S$ be a ring homomorphism with $I \subseteq \ker \varphi$. Then there is exactly one ring homomorphism $\bar\varphi : R/I \to S$ with $\bar\varphi(a + I) = \varphi(a)$ for all $a$ in $R$.
:::

::: proof
By @prop:hom-universal, applied to the additive groups, the rule $\bar\varphi(a + I) = \varphi(a)$ gives a well defined homomorphism of groups. In short, if $a + I = b + I$, then $a - b \in I \subseteq \ker\varphi$, so $\varphi(a) = \varphi(b)$. The map $\bar\varphi$ also respects products and the one:
$$ \bar\varphi(\bar a \bar b) = \bar\varphi(\overline{ab}) = \varphi(ab) = \varphi(a)\varphi(b) = \bar\varphi(\bar a)\bar\varphi(\bar b), \qquad \bar\varphi(\bar 1) = \varphi(1) = 1 . $$
The rule fixes the value of $\bar\varphi$ on each class, so $\bar\varphi$ is the only such map.
:::

::: lean prop:rquo-universal
:::

In words: a homomorphism that kills $I$ factors through $R/I$. The equation $\bar\varphi \circ \pi = \varphi$ is a triangle of maps, and @fig:rquo-first-iso draws it.

## The theorem

::: theorem thm:rquo-first-isomorphism (First isomorphism theorem for rings)
Let $\varphi : R \to S$ be a ring homomorphism. Then $\ker\varphi$ is an ideal of $R$, the image $\varphi(R)$ is a subring of $S$, and the map
$$ \bar\varphi : R/\ker\varphi \to \varphi(R), \qquad \bar\varphi(a + \ker\varphi) = \varphi(a), $$
is an isomorphism of rings.
:::

::: proof
The kernel is an ideal by @thm:rng-kernel-ideal. The image contains $\varphi(1) = 1$, and it is closed under differences and products, since $\varphi(a) - \varphi(b) = \varphi(a - b)$ and $\varphi(a)\varphi(b) = \varphi(ab)$. So it is a subring by @prop:rng-subring-test. By @prop:rquo-universal with $I = \ker\varphi$, the map $\bar\varphi$ is a ring homomorphism, and it is onto $\varphi(R)$. It is one to one, since $\bar\varphi(a + \ker\varphi) = 0$ means $a \in \ker\varphi$, that is, $a + \ker\varphi$ is the zero class. A bijective ring homomorphism is a [[ring-isomorphism|ring isomorphism]].
:::

::: lean thm:rquo-first-isomorphism
:::

This is @thm:hom-first-isomorphism for the additive groups, with one more line about products. To identify a quotient $R/I$, find a homomorphism $\varphi$ from $R$ into a known ring, find its image, and show that its kernel is exactly $I$. The inclusion $I \subseteq \ker\varphi$ is usually a check on the generators of $I$. The other inclusion needs an argument, and division with remainder often supplies it.

::: figure fig:rquo-first-iso {fig=a4-rquo-first-iso width=0.95}
Left: the triangle of @thm:rquo-first-isomorphism. The map $\varphi$ from $R$ to $S$ equals the quotient map $\pi$ followed by the isomorphism $\bar\varphi$ onto the image. Right: the case of evaluation at $i$, with $\mathbb{R}[x]/(x^2 + 1)$ in the middle and $\mathbb{C}$ on the right.
:::

## The complex numbers

::: example ex:rquo-complex (The complex numbers as a quotient)
Let $\varphi : \mathbb{R}[x] \to \mathbb{C}$ be evaluation at $i$, $\varphi(f) = f(i)$. It is a ring homomorphism, because the sum and the product of polynomials are computed by the same rules as the sum and the product of their values.

The image is all of $\mathbb{C}$, since $\varphi(a + bx) = a + bi$.

The kernel contains $x^2 + 1$, since $i^2 + 1 = 0$, so it contains the ideal $(x^2 + 1)$. Conversely, let $f(i) = 0$. Divide: $f = q(x^2 + 1) + a + bx$ with real $a$ and $b$. Then $0 = f(i) = q(i) \cdot 0 + a + bi$, so $a = b = 0$, and $f$ is a multiple of $x^2 + 1$. So $\ker\varphi = (x^2 + 1)$, and
$$ \mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}, \qquad a + b\alpha \mapsto a + bi . $$
:::

This explains the product of @ex:rquo-reals-mod-x2. A complex number is a class of real polynomials, and $i$ is the class of $x$. @fig:rquo-complex compares the two sides. The quotient is the cleanest way to build $\mathbb{C}$ from $\mathbb{R}$: it needs no geometry and no square root of $-1$ given in advance. @sec:rquo-adjoin uses the same idea to build a root of any irreducible polynomial.

::: figure fig:rquo-complex {fig=a4-rquo-complex width=0.95}
Left: the classes $a + b\alpha$ of $\mathbb{R}[x]$ modulo $x^2 + 1$, drawn at the points $(a, b)$, with a class $p$ and the product $\alpha p$. Right: the matching complex numbers $a + bi$. In both pictures multiplication by $\alpha$, or by $i$, is a quarter turn.
:::

## More examples

::: example ex:rquo-evaluation (Evaluation at a point)
Let $F$ be a field and $a \in F$. Evaluation $f \mapsto f(a)$ is a homomorphism from $F[x]$ onto $F$, since a constant $c$ goes to $c$. Division by $x - a$ gives $f = q \cdot (x - a) + f(a)$, so $f(a) = 0$ exactly when $x - a$ divides $f$. So the kernel is $(x - a)$, and
$$ F[x]/(x - a) \cong F . $$
:::

::: example ex:rquo-integer-adjoin (The rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\sqrt 2]$)
Evaluation at $\sqrt 2$ maps $\mathbb{Z}[x]$ into $\mathbb{R}$, and its image is $\mathbb{Z}[\sqrt 2] = \{a + b\sqrt 2 : a, b \in \mathbb{Z}\}$. The kernel contains $x^2 - 2$. Since $x^2 - 2$ is monic, division by it works over $\mathbb{Z}$: $f = q \cdot (x^2 - 2) + a + bx$ with integers $a$ and $b$. If $f(\sqrt 2) = 0$, then $a + b\sqrt 2 = 0$. As $\sqrt 2$ is irrational, $b = 0$ and then $a = 0$. So
$$ \mathbb{Z}[x]/(x^2 - 2) \cong \mathbb{Z}[\sqrt 2] . $$
The same argument with evaluation at $i$ gives $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$, since $a + bi = 0$ forces $a = b = 0$.
:::

::: example ex:rquo-gaussian-z5 (The Gaussian integers modulo $2 + i$)
Define $\varphi : \mathbb{Z}[i] \to \mathbb{Z}/5$ by $\varphi(a + bi) = \overline{a + 3b}$. In $\mathbb{Z}/5$ we have $\bar 3^2 = \bar 9 = -\bar 1$, so $\bar 3$ plays the part of $i$. The map respects sums, and for products
$$ \varphi\bigl((a + bi)(c + di)\bigr) = \overline{ac - bd + 3(ad + bc)}, \qquad \varphi(a + bi)\varphi(c + di) = \overline{ac + 3(ad + bc) + 9bd} . $$
The two agree since $9bd \equiv -bd \pmod 5$. The map is onto, since $\varphi(a) = \bar a$.

The kernel contains $2 + i$, since $2 + 3 = 5$. Conversely, let $a + 3b \equiv 0 \pmod 5$. Then $a - 2b$ is also a multiple of 5, say $5k$. Now
$$ a + bi = b(2 + i) + (a - 2b) = b(2 + i) + (2 + i)(2 - i)k , $$
since $(2 + i)(2 - i) = 5$. So $a + bi \in (2 + i)$, the kernel is $(2 + i)$, and
$$ \mathbb{Z}[i]/(2 + i) \cong \mathbb{Z}/5 . $$
This is the ring of the five colours in @fig:rquo-opening. The class of $a + bi$ is the class of $a + 3b$ modulo 5, which is also the class of $a - 2b$.
:::

Every ring $R$ receives exactly one homomorphism from $\mathbb{Z}$, namely $k \mapsto k \cdot 1$. Its kernel is $n\mathbb{Z}$ for one $n \geq 0$, by @thm:rng-ideals-of-z. So its image, the smallest subring of $R$, is a copy of $\mathbb{Z}/n$ or of $\mathbb{Z}$. The number $n$ is the [[characteristic]] of $R$.

::: pitfall pit:rquo-image-not-target (The image, not the target)
The theorem identifies $R/\ker\varphi$ with the image of $\varphi$, not with $S$. Evaluation at $i$ maps $\mathbb{Z}[x]$ into $\mathbb{C}$ with kernel $(x^2 + 1)$, but the quotient is $\mathbb{Z}[i]$, not $\mathbb{C}$.
:::

::: check chk:rquo-first
1. Use evaluation at $0$ to identify $\mathbb{Q}[x]/(x)$.
2. Is $a + bi \mapsto \overline{a + 2b}$ a ring homomorphism from $\mathbb{Z}[i]$ to $\mathbb{Z}/5$? What is its kernel?
3. Let $\varphi : \mathbb{R}[x] \to \mathbb{R} \times \mathbb{R}$, $\varphi(f) = (f(0), f(1))$. Name an element of the kernel of degree 2.
:::
