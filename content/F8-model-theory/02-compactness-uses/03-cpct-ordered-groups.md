---
title: Groups with an order
---

Addition respects the order of the integers: from $x < y$ follows $u + x < u + y$. Which groups have such an order? Compactness reduces the question to finitely generated subgroups.

## Orders and positive elements

::: definition def:cpct-orderable-group (Orderable group)
A linear order $<$ on a group $G$ is *invariant* if $x < y$ implies $uxv < uyv$ for all $x, y, u, v \in G$. A group is an **orderable group** if it has an invariant linear order.
:::

::: lean def:cpct-orderable-group
:::

So multiplication on the left and on the right must keep the order. For an abelian group the two conditions are the same. An invariant order is known if the elements larger than $1$ are known, since $x < y$ is the same as $1 < x^{-1}y$.

::: lemma lem:cpct-cone (Positive elements)
The map $< \; \mapsto P = \{x \in G : 1 < x\}$ is a bijection between the invariant linear orders on $G$ and the subsets $P$ of $G$ with these properties:

1. if $x, y \in P$, then $xy \in P$;
2. for each $x \in G$ exactly one of $x \in P$, $x = 1$, $x^{-1} \in P$ is true;
3. if $x \in P$ and $g \in G$, then $g^{-1}xg \in P$.
:::

::: proof
Let $<$ be invariant. From $1 < x$ and $1 < y$ follows $1 < x = x \cdot 1 < xy$. Multiplication of $x < 1$ by $x^{-1}$ gives $1 < x^{-1}$, and conversely, so 2 holds. Multiplication of $1 < x$ by $g^{-1}$ on the left and $g$ on the right gives 3. Conversely let $P$ have the three properties, and let $x < y$ mean $x^{-1}y \in P$. Property 2 says that two different elements are comparable in exactly one way. Property 1 gives transitivity, since $x^{-1}z = (x^{-1}y)(y^{-1}z)$. For invariance, $(uxv)^{-1}(uyv) = v^{-1}(x^{-1}y)v$ is in $P$ by 3. The two constructions are inverse to each other.
:::

::: lean lem:cpct-cone
:::

::: example ex:cpct-orders-z2 (Two kinds of orders on $\mathbb{Z}^2$)

1. In the *lexicographic order* the first coordinate decides, and the second one decides if the first ones are equal. Here $P$ consists of the pairs $(m, n)$ with $m > 0$, and of the pairs $(0, n)$ with $n > 0$. All multiples of $(0, 1)$ are smaller than $(1, 0)$.
2. Let $\alpha$ be an irrational number, and let $P$ be the set of the pairs with $m \alpha + n > 0$. If $m \alpha + n = 0$, then $m = n = 0$, because $\alpha$ is irrational. So property 2 holds. Property 1 holds too, and 3 because the group is abelian. @fig:cpct-slope shows $P$ for $\alpha = \sqrt{2}$. Here, for each positive $x$ and each $y$, some multiple of $x$ is larger than $y$.

An automorphism of $\mathbb{Z}^2$ cannot carry one order to the other. In the first order there are positive elements $x, y$ such that all multiples of $x$ are smaller than $y$, and in the second there are none.
:::

::: figure fig:cpct-slope {fig=f8-cpct-slope width=0.7}
The points of $\mathbb{Z}^2$ near the origin. The filled points are the positive elements $(m, n)$ with $m\sqrt{2} + n > 0$. They lie on one side of the line through the origin, and the line contains no other point of $\mathbb{Z}^2$. The points $(2, -3)$ and $(-2, 3)$ are close to the line, but not on it. The picture shows 63 points of the infinite group.
:::

An orderable group is *torsion-free*: only $1$ has a finite order. Indeed, if $1 < x$, then $1 < x < x^2 < x^3 < \cdots$, so no power $x^n$ with $n \geq 1$ is $1$. If $x < 1$, use $x^{-1}$. A subgroup of an orderable group is orderable, with the same order cut down to the subgroup.

## Finitely generated subgroups are enough

::: proposition prop:cpct-order-local (A local test)
A group $G$ is orderable if and only if each finitely generated subgroup of $G$ is orderable.
:::

::: proof
One direction was said above. Let each finitely generated subgroup be orderable.

*Step 1, the new symbols.* Take a relation symbol $\prec$ and a constant $c_g$ for each $g \in G$.

*Step 2, the sentences.* Let $\Sigma$ contain the axioms of linear orders for $\prec$, the sentences $c_g \neq c_h$ for $g \neq h$, and the sentences
$$ c_g \prec c_h \to c_{ugv} \prec c_{uhv} \qquad \text{for all } g, h, u, v \in G . $$

