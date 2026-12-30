---
title: Defined by identities
---

A group is an algebra $(G, \cdot, {}^{-1}, 1)$ that satisfies five equations: $(xy)z = x(yz)$, $x1 = x$, $1x = x$, $xx^{-1} = 1$ and $x^{-1}x = 1$, for all $x, y, z \in G$. Each axiom is an equation between two expressions, and it must hold for all values of the variables. The axioms of rings and of lattices have the same form.

A field is a commutative ring in which each $x \ne 0$ has an inverse. This axiom has a condition, $x \ne 0$, and so it is not an equation of this form. Can another set of equations define the fields? No. The ring $\mathbb{Q} \times \mathbb{Q}$ is a product of two fields, but $(1, 0)(0, 1) = (0, 0)$, so $(1, 0)$ has no inverse. Each equation that holds in $\mathbb{Q}$ holds in $\mathbb{Q} \times \mathbb{Q}$ too, coordinate by coordinate. So no set of equations defines the fields.

In the same way, $\mathbb{Z}$ is an integral domain, but its quotient $\mathbb{Z}/4$ has $2 \cdot 2 = 0$. Each equation that holds in $\mathbb{Z}$ holds in $\mathbb{Z}/4$, since the natural map is a homomorphism onto it. So no set of equations defines the integral domains. @exr:hsp-torsion-free does the same for the torsion-free groups.

So equations survive three constructions: homomorphic images, subalgebras and products. A class defined by equations is closed under all three. Birkhoff's theorem is the converse: each class closed under the three constructions is defined by equations. The proof needs a model of the equations of a class that satisfies no other equation, and that is the free algebra of the class.

::: check chk:hsp-opening

1. Is the class of commutative rings closed under products and under homomorphic images?
2. Is $\mathbb{Z} \times \mathbb{Z}$ an integral domain? Which construction does the example use?
:::
