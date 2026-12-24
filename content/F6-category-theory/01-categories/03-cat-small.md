---
title: Small categories you can write down
---

The categories of @sec:cat-definition have a morphism for each map of some kind, so their objects are sets with structure. This section turns the view round. A single group, a single poset or a single field gives a category, and in these categories the objects need not have elements and the morphisms need not be maps. They are small enough to write down in full, and they are the test cases of the whole book.

## Monoids and groups

A monoid is a group without the inverses. We fix the definition here.

::: definition def:cat-monoid (Monoid)
A **monoid** is a set $M$ with an associative product $M \times M \to M$ and an element $1 \in M$ with $1 m = m = m 1$ for all $m \in M$. A monoid homomorphism $\varphi \colon M \to N$ satisfies $\varphi(mn) = \varphi(m) \varphi(n)$ and $\varphi(1) = 1$.
:::

::: lean def:cat-monoid
:::

Examples of monoids are $(\mathbb{N}, +, 0)$ and $(\mathbb{Z}, \cdot, 1)$. Others are the words over an alphabet under concatenation with the empty word as $1$, the maps $X \to X$ of a set under composition, and the $n \times n$ matrices over a field under the product. Every group is a monoid.

A monoid is a category with one object. Compare the two definitions. A category with one object $*$ has one hom-set $\mathcal{C}(*, *)$, any two of its morphisms compose, composition is associative, and $1_*$ is a unit. That is a monoid. Conversely, a monoid gives a category in this way.

::: example ex:cat-monoid-category (The category of a monoid)
Let $M$ be a monoid. The category $\mathsf{B}M$ has one object $*$, the hom-set $\mathsf{B}M(*, *) = M$, the composite $g \circ f = gf$ and the identity $1_* = 1$. The axioms of a category are the axioms of a monoid. For example:

1. $\mathsf{B}(\mathbb{N}, +)$ has one morphism $n$ for each $n \in \mathbb{N}$, and $m \circ n = m + n$.
2. $\mathsf{B}(\mathbb{Z}/3)$ has three morphisms, and it is drawn in @fig:cat-monoid.
3. For a set $X$, the maps $X \to X$ form the monoid $\mathsf{Set}(X, X)$. Its category $\mathsf{B}\,\mathsf{Set}(X, X)$ keeps the object $X$ of $\mathsf{Set}$ and its morphisms to itself, and forgets everything else.
:::

::: figure fig:cat-monoid {fig=f6-cat-monoid width=0.8}
The group $\mathbb{Z}/3$ as a category with one object. Left: the object $*$ and one loop for each element; the loop $0$ is the identity. Right: the table of composition, in which the entry in row $g$ and column $f$ is $g \circ f = g + f$. The program checks associativity and the identity laws on the table, and that each loop has an inverse.
:::

In $\mathsf{B}M$ the object carries no information, and the arrows are the elements. A homomorphism of monoids $M \to N$ is a map between their categories that respects composition and identities. Chapter 2 calls such a map a functor.

The package `fincat` builds $\mathsf{B}M$ from the table of a monoid with elements $0, \dots, n - 1$. The work is in @alg:cat-check: the table is a category exactly when it is a monoid.

::: algorithm alg:cat-monoid (The category of a finite monoid)
1. make one object, and one morphism $a$ for each element $a$ of $M$, from the object to itself
2. let the identity be the unit $e$ of $M$
3. let $g \circ f$ be the product $g f$, from the table
4. check the axioms with @alg:cat-check, which checks that the table is a monoid
:::

::: lean alg:cat-monoid
:::

```go file=examples/F6/fincat/fincat.go region=monoid
n := len(table)
c := &Cat{Objects: 1, Id: []int{e}, Src: make([]int, n), Tgt: make([]int, n), Comp: make([][]int, n)}
for g := 0; g < n; g++ {
    c.Comp[g] = append([]int{}, table[g]...)
}
```

With this check the package also counts monoids. The function `Monoids` tries every table on $\{0, \dots, n - 1\}$ with $0$ as the unit, keeps the associative ones, and keeps one table for each class under renaming of the other elements. It finds $1$, $2$ and $7$ monoids of orders $1$, $2$ and $3$. The two monoids of order $2$ are the group $\mathbb{Z}/2$ and the monoid $\{1, 0\}$ under multiplication.

## Preorders

The second kind of small category has at most one arrow between two objects.

::: definition def:cat-preorder (Preorder)
A **preorder** on a set $P$ is a relation $\le$ that is reflexive and transitive. A partial order is a preorder that is also antisymmetric (F1).
:::

::: lean def:cat-preorder
:::

