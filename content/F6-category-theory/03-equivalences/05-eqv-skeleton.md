---
title: Skeletons
---

The examples of the last section replaced a category by a smaller one with one object in each class of isomorphic objects. This works for every category.

## Skeletal categories and skeletons

::: definition def:eqv-skeleton (Skeletal category, skeleton)
A category is a **skeletal category** when any two isomorphic objects of it are equal. A **skeleton** of a category $\mathcal{C}$ is a full subcategory $\mathcal{S}$ of $\mathcal{C}$ that is skeletal and contains an object isomorphic to each object of $\mathcal{C}$.
:::

::: lean def:eqv-skeleton
:::

So a skeleton has exactly one object in each class of isomorphic objects of $\mathcal{C}$, and all the morphisms of $\mathcal{C}$ between these objects.

::: example ex:eqv-skeletons (Skeletons)
1. *Sets.* The full subcategory of $\mathsf{FinSet}$ on the sets $\{0, 1, \dots, n - 1\}$, for $n \ge 0$, is a skeleton. Two finite sets are isomorphic exactly when they have the same number of elements.
2. *Spaces.* The full subcategory of $\mathsf{FinVect}_K$ on the spaces $K^n$ is a skeleton, by the dimension. The functor $M$ of @thm:eqv-mat-vect is a bijection from the objects of $\mathrm{Mat}_K$ onto it, and it is fully faithful. So this skeleton is isomorphic to $\mathrm{Mat}_K$ by @prop:eqv-iso-bijective.
3. *Orders.* A partial order is skeletal by @prop:cat-poset-iso. For a preorder $P$, a set of representatives of the classes, with the order of $P$, is a skeleton, and it is isomorphic to the poset $P/{\sim}$ of @ex:eqv-preorder.
4. *Groupoids.* The full subcategory of $\mathcal{B}_n$ on the one set $[n]$ is a skeleton of $\mathcal{B}_n$. It is the category $\mathsf{B}S_n$.
:::

## Every category is equivalent to a skeleton

::: theorem thm:eqv-skeleton (The skeleton theorem)
Every category $\mathcal{C}$ has a skeleton, and the inclusion of a skeleton $\mathcal{S}$ in $\mathcal{C}$ is an equivalence of categories. Any two skeletons of $\mathcal{C}$ are isomorphic.
:::

::: proof
Isomorphism of objects is an equivalence relation, by @prop:cat-iso-compose. Choose one object in each class, a choice over a class for a large $\mathcal{C}$ (@sec:eqv-equivalence), and let $\mathcal{S}$ be the full subcategory on the chosen objects. Two different chosen objects lie in different classes, so $\mathcal{S}$ is skeletal, and each object of $\mathcal{C}$ is isomorphic to the chosen object of its class. So $\mathcal{S}$ is a skeleton.

Let $\mathcal{S}$ be any skeleton. Its inclusion functor $I$ is fully faithful, since $\mathcal{S}$ is a full subcategory, and each object of $\mathcal{C}$ is isomorphic to an object of $\mathcal{S}$. By @thm:eqv-criterion, $I$ is an equivalence.

