---
title: Products and coproducts
---

The simplest universal properties concern one object, or two objects side by side. This section names them in a general category, and finds them in sets, groups, rings, vector spaces, spaces and posets. In each case the object is unique up to a unique isomorphism, and the proof is the same for all cases.

## Terminal and initial objects

Chapter 3 met these objects in passing (@sec:eqv-invariance). Here is their definition.

::: definition def:lim-terminal (Terminal and initial objects)
Let $\mathcal{C}$ be a category. An object $T$ of $\mathcal{C}$ is a **terminal object** when each object $X$ has exactly one morphism $X \to T$. An object $I$ is an **initial object** when each object $X$ has exactly one morphism $I \to X$.
:::

::: lean def:lim-terminal
:::

An initial object of $\mathcal{C}$ is a terminal object of $\mathcal{C}^{\mathrm{op}}$. So each statement about terminal objects gives a statement about initial objects, by the duality principle (@thm:cat-duality).

::: example ex:lim-terminal (Terminal and initial objects)
1. *Sets.* Each set $\{\ast\}$ with one element is terminal in $\mathsf{Set}$, since the only map $X \to \{\ast\}$ is constant. The empty set is initial, since the empty map is the only map $\varnothing \to X$.
2. *Groups.* The trivial group $\{1\}$ is terminal and initial in $\mathsf{Grp}$. A homomorphism $\{1\} \to G$ must send $1$ to $1$. The zero space is terminal and initial in $\mathsf{Vect}_K$ in the same way.
3. *Rings.* The zero ring $\{0\}$ is terminal in $\mathsf{Ring}$. The ring $\mathbb{Z}$ is initial: a homomorphism $\mathbb{Z} \to R$ sends $1$ to $1$, so it sends $n$ to $n \cdot 1$.
4. *Spaces.* A point is terminal in $\mathsf{Top}$, and the empty space is initial.
5. *Posets.* In the category of a poset there is at most one morphism between two objects. So $x$ is terminal exactly when $y \le x$ for all $y$, that is when $x$ is the greatest element. An initial object is a least element. The poset $\mathbb{Z}$ has neither.
:::

::: proposition prop:lim-terminal-unique (Terminal objects are unique)
Let $T$ and $T'$ be terminal objects of a category. There is exactly one morphism $T \to T'$, and it is an isomorphism. The same holds for two initial objects.
:::

