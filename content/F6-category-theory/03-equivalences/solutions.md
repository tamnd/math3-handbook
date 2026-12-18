---
title: Solutions
---

## Check yourself

::: answer chk:eqv-opening
1. A morphism from $2$ to $3$ is a $3 \times 2$ matrix, with $6$ entries in $K$, so there are $q^6$. A linear map $K^2 \to K^3$ is fixed by the images of the two standard vectors, each one of $q^3$ vectors, so there are $q^6$ too. This is the bijection of @prop:fnt-mat-vect.
2. For example $\mathbb{R}^3$, the polynomials of degree less than $3$, and the functions from a set with $3$ elements to $\mathbb{R}$.
3. The objects $3$ and $-3$.
:::

::: answer chk:eqv-isomorphism
1. Yes: the identity functor is its own inverse. Yes: if $G$ is an inverse of $F$ and $G'$ an inverse of $F'$, then $G \circ G'$ is an inverse of $F' \circ F$.
2. Yes. The map $x \mapsto 1 - x$ is a bijection with $x \le y$ in $P$ exactly when $1 - x \le 1 - y$ in $Q$, so it is an order isomorphism.
3. It is not a bijection on objects. No abelian group is equal to $S_3$, so $S_3$ is not in the image, and @prop:eqv-iso-bijective fails.
:::

::: answer chk:eqv-equivalence
1. The classes are $\{0\}$ and $\{n, -n\}$ for $n \ge 1$, so $P/{\sim}$ is the chain $0 < 1 < 2 < \dots$, a copy of $(\mathbb{N}, \le)$. On the class of $5$, $G$ is $5$ or $-5$.
2. The derivative sends $1$ to $0$ and $t$ to $1$. So the columns of $G(T)$ are $(0, 0)$ and $(1, 0)$, and $G(T)$ is the matrix with rows $(0, 1)$ and $(0, 0)$.
3. Let $(F, G, \eta, \varepsilon)$ be an equivalence from $\mathcal{C}$ to a groupoid $\mathcal{D}$, and $f \colon X \to X'$ a morphism of $\mathcal{C}$. Then $F(f)$ is an isomorphism, so $G(F(f))$ is one by @prop:fnt-preserves-iso. By naturality $f = \eta_{X'}^{-1} \circ G(F(f)) \circ \eta_X$, a composite of isomorphisms.
:::

::: answer chk:eqv-criterion
1. No: groups are not empty, so the empty set is not isomorphic to the underlying set of a group. No for groups either. The free group on the empty set is trivial, and a free group on a nonempty set maps onto $\mathbb{Z}$, by sending every generator to $1$, so it is infinite. So $\mathbb{Z}/2$ is not isomorphic to a free group. Neither functor reaches every object up to isomorphism, so neither is an equivalence.
2. No. The inclusion is fully faithful, but $\mathbb{Z}$ is not isomorphic to a finite group, so not every abelian group is isomorphic to an object of the subcategory.
3. The hom-sets of $\mathcal{D}'$ are those of $\mathcal{D}$, so $F$ is still fully faithful as a functor to $\mathcal{D}'$. Each object of $\mathcal{D}'$ is isomorphic to some $F(X)$, by the definition of $\mathcal{D}'$, and the isomorphism lies in $\mathcal{D}'$ since the subcategory is full. Now apply @thm:eqv-criterion.
:::

::: answer chk:eqv-skeleton
1. The groups of order at most $4$ up to isomorphism are the trivial group, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/4$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$. A skeleton is the full subcategory on these $5$ groups.
2. Yes. It has one object, so any two of its objects are equal.
3. The objects $a$ and $b$ are isomorphic, since the morphisms $a \to b$ and $b \to a$ compose to the only morphisms $a \to a$ and $b \to b$, the identities. So the full subcategory on the one object $a$ is a skeleton. It is the category $\mathsf{1}$.
:::