Let $\mathcal{S}'$ be a second skeleton, with inclusion $I'$. By @prop:eqv-inverse and @prop:eqv-compose, there is an equivalence $F \colon \mathcal{S} \to \mathcal{S}'$, the composite of $I$ with an inverse equivalence of $I'$. By @thm:eqv-criterion, $F$ is fully faithful and each object of $\mathcal{S}'$ is isomorphic to some $F(X)$, hence equal to it, as $\mathcal{S}'$ is skeletal. So $F$ is surjective on objects. If $F(X) = F(X')$, then $X \cong X'$ by @lem:eqv-reflect, so $X = X'$, as $\mathcal{S}$ is skeletal. So $F$ is a bijection on objects, and it is an isomorphism by @prop:eqv-iso-bijective.
:::

::: lean thm:eqv-skeleton
:::

The same argument proves a general fact: an equivalence between two skeletal categories is an isomorphism. Then @exr:eqv-skeletons-iso shows that two categories are equivalent exactly when their skeletons are isomorphic. So up to equivalence, a category is known by a skeleton, and a skeleton is known up to isomorphism. @fig:eqv-skeleton shows a skeleton of the finite sets.

::: figure fig:eqv-skeleton {fig=f6-eqv-skeleton width=0.85}
A skeleton of the finite sets, drawn for the sets with at most three elements. Left: some finite sets, grouped by their number of elements. Right: the skeleton, with one set $\{0, \dots, n - 1\}$ for each $n$, labelled with the number of maps from $m$ to $n$, which is $n^m$. The program builds all maps between the sets $\{0, \dots, n - 1\}$ with $n \le 4$, checks that there are $n^m$ from $m$ to $n$ and $499$ in all, and checks that no two of these sets are isomorphic.
:::

A skeleton is smaller than the category, and often much smaller. $\mathsf{FinSet}$ has a proper class of objects, and its skeleton has one object for each natural number. A skeleton also makes counting possible. In the skeleton of $\mathsf{FinSet}$ there are $n^m$ morphisms from $m$ to $n$, with $0^0 = 1$ for the empty map.

A skeleton has a price. It needs a choice in each class, and the choice is not natural. For a small category this is the axiom of choice. In Mathlib the objects of `Skeleton` are the classes of isomorphic objects, and `Quotient.out` chooses a member of each class for the morphisms. For a preorder, `ThinSkeleton` is the poset of the classes, and it needs no choice.

## Computing a skeleton

For a finite category, @thm:eqv-skeleton is an algorithm. The function `Classes` sorts the objects into classes of isomorphic objects, by a search for a morphism with an inverse. Then `Skeleton` keeps the first object of each class and all the morphisms between kept objects, and renumbers them.

::: algorithm alg:eqv-skeleton (Skeleton of a finite category)
1. sort the objects into classes of isomorphic objects, and keep the first object of each class
2. for each morphism $f$ of $\mathcal{C}$
3. | if its source and its target are kept, keep $f$ and give it a new number
4. the identities of the kept objects are kept morphisms
5. the composite of two kept morphisms is the new number of their composite in $\mathcal{C}$
:::

::: lean alg:eqv-skeleton
:::

```go file=examples/F6/equiv/equiv.go region=skeleton
var reps []int // the chosen object of each class
for _, cl := range Classes(c) {
    reps = append(reps, cl[0])
}
where := map[int]int{} // object of c -> object of the skeleton
for i, x := range reps {
    where[x] = i
}
s := &fincat.Cat{Objects: len(reps), Id: make([]int, len(reps))}
var keep []int         // morphism of the skeleton -> morphism of c
index := map[int]int{} // morphism of c -> morphism of the skeleton
for f := 0; f < c.Morphisms(); f++ {
    x, okx := where[c.Src[f]]
    y, oky := where[c.Tgt[f]]
    if okx && oky { // full: every morphism between chosen objects
        index[f] = len(keep)
        keep = append(keep, f)
        s.Src = append(s.Src, x)
        s.Tgt = append(s.Tgt, y)
        s.Names = append(s.Names, c.Name(f))
    }
}
for i, x := range reps {
    s.Id[i] = index[c.Id[x]]
}
s.Comp = make([][]int, len(keep))
for g := range keep {
    s.Comp[g] = make([]int, len(keep))
    for f := range keep {
        s.Comp[g][f] = fincat.None
        if s.Tgt[f] == s.Src[g] {
            s.Comp[g][f] = index[c.Comp[keep[g]][keep[f]]]
        }
    }
}
```

The composite of two kept morphisms has a kept source and target, so it is kept, and the subcategory is closed under composition. The test `TestGroupoidWithTwoClasses` takes the preorder on six objects with $x \le y$ when $x$ and $y$ are both below $3$ or both at least $3$. It has two classes. The skeleton has two objects and two morphisms, the identities, and `IsEquivalence` confirms that the inclusion is an equivalence. The test `TestDivisorsOfTwelveAreSkeletal` checks that the poset of the divisors of $12$ is its own skeleton.

::: check chk:eqv-skeleton
1. Describe a skeleton of the category of finite groups of order at most $4$ and all homomorphisms. How many objects does it have?
2. Is the category $\mathsf{B}M$ of a monoid $M$ skeletal?
3. Let $\mathcal{C}$ be the category with two objects $a$, $b$ and exactly one morphism between any two objects. What is a skeleton of $\mathcal{C}$?
:::