The relation "divides" on $\mathbb{Z}$ is a preorder and not a partial order, since $2$ divides $-2$ and $-2$ divides $2$. The relation $|x| \le |y|$ on $\mathbb{C}$ is another.

::: example ex:cat-preorder-category (The category of a preorder)
Let $(P, \le)$ be a preorder. Its category has the elements of $P$ as objects and one morphism $x \to y$ exactly when $x \le y$. The composite of $x \le y$ and $y \le z$ is $x \le z$, which exists by transitivity. The identity of $x$ is $x \le x$, which exists by reflexivity. The axioms hold, since there is at most one morphism between two objects, so any two morphisms with the same ends are equal.
:::

The last sentence of the example is worth a name. A category is *thin* when it has at most one morphism between any two objects.

::: proposition prop:cat-thin (Thin categories are preorders)
Let $\mathcal{C}$ be a thin category whose objects form a set $P$. Write $X \le Y$ when $\mathcal{C}(X, Y)$ is not empty. Then $\le$ is a preorder on $P$, and $\mathcal{C}$ is the category of this preorder.
:::

::: proof
The identity $1_X$ gives $X \le X$. If $X \le Y$ and $Y \le Z$, then a morphism $X \to Y$ and a morphism $Y \to Z$ compose to a morphism $X \to Z$, so $X \le Z$. Since $\mathcal{C}$ is thin, it has one morphism $X \to Y$ for each pair with $X \le Y$ and none for the other pairs. That is the category of the preorder.
:::

::: lean prop:cat-thin
:::

In a thin category every diagram commutes, since two paths with the same ends have composites with the same ends. The diagrams in a poset therefore say only which arrows exist. This is why only existence mattered in panel (d) of @fig:cat-opening.

::: example ex:cat-divisors (The divisors of 12)
The divisors $1, 2, 3, 4, 6, 12$ of $12$, ordered by divisibility, form a category with $6$ objects. There is a morphism $d \to e$ for each pair with $d$ dividing $e$. Count them by the target: $e$ has as many incoming morphisms as it has divisors, which gives $1 + 2 + 2 + 3 + 4 + 6 = 18$ morphisms. Of these, $6$ are identities, $7$ are the edges of the Hasse diagram, and $5$ are composites of two or more edges (@fig:cat-divisors).
:::

::: figure fig:cat-divisors {fig=f6-cat-divisors width=0.5}
The divisors of $12$ under divisibility as a category. The solid arrows are the $7$ edges of the Hasse diagram, and the faint dashed arrows are the $5$ composites that skip a level. The $6$ identities are not drawn. The program finds the arrows from divisibility and checks the counts $6$, $18$, $7$ and $5$.
:::

Two more preorders from the earlier books are categories in the same way.

1. The open sets of a topological space $X$, ordered by inclusion, form a category $\mathcal{O}(X)$. There is a morphism $U \to V$ exactly when $U \subseteq V$.
2. The subgroups of $S_3$, ordered by inclusion, form a category with $6$ objects: the trivial group, the three subgroups of order $2$, the group $A_3$ and $S_3$. It has $6 + 6 + 2 + 1 = 15$ morphisms, counted by the source.

The package builds the category of a finite preorder from the relation, and it reports a failure of reflexivity or of transitivity.

::: algorithm alg:cat-poset (The category of a finite preorder)
1. for each pair $(x, y)$ with $x \le y$, make one morphism from $x$ to $y$
2. for each $x$, let the identity be the morphism of $x \le x$, or report that $\le$ is not reflexive
3. for each pair of morphisms $x \le y$ and $y \le z$
4. | let the composite be the morphism of $x \le z$, or report that $\le$ is not transitive
:::

::: lean alg:cat-poset
:::

```go file=examples/F6/fincat/fincat.go region=poset
c := &Cat{Objects: n, Id: make([]int, n)}
index := map[[2]int]int{}
for x := 0; x < n; x++ {
    for y := 0; y < n; y++ {
        if leq(x, y) {
            index[[2]int{x, y}] = len(c.Src)
            c.Src = append(c.Src, x)
            c.Tgt = append(c.Tgt, y)
            c.Names = append(c.Names, fmt.Sprintf("%d≤%d", x, y))
        }
    }
}
for x := 0; x < n; x++ {
    i, ok := index[[2]int{x, x}]
    if !ok {
        return nil, fmt.Errorf("fincat: the relation is not reflexive at %d", x)
    }
    c.Id[x] = i
}
m := len(c.Src)
c.Comp = make([][]int, m)
for g := 0; g < m; g++ {
    c.Comp[g] = make([]int, m)
    for f := 0; f < m; f++ {
        c.Comp[g][f] = None
        if c.Tgt[f] == c.Src[g] {
            h, ok := index[[2]int{c.Src[f], c.Tgt[g]}]
            if !ok {
                return nil, fmt.Errorf("fincat: the relation is not transitive at %d, %d, %d", c.Src[f], c.Tgt[f], c.Tgt[g])
            }
            c.Comp[g][f] = h
        }
    }
}
```

