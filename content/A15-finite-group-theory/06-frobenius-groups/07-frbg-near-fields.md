---
title: Near-fields
---

In each of the two groups of Section 6.1, exactly one element moves a given ordered pair of different points to another given pair. For $G_1$ these are the maps $x \mapsto xa + b$ of a field. What replaces the field in the case of $G_2$?

## Almost a field

::: definition def:frbg-near-field (Near-field) {lean="none: Mathlib has no near-fields"}
A **near-field** is a set $K$ with an addition and a multiplication $\circ$ such that

1. $(K, +)$ is an abelian group with the zero element 0,
2. $(K \setminus \{0\}, \circ)$ is a group, whose identity we call 1,
3. $a \circ 0 = 0$ for all $a \in K$,
4. $(a + b) \circ c = a \circ c + b \circ c$ for all $a, b, c \in K$.
:::

Only the right distributive law is required. Some books require the left one instead, and then all products are written in the other order. From rule 4 we get $0 \circ c = 0$ and $(-a) \circ c = -(a \circ c)$. So the associative law holds for all elements of $K$, including 0. A field is a near-field. A near-field with commutative multiplication satisfies both distributive laws, and it is a field.

::: example ex:frbg-dickson (Two multiplications on one set)
Let $q$ be a power of an odd prime. On the field $\mathbb{F}_{q^2}$ define
$$
a \circ b = \begin{cases} ab & \text{if } b \text{ is a square,} \\ a^q b & \text{if } b \text{ is not a square.} \end{cases}
$$
The map $a \mapsto a^q$ is an automorphism of the field, and its square is the identity. So $a \circ b = \sigma_b(a)b$, where $\sigma_b$ is the identity or this automorphism. The right distributive law is clear, and 0 is a square, so $a \circ 0 = 0$.

The multiplication is associative. For $b, c \ne 0$ the element $\sigma_c(b)$ is a square if and only if $b$ is one. So $b \circ c = \sigma_c(b)c$ is a square if and only if both of $b$ and $c$ are squares, or both are not. Hence $\sigma_{b \circ c} = \sigma_c\sigma_b$, and
$$
(a \circ b) \circ c = \sigma_c(\sigma_b(a)b)c = \sigma_c\sigma_b(a) \cdot \sigma_c(b)c = a \circ (b \circ c) .
$$
The identity is 1. For $a \ne 0$ the equation $x \circ a = 1$ has the solution $x = \sigma_a(a^{-1})$. So the nonzero elements form a group, and we have a near-field with $q^2$ elements.

It is not a field. The squares other than 0 form a group of order $(q^2 - 1)/2$, and this is more than $q - 1$. So there is a square $a$ that does not lie in $\mathbb{F}_q$, and $a^q \ne a$. Let $b$ be a nonsquare. Then $a \circ b = a^qb \ne ab = ba = b \circ a$.
:::

::: example ex:frbg-near-field-nine (The near-field with nine elements)
For $q = 3$ the rule is $a \circ b = ab$ or $a \circ b = a^3b$ on $\mathbb{F}_9 = \mathbb{F}_3(i)$. The table in @fig:frbg-near-field shows all products. For example $i \circ (1 + i) = i^3(1 + i) = 1 - i$, and $(1 + i) \circ i = i + i^2 = -1 + i$. So the two products are negatives of each other. The element $-1$ is the only one of order 2. If $b$ is not a square, then $b \circ b = b^4 = -1$. Also $i \circ i = (-i) \circ (-i) = -1$. So the group $(K \setminus \{0\}, \circ)$ has six elements of order 4. It is the quaternion group $Q_8$.

The left distributive law fails. We have $(1 + i) \circ (1 + i) = -1$. But $(1 + i) \circ 1 + (1 + i) \circ i = 1 + i + (-1 + i) = 2i$.
:::

::: figure fig:frbg-near-field {fig=a15-frbg-near-field width=0.8}
The products $a \circ b$ in the near-field with nine elements, for $a, b \ne 0$. The row gives $a$ and the column gives $b$. The first four columns belong to the squares. In the 24 shaded cells the product is different from the product $ab$ in the field $\mathbb{F}_9$.
:::

## Sharply 2-transitive groups

