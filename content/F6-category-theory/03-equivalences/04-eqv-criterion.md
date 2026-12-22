---
title: A criterion
---

To check the definition, one must build the inverse equivalence $G$ and both natural isomorphisms. This section shows that two properties of $F$ are enough. Then $G$, $\eta$ and $\varepsilon$ come from a choice.

## Reaching every object up to isomorphism

::: definition def:eqv-essentially-surjective (Essential surjectivity)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
A functor $F \colon \mathcal{C} \to \mathcal{D}$ is **essentially surjective** when each object $Y$ of $\mathcal{D}$ is isomorphic to $F(X)$ for some object $X$ of $\mathcal{C}$.
:::

::: lean def:eqv-essentially-surjective
:::

A functor that is surjective on objects has this property, and so does $M \colon \mathrm{Mat}_K \to \mathsf{FinVect}_K$, which is not surjective on objects: each $V$ is isomorphic to $K^{\dim V}$. The inclusion of the full subcategory of $\mathsf{FinSet}$ on the sets $\{0, \dots, n - 1\}$ has the property too. The inclusion of $\mathsf{Ab}$ in $\mathsf{Grp}$ does not, since no abelian group is isomorphic to $S_3$.

A fully faithful functor also reflects isomorphisms.

::: lemma lem:eqv-reflect (Fully faithful functors reflect isomorphisms)
Let $F$ be fully faithful and $f \colon X \to X'$ a morphism such that $F(f)$ is an isomorphism. Then $f$ is an isomorphism. So $F(X) \cong F(X')$ implies $X \cong X'$.
:::