::: answer chk:eqv-duality
1. The dual of an injective linear map is surjective, and the dual of the zero space is the zero space. In the language of @prop:eqv-preserves, a dual equivalence exchanges monomorphisms and epimorphisms.
2. The homomorphisms $\mathcal{P}(\{1, 2\}) \to \mathcal{P}(\{1, 2, 3\})$ are the inverse images of the maps $\{1, 2, 3\} \to \{1, 2\}$, so there are $2^3 = 8$. In the other direction there are $3^2 = 9$.
3. The Boolean algebra with $2$ elements is $\mathcal{P}$ of a set with one element. The one with $1$ element, where $0 = 1$, is $\mathcal{P}(\varnothing)$.
:::

::: answer chk:eqv-invariance
1. Yes: the empty map is the only map from $\varnothing$ to a set. In the skeleton it is the object $0$, the empty set $\{0, \dots, -1\}$. In $\mathsf{FinBool}$ it is $\mathcal{P}(\varnothing)$, the algebra with one element. A dual equivalence reverses the arrows, so this algebra is terminal: every Boolean algebra has exactly one homomorphism to it.
2. Yes. Its skeleton has one object for each natural number, and each hom-set is a set, so the skeleton is small. By @thm:eqv-skeleton, $\mathsf{FinSet}$ is equivalent to it.
3. The number of objects, or being skeletal. The category $\mathsf{1}$ and the category with two objects and one morphism between any two of them are equivalent, and they differ in both.
:::

## Exercises

::: solution exr:eqv-exponent-two
A vector space over $\mathbb{F}_2$ needs $0 \cdot a = 0$ and $1 \cdot a = a$, so the scalar multiplication is fixed by the group. This multiplication satisfies the axioms: the only one to check is $(1 + 1) a = a + a = 0 = 0 \cdot a$, which holds since $a + a = 0$. So the passage from these groups to the spaces over $\mathbb{F}_2$ is a bijection on objects, with the forgetful map as inverse. A homomorphism $f$ satisfies $f(0 \cdot a) = 0$ and $f(1 \cdot a) = f(a)$, so it is linear, and a linear map is a homomorphism. The hom-sets are equal, and @prop:eqv-iso-bijective gives the isomorphism.
:::

::: solution exr:eqv-two-one
A functor $\mathsf{1} \to \mathsf{2}$ hits one object, $0$ or $1$. The other object is not isomorphic to it, since $\mathsf{2}$ has no morphism $1 \to 0$. So the functor fails the second condition of @thm:eqv-criterion. A functor $\mathsf{2} \to \mathsf{1}$ sends the empty hom-set $\mathsf{2}(1, 0)$ to the hom-set of $\mathsf{1}$, which has one element. So it is not full. By @thm:eqv-criterion neither functor is an equivalence. Another proof: both categories are skeletal, so an equivalence would be an isomorphism by @exr:eqv-skeletons-iso, and they have different numbers of objects.
:::

::: solution exr:eqv-preorder-skeleton
Each $a$ divides $a$, and if $a$ divides $b$ and $b$ divides $c$, then $a$ divides $c$. So divisibility is a preorder. Two integers divide each other exactly when $b = \pm a$, so the classes are $\{0\}$ and $\{n, -n\}$ for $n \ge 1$. The full subcategory on $0, 1, 2, \dots$ is a skeleton: the natural numbers ordered by divisibility. Every integer divides $0$, so $0$ is the greatest element, and $1$ is the least.
:::

::: solution exr:eqv-initial
In $\mathrm{Mat}_K$, the object $0$ has exactly one morphism $0 \to m$, the empty $m \times 0$ matrix, and exactly one morphism $m \to 0$, the empty $0 \times m$ matrix. So $0$ is initial and terminal, and it is the only such object, since $\mathrm{Mat}_K$ is skeletal. In $\mathsf{FinVect}_K$, the zero spaces are initial and terminal: a linear map from a zero space sends $0$ to $0$, and the only map to a zero space is the zero map. A space $V \ne 0$ is neither, since it has at least two maps $V \to V$ and at least two maps $K \to V$. The functor $M$ sends $0$ to $K^0$, a zero space.
:::

