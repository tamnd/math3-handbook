---
title: Filtered colimits
---

The colimit of a chain of sets is its union, and each element of the union lies in one set of the chain. Two elements are equal when they become equal at a later stage. This section finds the shapes for which every colimit of sets has this simple form. For these shapes, colimits commute with finite limits, so a colimit of groups along such a shape is a colimit of the underlying sets.

## Filtered categories

A [[directed-set|directed set]] has an upper bound for any two of its elements. A filtered category asks the same for objects, and also asks that two parallel morphisms become equal later.

::: definition def:lim-filtered (Filtered category and filtered colimit)
A category $J$ is a **filtered category** when the following three conditions hold.

1. $J$ has at least one object.
2. For objects $i$ and $j$ there are an object $k$ and morphisms $i \to k$ and $j \to k$.
3. For parallel morphisms $u, v \colon i \to j$ there is a morphism $w \colon j \to k$ with $w \circ u = w \circ v$.

A **filtered colimit** is a colimit of a diagram $D \colon J \to \mathcal{C}$ with $J$ small and filtered.
:::

::: lean def:lim-filtered
:::

Three kinds of categories are filtered.

1. A directed set, as a preorder. Condition 3 holds with $w = 1_j$, since a preorder has at most one morphism $i \to j$. The chain $\mathbb{N}$ is an example.
2. A category with a terminal object $1$. For parallel $u, v \colon i \to j$, the composites of $u$ and $v$ with the morphism $j \to 1$ are equal, since there is only one morphism $i \to 1$.
3. The opposite of the poset of the open neighbourhoods of a point $a$ in a space. Two neighbourhoods $U$ and $V$ contain the neighbourhood $U \cap V$, which is an upper bound in the opposite order.

The discrete category with two objects is not filtered, since condition 2 fails. The parallel pair is not filtered: its two morphisms $u, v \colon 0 \to 1$ are different, and the only morphism out of $1$ is $1_1$. The category $\mathsf{B}G$ of a group $G \ne \{e\}$ is not filtered either, since $w g = w$ fails for $g \ne e$. So the shapes of a coproduct and of a coequalizer are not filtered.

The three conditions give cocones over the finite pieces of $J$. A finite category has finitely many objects and morphisms.

::: lemma lem:lim-finite-cocone (Finite diagrams in a filtered category)
Let $J$ be filtered, and let $F \colon K \to J$ be a diagram with $K$ finite. Then $F$ has a cocone.
:::