::: proof
Since $F$ is full, $F(f)^{-1} = F(g)$ for some $g \colon X' \to X$. Then $F(g \circ f) = 1_{F(X)} = F(1_X)$, and $F$ is faithful, so $g \circ f = 1_X$. In the same way $f \circ g = 1_{X'}$. For the second claim, an isomorphism $F(X) \to F(X')$ is $F(f)$ for some $f$, since $F$ is full.
:::

::: lean lem:eqv-reflect
:::

## The criterion

::: theorem thm:eqv-criterion (Criterion for an equivalence)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
A functor $F \colon \mathcal{C} \to \mathcal{D}$ is part of an equivalence of categories exactly when it is fully faithful and essentially surjective.
:::

::: proof
First let $(F, G, \eta, \varepsilon)$ be an equivalence. Each $Y$ is isomorphic to $F(G(Y))$ by $\varepsilon_Y$, so $F$ has the property of @def:eqv-essentially-surjective. Let $f, f' \colon X \to X'$ with $F(f) = F(f')$. The naturality of $\eta$ gives $f = \eta_{X'}^{-1} \circ G(F(f)) \circ \eta_X$, and the same formula for $f'$. So $f = f'$, and $F$ is faithful. By the symmetry of @prop:eqv-inverse, $G$ is faithful too. Now let $g \colon F(X) \to F(X')$, and let $f = \eta_{X'}^{-1} \circ G(g) \circ \eta_X$. Naturality gives $G(F(f)) = \eta_{X'} \circ f \circ \eta_X^{-1} = G(g)$. Since $G$ is faithful, $F(f) = g$, so $F$ is full.

Conversely, let $F$ be fully faithful, and let each object of $\mathcal{D}$ be isomorphic to some $F(X)$. For each object $Y$ of $\mathcal{D}$, choose an object $G(Y)$ of $\mathcal{C}$ and an isomorphism $\varepsilon_Y \colon F(G(Y)) \to Y$. For $g \colon Y \to Y'$, the morphism $\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y \colon F(G(Y)) \to F(G(Y'))$ is $F(h)$ for exactly one $h \colon G(Y) \to G(Y')$, and we let $G(g) = h$. This is @fig:eqv-criterion. Then
$$ F(G(g') \circ G(g)) = \varepsilon_{Y''}^{-1} \circ g' \circ \varepsilon_{Y'} \circ \varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y = F(G(g' \circ g)) , $$
and $F(G(1_Y)) = 1 = F(1_{G(Y)})$. Since $F$ is faithful, $G$ is a functor. By construction $\varepsilon_{Y'} \circ F(G(g)) = g \circ \varepsilon_Y$, so $\varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}}$ is a natural isomorphism.

For $X$ in $\mathcal{C}$, let $\eta_X \colon X \to G(F(X))$ be the one morphism with $F(\eta_X) = \varepsilon_{F(X)}^{-1}$. It is an isomorphism by @lem:eqv-reflect. For $f \colon X \to X'$, the naturality of $\varepsilon$ at $F(f)$ gives
$$ F(G(F(f)) \circ \eta_X) = F(G(F(f))) \circ \varepsilon_{F(X)}^{-1} = \varepsilon_{F(X')}^{-1} \circ F(f) = F(\eta_{X'} \circ f) . $$
Since $F$ is faithful, $G(F(f)) \circ \eta_X = \eta_{X'} \circ f$, and $\eta$ is natural.
:::

::: lean thm:eqv-criterion
:::

::: figure fig:eqv-criterion {fig=f6-eqv-criterion width=0.7}
How the criterion defines $G$ on a morphism $g \colon Y \to Y'$. The isomorphisms $\varepsilon_Y$ and $\varepsilon_{Y'}$, in the accent colour, are chosen. The top arrow $\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y$ is $F(h)$ for exactly one $h$, and $G(g)$ is that $h$. The program takes the inclusion of $\mathsf{B}S_2$ in the groupoid of @fig:eqv-equivalence, builds $G$ in this way, and checks that each $h$ exists, is unique, and that $G$ is a functor.
:::

## The choice

The proof chooses an object $G(Y)$ and an isomorphism $\varepsilon_Y$ for every object $Y$ of $\mathcal{D}$. For a small category this is the axiom of choice for a family of nonempty sets. For a large one, such as $\mathsf{FinVect}_K$, it is a choice over a class, which this book allows, as explained after the proof of @thm:eqv-mat-vect. Different choices give different functors $G$, and @exr:eqv-unique-inverse shows that any two of them are naturally isomorphic. So the inverse equivalence is unique up to natural isomorphism, which is all the definition can ask.

The theorem also says that the matrix of a linear map is a canonical notion up to that choice. The functor $M$ is fully faithful by @prop:fnt-mat-vect, and each space $V$ is isomorphic to $K^{\dim V}$, so @thm:eqv-criterion gives @thm:eqv-mat-vect again, with $G$ built from the chosen bases.

## Testing the criterion

For a functor between finite categories, both properties are finite tests. Full and faithful is the test of Chapter 2. For the second property, each object $y$ of $\mathcal{D}$ needs an object $x$ and an isomorphism $F(x) \to y$.

::: algorithm alg:eqv-check (Is a functor an equivalence?)
1. test whether $F$ is faithful and full, as in Chapter 2
2. for each object $y$ of $\mathcal{D}$
3. | search the objects $x$ of $\mathcal{C}$ for a morphism $F(x) \to y$ that has an inverse
4. | if there is none, $F$ is not an equivalence
5. $F$ is an equivalence exactly when it is fully faithful and the search succeeds for every $y$
:::

```go file=examples/F6/equiv/equiv.go region=check
faithful, full := functors.FullFaithful(F)
fullyFaithful = faithful && full
essSurj = true
for y := 0; y < F.D.Objects; y++ {
    hit := false
    for x := 0; x < F.C.Objects && !hit; x++ {
        for _, f := range F.D.Hom(F.Ob[x], y) {
            if _, ok := F.D.Inverse(f); ok {
                hit = true // F(x) ≅ y
                break
            }
        }
    }
    if !hit {
        essSurj = false
    }
}
```

The test `TestTwoIsNotEquivalentToOne` takes the functor from $\mathsf{2}$ to $\mathsf{1}$. It reaches every object, but it is not full: the hom-set from $1$ to $0$ in $\mathsf{2}$ is empty, while its image hom-set has the identity. So $\mathsf{2}$ and $\mathsf{1}$ are not equivalent by this functor, and @exr:eqv-two-one shows that no functor works.

::: check chk:eqv-criterion
1. Is each set isomorphic to the underlying set of a group? Is each group isomorphic to a free group? What do the answers say about the forgetful functor $\mathsf{Grp} \to \mathsf{Set}$ and the free group functor?
2. Is the inclusion of the full subcategory of $\mathsf{Ab}$ on the finite abelian groups an equivalence onto $\mathsf{Ab}$?
3. Let $F \colon \mathcal{C} \to \mathcal{D}$ be fully faithful, and let $\mathcal{D}'$ be the full subcategory of $\mathcal{D}$ on the objects isomorphic to some $F(X)$. Show that $F$ gives an equivalence $\mathcal{C} \simeq \mathcal{D}'$.
:::
