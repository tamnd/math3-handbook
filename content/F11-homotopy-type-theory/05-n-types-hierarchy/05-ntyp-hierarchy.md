---
title: The hierarchy of n-types
---

Contractible types, propositions and sets are the first three rungs of one ladder. A type is on the rung $n + 1$ when all its path types are on the rung $n$. This section defines the ladder, compares its numbers with those of F7, and proves that each rung is closed under the type formers.

## The index type

The levels start at $-2$. We use the type $\mathbb{N}_{-2}$ with two constructors, a constant $-2 : \mathbb{N}_{-2}$ and a successor $\mathrm{succ} : \mathbb{N}_{-2} \to \mathbb{N}_{-2}$. It has the same rules as $\mathbb{N}$, with $-2$ in the place of $0$. We write $n + 1$ for $\mathrm{succ}(n)$, and $-1 :\equiv -2 + 1$, $0 :\equiv -1 + 1$, $1 :\equiv 0 + 1$ and so on. The relation $n \ge -1$ means that $n$ is of the form $m + 1$. The map $\mathbb{N}_{-2} \to \mathbb{N}$ with $-2 \mapsto 0$ and $n + 1 \mapsto (\text{image of } n) + 1$ is an equivalence, and it adds $2$ to each level.

::: definition def:ntyp-n-type (n-types) {lean="none: Lean's Eq is a Prop with proof irrelevance, so every type of Lean is a set and the levels above 0 have no content there"}
For $A : \mathcal{U}_i$ define $\mathrm{isTrunc}_n(A) : \mathcal{U}_i$ by recursion on $n : \mathbb{N}_{-2}$:
$$ \mathrm{isTrunc}_{-2}(A) := \mathrm{isContr}(A), \qquad \mathrm{isTrunc}_{n+1}(A) := \prod_{x, y : A} \mathrm{isTrunc}_n(x = y). $$
A type $A$ with an element of $\mathrm{isTrunc}_n(A)$ is an **n-type**. The recursion defines one function $\mathbb{N}_{-2} \to (\mathcal{U}_i \to \mathcal{U}_i)$, and its second line uses the value at $n$ for all path types of $A$ at once.
:::

We check the two lowest cases by hand.

- For $n = -2$ the definition says that $A$ is contractible.
- For $n = -1$ it says $\prod_{x, y : A} \mathrm{isContr}(x = y)$. By @prop:ntyp-prop-characterization this gives $\mathrm{isProp}(A)$ and back. So the $(-1)$-types are the propositions.
- For $n = 0$ it says $\prod_{x, y : A} \mathrm{isTrunc}_{-1}(x = y)$, and the case $n = -1$ turns each factor into $\mathrm{isProp}(x = y)$ and back. So the $0$-types are the sets.

The types $\mathrm{isTrunc}_{-1}(A)$ and $\mathrm{isProp}(A)$ are not the same type, but they are logically equivalent propositions (@thm:ntyp-closure, part 5, and @lem:ntyp-isprop-prop), so they are equivalent by @lem:ntyp-logical-equivalence. The same holds for $\mathrm{isTrunc}_0(A)$ and $\mathrm{isSet}(A)$.

F7 counts the same ladder from $0$ and calls the rungs h-levels (@def:idty-contractible). An $n$-type here is a type of h-level $n + 2$ there.

| This chapter | $n = -2$ | $n = -1$ | $n = 0$ | $n = 1$ | $n$ |
| --- | --- | --- | --- | --- | --- |
| F7, h-level | $0$ | $1$ | $2$ | $3$ | $n + 2$ |
| Name | contractible | proposition | set | 1-type | $n$-type |

We use the numbers of this chapter from here on.

## Cumulativity

::: proposition prop:ntyp-cumulative (n-types are (n+1)-types) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
For each $n \ge -2$, every $n$-type is an $(n + 1)$-type. So the path types of an $n$-type are again $n$-types.
:::

::: proof
We prove $\prod_{A : \mathcal{U}} \mathrm{isTrunc}_n(A) \to \mathrm{isTrunc}_{n+1}(A)$ by induction on $n$, for all $A$ at once.

For $n = -2$, let $A$ be contractible. Its path types are contractible (@sec:eqvt-contractible), so $A$ is a $(-1)$-type.

For the step, let $A$ be an $(n + 1)$-type. Then each $x = y$ is an $n$-type, so by the hypothesis of induction, applied to the type $x = y$, it is an $(n + 1)$-type. So $A$ is an $(n + 2)$-type.