::: proof
By conditions 1 and 2 and induction on the number of objects of $K$, there are an object $j_0$ and morphisms $a_k \colon F(k) \to j_0$ for all objects $k$ of $K$. The cocone condition may fail. For each morphism $e \colon k \to k'$ of $K$, the morphisms $a_{k'} \circ F(e)$ and $a_k$ from $F(k)$ to $j_0$ are parallel. Condition 3 gives $w_e \colon j_0 \to j_e$ with $w_e \circ a_{k'} \circ F(e) = w_e \circ a_k$.

By condition 2 again, all $j_e$ have morphisms $b_e \colon j_e \to j_1$ to one object $j_1$. The composites $b_e \circ w_e \colon j_0 \to j_1$ are parallel, and finitely many uses of condition 3 give $c \colon j_1 \to j_2$ with all $c \circ b_e \circ w_e$ equal to one morphism $w$. Then the morphisms $w \circ a_k$ form a cocone with apex $j_2$: for each $e \colon k \to k'$,
$$ w \circ a_{k'} \circ F(e) = c \circ b_e \circ w_e \circ a_{k'} \circ F(e) = c \circ b_e \circ w_e \circ a_k = w \circ a_k . $$
:::

::: lean lem:lim-finite-cocone
:::

## Filtered colimits of sets

In the colimit of @prop:lim-set, the relation $\sim$ is generated, and two elements can be equal through a long chain of steps. For a filtered shape, one step is enough.

::: proposition prop:lim-filtered-set (Filtered colimits of sets)
Let $J$ be small and filtered, and let $D \colon J \to \mathsf{Set}$ be a diagram. On the disjoint union $\coprod_i D(i)$, let $(i, x) \approx (j, y)$ when there are morphisms $u \colon i \to k$ and $v \colon j \to k$ with $D(u)(x) = D(v)(y)$. Then $\approx$ is the equivalence relation $\sim$ of @prop:lim-set. So the colimit of $D$ is $\coprod_i D(i) / {\approx}$. Each element of the colimit is $s_i(x)$ for some $i$ and $x$, and $s_i(x) = s_i(x')$ exactly when $D(w)(x) = D(w)(x')$ for some $w \colon i \to k$.
:::

::: proof
The relation $\approx$ is reflexive, with $u = v = 1_i$, and symmetric. For transitivity, let $(i, x) \approx (j, y)$ by $u \colon i \to k$ and $v \colon j \to k$, and $(j, y) \approx (l, z)$ by $v' \colon j \to k'$ and $w' \colon l \to k'$. Condition 2 gives $a \colon k \to m$ and $b \colon k' \to m$. The morphisms $a \circ v$ and $b \circ v'$ from $j$ to $m$ are parallel, so condition 3 gives $c \colon m \to n$ with $c \circ a \circ v = c \circ b \circ v'$. Then
$$ D(c a u)(x) = D(c a v)(y) = D(c b v')(y) = D(c b w')(z) , $$
so $(i, x) \approx (l, z)$.

The relation $\approx$ contains the generating pairs of $\sim$: for $u \colon i \to j$, take $u$ and $1_j$. If $(i, x) \approx (j, y)$ by $u$ and $v$, then $(i, x) \sim (k, D(u)(x)) = (k, D(v)(y)) \sim (j, y)$. So $\approx$ is the smallest equivalence relation that contains the generating pairs, which is $\sim$.

For the last claim, let $s_i(x) = s_i(x')$, by $u, v \colon i \to k$ with $D(u)(x) = D(v)(x')$. Condition 3 gives $c$ with $c \circ u = c \circ v$, and $w = c \circ u$ works. The converse is clear from the definition of $\approx$.
:::

::: lean prop:lim-filtered-set
:::

@fig:lim-filtered draws the first rows of a chain of groups whose union is $\mathbb{Q}$.

::: figure fig:lim-filtered {fig=f6-lim-filtered width=0.8}
The chain of groups $\frac{1}{n!} \mathbb{Z}$ and its union $\mathbb{Q}$. The four rows show, for $n = 1, 2, 3, 4$, the points $0, 1/n!, \dots, 1$ of $\frac{1}{n!} \mathbb{Z}$ in the interval $[0, 1]$. Each row is contained in the next, and the union of the chain is $\mathbb{Q}$. The program checks that $\frac{1}{n!} \mathbb{Z} \subseteq \frac{1}{(n+1)!} \mathbb{Z}$ for $n \le 6$, and that each fraction $p/q$ with $1 \le q \le 30$ lies in $\frac{1}{q!} \mathbb{Z}$. It computes the colimit of the chain of the finite sets of the rows by union-find, and finds the $25$ points of the last row.
:::

1. *The rationals.* The groups $\frac{1}{n!} \mathbb{Z}$ form a chain, since $\frac{1}{n!} = \frac{n+1}{(n+1)!}$. Each fraction $p/q$ with $q \ge 1$ lies in $\frac{1}{q!} \mathbb{Z}$, since $q$ divides $q!$. So the colimit of the chain in $\mathsf{Set}$ is $\mathbb{Q}$. It is also the colimit in $\mathsf{Ab}$. Two elements of the union lie in one group of the chain, so their sum is defined there, and a cocone of homomorphisms gives a homomorphism on the union.
2. *The Prüfer group.* Fix a prime $p$, and let $D(n) = \mathbb{Z}/p^n$, with the maps $\mathbb{Z}/p^n \to \mathbb{Z}/p^{n+1}$, $x \mapsto p x$. The maps $x \mapsto x / p^n$ identify $\mathbb{Z}/p^n$ with the subgroup $\frac{1}{p^n} \mathbb{Z} / \mathbb{Z}$ of $\mathbb{Q}/\mathbb{Z}$. Under these maps, $x \mapsto p x$ becomes the inclusion, since $x / p^n = p x / p^{n+1}$. So the colimit is the union $\mathbb{Z}[1/p] / \mathbb{Z}$, the Prüfer group. It is infinite, and each of its elements has order a power of $p$.
3. *Germs.* Let $a$ be a point of a space $X$. The rule $U \mapsto C(U, \mathbb{R})$, with the restrictions, is a diagram on the opposite of the poset of the open neighbourhoods of $a$. By @prop:lim-filtered-set, its colimit is the set of the germs at $a$: two functions have the same germ when they agree on some smaller neighbourhood of $a$. Here the maps are not injective, so the colimit is not a union. Chapter 12 calls this colimit a stalk.

## Filtered colimits commute with finite limits

Let $D \colon J \times K \to \mathsf{Set}$ be a functor. Write $D(u, k)$ for $D(u, 1_k)$, and $D(j, e)$ for $D(1_j, e)$. For each $k$, let $C(k) = \operatorname{colim}_j D(j, k)$, and write $[j, y]$ for the class of $y \in D(j, k)$. The maps $(x_k)_k \mapsto ([j, x_k])_k$ from $\lim_k D(j, k)$ to $\lim_k C(k)$ form a cocone in $j$. So they give a map
$$ \varphi \colon \operatorname{colim}_j \lim_k D(j, k) \to \lim_k \operatorname{colim}_j D(j, k) . $$

::: theorem thm:lim-filtered-commute (Filtered colimits commute with finite limits)
Let $J$ be small and filtered, let $K$ be finite, and let $D \colon J \times K \to \mathsf{Set}$ be a functor. Then the map $\varphi$ is a bijection.
:::

::: proof
By @prop:lim-filtered-set, an element of the source of $\varphi$ is a class $[j, x]$ of a compatible family $x = (x_k)$ of $D(j, -)$, and $\varphi([j, x]) = ([j, x_k])_k$. Two morphisms $u$ and $v$ of $J$ with $[j, y] = [j, y']$ in $C(k)$ can be replaced by one morphism $w \colon j \to m$ with $D(w, k)(y) = D(w, k)(y')$, by the last claim of @prop:lim-filtered-set.

*Surjective.* Let $(c_k) \in \lim_k C(k)$, with $c_k = [j_k, y_k]$. Since $K$ has finitely many objects, conditions 1 and 2 give an object $j$ with morphisms $a_k \colon j_k \to j$. Replace $y_k$ by $D(a_k, k)(y_k)$, which has the same class. So $c_k = [j, y_k]$ with one $j$ for all $k$. For each morphism $e \colon k \to k'$ of $K$, compatibility says $[j, D(j, e)(y_k)] = [j, y_{k'}]$ in $C(k')$. So there is $w_e \colon j \to j_e$ with
$$ D(w_e, k')(D(j, e)(y_k)) = D(w_e, k')(y_{k'}) . $$
The morphisms $w_e$ form a finite diagram in $J$. By @lem:lim-finite-cocone it has a cocone, with apex $j^\ast$, a morphism $b \colon j \to j^\ast$, and morphisms $b_e \colon j_e \to j^\ast$ with $b_e \circ w_e = b$. Then $D(b, k')(D(j, e)(y_k)) = D(b, k')(y_{k'})$ for each $e$. Let $z_k = D(b, k)(y_k)$. Since $D$ is a functor on $J \times K$, $D(j^\ast, e) \circ D(b, k) = D(b, k') \circ D(j, e)$. So
$$ D(j^\ast, e)(z_k) = D(b, k')(D(j, e)(y_k)) = D(b, k')(y_{k'}) = z_{k'} , $$
and $z = (z_k)$ is a compatible family of $D(j^\ast, -)$. Its image is $\varphi([j^\ast, z]) = ([j^\ast, z_k])_k = (c_k)$.

*Injective.* Let $[j, x]$ and $[j', x']$ have the same image. By condition 2 we can move both to one object, so let $j = j'$. For each object $k$, $[j, x_k] = [j, x'_k]$ in $C(k)$, so there is $w_k \colon j \to m_k$ with $D(w_k, k)(x_k) = D(w_k, k)(x'_k)$. By @lem:lim-finite-cocone the finite diagram of the $w_k$ has a cocone, with a morphism $b \colon j \to m$ that factors through each $w_k$. Then $D(b, k)(x_k) = D(b, k)(x'_k)$ for all $k$. So the image of $x$ and the image of $x'$ in $\lim_k D(m, k)$ are equal, and $[j, x] = [j, x']$.
:::

::: lean thm:lim-filtered-commute
:::

The two hypotheses are needed. Two examples show this, and a third shows the theorem at work.

1. *An infinite limit.* Let $J = \mathbb{N}$, let $K$ be the discrete category on $\mathbb{N}$, and let $D(n, k) = \{\ast\}$ for $k < n$ and $D(n, k) = \varnothing$ for $k \ge n$, with the only possible maps. Each $\operatorname{colim}_n D(n, k)$ is a point, so the right side of $\varphi$ is a point. Each product $\prod_k D(n, k)$ is empty, since its factor $D(n, n)$ is empty. So the left side is empty.
2. *A coproduct.* Let $J$ be the discrete category with two objects, which is not filtered, and let $K$ be discrete with two objects. A functor $D$ is four sets, $A(j) = D(j, 0)$ and $B(j) = D(j, 1)$. For $A = (1, 3)$ and $B = (2, 4)$, the colimit of the products is $1 \cdot 2 + 3 \cdot 4 = 14$ elements. The product of the colimits has $4 \cdot 6 = 24$ elements.
3. *A chain.* For the chain $0 \to 1 \to 2$, a filtered category, let $A$ be the inclusions $\{0\} \subseteq \{0, 1\} \subseteq \{0, 1, 2\}$, and $B$ the inclusions of sets of sizes $2, 3, 4$. The colimit of $A \times B$ has $12 = 3 \cdot 4$ elements, as the theorem says.

The test `TestFilteredCommutes` of the package `finlim` computes the last two examples with `Colimit`, and finds $14$, $24$ and $12$.

The theorem explains the example of the rationals. The group law of a group $G$ is a map $G \times G \to G$, and the theorem with $K$ discrete on two objects says that $\operatorname{colim}_j (G_j \times G_j)$ is $(\operatorname{colim}_j G_j) \times (\operatorname{colim}_j G_j)$. So the group laws of a filtered diagram of groups give a group law on the colimit of the sets. In this way, the forgetful functor $\mathsf{Grp} \to \mathsf{Set}$ preserves filtered colimits, while it does not preserve coproducts (@sec:lim-preservation). The same holds for rings and modules.

::: check chk:lim-filtered
1. Is the poset $\{a, b, c\}$ with $a \le c$ and $b \le c$ a filtered category? Is the poset $\{a, b\}$ with no relation between $a$ and $b$ filtered?
2. Let $D \colon \mathbb{N} \to \mathsf{Ab}$ send each $n$ to $\mathbb{Z}$, and each morphism $n \to n + 1$ to multiplication by $2$. Show that the class of $(n, x)$ in the colimit equals the class of $(n + 1, 2x)$, and that $[(n, x)] \mapsto x / 2^n$ is a bijection from the colimit to $\mathbb{Z}[1/2]$.
3. In the Prüfer group $\operatorname{colim}_n \mathbb{Z}/2^n$, find the order of the class of $3 \in \mathbb{Z}/8$.
:::