::: solution exr:eqv-group-categories
An isomorphism $\varphi \colon G \to H$ gives a functor $\mathsf{B}G \to \mathsf{B}H$ that is an isomorphism of categories, so the categories are equivalent. Conversely, both categories have one object, so they are skeletal, and an equivalence between them is an isomorphism of categories by @exr:eqv-skeletons-iso. An isomorphism $\mathsf{B}G \to \mathsf{B}H$ is a bijection $G \to H$ that keeps the products and the identity, that is, an isomorphism of groups.
:::

::: solution exr:eqv-opposite-equivalence
1. Let $(F, G, \eta, \varepsilon)$ be an equivalence. The functors $F^{\mathrm{op}}$ and $G^{\mathrm{op}}$ do the same as $F$ and $G$ on objects and morphisms. The components $\eta_X^{-1} \colon G(F(X)) \to X$ of $\mathcal{C}$ are morphisms $X \to G(F(X))$ of $\mathcal{C}^{\mathrm{op}}$, and their naturality squares are the squares of $\eta$ read backwards. So $\eta^{-1}$ gives the natural isomorphism $1 \Rightarrow G^{\mathrm{op}} \circ F^{\mathrm{op}}$, and in the same way $\varepsilon^{-1}$ gives the other one.
2. The map $n \mapsto -n$ is a bijection with $m \le n$ exactly when $-n \le -m$, so it is an isomorphism $(\mathbb{Z}, \le) \to (\mathbb{Z}, \le)^{\mathrm{op}}$.
3. In $(\mathbb{N}, \le)$ the object $0$ is initial, since $0 \le n$ for every $n$. In the opposite poset an initial object would be a greatest element of $\mathbb{N}$, and there is none. By @prop:eqv-preserves an equivalence keeps initial objects, so the two posets are not equivalent.
:::

::: solution exr:eqv-polynomials
1. The space $P_n$ has the basis $1, t, \dots, t^{n-1}$, so it has dimension $n$. So the spaces $P_n$ are pairwise not isomorphic, and each space of finite dimension $n$ is isomorphic to $P_n$. The full subcategory is a skeleton.
2. Send $n$ to $P_n$ and an $m \times n$ matrix $A$ to the linear map $P_n \to P_m$ whose matrix in the chosen bases is $A$. This is a functor, since the matrix of a composite is the product. It is a bijection on objects and fully faithful, so by @prop:eqv-iso-bijective it is an isomorphism of categories, and so an equivalence.
3. The derivative sends $1, t, t^2$ to $0, 1, 2t$. The columns of its matrix are $(0, 0, 0)$, $(1, 0, 0)$ and $(0, 2, 0)$, so its rows are $(0, 1, 0)$, $(0, 0, 2)$ and $(0, 0, 0)$.
:::

::: solution exr:eqv-bijections-skeleton
The full subcategory of $\mathcal{B}$ on the sets $[n] = \{1, \dots, n\}$, for $n \ge 0$, is a skeleton, since two finite sets are isomorphic in $\mathcal{B}$ exactly when they have the same number of elements. There are no bijections $[m] \to [n]$ for $m \ne n$, and the bijections $[n] \to [n]$ form $S_n$. So this skeleton is $\mathcal{S}$, with the object $n$ for $[n]$, and @thm:eqv-skeleton gives $\mathcal{B} \simeq \mathcal{S}$. @ex:eqv-bijections is the part on the sets with $n$ elements: there $\mathcal{B}_n \simeq \mathsf{B}S_n$.
:::