For the last sentence, an $n$-type $A$ is an $(n + 1)$-type, so its path types are $n$-types by the definition.
:::

## Closure under the type formers

::: theorem thm:ntyp-closure (Closure of the levels) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $n \ge -2$.

1. If $A$ is a retract of an $n$-type $B$, then $A$ is an $n$-type.
2. If $A \simeq B$ and $B$ is an $n$-type, then $A$ is an $n$-type.
3. Let $A$ be an $n$-type and $B : A \to \mathcal{U}$ a family of $n$-types. Then $\sum_{x : A} B(x)$ is an $n$-type.
4. Let $A : \mathcal{U}_i$ and $B : A \to \mathcal{U}_j$ with each $B(x)$ an $n$-type. Then $\prod_{x : A} B(x)$ is an $n$-type. The proof uses the axiom for $\mathcal{U}_{\max(i, j)}$.
5. For $A : \mathcal{U}_i$ the type $\mathrm{isTrunc}_n(A)$ is a proposition. The proof uses the axiom for $\mathcal{U}_i$.
:::

Part 3 needs all fibers to be $n$-types, and the base as well. Part 4 needs only the values: $A$ can be any type. @exr:ntyp-product-factor shows that the converse of part 3 for products needs an element.

::: proof
Each part is proved by induction on $n$, for all types at once.

*Part 1.* Let $s : A \to B$, $r : B \to A$ and $H : \prod_{x : A} r(s(x)) = x$. For $n = -2$ this is @prop:eqvt-retract-contractible. For the step, let $B$ be an $(n + 1)$-type and $x, y : A$. We show that $x = y$ is a retract of $s(x) = s(y)$. The section is $\mathrm{ap}_s$. The retraction is
$$ t(q) := \bigl(H(x)^{-1} \bullet \mathrm{ap}_r(q)\bigr) \bullet H(y), $$
which is a path $x = r(s(x)) = r(s(y)) = y$. For the homotopy $t(\mathrm{ap}_s(p)) = p$ we use based path induction on $p$. For $p \equiv \mathrm{refl}_x$ the left side is $(H(x)^{-1} \bullet \mathrm{refl}) \bullet H(x) \equiv H(x)^{-1} \bullet H(x)$, since $\mathrm{ap}$ computes on $\mathrm{refl}$ and $q \bullet \mathrm{refl} \equiv q$. The law $H(x)^{-1} \bullet H(x) = \mathrm{refl}_x$ of @thm:idty-groupoid finishes the case. The type $s(x) = s(y)$ is an $n$-type, so $x = y$ is an $n$-type by the hypothesis of induction.

*Part 2.* An equivalence $(f, ((g, \eta), (h, \varepsilon)))$ from $A$ to $B$ has the left inverse $g$ with $\eta : g \circ f \sim \mathrm{id}_A$. So $A$ is a retract of $B$ by $(f, g, \eta)$, and part 1 applies.

*Part 3.* For $n = -2$ this is @prop:eqvt-sigma-contractible. For the step, let $A$ and each $B(x)$ be $(n + 1)$-types, and let $(x, u), (y, v)$ be elements of the $\Sigma$-type. By @thm:pths-sigma-paths
$$ \bigl((x, u) = (y, v)\bigr) \simeq \sum_{p : x = y} \bigl(\mathrm{transport}^B(p, u) = v\bigr). $$
The base $x = y$ is an $n$-type. Each fiber is a path type of the $(n + 1)$-type $B(y)$, so it is an $n$-type. By the hypothesis of induction the right side is an $n$-type, and by part 2 so is the left side.

*Part 4.* For $n = -2$ this is @thm:uafe-weak-funext. For the step, let each $B(x)$ be an $(n + 1)$-type and $f, g : \prod_{x : A} B(x)$. By @thm:uafe-funext, with the axiom for $\mathcal{U}_{\max(i, j)}$, we have $(f = g) \simeq \prod_{x : A} (f(x) = g(x))$. Each $f(x) = g(x)$ is an $n$-type. By the hypothesis of induction the product is an $n$-type, and by part 2 so is $f = g$.

