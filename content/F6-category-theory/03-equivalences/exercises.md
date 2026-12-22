---
title: Exercises
---

::: exercise exr:eqv-exponent-two {level=1}
Let $A$ be an abelian group with $a + a = 0$ for every $a \in A$. Show that $A$ is a vector space over the field $\mathbb{F}_2$ with two elements in exactly one way. Then show that the full subcategory of $\mathsf{Ab}$ on these groups is isomorphic to $\mathsf{Vect}_{\mathbb{F}_2}$.
:::

::: exercise exr:eqv-two-one {level=1}
Let $\mathsf{1}$ be the category with one object and one morphism, and $\mathsf{2}$ the poset $0 < 1$. Show that no functor $\mathsf{1} \to \mathsf{2}$ and no functor $\mathsf{2} \to \mathsf{1}$ is an equivalence. So $\mathsf{1}$ and $\mathsf{2}$ are not equivalent.
:::

::: exercise exr:eqv-preorder-skeleton {level=1}
Order the integers by divisibility: $a \le b$ when $a$ divides $b$. Show that this is a preorder, and find its classes of isomorphic objects. Describe a skeleton. Which integer is the greatest element of the skeleton?
:::

::: exercise exr:eqv-initial {level=1}
Find the initial and the terminal objects of $\mathrm{Mat}_K$ and of $\mathsf{FinVect}_K$. Check that the functor $M$ of @thm:eqv-mat-vect sends them to each other, as @prop:eqv-preserves says.
:::

::: exercise exr:eqv-group-categories {level=1}
Let $G$ and $H$ be groups. Show that $\mathsf{B}G \simeq \mathsf{B}H$ exactly when $G \cong H$.
:::

::: exercise exr:eqv-opposite-equivalence {level=2}
1. Show that an equivalence $F \colon \mathcal{C} \to \mathcal{D}$ gives an equivalence $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$ with the same action on objects and morphisms.
2. Show that the poset $(\mathbb{Z}, \le)$ is isomorphic to its opposite.
3. Show that the poset $(\mathbb{N}, \le)$ is not equivalent to its opposite. (Use @prop:eqv-preserves.)
:::

::: exercise exr:eqv-polynomials {level=2}
Let $K$ be a field, and for $n \ge 0$ let $P_n$ be the space of the polynomials over $K$ of degree less than $n$, with $P_0 = \{0\}$.

1. Show that the full subcategory of $\mathsf{FinVect}_K$ on the spaces $P_n$ is a skeleton.
2. With the bases $1, t, \dots, t^{n-1}$, describe an equivalence of this skeleton with $\mathrm{Mat}_K$. Is it an isomorphism of categories?
3. Which matrix does the derivative $P_3 \to P_3$ give?
:::

::: exercise exr:eqv-bijections-skeleton {level=2}
Let $\mathcal{B}$ be the groupoid of the finite sets and the bijections between them. Let $\mathcal{S}$ be the category with objects $0, 1, 2, \dots$, with $\mathcal{S}(n, n) = S_n$, the symmetric group on $\{1, \dots, n\}$ with $S_0$ trivial, and with no morphisms between different objects. Show that $\mathcal{B} \simeq \mathcal{S}$. How does this relate to @ex:eqv-bijections?
:::

::: exercise exr:eqv-pointed {level=2}
A pointed set is a set $X$ with a chosen element $x_0$, and a morphism $(X, x_0) \to (Y, y_0)$ is a map $f$ with $f(x_0) = y_0$. A partial function $X \rightharpoonup Y$ is a function $g \colon D \to Y$ from a subset $D \subseteq X$. The composite of $g \colon X \rightharpoonup Y$ and $h \colon Y \rightharpoonup Z$ is defined at $x$ when $g$ is defined at $x$ and $h$ is defined at $g(x)$.

