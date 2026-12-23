---
title: Faithful and full functors
---

A functor $F \colon \mathcal{C} \to \mathcal{D}$ gives, for each pair of objects $X$ and $Y$, a map of hom-sets
$$ \mathcal{C}(X, Y) \to \mathcal{D}(F(X), F(Y)) , \qquad f \mapsto F(f) . $$
A functor can lose morphisms, by sending two of them to one, and it can miss morphisms, by hitting only some of those between the images. These maps of hom-sets, one for each pair of objects, measure both.

## The definitions

::: definition def:fnt-full-faithful (Faithful, full and fully faithful)
A functor $F \colon \mathcal{C} \to \mathcal{D}$ is

1. a **faithful functor** when each map $\mathcal{C}(X, Y) \to \mathcal{D}(F(X), F(Y))$ is injective;
2. a **full functor** when each of these maps is surjective;
3. a **fully faithful functor** when each of these maps is bijective.
:::

::: lean def:fnt-full-faithful
:::

The conditions are on the maps of hom-sets, one pair of objects at a time. A faithful functor can send two different objects to one object, and a full functor can miss objects. So a faithful functor need not be injective on all the morphisms of $\mathcal{C}$.

::: example ex:fnt-full-faithful (Faithful and full)
1. The forgetful functors $\mathsf{Grp} \to \mathsf{Set}$, $\mathsf{Ring} \to \mathsf{Set}$ and $\mathsf{Top} \to \mathsf{Set}$ are faithful: two homomorphisms or continuous maps with the same ends and the same map are equal. They are not full. The map $\mathbb{Z}/2 \to \mathbb{Z}/2$ that exchanges $0$ and $1$ is not a homomorphism. The identity map from $\{0, 1\}$ with the indiscrete topology to $\{0, 1\}$ with the discrete topology is not continuous.
2. The inclusion $\mathsf{Ab} \to \mathsf{Grp}$ is fully faithful. A homomorphism between abelian groups is a morphism of $\mathsf{Ab}$, since $\mathsf{Ab}$ is a full subcategory. The inclusion of any full subcategory is fully faithful.
3. $\pi_0 \colon \mathsf{Top} \to \mathsf{Set}$ is not faithful. The identity of $[0, 1]$ and the constant map with value $0$ are different maps $[0, 1] \to [0, 1]$. The interval has one path component, so both go to the identity of a one-point set.
4. The free functor $\mathsf{Set} \to \mathsf{Vect}_K$ is faithful and not full. Different maps of bases give different linear maps. But for a nonempty set $S$ the zero map $K^{(S)} \to K^{(S)}$ is not an image, since the image of a map of sets sends each basis vector to a basis vector.
:::

The first part of the example has a name, because many categories come with such a functor.

::: definition def:fnt-concrete (Concrete category)
A **concrete category** is a category $\mathcal{C}$ together with a faithful functor $U \colon \mathcal{C} \to \mathsf{Set}$.
:::

::: lean def:fnt-concrete
:::

In a concrete category the morphisms from $X$ to $Y$ are, through $U$, some of the maps from $U(X)$ to $U(Y)$. This makes precise the phrase "sets with structure" of Chapter 1 (@ex:cat-concrete). Every small category is concrete, by the construction of part 2 of @exr:cat-freyd-outline. Freyd proved that the homotopy category of pointed spaces is not concrete [@freyd1970].

## Matrices and vector spaces

The category $\mathrm{Mat}_K$ of Chapter 1 has the numbers $n \ge 0$ as objects, and the $m \times n$ matrices over $K$ as morphisms from $n$ to $m$ (@def:cat-matrices). A matrix acts on column vectors, and this action is a functor into $\mathsf{Vect}_K$.

::: proposition prop:fnt-mat-vect (Matrices are linear maps)
The rule that sends $n$ to $K^n$ and an $m \times n$ matrix $A$ to the linear map $x \mapsto Ax$ from $K^n$ to $K^m$ is a fully faithful functor $\mathrm{Mat}_K \to \mathsf{Vect}_K$.
:::

::: proof
The identity matrix gives the identity map, and $(BA)x = B(Ax)$, so the rule is a functor. A linear map $T \colon K^n \to K^m$ is $x \mapsto Ax$ for exactly one matrix $A$: the matrix whose columns are $T(e_1), \dots, T(e_n)$ (A1, @thm:matrix-of-map, whose proof works over any field $K$). So each map of hom-sets is a bijection.
:::

::: lean prop:fnt-mat-vect
:::

The functor is not an isomorphism of categories. A space of dimension $n$ that is not $K^n$, such as the polynomials of degree less than $n$, is not an image of any object. But each space of finite dimension is isomorphic to an image, and Chapter 3 shows that this is enough to make $\mathrm{Mat}_K$ and the spaces of finite dimension equivalent.

## Counting hom-sets

For finite categories, the definition is a test on each pair of objects: collect the images of the morphisms $x \to y$, and compare their number with the numbers of morphisms $x \to y$ and $F(x) \to F(y)$.

::: algorithm alg:fnt-full-faithful (Is a functor faithful? Is it full?)
1. for each pair of objects $x, y$ of $\mathcal{C}$
2. | let $I$ be the set of the $F(f)$ for $f \colon x \to y$
3. | if two morphisms $x \to y$ have the same image, $F$ is not faithful
4. | if $I$ has fewer elements than $\mathcal{D}(F(x), F(y))$, $F$ is not full
:::

::: lean alg:fnt-full-faithful
:::

```go file=examples/F6/functors/functors.go region=faithful
for x := 0; x < C.Objects; x++ {
    for y := 0; y < C.Objects; y++ {
        image := map[int]bool{}
        for _, f := range C.Hom(x, y) {
            if image[F.Mor[f]] {
                faithful = false // two morphisms x → y with the same image
            }
            image[F.Mor[f]] = true
        }
        if len(image) < len(D.Hom(F.Ob[x], F.Ob[y])) {
            full = false // a morphism F(x) → F(y) that is not an image
        }
    }
}
```

The test `TestFullFaithful` checks two small cases. The functor from the parallel pair to $\mathsf{2}$, which sends both parallel arrows to the one arrow $0 \to 1$, is full and not faithful. The functor from $\mathsf{2}$ to the parallel pair, which sends the arrow to one of the two parallel arrows, is faithful and not full.

::: check chk:fnt-full-faithful
1. Is the forgetful functor $\mathsf{Ring} \to \mathsf{Ab}$ faithful? Is it full?
2. A functor between the categories of two preorders is always faithful. Why?
3. Is the abelianization functor $\mathsf{Grp} \to \mathsf{Ab}$ faithful?
:::