*Part 5.* For $n = -2$, an element of $\mathrm{isContr}(A)$ makes $\mathrm{isContr}(A)$ contractible by @prop:uafe-contractible-property. By @prop:ntyp-prop-characterization, $\mathrm{isContr}(A)$ is a proposition. For the step, $\mathrm{isTrunc}_{n+1}(A)$ is the product over $x, y$ of the types $\mathrm{isTrunc}_n(x = y)$, which are propositions by the hypothesis of induction. By part 4 with $n = -1$, the product is a $(-1)$-type, that is, a proposition. Both steps use function extensionality for types of $\mathcal{U}_i$.
:::

So "$A$ is an $n$-type" carries no data beyond $A$, as "$f$ is an equivalence" carries none beyond $f$ (@thm:uafe-equivalence-property). In particular the types $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $\mathbb{N}$ and all sets of @sec:ntyp-hedberg are $n$-types for each $n \ge 0$, by @prop:ntyp-cumulative, and $\mathbf{0}$ and $\mathbf{1}$ are $n$-types for each $n \ge -1$.

## Levels of finite groupoids

@sec:pths-groupoid-models drew finite groupoids as pictures of types: an object is a point, an arrow from $x$ to $y$ is a path, and composition is concatenation. In such a picture there are no paths between arrows other than equalities. So the path type from $x$ to $y$ is the finite set $G(x, y)$ of arrows, with only trivial paths. A finite set with one element is contractible, a finite set with at most one element is a proposition, and every finite set is a set. The definition of $\mathrm{isTrunc}$ then gives the level of a finite groupoid $G$ from its path types.

- $G$ is a $1$-type, since each $G(x, y)$ is a set.
- $G$ is a $0$-type when each $G(x, y)$ has at most one element. Since $G(x, y)$ is empty or in bijection with the loop group at $x$, this holds when all loop groups are trivial.
- $G$ is a $(-1)$-type when each $G(x, y)$ has exactly one element: all loop groups are trivial, and all objects lie in one component. The empty groupoid satisfies this.
- $G$ is a $(-2)$-type when in addition it has an object.

The level of $G$ is the least $n$ that applies. @fig:ntyp-groupoids shows one groupoid at each level.

::: figure fig:ntyp-groupoids {fig=f11-ntyp-groupoids width=0.85}
Four finite groupoids and their levels. One object with only the identity arrow has level $-2$. The empty groupoid has level $-1$. Three objects in two components, with an arrow $h$ and its inverse between the two objects of the first component and trivial loops, have level $0$. One object with the loop group $\mathbb{Z}/2$ has level $1$.
:::

::: example ex:ntyp-groupoid-product (The level of a product of groupoids)
Let $G$ and $H$ be finite groupoids. The product $G \times H$ has the pairs of objects as objects and the pairs of arrows as arrows. Its components are the pairs of components, and its loop group at $(x, y)$ is the product of the loop groups at $x$ and at $y$. If both $G$ and $H$ have an object, then the level of $G \times H$ is the larger of the two levels. Indeed, the product of two groups is trivial exactly when both are, and a product of two nonempty sets of components has one element exactly when both have one. If one of them is empty, then so is $G \times H$, and its level is $-1$, whatever the level of the other factor. For example, the groupoid of level $1$ in @fig:ntyp-groupoids times the empty groupoid has level $-1$. Part 3 of @thm:ntyp-closure says only that the level of a product is at most the larger of the two levels. The example shows that it can be smaller.
:::

The program in examples/F11/levels computes these levels and checks the rule for products on random groupoids (@exr:ntyp-groupoid-levels). A finite model shows examples and proves no theorem.

```go file=examples/F11/levels/levels.go region=level
    // Level returns the level of the groupoid: -2 if it has one component and
    // all loop groups are trivial, -1 if it has no object, 0 if all loop groups
    // are trivial and there are at least two components, and 1 otherwise.
    func (g Groupoid) Level() int {
        if len(g) == 0 {
            return -1
        }
        for _, c := range g {
            if len(c.Group) > 1 {
                return 1
            }
        }
        if len(g) == 1 {
            return -2
        }
        return 0
    }
```

::: check chk:ntyp-hierarchy

1. Which h-level of F7 does a $1$-type have, and which $n$ does a type of h-level $1$ have?
2. In the proof of part 1 of @thm:ntyp-closure, why is $t(\mathrm{refl}_{s(x)})$ equal to $\mathrm{refl}_x$ only up to a path?
3. Why does part 4 of @thm:ntyp-closure need no hypothesis on the type $A$?
:::
