---
title: Categories and commutative diagrams
---

@sec:cat-opening found three facts that the arrows of four books share: they compose, composition is associative, and each object has an identity. This section makes the three facts a definition, and it checks the definition on the categories of the earlier books.

## The definition

::: definition def:cat-category (Category)
A **category** $\mathcal{C}$ consists of the following data.

1. A class $\operatorname{ob} \mathcal{C}$, whose elements are the *objects* of $\mathcal{C}$.
2. For each two objects $X$ and $Y$, a set $\mathcal{C}(X, Y)$, whose elements are the **morphisms** from $X$ to $Y$. We write $f \colon X \to Y$ for $f \in \mathcal{C}(X, Y)$, and call $X$ the *source* and $Y$ the *target* of $f$.
3. For each three objects $X$, $Y$ and $Z$, a *composition* that sends $f \colon X \to Y$ and $g \colon Y \to Z$ to a morphism $g \circ f \colon X \to Z$.
4. For each object $X$, a morphism $1_X \colon X \to X$, the **identity morphism** of $X$.

These data satisfy two axioms.

1. Associativity: $h \circ (g \circ f) = (h \circ g) \circ f$ for all $f \colon W \to X$, $g \colon X \to Y$ and $h \colon Y \to Z$.
2. Identity: $1_Y \circ f = f$ and $f \circ 1_X = f$ for all $f \colon X \to Y$.

We also ask that the sets $\mathcal{C}(X, Y)$ be disjoint for different pairs $(X, Y)$, so that each morphism has one source and one target.
:::

::: lean def:cat-category
:::

The set $\mathcal{C}(X, Y)$ is the **hom-set** from $X$ to $Y$. Many books write it $\operatorname{Hom}(X, Y)$, with the name of the category as a subscript when it is not clear. Morphisms are also called *arrows*, and for most categories in this chapter they are maps of some kind. The class of objects can be too large to be a set, as the class of all sets is. @sec:cat-size comes back to this point.

The composite $g \circ f$ is defined only when the target of $f$ is the source of $g$. It is read "$g$ after $f$", as for functions: first $f$, then $g$. We also write $gf$ for $g \circ f$. Mathlib writes the other order: its `f ≫ g` is our $g \circ f$.

## Commutative diagrams

The axioms are equations between morphisms, and pictures show such equations best. A diagram is a picture of objects as points and of morphisms as arrows between them.

::: definition def:cat-commutative-diagram (Commutative diagram) {lean="none: this library has only the commutative square, not a commutative diagram of any shape"}
A diagram in a category is a set of objects and of morphisms between them, drawn as points and arrows. A **commutative diagram** is a diagram in which any two paths of arrows with the same start and the same end have the same composite.
:::

We say that a diagram *commutes* when it is a commutative diagram. A triangle with $f \colon X \to Y$, $g \colon Y \to Z$ and $h \colon X \to Z$ commutes when $h = g \circ f$. A square with $f \colon A \to B$, $g \colon B \to D$, $u \colon A \to C$ and $v \colon C \to D$ commutes when $g \circ f = v \circ u$. A path of length zero at an object is its identity, so a loop $e \colon X \to X$ in a commutative diagram must be $1_X$, unless we say that the loop is excluded.

@fig:cat-axioms draws the two axioms as commutative diagrams. In the left panel the paths from $W$ to $Z$ through the two composites are the two sides of the associative law. The axiom says that the whole diagram commutes. In the right panel each triangle has an identity on one side.

::: figure fig:cat-axioms {fig=f6-cat-axioms width=0.95}
The axioms of a category as commutative diagrams. Left: associativity, $h \circ (g \circ f) = (h \circ g) \circ f$; the bent arrows are $g \circ f$ and $h \circ g$, and the long arrow is the common value. Right: the identity laws $1_Y \circ f = f$ and $f \circ 1_X = f$. The program checks both laws for all functions between sets of two and three elements.
:::

Associativity has a useful effect: a composite of $n$ morphisms needs no brackets. The proof is the same induction as for the product of $n$ elements of a group (A3), since it uses only the associative law. So we write $h \circ g \circ f$ and $f_n \circ \dots \circ f_1$.

## The categories of the earlier books

Each of the following is a category. In each, the composition is the composition of functions and the identity is the identity function. The two axioms then hold because they hold for functions (F1). What needs a proof is only that a composite of two morphisms is again a morphism, and that the identity function is a morphism.

::: example ex:cat-concrete (Categories of sets with structure)
1. $\mathsf{Set}$: the objects are all sets, and the morphisms from $X$ to $Y$ are the functions $X \to Y$.
2. $\mathsf{Grp}$: groups and group homomorphisms. A composite of homomorphisms is a homomorphism, since $g(f(ab)) = g(f(a) f(b)) = g(f(a)) g(f(b))$.
3. $\mathsf{Ab}$: abelian groups and group homomorphisms.
4. $\mathsf{Ring}$: rings with $1$ and ring homomorphisms, which send $1$ to $1$ (A4). $\mathsf{CRing}$: commutative rings and ring homomorphisms.
5. $\mathsf{Vect}_K$: vector spaces over a field $K$ and $K$-linear maps (A1). More generally $\mathsf{Mod}_R$: modules over a ring $R$ and module homomorphisms (A4).
6. $\mathsf{Top}$: topological spaces and continuous maps. A composite of continuous maps is continuous, since $(g \circ f)^{-1}(U) = f^{-1}(g^{-1}(U))$ (G1).
7. $\mathsf{Pos}$: partially ordered sets and monotone maps, the maps $f$ with $f(x) \le f(y)$ whenever $x \le y$.
8. $\mathsf{Mon}$: monoids and monoid homomorphisms, which respect the product and send $1$ to $1$.
:::