1. Show that the sets and the partial functions form a category $\mathsf{Par}$.
2. Show that $(X, x_0) \mapsto X \setminus \{x_0\}$ gives a functor from the pointed sets to $\mathsf{Par}$, where $f$ goes to the restriction of $f$ to the points $x$ with $f(x) \ne y_0$.
3. Show that this functor is an equivalence. Is it an isomorphism of categories?
:::

::: exercise exr:eqv-character-compute {level=2}
Use the characters of @prop:eqv-finite-abelian.

1. List the characters of $A = \mathbb{Z}/2 \times \mathbb{Z}/4$, by their values on $(1, 0)$ and $(0, 1)$. Show that $\widehat{A} \cong A$.
2. Let $i \colon \mathbb{Z}/2 \to \mathbb{Z}/4$ be $x \mapsto 2x$. Compute $\widehat{i} \colon \widehat{\mathbb{Z}/4} \to \widehat{\mathbb{Z}/2}$. Show that $i$ is injective and $\widehat{i}$ is surjective.
:::

::: exercise exr:eqv-skeletons-iso {level=3}
1. Show that an equivalence between two skeletal categories is an isomorphism of categories.
2. Let $\mathcal{S}$ be a skeleton of $\mathcal{C}$ and $\mathcal{T}$ a skeleton of $\mathcal{D}$. Show that $\mathcal{C} \simeq \mathcal{D}$ exactly when $\mathcal{S} \cong \mathcal{T}$.
:::

::: exercise exr:eqv-unique-inverse {level=3}
Let $F \colon \mathcal{C} \to \mathcal{D}$ be a functor, and let $G$ and $G'$ both be inverse equivalences of $F$, with natural isomorphisms $\eta, \varepsilon$ for $G$ and $\eta', \varepsilon'$ for $G'$. Show that $G \cong G'$, by a natural isomorphism built from $\eta$ and $\varepsilon'$. Deduce that the functors $G$ of the proof of @thm:eqv-criterion for two different choices are naturally isomorphic.
:::

::: exercise exr:eqv-boolean-atoms {level=3}
1. Let $B$ be the set of the positive divisors of $30$, with $b \wedge c = \gcd(b, c)$, $b \vee c = \operatorname{lcm}(b, c)$, $b' = 30/b$, $0 = 1$ and $1 = 30$. Show that $B$ is a Boolean algebra. Find its atoms and a set $X$ with $B \cong \mathcal{P}(X)$.
2. Show that a finite Boolean algebra has $2^n$ elements for some $n \ge 0$. Deduce that the divisors of $12$ with $\gcd$ and $\operatorname{lcm}$ do not form a Boolean algebra for any complement.
3. Which map of finite sets corresponds, under @thm:eqv-boolean, to the homomorphism from the divisors of $6$ to the divisors of $30$ that sends $2$ to $2$ and $3$ to $15$?
:::

::: exercise exr:eqv-groupoid-connected {level=3}
Let $\mathcal{G}$ be a groupoid. For each class $c$ of isomorphic objects, choose an object $X_c$ in it, and let $G_c$ be the group of the automorphisms of $X_c$.

1. Show that $\mathcal{G}$ is equivalent to the category with one object for each class $c$, with the morphisms from $c$ to $c$ the elements of $G_c$, and with no morphisms between different objects.
2. Deduce that two groupoids are equivalent exactly when there is a bijection between their classes that matches isomorphic groups.
:::

::: exercise exr:eqv-stone {level=4 source=stone1936}
Stone showed that Boolean algebras are the same as rings in which every element satisfies $x^2 = x$ [@stone1936]. Call such a ring with $1$ a Boolean ring.

1. Show that in a Boolean ring $x + x = 0$ and $xy = yx$. (Expand $(x + x)^2$ and $(x + y)^2$.)
2. In a Boolean ring, let $x \wedge y = xy$, $x \vee y = x + y + xy$ and $x' = 1 + x$. Show that this is a Boolean algebra.
3. In a Boolean algebra, let $x + y = (x \wedge y') \vee (x' \wedge y)$ and $xy = x \wedge y$. Show that this is a Boolean ring.
4. Show that the two passages are inverse to each other, and that a map is a homomorphism of Boolean algebras exactly when it is a homomorphism of rings that keeps $1$. Deduce that the category of Boolean algebras is isomorphic to the category of Boolean rings. What is $x + y$ in $\mathcal{P}(X)$?
:::

