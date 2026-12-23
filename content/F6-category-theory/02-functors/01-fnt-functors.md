---
title: Functors
---

A homomorphism of groups respects the product and the unit. A functor is the same idea one level up: a map of categories that respects composition and identities.

## The definition

::: definition def:fnt-functor (Functor)
Let $\mathcal{C}$ and $\mathcal{D}$ be categories. A **functor** $F \colon \mathcal{C} \to \mathcal{D}$ assigns

1. to each object $X$ of $\mathcal{C}$ an object $F(X)$ of $\mathcal{D}$, and
2. to each morphism $f \colon X \to Y$ of $\mathcal{C}$ a morphism $F(f) \colon F(X) \to F(Y)$ of $\mathcal{D}$,

such that $F(1_X) = 1_{F(X)}$ for each object $X$, and $F(g \circ f) = F(g) \circ F(f)$ whenever $g \circ f$ is defined.
:::

::: lean def:fnt-functor
:::

We often write $FX$ and $Ff$ for $F(X)$ and $F(f)$. The two laws say that $F$ sends each commutative diagram of $\mathcal{C}$ to a commutative diagram of $\mathcal{D}$. A triangle $h = g \circ f$ goes to the triangle $F(h) = F(g) \circ F(f)$.

Two functors always exist. The identity functor $1_{\mathcal{C}}$ sends each object and each morphism to itself. For an object $D$ of $\mathcal{D}$, the constant functor with value $D$ sends each object to $D$ and each morphism to $1_D$. Two functors $F \colon \mathcal{C} \to \mathcal{D}$ and $G \colon \mathcal{D} \to \mathcal{E}$ have a composite $G \circ F$, with $(G \circ F)(X) = G(F(X))$ and $(G \circ F)(f) = G(F(f))$. It is a functor, since $G(F(g \circ f)) = G(F(g) \circ F(f)) = G(F(g)) \circ G(F(f))$, and the same holds for identities.

## Forgetful and free functors

::: example ex:fnt-forgetful (Forgetful functors)
A **forgetful functor** keeps part of the structure of an object and forgets the rest.

1. $U \colon \mathsf{Grp} \to \mathsf{Set}$ sends a group to its set of elements and a homomorphism to its map. Identities go to identity maps, and the composite of homomorphisms is the composite of their maps.
2. $\mathsf{Ring} \to \mathsf{Ab}$ sends a ring $R$ to the abelian group $(R, +)$ and forgets the product. A ring homomorphism respects sums, so it is a homomorphism of the additive groups.
3. $\mathsf{Top} \to \mathsf{Set}$ forgets the topology, and $\mathsf{Vect}_K \to \mathsf{Ab}$ forgets the scalars.
4. $\mathsf{Ab} \to \mathsf{Grp}$ forgets that the product is commutative. This functor sends each object and morphism to itself, as the inclusion of a subcategory does.
:::

The other direction is harder, because the structure must be built. A **free functor** builds the free object on a set.

::: example ex:fnt-free (Free functors)
1. The free group gives a functor $F \colon \mathsf{Set} \to \mathsf{Grp}$. A set $S$ goes to the group $F(S)$ of reduced words in $S$ (A3, Chapter 11). A map $f \colon S \to T$ goes to the homomorphism $F(f) \colon F(S) \to F(T)$ that replaces each letter $s$ by $f(s)$ and reduces. By the universal property, $F(f)$ is the one homomorphism that agrees with $f$ on the letters. The functor laws follow from this uniqueness: $F(g) \circ F(f)$ and $F(g \circ f)$ both agree with $g \circ f$ on the letters.
2. The free vector space gives $\mathsf{Set} \to \mathsf{Vect}_K$. A set $S$ goes to the space $K^{(S)}$ of the functions $S \to K$ that are zero outside a finite set, with the basis $e_s$, $s \in S$. A map $f$ goes to the linear map with $e_s \mapsto e_{f(s)}$.
3. In the same way the free abelian group $\mathbb{Z}^{(S)}$ gives $\mathsf{Set} \to \mathsf{Ab}$.
:::

The free group of panel (a) of @fig:cat-opening had two kinds of arrow, maps of sets and homomorphisms. The functors $F$ and $U$ connect the two kinds. Chapter 6 shows that they are a pair of adjoint functors.

## Functors from the earlier books

::: example ex:fnt-functors (More functors)
1. *Abelianization.* Send a group $G$ to $G/G'$, its largest abelian quotient (A3, @prop:hom-abelianization). A homomorphism $f \colon G \to H$ sends commutators to commutators, so $f(G') \subseteq H'$, and $f$ induces $\bar f \colon G/G' \to H/H'$, $gG' \mapsto f(g)H'$. The laws hold because $\bar f$ is computed on representatives. This is a functor $\mathsf{Grp} \to \mathsf{Ab}$.
2. *Path components.* Send a space $X$ to the set $\pi_0(X)$ of its path components (G1, @def:tcon-path-component). A continuous map $f \colon X \to Y$ sends a path from $x$ to $x'$ to a path from $f(x)$ to $f(x')$. So it sends each path component into one path component, and gives a map $\pi_0(f) \colon \pi_0(X) \to \pi_0(Y)$. This is a functor $\pi_0 \colon \mathsf{Top} \to \mathsf{Set}$.
3. *Power set.* Send a set $X$ to its power set $\mathcal{P}(X)$, and a map $f \colon X \to Y$ to the direct image $\mathcal{P}(f) \colon S \mapsto f(S)$. Then $\mathcal{P}(g \circ f)(S) = g(f(S))$ and $\mathcal{P}(1_X)(S) = S$. This is the covariant power set functor $\mathsf{Set} \to \mathsf{Set}$.
4. *Monoids and preorders.* Let $M$ and $N$ be monoids. A functor $\mathsf{B}M \to \mathsf{B}N$ sends the one object to the one object, and the morphisms, the elements of $M$, to elements of $N$. The laws say $F(1) = 1$ and $F(ab) = F(a) F(b)$. So a functor $\mathsf{B}M \to \mathsf{B}N$ is a monoid homomorphism. In the same way, a functor between the categories of two preorders is a monotone map, as in @fig:fnt-functor: if $x \le y$ there is an arrow $x \to y$, so there is an arrow $F(x) \to F(y)$.
:::