A group $G$ that acts on a set $X$ with at least two elements is called sharply 2-transitive if it has the following property. For all $x_1 \ne x_2$ and $y_1 \ne y_2$ in $X$ there is exactly one $g \in G$ with $gx_1 = y_1$ and $gx_2 = y_2$ (@def:prim-multiply-transitive). If $X$ is finite with $n$ elements, then $|G| = n(n - 1)$.

::: theorem thm:frbg-sharply (Near-fields and sharply 2-transitive groups) {lean="none: Mathlib has neither near-fields nor Frobenius groups"}

1. Let $K$ be a near-field, finite or infinite. The maps $x \mapsto x \circ a + b$ with $a, b \in K$ and $a \ne 0$ form a group. This group is sharply 2-transitive on $K$.
2. Let $G$ be a finite group that is sharply 2-transitive on a set $X$. Then there are a near-field $K$ and a bijection from $X$ to $K$ that turns $G$ into the group in 1.
:::

*Plan of the proof of 2.* The stabilizer $H$ of a point is a Frobenius complement, and the kernel $N$ moves the points like an addition. Since $H$ is transitive on the other points, all elements of $N \setminus \{1\}$ are conjugate, and it follows that $N$ is abelian. So $X$ becomes an abelian group. The multiplication comes from $H$: we name each element of $H$ by the point to which it sends a fixed point $e$.

::: proof
*Part 1.* For $a \ne 0$ the map $x \mapsto x \circ a$ is bijective, because it is a right multiplication in the group $K \setminus \{0\}$, and it sends 0 to 0. So all maps in question are permutations of $K$. By the distributive law
$$
(x \circ a + b) \circ c + d = x \circ (a \circ c) + (b \circ c + d) .
$$
So the set of maps is closed under composition. It contains the identity $x \circ 1 + 0$. The inverse of $x \mapsto x \circ a + b$ is given by $a \circ c = 1$ and $d = -(b \circ c)$. Hence the maps form a group.

Let $x_1 \ne x_2$ and $y_1 \ne y_2$. The two equations $x_i \circ a + b = y_i$ give $(x_1 - x_2) \circ a = y_1 - y_2$. This has exactly one solution $a$ in the group $K \setminus \{0\}$. Then $b = y_1 - x_1 \circ a$, and both equations hold for this pair.

*Part 2, two points.* If $|X| = 2$, then $|G| = 2$, and $G$ consists of the two permutations of $X$. These are the maps $x \mapsto x$ and $x \mapsto x + 1$ of $\mathbb{F}_2$.

*Part 2, the kernel.* Now let $n = |X| \ge 3$. Choose a point of $X$ and call it 0. Let $H$ be its stabilizer. The group $G$ is transitive, $|H| = n - 1 > 1$ and $|G : H| = n > 1$. Only the identity fixes two points. By @prop:frbg-descriptions $G$ is a Frobenius group with the complement $H$. This step uses the theorem of Frobenius, and so it uses that $G$ is finite. Let $N$ be the kernel. No element of $N$ other than 1 has a fixed point, and $|N| = |G : H| = n$. So for each $x \in X$ there is exactly one $n_x \in N$ with $n_x0 = x$.