::: solution exr:eqv-pointed
1. The identity of $X$ is defined everywhere. For $g$, $h$ and $k$ composable, $k \circ (h \circ g)$ and $(k \circ h) \circ g$ are both defined at $x$ exactly when $g(x)$, $h(g(x))$ and $k(h(g(x)))$ are all defined, and then they agree. So $\mathsf{Par}$ is a category.
2. Write $P(f)$ for the restriction. If $f(x) \ne y_0$ and $f'(f(x)) \ne z_0$, then $P(f')(P(f)(x)) = f'(f(x))$. If $f(x) = y_0$, then $f'(f(x)) = z_0$, so both $P(f' \circ f)$ and $P(f') \circ P(f)$ are undefined at $x$. If $f(x) \ne y_0$ and $f'(f(x)) = z_0$, both are undefined. The identity goes to the identity. So $P$ is a functor.
3. Faithful: $f$ is fixed by $P(f)$, since $f(x) = y_0$ where $P(f)$ is undefined. Full: a partial function $g \colon X \setminus \{x_0\} \rightharpoonup Y \setminus \{y_0\}$ is $P(f)$ for the map $f$ that is $g$ where $g$ is defined and $y_0$ elsewhere. Each object is reached: a set $Z$ is $P$ of the pointed set $Z \cup \{Z\}$ with the point $Z$, since $Z \notin Z$. So $P$ is an equivalence. It is not an isomorphism of categories: the pointed sets $(\{0, 1\}, 0)$ and $(\{1, 2\}, 2)$ are different and both go to $\{1\}$.
:::

::: solution exr:eqv-character-compute
1. A character $\chi$ of $A$ is fixed by $\chi(1, 0)$, which satisfies $2\chi(1, 0) = 0$, and $\chi(0, 1)$, which satisfies $4\chi(0, 1) = 0$. So $\chi(1, 0) \in \{0, \tfrac12\}$ and $\chi(0, 1) \in \{0, \tfrac14, \tfrac12, \tfrac34\}$ modulo $\mathbb{Z}$, and every such pair gives a character. There are $8$ characters: $\chi(1, 0) = k/2$ and $\chi(0, 1) = l/4$ modulo $\mathbb{Z}$, for $k \in \{0, 1\}$ and $l \in \{0, 1, 2, 3\}$. The map $\chi \mapsto (k \bmod 2, l \bmod 4)$ is additive and bijective, so it is an isomorphism $\widehat{A} \to \mathbb{Z}/2 \times \mathbb{Z}/4$.
2. A character $\chi$ of $\mathbb{Z}/4$ with $\chi(1) = \tfrac{k}{4}$ goes to $\chi \circ i$, with $(\chi \circ i)(1) = \chi(2) = \tfrac{k}{2}$. So $\widehat{i}$ sends the character with $\chi(1) = \tfrac14$ to the character of $\mathbb{Z}/2$ with value $\tfrac12$ at $1$, and $\widehat{i}$ is surjective. The map $i$ is injective, since $2x = 0$ in $\mathbb{Z}/4$ only for $x = 0$ in $\mathbb{Z}/2$.
:::

