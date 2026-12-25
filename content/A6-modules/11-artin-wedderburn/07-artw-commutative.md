---
title: The commutative case
---

## Products of fields

For a commutative ring the Artin-Wedderburn theorem says less, and it is easier to use. The matrix rings disappear, and the division rings become fields.

::: theorem thm:artw-commutative (Commutative semisimple rings)
1. A commutative semisimple ring is a finite product of fields, unique up to order and isomorphism.
2. A commutative Artinian ring with no nilpotent element other than $0$ is a finite product of fields.
3. Let $k$ be a field and $f \in k[x]$ of degree at least $1$. Then $k[x]/(f)$ is semisimple exactly when $f$ has no square factor. If $f = c \, p_1 \cdots p_m$ with distinct monic irreducible $p_i$ and $c \in k^\times$, then $k[x]/(f) \cong \prod_{i=1}^{m} k[x]/(p_i)$.
:::

::: proof
1. By @thm:artw-artin-wedderburn, $R \cong \prod M_{n_i}(D_i)$. Each factor is commutative. If $n_i \geq 2$, then $E_{12} E_{21} = E_{11}$ and $E_{21} E_{12} = E_{22}$ differ, so $n_i = 1$. Then $D_i$ is a commutative division ring, a field. Uniqueness is part of @thm:artw-artin-wedderburn.

2. An ideal $I$ with $I^m = 0$ consists of nilpotent elements, so $I = 0$. By @thm:artw-no-nilpotent the ring is semisimple, and part 1 applies.

3. Let $f = c \, p_1 \cdots p_m$ with distinct $p_i$. The ideals $(p_i)$ are pairwise coprime, since a common factor of $p_i$ and $p_j$ would be a unit. By @thm:rcrt-crt, $k[x]/(f) \cong \prod k[x]/(p_i)$, a product of fields, which is semisimple by @prop:ssm-matrix-ring. If $p^2$ divides $f$ for some $p$ of degree at least $1$, let $g = f/p$. Then $g \notin (f)$ and $g^2 = f \cdot (f/p^2) \in (f)$. So the class of $g$ is a nonzero nilpotent element, and the ideal it generates is nilpotent. By the converse in @thm:artw-no-nilpotent, $k[x]/(f)$ is not semisimple.
:::

::: lean thm:artw-commutative
:::

Part 3 gives quick examples. Over $\mathbb{Q}$, $x^3 - x = x(x - 1)(x + 1)$, so $\mathbb{Q}[x]/(x^3 - x) \cong \mathbb{Q}^3$. Over $\mathbb{R}$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, so $\mathbb{R}[x]/(x^4 - 1) \cong \mathbb{R} \times \mathbb{R} \times \mathbb{C}$, which is $\mathbb{R}[C_4]$. Over $\mathbb{F}_2$, $x^3 + 1 = (x + 1)(x^2 + x + 1)$, so $\mathbb{F}_2[x]/(x^3 + 1) \cong \mathbb{F}_2 \times \mathbb{F}_4$. The ring $\mathbb{Z}/12$ is Artinian, and it is not a product of fields, since $6^2 = 36 \equiv 0$. The same proof as in part 3 works over $\mathbb{Z}$: since $2^2$ divides $12$, the class of $12/2 = 6$ is a nonzero nilpotent element.

In characteristic $p$ the polynomial $x^p - 1 = (x - 1)^p$ has a square factor. The ring $\mathbb{F}_p[C_p] \cong \mathbb{F}_p[x]/((x - 1)^p)$ has the nonzero nilpotent element $x - 1$, so it is not semisimple. This is the case $\operatorname{char} k \mid n$ of @thm:ssm-cyclic-group.

The condition in part 3 is "no square factor", which is weaker than "no repeated root". Over $\mathbb{Q}$ the two agree, and the test with $\gcd(f, f')$ of @alg:ssm-test decides both. Over $k = \mathbb{F}_p(t)$ the polynomial $f = x^p - t$ is irreducible, so $k[x]/(f)$ is a field. Yet $f' = 0$, and $f$ has one root of multiplicity $p$ over a splitting field (@ex:sepn-xp-t). @pit:ssm-derivative-char-p meets the same example for operators.

The idempotents of a product of fields are easy to list. In $K_1 \times \dots \times K_m$ an element $e$ with $e^2 = e$ has each coordinate $0$ or $1$, so there are $2^m$ idempotents. For $\mathbb{Q}[x]/(x^3 - x)$ the three primitive ones are the Lagrange polynomials
$$ e_0 = 1 - x^2 , \qquad e_1 = \tfrac{1}{2}(x^2 + x) , \qquad e_{-1} = \tfrac{1}{2}(x^2 - x) , $$
with $e_a(b) = 1$ if $b = a$ and $0$ for the other roots $b$ of $x^3 - x$. They add up to $1$.

::: check chk:artw-commutative
1. Write $\mathbb{Q}[x]/(x^4 - 1)$ and $\mathbb{C}[x]/(x^4 - 1)$ as products of fields.
2. Is $\mathbb{F}_3[x]/(x^2 + 1)$ semisimple? Is $\mathbb{F}_2[x]/(x^2 + 1)$?
3. For which $n$ is $\mathbb{Z}/n$ a semisimple ring?
:::