## What a functor keeps

A functor keeps every equation between composites. Each notion of Chapter 1 that is defined by such an equation is kept too.

::: proposition prop:fnt-preserves-iso (Functors preserve isomorphisms)
Let $F \colon \mathcal{C} \to \mathcal{D}$ be a functor. If $f \colon X \to Y$ is an isomorphism of $\mathcal{C}$, then $F(f)$ is an isomorphism of $\mathcal{D}$, and $F(f)^{-1} = F(f^{-1})$. So $X \cong Y$ implies $F(X) \cong F(Y)$.
:::

::: proof
$F(f^{-1}) \circ F(f) = F(f^{-1} \circ f) = F(1_X) = 1_{F(X)}$, and in the same way $F(f) \circ F(f^{-1}) = 1_{F(Y)}$.
:::

::: lean prop:fnt-preserves-iso
:::

The proposition is a quick test that two objects are not isomorphic. The spaces $\mathbb{R}$ and $\mathbb{R} \setminus \{0\}$ are not homeomorphic, since $\pi_0$ sends them to sets with $1$ and $2$ elements. The groups $S_3$ and $\mathbb{Z}/6$ are not isomorphic, since abelianization sends them to $\mathbb{Z}/2$ and $\mathbb{Z}/6$. The exercise in Lean at the end of the chapter proves the proposition in Mathlib.

The same proof shows that a functor keeps split monomorphisms and split epimorphisms. It does not keep all monomorphisms. In the category $\mathsf{2}$ the arrow $u \colon 0 \to 1$ is a monomorphism, as every arrow of a preorder is. Let $F \colon \mathsf{2} \to \mathsf{Set}$ send $0$ to $\{a, b\}$, $1$ to $\{c\}$ and $u$ to the constant map. This is a functor, and $F(u)$ is not injective, so it is not a monomorphism of $\mathsf{Set}$.

## Checking a functor

For finite categories the laws are a finite test. The package `functors` stores a functor as two lists: the image of each object and the image of each morphism, as numbers in the tables of `fincat`.

::: algorithm alg:fnt-check (Is a map of finite categories a functor?)
1. for each morphism $f \colon x \to y$ of $\mathcal{C}$
2. | if $F(f)$ does not go from $F(x)$ to $F(y)$, return "no"
3. for each object $x$ of $\mathcal{C}$
4. | if $F(1_x) \neq 1_{F(x)}$, return "no"
5. for each pair $g, f$ with $g \circ f$ defined
6. | if $F(g \circ f) \neq F(g) \circ F(f)$, return "no"
7. return "a functor"
:::

::: lean alg:fnt-check
:::

```go file=examples/F6/functors/functors.go region=fcheck
for f := range C.Src {
    if D.Src[F.Mor[f]] != F.Ob[C.Src[f]] || D.Tgt[F.Mor[f]] != F.Ob[C.Tgt[f]] {
        return fmt.Errorf("F(%s) does not go from F(source) to F(target)", C.Name(f))
    }
}
for x := 0; x < C.Objects; x++ {
    if F.Mor[C.Id[x]] != D.Id[F.Ob[x]] {
        return fmt.Errorf("F does not send the identity of %d to an identity", x)
    }
}
for g := range C.Src {
    for f := range C.Src {
        if gf := C.Comp[g][f]; gf != fincat.None && F.Mor[gf] != D.Comp[F.Mor[g]][F.Mor[f]] {
            return fmt.Errorf("F(%s ∘ %s) is not F(%s) ∘ F(%s)", C.Name(g), C.Name(f), C.Name(g), C.Name(f))
        }
    }
}
```

The test `TestMonotoneMapIsAFunctor` builds the functor of @fig:fnt-functor and checks it. The test `TestBrokenFunctor` maps the parallel pair to itself, sends the identity of the object $1$ to the identity of $0$, and sees the check fail. That morphism does not go from $F(1)$ to $F(1)$. For categories with $m$ morphisms the check makes about $m^2$ steps.

::: check chk:fnt-functors
1. What does the abelianization functor do to the homomorphism $S_3 \to \{\pm 1\}$ that sends a permutation to its sign?
2. Let $F \colon \mathsf{B}(\mathbb{Z}, +) \to \mathsf{B}(\mathbb{Z}, +)$ send $n$ to $3n$. Is $F$ a functor? Is $n \mapsto n + 1$ one?
3. Use $\pi_0$ to show that the circle and the figure eight are not homeomorphic to the space of two disjoint circles.
:::