::: proof
Let $f \colon T \to T'$ and $g \colon T' \to T$ be the unique morphisms. Then $g \circ f$ and $1_T$ are both morphisms $T \to T$. Since $T$ is terminal there is only one such morphism, so $g \circ f = 1_T$. In the same way $f \circ g = 1_{T'}$. So $f$ is an isomorphism, and it is the only morphism $T \to T'$. The case of initial objects is the dual statement.
:::

::: lean prop:lim-terminal-unique
:::

## Products

The product of two sets comes with its two projections, and a map into it is a pair of maps. The definition keeps this property and drops the elements.

::: definition def:lim-product (Product and coproduct)
Let $\mathcal{C}$ be a category, and let $(X_i)_{i \in I}$ be a family of objects indexed by a set $I$. A **categorical product** of the family is an object $P$ with morphisms $p_i \colon P \to X_i$, the projections, such that the following holds. For each object $T$ and each family of morphisms $f_i \colon T \to X_i$, there is exactly one morphism $u \colon T \to P$ with $p_i \circ u = f_i$ for all $i$.

A **coproduct** of the family is an object $S$ with morphisms $\iota_i \colon X_i \to S$, the inclusions, such that for each family $f_i \colon X_i \to T$ there is exactly one $v \colon S \to T$ with $v \circ \iota_i = f_i$ for all $i$.
:::

::: lean def:lim-product
:::

We write $\prod_i X_i$ for a product and $\coprod_i X_i$ for a coproduct. For two objects we write $X \times Y$ and $X \sqcup Y$. The morphism $u$ for a pair $f$, $g$ is $\langle f, g \rangle \colon T \to X \times Y$, and the morphism $v$ is $[f, g] \colon X \sqcup Y \to T$. A coproduct in $\mathcal{C}$ is a product in $\mathcal{C}^{\mathrm{op}}$.

The product of the empty family is an object $P$ with exactly one morphism from each $T$, since the family of the $f_i$ is empty. So it is a terminal object. In the same way, the coproduct of the empty family is an initial object. Two products of one family are isomorphic by exactly one isomorphism that respects the projections. The proof is that of @prop:lim-terminal-unique, and @sec:lim-general proves it for all limits at once.

@fig:lim-product draws the property for two sets.

::: figure fig:lim-product {fig=f6-lim-product width=0.85}
The product of two sets. Left: two maps $f \colon T \to X$ and $g \colon T \to Y$ factor through the projections $p_1$ and $p_2$ by exactly one map $\langle f, g \rangle$, dashed. Right: $X = \{a, b\}$, $Y = \{1, 2, 3\}$, and $X \times Y$ as a grid of six points, with $p_1$ and $p_2$ read off the columns and the rows. The program checks the property for these two sets and every set $T$ with at most three elements. It also checks that a set of six elements with other maps to $X$ and $Y$ fails the test.
:::

::: example ex:lim-products (Products in six categories)
1. *Sets.* The cartesian product $X \times Y$ with the two projections is a product in $\mathsf{Set}$. For $f \colon T \to X$ and $g \colon T \to Y$, the map $u(t) = (f(t), g(t))$ satisfies $p_1 \circ u = f$ and $p_2 \circ u = g$. It is the only one, since these equations fix both coordinates of $u(t)$. The same proof works for a family, with $\prod_i X_i$ the set of the families $(x_i)_{i \in I}$.
2. *Groups.* The [[direct-product|direct product]] $G \times H$ (A3, @def:sdp-direct-product) is a product in $\mathsf{Grp}$. The projections are homomorphisms. For homomorphisms $f$ and $g$, the map $\langle f, g \rangle$ of sets is a homomorphism, since $(f(st), g(st)) = (f(s), g(s)) (f(t), g(t))$. It is the only one, since it is the only map of sets.
3. *Rings.* The [[product-ring|product ring]] $R \times S$ (A4, @def:rcrt-product-ring) is a product in $\mathsf{Ring}$, by the same proof. Its identity is $(1, 1)$, and $\langle f, g \rangle$ sends $1$ to it.
4. *Vector spaces.* The space $V \times W$ of pairs, with the operations by coordinates, is a product in $\mathsf{Vect}_K$, again with $\langle f, g \rangle (t) = (f(t), g(t))$.
5. *Spaces.* The set $X \times Y$ with the [[product-topology|product topology]] is a product in $\mathsf{Top}$. The projections are continuous, and a map into $X \times Y$ is continuous exactly when both coordinates are (G1, @thm:spq-product-universal). The box topology on an infinite product (G1, @def:spq-box) makes the projections continuous too, but it fails the property: the diagonal map $\mathbb{R} \to \mathbb{R}^{\mathbb{N}}$ has continuous coordinates and is not continuous for it.
6. *Posets.* In a poset, a pair of morphisms $t \to x$ and $t \to y$ says that $t$ is a lower bound of $x$ and $y$. So a product of $x$ and $y$ is a lower bound $p$ with $t \le p$ for each lower bound $t$. It is the greatest lower bound $x \wedge y$. In the divisors of $12$ under divisibility (@ex:cat-divisors), the product of $4$ and $6$ is $\gcd(4, 6) = 2$.
:::

In the first five cases, the underlying set of the product is the product of the underlying sets. @sec:lim-preservation explains this pattern. A product need not exist. The poset $\{0, 1\}$ with no order between $0$ and $1$ has no product of $0$ and $1$, since they have no lower bound. @sec:lim-construction shows that the category of fields has no product of $\mathbb{F}_2$ and $\mathbb{F}_3$.

## Coproducts

Coproducts are the dual notion, and they differ more from one category to the next.

::: example ex:lim-coproducts (Coproducts in five categories)
1. *Sets.* The disjoint union $X \sqcup Y = (X \times \{1\}) \cup (Y \times \{2\})$, with $\iota_1(x) = (x, 1)$ and $\iota_2(y) = (y, 2)$, is a coproduct in $\mathsf{Set}$. For $f \colon X \to T$ and $g \colon Y \to T$, the map $[f, g]$ is $f$ on the first copy and $g$ on the second, and the equations $v \circ \iota_1 = f$ and $v \circ \iota_2 = g$ fix $v$ on each copy. A set of $2$ elements and a set of $3$ elements have a coproduct of $5$ elements and a product of $6$.
2. *Abelian groups.* The direct sum $A \oplus B$, which is the group $A \times B$, with $\iota_1(a) = (a, 0)$ and $\iota_2(b) = (0, b)$, is a coproduct in $\mathsf{Ab}$. For homomorphisms $f \colon A \to C$ and $g \colon B \to C$, the map $[f, g](a, b) = f(a) + g(b)$ is a homomorphism, since $C$ is abelian. It is the only one, since $(a, b) = \iota_1(a) + \iota_2(b)$. The direct sum of vector spaces is a coproduct in $\mathsf{Vect}_K$ in the same way.
3. *Groups.* Let $G$ and $H$ be groups. Their free product $G \ast H$ is the group with the presentation (A3, @def:pres-presentation) whose generators are the elements of $G \sqcup H$, and whose relations come from the products of $G$ and of $H$. They are $[g][g'] = [g g']$ for $g, g' \in G$, and the same for $H$. The maps $\iota_1(g) = [g]$ and $\iota_2(h) = [h]$ are homomorphisms, by these relations. Let $\varphi \colon G \to K$ and $\psi \colon H \to K$ be homomorphisms. Send $[x]$ to $\varphi(x)$ for $x \in G$ and $[y]$ to $\psi(y)$ for $y \in H$. This map of generators respects the relations, since $\varphi$ and $\psi$ are homomorphisms. So von Dyck's theorem (A3, @thm:pres-dyck) gives exactly one homomorphism $[\varphi, \psi]$ that extends it. So $G \ast H$ is a coproduct in $\mathsf{Grp}$.
4. *Spaces.* The disjoint union $X \sqcup Y$ with the [[final-topology|final topology]] of the two inclusions is a coproduct in $\mathsf{Top}$. A map out of it is continuous exactly when its two restrictions are (G1, @thm:tmap-final-universal).
5. *Posets.* Dually to the products, a coproduct of $x$ and $y$ in a poset is a [[least-upper-bound|least upper bound]] $x \vee y$. In the divisors of $12$ it is the least common multiple.
:::

In $\mathsf{Grp}$ the product and the coproduct are far apart. The group $\mathbb{Z} \times \mathbb{Z}$ is abelian. The group $\mathbb{Z} \ast \mathbb{Z}$ is the free group on two generators $a$ and $b$. The reason is that a homomorphism from $\mathbb{Z} \ast \mathbb{Z}$ to $K$ is a pair of elements of $K$, and so is a homomorphism from the free group on $a$ and $b$. Then @thm:yon-unique makes the two groups isomorphic. So $ab \ne ba$ in $\mathbb{Z} \ast \mathbb{Z}$. The group $\mathbb{Z}/2 \ast \mathbb{Z}/2$ is infinite, although both factors are finite. Let $s(x) = -x$ and $t(x) = 1 - x$ act on $\mathbb{Z}$. Both have order $2$, so each gives a homomorphism from $\mathbb{Z}/2$ to the group of the bijections of $\mathbb{Z}$, and $[s, t]$ is a homomorphism from $\mathbb{Z}/2 \ast \mathbb{Z}/2$ to that group. The image of the product of the two generators is $s \circ t \colon x \mapsto x - 1$, which has infinite order. So the product of the generators has infinite order in $\mathbb{Z}/2 \ast \mathbb{Z}/2$ too.

## One object, two roles

In $\mathsf{Ab}$ the direct sum is a product and a coproduct, with the same object $A \times B$. @fig:lim-coproduct draws it beside the disjoint union of sets.

::: figure fig:lim-coproduct {fig=f6-lim-coproduct width=0.9}
Left: the coproduct in $\mathsf{Set}$. The sets $X$ and $Y$ go into $X \sqcup Y$ by $\iota_1$ and $\iota_2$, and two maps $f \colon X \to T$ and $g \colon Y \to T$ give exactly one map $[f, g]$, dashed. Right: in $\mathsf{Ab}$, the direct sum $A \oplus B$ has the inclusions $\iota_1$, $\iota_2$ and the projections $p_1$, $p_2$, so it is a product and a coproduct. The program checks the property of $X \sqcup Y$ for $X = \{a, b\}$, $Y = \{1, 2, 3\}$ and each $T$ with at most three elements, and that of $\mathbb{Z}/2 \oplus \mathbb{Z}/3$ for homomorphisms to $\mathbb{Z}/n$ with $n \le 6$. It also checks the equations $p_1 \iota_1 = 1$, $p_2 \iota_1 = 0$, $p_1 \iota_2 = 0$, $p_2 \iota_2 = 1$ and $\iota_1 p_1 + \iota_2 p_2 = 1$.
:::

The equations in @fig:lim-coproduct characterize this case. Let $A$, $B$ and $S$ be abelian groups, with homomorphisms $\iota_1 \colon A \to S$, $\iota_2 \colon B \to S$, $p_1 \colon S \to A$ and $p_2 \colon S \to B$. Assume that $p_1 \iota_1 = 1_A$, $p_2 \iota_2 = 1_B$, $p_2 \iota_1 = 0$, $p_1 \iota_2 = 0$ and $\iota_1 p_1 + \iota_2 p_2 = 1_S$. Then $(S, p_1, p_2)$ is a product. For $f \colon T \to A$ and $g \colon T \to B$, the morphism $u = \iota_1 f + \iota_2 g$ has $p_1 u = f$ and $p_2 u = g$. If $u'$ is another, then $u' = (\iota_1 p_1 + \iota_2 p_2) u' = \iota_1 f + \iota_2 g = u$. The dual proof shows that $(S, \iota_1, \iota_2)$ is a coproduct. Chapter 9 calls such an object a biproduct, and it is the base of abelian categories.

In $\mathsf{Set}$, $\mathsf{Grp}$ and $\mathsf{Top}$ the product and the coproduct differ. In $\mathsf{Ab}$ an infinite product and an infinite coproduct differ too. The coproduct of the family $(\mathbb{Z})_{n \in \mathbb{N}}$ is the subgroup of the sequences with finitely many nonzero terms, and $[f_n]$ sends $(a_n)$ to the finite sum of the $f_n(a_n)$. This group is countable, and the product $\mathbb{Z}^{\mathbb{N}}$ is not, so the two are not isomorphic.

::: check chk:lim-products
1. Find the terminal and the initial objects of the category of a poset with a least element and no greatest element.
2. In $\mathsf{Set}$, write the map $\langle f, g \rangle$ for $f(t) = t^2$ and $g(t) = t + 1$, from $\mathbb{Z}$ to $\mathbb{Z} \times \mathbb{Z}$.
3. In the divisors of $12$, find the product and the coproduct of $3$ and $4$.
:::
