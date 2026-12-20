---
title: The universal property
---

The field $\operatorname{Frac} \mathbb{Z}[i]$ is a set of classes of pairs, and $\mathbb{Q}(i)$ is a set of complex numbers. They are not the same set, but they should be the same field. This section proves a property of $\operatorname{Frac} R$ that settles such questions. A map from $R$ into a field extends to $\operatorname{Frac} R$ in exactly one way.

## Extending a homomorphism

::: theorem thm:idom-universal (The universal property of the field of fractions)
Let $R$ be an integral domain, let $K$ be a field, and let $\varphi : R \to K$ be a one to one ring homomorphism. Then there is exactly one ring homomorphism $\Phi : \operatorname{Frac} R \to K$ with $\Phi(a/1) = \varphi(a)$ for all $a$ in $R$. It is
$$ \Phi\Big(\frac{a}{b}\Big) = \varphi(a)\varphi(b)^{-1} , $$
and it is one to one.
:::

::: proof
For $b \neq 0$, $\varphi(b) \neq 0$, since $\varphi$ is one to one. So $\varphi(b)$ has an inverse in $K$.

Uniqueness. Let $\Phi$ be such a homomorphism. Then $\Phi(a/b)\Phi(b/1) = \Phi(a/1)$, since $(a/b)(b/1) = a/1$. So $\Phi(a/b)\varphi(b) = \varphi(a)$, and $\Phi(a/b) = \varphi(a)\varphi(b)^{-1}$.

Existence. We show that the formula gives a well defined map. Let $a/b = c/d$, so that $ad = bc$. Then $\varphi(a)\varphi(d) = \varphi(b)\varphi(c)$, and multiplication by $\varphi(b)^{-1}\varphi(d)^{-1}$ gives $\varphi(a)\varphi(b)^{-1} = \varphi(c)\varphi(d)^{-1}$. The map $\Phi$ respects products:
$$ \Phi\Big(\frac{a}{b} \cdot \frac{c}{d}\Big) = \varphi(ac)\varphi(bd)^{-1} = \varphi(a)\varphi(b)^{-1} \cdot \varphi(c)\varphi(d)^{-1} . $$
It respects sums, since
$$ \varphi(ad + bc)\varphi(bd)^{-1} = \varphi(a)\varphi(d)\varphi(b)^{-1}\varphi(d)^{-1} + \varphi(b)\varphi(c)\varphi(b)^{-1}\varphi(d)^{-1} = \varphi(a)\varphi(b)^{-1} + \varphi(c)\varphi(d)^{-1} . $$
Also $\Phi(1/1) = 1$ and $\Phi(a/1) = \varphi(a)$. Finally, $\Phi$ is a homomorphism from a field to a field, so it is one to one by @prop:rng-hom-from-field.
:::

::: lean thm:idom-universal
:::

@fig:idom-universal draws the theorem as a triangle. The two paths from $R$ to $K$ agree, and the dashed arrow is the only one that makes them agree. The proof uses that $\varphi$ is one to one at the first step. A denominator $b$ must go to an element $\varphi(b)$ that has an inverse.

::: figure fig:idom-universal {fig=a4-idom-universal width=0.9}
Left: a domain $R$, its field of fractions with the map $a \mapsto a/1$, and a field $K$ with a one to one homomorphism $\varphi$. The dashed arrow $\Phi$ is the only homomorphism that closes the triangle. Right: the same triangle for $\mathbb{Z}[i]$ inside $\mathbb{C}$, where $\Phi$ sends the class of $(1 + 2i, 3 - i)$ to the complex number $\tfrac{1}{10} + \tfrac{7}{10}i$.
:::

::: pitfall pit:idom-needs-injective (The map must be one to one)
Reduction modulo $p$ is a homomorphism $\mathbb{Z} \to \mathbb{F}_p$ into a field, but it does not extend to $\mathbb{Q}$. An extension $\Phi$ would satisfy $\Phi(1/p) \cdot \Phi(p/1) = 1$, with $\Phi(p/1) = p \cdot 1 = 0$. In fact there is no homomorphism $\mathbb{Q} \to \mathbb{F}_p$ at all: it would be one to one by @prop:rng-hom-from-field, and $\mathbb{Q}$ is infinite.
:::

## The smallest field that contains R

Let $R$ be a subring of a field $K$. The inclusion $R \to K$ is one to one, so @thm:idom-universal gives a one to one homomorphism $\Phi : \operatorname{Frac} R \to K$, with $\Phi(a/b) = ab^{-1}$.