The disjointness condition of @def:cat-category hides a small point. In $\mathsf{Set}$ the function $x \mapsto x^2$ from $\mathbb{Z}$ to $\mathbb{Z}$ and the function $x \mapsto x^2$ from $\mathbb{Z}$ to $\mathbb{N}$ have the same values. They are different morphisms, since their targets differ. So a morphism of $\mathsf{Set}$ is a function together with its target. F1 already made the target part of a function, so nothing changes in practice.

::: pitfall pit:cat-same-underlying (The same map can be two morphisms)
A morphism carries its source and target, and in a category of sets with structure it also carries the structure. The identity function of $\mathbb{R}$ is a morphism of $\mathsf{Top}$ from $\mathbb{R}$ with the usual topology to $\mathbb{R}$ with the indiscrete topology. It is a different morphism from the identity morphism $1_{\mathbb{R}}$, and it has no inverse in $\mathsf{Top}$, since the identity function back is not continuous.
:::

The identity of an object is fixed by the axioms, so the data of item 4 are not a real choice.

::: proposition prop:cat-identity-unique (Identities are unique)
Let $X$ be an object of a category. If $e \colon X \to X$ and $e' \colon X \to X$ both satisfy the identity laws, then $e = e'$.
:::

::: proof
Compose the two: $e' \circ e = e$, since $e'$ is an identity, and $e' \circ e = e'$, since $e$ is an identity. So $e = e'$.
:::

::: lean prop:cat-identity-unique
:::

This is the proof that a group has one unit, and it uses only arrows. It is the first proof in this book that holds in every category at once.

## Checking the axioms by machine

A finite category can be given by a table. Number the objects $0, \dots, n - 1$ and the morphisms $0, \dots, m - 1$. Store the source, the target and the identities as lists, and the composition as an $m \times m$ table with an empty entry where the ends do not match. The package `fincat` stores a category in this way, and checks the axioms by trying every case.

::: algorithm alg:cat-check (Check the axioms of a finite category)
1. check that each source and target is an object, and that the identity of $x$ goes from $x$ to $x$
2. for each pair $(g, f)$ of morphisms
3. | check that $g \circ f$ is defined exactly when the target of $f$ is the source of $g$
4. | if it is defined, check that $g \circ f$ goes from the source of $f$ to the target of $g$
5. for each morphism $f \colon x \to y$, check $1_y \circ f = f$ and $f \circ 1_x = f$
6. for each composable triple $(h, g, f)$, check $h \circ (g \circ f) = (h \circ g) \circ f$
:::

::: lean alg:cat-check
:::

```go file=examples/F6/fincat/fincat.go region=check
for _, f := range append(append([]int{}, c.Src...), c.Tgt...) {
    if f < 0 || f >= c.Objects {
        return errors.New("fincat: a morphism has no object as its source or target")
    }
}
for x, i := range c.Id { // the identity of x goes from x to x
    if c.Src[i] != x || c.Tgt[i] != x {
        return fmt.Errorf("fincat: the identity of %d does not go from %d to %d", x, x, x)
    }
}
for g := 0; g < m; g++ { // composites exist exactly for matching ends
    for f := 0; f < m; f++ {
        h := c.Comp[g][f]
        if c.Tgt[f] != c.Src[g] {
            if h != None {
                return fmt.Errorf("fincat: %s ∘ %s is defined, but the ends do not match", c.Name(g), c.Name(f))
            }
            continue
        }
        if h < 0 || h >= m || c.Src[h] != c.Src[f] || c.Tgt[h] != c.Tgt[g] {
            return fmt.Errorf("fincat: %s ∘ %s has the wrong source or target", c.Name(g), c.Name(f))
        }
    }
}
for f := 0; f < m; f++ { // identity laws
    if c.Comp[c.Id[c.Tgt[f]]][f] != f || c.Comp[f][c.Id[c.Src[f]]] != f {
        return fmt.Errorf("fincat: an identity law fails at %s", c.Name(f))
    }
}
for h := 0; h < m; h++ { // associativity: h ∘ (g ∘ f) = (h ∘ g) ∘ f
    for g := 0; g < m; g++ {
        if c.Tgt[g] != c.Src[h] {
            continue
        }
        for f := 0; f < m; f++ {
            if c.Tgt[f] != c.Src[g] {
                continue
            }
            if c.Comp[h][c.Comp[g][f]] != c.Comp[c.Comp[h][g]][f] {
                return fmt.Errorf("fincat: associativity fails at %s, %s, %s", c.Name(h), c.Name(g), c.Name(f))
            }
        }
    }
}
```

With $m$ morphisms the last step makes at most $m^3$ tests, which is fast for the small categories of the next section. The program reports the first failure. The test `TestNotACategory` gives it two broken tables. In the first the relation $0 \le 1 \le 2$ lacks $0 \le 2$, so a composite is missing. In the second $1_1 \circ u$ is set to $v$, and the check reports that an identity law fails at $u$.

::: check chk:cat-definition
1. In $\mathsf{Grp}$, what is the identity morphism of $\mathbb{Z}/3$, and why is it a homomorphism?
2. A triangle has $f \colon X \to Y$, $g \colon Y \to X$ and $1_X$ on its third side. When does it commute?
3. The constant map from $\mathbb{R}$ to $\{0\}$ and the constant map from $\mathbb{R}$ to $\{0, 1\}$ with the value $0$: are they the same morphism of $\mathsf{Set}$?
:::