*Step 3, a finite part.* It contains sentences for finitely many choices of $g, h, u, v$. Let $H$ be the subgroup that these elements generate. It is finitely generated, and it contains also the products $ugv$ and $uhv$.

*Step 4, a model of the finite part.* Take $H$ with an invariant order. Let $c_g$ have the value $g$ for $g \in H$, and any value for the others. The finite part is true.

By compactness there is a model $\mathfrak{M}$ of $\Sigma$. For $g, h \in G$ let $g < h$ if $\mathfrak{M} \models c_g \prec c_h$. As in @thm:cpct-order-extension this is a linear order on $G$, and the last sentences make it invariant.
:::

::: lean prop:cpct-order-local
:::

::: theorem thm:cpct-levi (Levi)
An abelian group is orderable if and only if it is torsion-free.
:::

::: proof
Each orderable group is torsion-free. Let $G$ be abelian and torsion-free. By @prop:cpct-order-local it is enough to order a finitely generated subgroup $H$. By @cor:fab-torsion-free, $H$ is isomorphic to $\mathbb{Z}^n$ for some $n$. Let $P$ be the set of the elements of $\mathbb{Z}^n$ that are not $0$ and whose first coordinate different from $0$ is positive. This is the lexicographic order. The sum of two elements of $P$ is in $P$: look at the first place where one of them is not $0$. Property 2 of @lem:cpct-cone holds, since $x$ and $-x$ have opposite coordinates, and property 3 holds because the group is abelian.
:::

::: lean thm:cpct-levi
:::

For example, the additive group of $\mathbb{C}$ is orderable, and so is each vector space over $\mathbb{Q}$. But the field $\mathbb{C}$ has no order that both operations respect, since $-1$ is a square.

## A torsion-free group without an order

For groups that are not abelian, "torsion-free" is not enough. Let
$$ K = \langle a, b : a^{-1} b a = b^{-1} \rangle . $$

::: example ex:cpct-klein (The group with $a^{-1}ba = b^{-1}$)
*A model.* On $\mathbb{Z}^2$ define a product by
$$ (m, n) \cdot (p, q) = (m + p, \; (-1)^p n + q) . $$
It is associative: both ways to multiply $(m, n)$, $(p, q)$, $(r, s)$ give $(m + p + r, \; (-1)^{p + r} n + (-1)^r q + s)$. The neutral element is $(0, 0)$, and the inverse of $(m, n)$ is $(-m, -(-1)^m n)$. So we have a group $W$. With $a' = (1, 0)$ and $b' = (0, 1)$ we get
$$ a'^{-1} b' a' = (-1, 1) \cdot (1, 0) = (0, -1) = b'^{-1} . $$

*The model is $K$.* By @thm:pres-dyck there is a homomorphism from $K$ to $W$ with $a \mapsto a'$ and $b \mapsto b'$. In $K$ the relation gives $b a = a b^{-1}$ and also $b a^{-1} = a^{-1} b^{-1}$, and from these $b^{-1} a = a b$ and $b^{-1} a^{-1} = a^{-1} b$. So we can move all letters $a^{\pm 1}$ to the left, and each element of $K$ has the form $a^m b^n$. Its image is $a'^m b'^n = (m, n)$. Different pairs have different images, so the homomorphism is an isomorphism.

*$K$ is torsion-free.* The first coordinate of $(m, n)^k$ is $km$. For $m \neq 0$ it is not $0$ if $k \geq 1$. For $m = 0$ the power is $(0, kn)$, and this is $(0, 0)$ only if $n = 0$.

*$K$ is not orderable.* Suppose that $<$ is an invariant order. We have $b \neq 1$. If $1 < b$, then $1 < a^{-1} b a = b^{-1}$, so $b < 1$, a contradiction. If $b < 1$, the same step gives $b^{-1} < 1$, so $1 < b$, again a contradiction.
:::

The proof of the last part needs both sides of the multiplication. An order that only the left multiplication keeps does exist on $K$ (@exr:cpct-left-order). For free groups see @exr:cpct-free-orderable.

::: check chk:cpct-ordered-groups

1. Is $\mathbb{Z} \times \mathbb{Z}/2$ orderable?
2. How many invariant orders does $\mathbb{Z}$ have?
3. Which positive elements does $\mathbb{Z}^2$ have in the order with $(m, n) > 0$ if $n > 0$, or if $n = 0$ and $m > 0$? Does the line of @fig:cpct-slope exist here?
:::