For $h \in H$ we have $hn_xh^{-1}0 = hn_x0 = hx$, so
$$
hn_xh^{-1} = n_{hx} .
$$ {#eq:frbg-kernel-action}
The group $H$ is transitive on $X \setminus \{0\}$, because $G$ is 2-transitive. So all elements of $N \setminus \{1\}$ are conjugate under $H$, and they have the same order. This order is a prime $p$, since each element other than 1 has a power of prime order. Hence $N$ is a $p$-group, and $Z(N) \ne 1$ by @prop:act-p-group-center. The center is mapped to itself by $H$, so it contains all elements of $N$. Thus $N$ is abelian, and $n$ is a power of $p$.

*Part 2, the addition.* For $x, y \in X$ define $x + y$ by $n_{x+y} = n_xn_y$. Then $(X, +)$ is a group isomorphic to $N$, its zero element is 0, and $n_b(x) = n_bn_x0 = x + b$. By @eq:frbg-kernel-action each $h \in H$ satisfies $h(x + y) = hx + hy$.

*Part 2, the multiplication.* Choose a point $e \ne 0$. For each $a \ne 0$ there is exactly one $h_a \in H$ with $h_a(e) = a$. Define
$$
x \circ a = h_a(x) \quad \text{for } a \ne 0, \qquad x \circ 0 = 0 .
$$
The right distributive law holds, because $h_a$ is additive. Let $a, b \ne 0$. Then $h_bh_a(e) = h_b(a) = a \circ b$, and this point is not 0. So $h_bh_a = h_{a \circ b}$. The map $a \mapsto h_a$ is therefore a bijection from $X \setminus \{0\}$ to $H$ that reverses products. So $X \setminus \{0\}$ is a group under $\circ$, with the identity $e$. We have shown that $X$ is a near-field $K$.

*Part 2, the group.* Each $g \in G$ has the form $g = n_bh_a$ with $b \in X$ and $a \ne 0$, because $G = NH$. It is the map $x \mapsto h_a(x) + b = x \circ a + b$. So $G$ is the group in Part 1.
:::

The proof shows more. The number of elements of a finite near-field is a prime power. The group $K \setminus \{0\}$ is isomorphic to $H$, by the map $a \mapsto h_a^{-1}$. By @thm:frbg-complement-sylow its Sylow subgroups are cyclic or generalized quaternion.

For $G_1$ we get the field $\mathbb{F}_9$, and for $G_2$ the near-field of @ex:frbg-near-field-nine. Are there more on nine points? By the theorem $H$ is a group of eight invertible $2 \times 2$ matrices over $\mathbb{F}_3$, and it is cyclic or a quaternion group. The group $\mathrm{GL}_2(3)$ has order 48, and its Sylow 2-subgroups have order 16. One of them consists of the 16 maps $a \mapsto ba$ and $a \mapsto ba^3$ of $\mathbb{F}_9$ with $b \ne 0$. The map $a \mapsto ba^3$ has order 2 if $b$ is a square, and order 4 if not. So only maps $a \mapsto ba$ have order 8, and there is one cyclic subgroup of order 8. A quaternion group has only one element of order 2 and none of order 8. So it consists of the maps $a \mapsto ba$ with a square $b$ and the maps $a \mapsto ba^3$ with a nonsquare $b$. Since the Sylow subgroups are conjugate, there are exactly two sharply 2-transitive groups on nine points, up to renaming the points.

## All finite near-fields

Dickson found a general construction in 1905 [@dickson1905]. It generalizes @ex:frbg-dickson. Let $q$ be a prime power and $n \ge 1$, and suppose that

1. each prime divisor of $n$ divides $q - 1$,
2. if 4 divides $n$, then 4 divides $q - 1$.

Then the multiplication of $\mathbb{F}_{q^n}$ can be changed by powers of the automorphism $a \mapsto a^q$ such that a near-field results. For $n = 1$ nothing changes. For $n = 2$ the conditions say that $q$ is odd, and one obtains the near-fields of @ex:frbg-dickson.

Zassenhaus proved that this is almost all [@zassenhaus1935]. We state his theorem without a proof. Each finite near-field comes from Dickson's construction, with exactly seven exceptions. They have the orders
$$
5^2, \quad 7^2, \quad 11^2, \quad 11^2, \quad 23^2, \quad 29^2, \quad 59^2 .
$$

We have already met one exception. By @ex:frbg-sl25 the group $\mathbb{F}_{11}^2 \rtimes \mathrm{SL}_2(5)$ is sharply 2-transitive on 121 points, and the multiplicative group of its near-field is not solvable. The exception with 25 elements belongs to the group $\mathrm{SL}_2(3)$ (@exr:frbg-sl23).

## Infinite groups

Part 1 of the theorem holds for infinite near-fields. Part 2 needs the finite case, because it uses the kernel. Is each infinite sharply 2-transitive group also the group of a near-field? Such a group would have an abelian normal subgroup other than 1, the group of the maps $x \mapsto x + b$. Rips, Segev and Tent constructed a sharply 2-transitive group that has no abelian normal subgroup other than 1 [@rips2017]. So the answer is no.

::: check chk:frbg-near-fields
1. Compute $(1 + i) \circ (1 - i)$ and $(1 - i) \circ (1 + i)$ in the near-field with nine elements.
2. Is there a sharply 2-transitive group on a set with 15 points?
3. Show that $a \circ (-1) = -a$ in each finite near-field.
:::