The test `TestDivisorsOf12` runs it on the divisors of $12$ and finds $6$ objects and $18$ morphisms.

## Matrices

The third example is linear algebra with the vector spaces removed.

::: definition def:cat-matrices (The category of matrices)
Let $K$ be a field. The **category of matrices** $\mathrm{Mat}_K$ has the natural numbers $0, 1, 2, \dots$ as objects. A morphism $A \colon m \to n$ is an $n \times m$ matrix over $K$. The composite of $A \colon m \to n$ and $B \colon n \to p$ is the product $BA$, and the identity of $n$ is the identity matrix $I_n$.
:::

::: lean def:cat-matrices
:::

The axioms are associativity of the matrix product and $I_n A = A = A I_m$ (A1). The order of the sizes is chosen so that a matrix $A \colon m \to n$ acts on columns $K^m \to K^n$, and the composite $B \circ A$ is the product $BA$ in that order. There is one matrix with $0$ rows or $0$ columns of each size, the empty matrix, so the object $0$ has exactly one morphism to each object and from each object. In $\mathrm{Mat}_K$ the objects are numbers, not spaces, and the morphisms are tables of numbers, not maps. Chapter 3 shows that $\mathrm{Mat}_K$ and the category of finite dimensional spaces over $K$ are the same in every property that categories can see.

## Discrete and finite categories

At the other end from a monoid is a category with as few morphisms as possible.

::: definition def:cat-discrete (Discrete category)
A **discrete category** is a category whose only morphisms are the identities. Each set $S$ gives the discrete category with the objects $S$ and the hom-sets $\{1_x\}$ from $x$ to $x$ and $\varnothing$ from $x$ to $y \neq x$.
:::

::: lean def:cat-discrete
:::

A discrete category is the category of the preorder of equality. The smallest examples have names, and @fig:cat-finite draws them.

::: example ex:cat-finite (Four finite categories)
1. $\mathsf{1}$: one object and its identity. It is the discrete category on one object, and it is also $\mathsf{B}$ of the monoid with one element.
2. $\mathsf{2}$: the objects $0$ and $1$, and one morphism $0 \to 1$ besides the identities. It is the category of the order $0 < 1$, and it has $3$ morphisms.
3. $\mathsf{3}$: the category of the order $0 < 1 < 2$. It has $3$ identities, the morphisms $a \colon 0 \to 1$ and $b \colon 1 \to 2$, and their composite $b \circ a \colon 0 \to 2$, so $6$ morphisms.
4. The parallel pair: the objects $0$ and $1$, the two identities, and two morphisms $u, v \colon 0 \to 1$. It has $4$ morphisms, and it is not thin.
:::

::: figure fig:cat-finite {fig=f6-cat-finite width=0.95}
The categories $\mathsf{1}$, $\mathsf{2}$, $\mathsf{3}$ and the parallel pair. The identities are not drawn. In $\mathsf{3}$ the bent arrow is the composite $b \circ a$. The program closes the arrows under composition, adds the identities, and counts $1$, $3$, $6$ and $4$ morphisms.
:::

These categories look too small to matter, but they become shapes. A morphism of a category $\mathcal{C}$ is the same as a picture of $\mathsf{2}$ in $\mathcal{C}$, and a pair of morphisms with the same ends is a picture of the parallel pair. Chapter 5 defines limits as limits over such shapes.

::: pitfall pit:cat-draw-the-composites (A picture is not the whole category)
A drawing of a category shows some arrows and leaves the rest to composition. The drawing of $\mathsf{3}$ with only $a$ and $b$ says that $b \circ a$ exists, and it is a morphism of $\mathsf{3}$. When you count morphisms, add the identities and every composite. A loop drawn at an object of a monoid generates all its powers. In $\mathsf{B}(\mathbb{N}, +)$ the one loop $1$ gives all the morphisms $n$.
:::

::: check chk:cat-small
1. How many morphisms does the category of the divisors of $8$ have?
2. In $\mathrm{Mat}_{\mathbb{R}}$, how many morphisms are there from $2$ to $0$, and what is the source and target of a $3 \times 2$ matrix?
3. Is the category of a preorder with two elements $x \le y$ and $y \le x$ the same as $\mathsf{2}$?
4. Write the table of composition of $\mathsf{B}(\{1, 0\}, \cdot)$.
:::