::: solution exr:eqv-skeletons-iso
1. This is the last paragraph of the proof of @thm:eqv-skeleton. Let $F \colon \mathcal{S} \to \mathcal{S}'$ be an equivalence of skeletal categories. Each object of $\mathcal{S}'$ is isomorphic to some $F(X)$, so equal to it. If $F(X) = F(X')$, then $X \cong X'$ by @lem:eqv-reflect, so $X = X'$. So $F$ is a bijection on objects and fully faithful, and @prop:eqv-iso-bijective applies.
2. By @thm:eqv-skeleton, $\mathcal{S} \simeq \mathcal{C}$ and $\mathcal{T} \simeq \mathcal{D}$. If $\mathcal{C} \simeq \mathcal{D}$, then $\mathcal{S} \simeq \mathcal{T}$ by @prop:eqv-inverse and @prop:eqv-compose, and part 1 makes this an isomorphism. Conversely, an isomorphism $\mathcal{S} \cong \mathcal{T}$ is an equivalence, and composing gives $\mathcal{C} \simeq \mathcal{S} \simeq \mathcal{T} \simeq \mathcal{D}$.
:::

::: solution exr:eqv-unique-inverse
For $Y$ in $\mathcal{D}$, let
$$ \theta_Y = \eta^{-1}_{G'(Y)} \circ G(\varepsilon'_Y)^{-1} \colon G(Y) \to G(F(G'(Y))) \to G'(Y) . $$
Each factor is an isomorphism, the second by @prop:fnt-preserves-iso. For $g \colon Y \to Y'$, the naturality of $\varepsilon'$ gives $G(\varepsilon'_{Y'})^{-1} \circ G(g) = G(F(G'(g))) \circ G(\varepsilon'_Y)^{-1}$, and the naturality of $\eta$ at $G'(g)$ gives $\eta^{-1}_{G'(Y')} \circ G(F(G'(g))) = G'(g) \circ \eta^{-1}_{G'(Y)}$. Together, $\theta_{Y'} \circ G(g) = G'(g) \circ \theta_Y$. So $\theta \colon G \Rightarrow G'$ is a natural isomorphism. The functors $G$ of the proof of @thm:eqv-criterion are inverse equivalences of $F$, so any two of them are naturally isomorphic.
:::

::: solution exr:eqv-boolean-atoms
1. Write $b = 2^{x_1} 3^{x_2} 5^{x_3}$ with each $x_i \in \{0, 1\}$, and send $b$ to the set of the primes $p$ with $p \mid b$. This is a bijection from $B$ to $\mathcal{P}(\{2, 3, 5\})$. It sends $\gcd$ to $\cap$, $\operatorname{lcm}$ to $\cup$, $30/b$ to the complement, $1$ to $\varnothing$ and $30$ to $\{2, 3, 5\}$. So $B$ satisfies the axioms, since $\mathcal{P}(\{2, 3, 5\})$ does. The atoms are $2$, $3$ and $5$, and $X = \{2, 3, 5\}$.
2. By @thm:eqv-boolean, a finite Boolean algebra $B$ is isomorphic to $\mathcal{P}(A)$ for its set $A$ of atoms, which has $2^{|A|}$ elements. The divisors of $12$ are $6$ elements, and $6$ is not a power of $2$.
3. The atoms of the divisors of $6$ are $2$ and $3$, and those of the divisors of $30$ are $2$, $3$ and $5$. The homomorphism $h$ sends the atom $2$ to $2$, below which lies the atom $2$, and the atom $3$ to $15$, below which lie the atoms $3$ and $5$. So $h = f^{-1}$ for the map $f \colon \{2, 3, 5\} \to \{2, 3\}$ with $f(2) = 2$ and $f(3) = f(5) = 3$.
:::

::: solution exr:eqv-groupoid-connected
1. The full subcategory $\mathcal{S}$ on the chosen objects $X_c$ is a skeleton of $\mathcal{G}$. Two different chosen objects are not isomorphic, and in a groupoid every morphism is an isomorphism, so there are no morphisms between them. The morphisms $X_c \to X_c$ are the elements of $G_c$. So $\mathcal{S}$ is the category of the exercise, and @thm:eqv-skeleton gives $\mathcal{G} \simeq \mathcal{S}$.
2. By @exr:eqv-skeletons-iso, two groupoids are equivalent exactly when these skeletons are isomorphic. An isomorphism of the skeletons is a bijection $c \mapsto c'$ of the classes with an isomorphism $G_c \to G'_{c'}$ for each $c$, as in @exr:eqv-group-categories.
:::

::: solution exr:eqv-stone
1. $x + x = (x + x)^2 = x + x + x + x$, so $x + x = 0$. Then $x + y = (x + y)^2 = x + xy + yx + y$, so $xy + yx = 0$, and $xy = -yx = yx$.
2. The operation $\wedge$ is associative and commutative, and $\vee$ is too, by computing. Distributivity: $x(y + z + yz) = xy + xz + xyz = xy + xz + (xy)(xz)$, using $x^2 = x$. In the same way $\vee$ distributes over $\wedge$. Also $x \vee 0 = x$, $x \wedge 1 = x$, $x \wedge x' = x + x^2 = 0$ and $x \vee x' = x + 1 + x + x + x^2 = 1$.
3. The sum is the symmetric difference in a power set, so the ring laws hold in every $\mathcal{P}(X)$, and so in every finite Boolean algebra by @thm:eqv-boolean. For an infinite algebra, each law involves finitely many elements, which generate a finite Boolean algebra: its elements are the joins of meets of the generators and their complements. The law holds there. Also $x^2 = x \wedge x = x$, and $1$ is the unit of the product.
4. Starting from a ring, $(x \wedge y') \vee (x' \wedge y)$ is $x(1 + y) + (1 + x)y + x(1 + y)(1 + x)y = x + y$, since $x(1 + x) = 0$. Starting from an algebra, $x + y + xy$ computed with the new sum is $x \vee y$, as one checks in a power set. So the passages are inverse. A map that keeps $\wedge$, $\vee$, the complement, $0$ and $1$ keeps the ring operations, which are built from them, and the converse holds in the same way. So the two categories have the same objects and the same morphisms, up to this bijection, and they are isomorphic by @prop:eqv-iso-bijective. In $\mathcal{P}(X)$ the sum is the symmetric difference $(S \setminus T) \cup (T \setminus S)$.
:::

::: solution exr:eqv-morita
1. For a column $u \in M^n$ and $a \in S$, $(a u)_i = \sum_j a_{ij} u_j$. The module laws follow from those of $M$ and the rules of the product of matrices. A linear map $\varphi \colon M \to M'$ acts on each entry, and it commutes with this product. So $M \mapsto M^n$ is a functor.
2. The matrices $r e_{11}$ multiply as $r e_{11} \cdot s e_{11} = rs\,e_{11}$, so $r \mapsto r e_{11}$ is a homomorphism of rings $R \to e_{11} S e_{11}$ that keeps the unit $e_{11}$ of the target. This ring acts on $e_{11} N$. A linear map $\psi \colon N \to N'$ sends $e_{11} N$ into $e_{11} N'$, which gives the functor.
3. A column $u \in M^n$ has $e_{11} u = (u_1, 0, \dots, 0)$, so $e_{11}(M^n) \cong M$ by the first entry. For $N$, the map $u \mapsto (e_{11} u, e_{12} u, \dots, e_{1n} u)$ lands in $(e_{11} N)^n$, since $e_{11} e_{1j} = e_{1j}$. Its inverse is $(v_1, \dots, v_n) \mapsto \sum_j e_{j1} v_j$: indeed $e_{1k} \sum_j e_{j1} v_j = e_{11} v_k = v_k$ and $\sum_j e_{j1} e_{1j} u = \sum_j e_{jj} u = u$. It is linear over $S$, since $e_{1i} a = \sum_j a_{ij} e_{1j}$. Both maps are natural, since they are built from the action of fixed matrices, which every linear map commutes with. So the two functors are inverse equivalences.
4. The ring $M_2(K)$ is not commutative: $e_{12} e_{21} = e_{11}$ and $e_{21} e_{12} = e_{22}$. So it is not isomorphic to the field $K$.
:::

::: solution exr:eqv-finset-count
1. There are $n^m$ maps from a set with $m$ elements to one with $n$, with $0^0 = 1$. The sum over $0 \le m, n \le 4$ is $1 + 5 + 31 + 121 + 341 = 499$, by the target $n = 0, 1, 2, 3, 4$.
2. The isomorphisms are the bijections from a set to itself: $0! + 1! + 2! + 3! + 4! = 1 + 1 + 2 + 6 + 24 = 34$.
3. `Classes` finds $5$ classes, one for each object, and `Skeleton` keeps every object and every morphism. Two different sets $\{0, \dots, n - 1\}$ have different sizes and are not isomorphic, so `FinSets(4)` is skeletal and is its own skeleton.
:::

::: solution exr:eqv-lean-faithful
Two morphisms with the same image under `F ⋙ G` have the same image under `F`, since `G` is faithful, and then they are equal, since `F` is faithful:

```lean
import Mathlib.CategoryTheory.Equivalence
open CategoryTheory

example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    [F.Faithful] [G.Faithful] : (F ⋙ G).Faithful where
  map_injective := fun h => F.map_injective (G.map_injective h)
```
:::