::: exercise exr:eqv-morita {level=4 source=andersonfuller1992}
Let $R$ be a ring, $n \ge 1$, and $S = M_n(R)$ the ring of $n \times n$ matrices over $R$. Write $e_{ij}$ for the matrix with $1$ at $(i, j)$ and $0$ elsewhere [@andersonfuller1992].

1. For a module $M$ over $R$, show that the columns $M^n$ form a module over $S$ by the product of a matrix and a column. Show that $M \mapsto M^n$ is a functor $\mathsf{Mod}_R \to \mathsf{Mod}_S$.
2. For a module $N$ over $S$, show that $e_{11} N$ is a module over $R$, with $r$ acting as the matrix $r e_{11}$. Show that $N \mapsto e_{11} N$ is a functor $\mathsf{Mod}_S \to \mathsf{Mod}_R$.
3. Show that $e_{11}(M^n) \cong M$ and $N \cong (e_{11} N)^n$, by $u \mapsto (e_{11} u, e_{12} u, \dots, e_{1n} u)$, naturally. Deduce that $\mathsf{Mod}_R \simeq \mathsf{Mod}_S$.
4. Let $R = K$ be a field and $n = 2$. Show that the rings $K$ and $M_2(K)$ are not isomorphic, although their categories of modules are equivalent.
:::

::: exercise exr:eqv-finset-count {level=2 compute=true}
The function `FinSets(k)` of the package `equiv` builds the full subcategory of $\mathsf{FinSet}$ on the sets $\{0, \dots, n - 1\}$ with $n \le k$.

1. Show by hand that `FinSets(4)` has $499$ morphisms.
2. How many of them are isomorphisms?
3. Run `Classes` and `Skeleton` on `FinSets(4)`. Check that there are $5$ classes and that the skeleton has $499$ morphisms. Why?
:::

::: exercise exr:eqv-lean-faithful {level=2 lean=true}
In Mathlib a functor `F : C ⥤ D` is faithful when it has an instance `F.Faithful`, and then `F.map_injective` says that `F.map` is injective on each hom-set. The composite of `F` and `G` is `F ⋙ G`. Prove that the composite of two faithful functors is faithful:

```lean
import Mathlib.CategoryTheory.Equivalence
open CategoryTheory

example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    [F.Faithful] [G.Faithful] : (F ⋙ G).Faithful where
  map_injective := sorry
```

Mathlib has this as `Functor.Faithful.comp`. Its structure `Equivalence`, written `C ≌ D`, holds the functors and the natural isomorphisms `unitIso` and `counitIso`.
:::

::: lean exr:eqv-lean-faithful
:::

## Talk about it

- Explain to a friend who knows linear algebra why "a matrix is the same as a linear map" is true and false. Which half is @prop:eqv-mat-not-iso, and which half is @thm:eqv-mat-vect?
- The definition of an equivalence asks for $G \circ F \cong 1$, not $G \circ F = 1$. Discuss why the equations of functors are too strong, with $\mathsf{FinSet}$ and its skeleton as the example.
- A skeleton has one object of each kind, and it is unique up to isomorphism. Why do mathematicians still prefer $\mathsf{FinVect}_K$ to $\mathrm{Mat}_K$, and $\mathsf{FinSet}$ to its skeleton?
- Discuss the claim "a space is known by the functions on it". Which of the dualities of @sec:eqv-duality support it?
- A small project: with the package `equiv`, build the groupoid of the finite sets with at most four elements and their bijections. Compute its skeleton, and compare the automorphism groups with @exr:eqv-groupoid-connected.