::: corollary cor:idom-smallest-field (The smallest field that contains R)
Let $R$ be a subring of a field $K$, and let $L$ be the set of the quotients $ab^{-1}$ in $K$ with $a, b \in R$ and $b \neq 0$.

1. $L$ is a subfield of $K$, and $\Phi$ is an isomorphism from $\operatorname{Frac} R$ onto $L$.
2. Every subfield of $K$ that contains $R$ contains $L$.
:::

::: proof
1. $L$ is the image of the homomorphism $\Phi$. The image of a field under a one to one homomorphism is a field: it is a subring, and $\Phi(x)^{-1} = \Phi(x^{-1})$ lies in the image. So $L$ is a subfield, and $\Phi$ is an isomorphism onto $L$.
2. A subfield $E$ with $R \subseteq E$ contains $b^{-1}$ for each $b \neq 0$ in $R$, and so all the products $ab^{-1}$.
:::

::: lean cor:idom-smallest-field
:::

So $\operatorname{Frac} R$ is, up to isomorphism, the smallest field that contains $R$. This answers the question of the opening.

::: example ex:idom-smallest-fields (Smallest fields)
1. The smallest subfield of $\mathbb{R}$ that contains $\mathbb{Z}$ is $\mathbb{Q}$.
2. The smallest subfield of $\mathbb{C}$ that contains $\mathbb{Z}[i]$ is $\mathbb{Q}(i)$, by @ex:idom-gaussian-fractions. So $\operatorname{Frac} \mathbb{Z}[i] \cong \mathbb{Q}(i)$, and the right panel of @fig:idom-universal shows one value of the isomorphism.
3. The smallest subfield of $\mathbb{R}$ that contains $\mathbb{Z}[\sqrt 2]$ is $\mathbb{Q}(\sqrt 2)$, and $\operatorname{Frac} \mathbb{Z}[\sqrt 2] \cong \mathbb{Q}(\sqrt 2)$.
4. The ring $\mathbb{Z}[\sqrt 2]$ and the ring $\mathbb{Q}[\sqrt 2]$ of the numbers $r + s\sqrt 2$ have the same field of fractions. A domain and a larger domain inside its field of fractions always do.
:::

The corollary also explains the prime field of A2. Let $F$ be a field of characteristic $0$. The homomorphism $\chi : \mathbb{Z} \to F$ of @sec:idom-characteristic is one to one. So it extends to a one to one homomorphism $\mathbb{Q} \to F$, $m/k \mapsto (m \cdot 1)(k \cdot 1)^{-1}$. Its image is the prime field of @def:fld-prime-field, a copy of $\mathbb{Q}$. In the same way, for a domain $R$ of characteristic $0$, the field $\operatorname{Frac} R$ contains a copy of $\mathbb{Q}$.

## Maps between domains

A one to one homomorphism $\psi : R \to S$ of domains extends to their fields of fractions. Apply @thm:idom-universal to the one to one composite $R \to S \to \operatorname{Frac} S$. The extension sends $a/b$ to $\psi(a)/\psi(b)$.

::: example ex:idom-extend-maps (Two extensions)
1. Complex conjugation is a one to one homomorphism $\mathbb{Z}[i] \to \mathbb{Z}[i]$. It extends to $\mathbb{Q}(i)$, where it sends $r + si$ to $r - si$.
2. The Frobenius map of $\mathbb{F}_p[x]$ is one to one by @prop:idom-frobenius-hom. It extends to $\mathbb{F}_p(x)$ as $f/g \mapsto f^p/g^p$, and this is the Frobenius map of $\mathbb{F}_p(x)$, since $(f/g)^p = f^p/g^p$.
:::

::: check chk:idom-universal
1. Let $\varphi : \mathbb{Z}[x] \to \mathbb{R}$ be evaluation at $\pi$. Is $\varphi$ one to one? Accept that $\pi$ is not a root of any nonzero polynomial with integer coefficients. What does $\Phi$ do to $(x^2 + 1)/(x - 3)$?
2. Why does evaluation at $2$, from $\mathbb{Z}[x]$ to $\mathbb{Q}$, not extend to $\mathbb{Q}(x)$?
3. What is the smallest subfield of $\mathbb{C}$ that contains $\mathbb{Z}[\sqrt{-5}]$?
:::
