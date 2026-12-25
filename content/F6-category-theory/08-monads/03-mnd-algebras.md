---
title: Algebras for a monad
---

An element of $T(X)$ is a formal expression in the elements of $X$: a list, a subset, a value that may be missing. An algebra evaluates these expressions in $X$. This section shows that the algebras for the list monad are the monoids, and that the algebras for the power set monad are the complete lattices.

## The definition

::: definition def:mnd-algebra (Algebra for a monad)
Let $(T, \eta, \mu)$ be a monad on $\mathcal{C}$. An **algebra** for $T$ is a pair $(X, a)$ of an object $X$ and a morphism $a \colon T(X) \to X$, the structure map, such that
$$ a \circ \eta_X = 1_X , \qquad a \circ \mu_X = a \circ T(a) . $$
A morphism of algebras $f \colon (X, a) \to (Y, b)$ is a morphism $f \colon X \to Y$ with $f \circ a = b \circ T(f)$.
:::

::: lean def:mnd-algebra
:::

The first law says that evaluating a single element gives back the element. The second says that we can evaluate a nested expression in two ways: flatten it with $\mu_X$ and then evaluate, or evaluate the inner expressions and then the outer one. @fig:mnd-algebra traces both laws for the sum on $\mathbb{Z}/3\mathbb{Z}$.

::: figure fig:mnd-algebra {fig=f6-mnd-algebra width=0.95}
The two laws of an algebra for the list monad, traced for the group $\mathbb{Z}/3\mathbb{Z}$ with the sum as the structure map. The structure map $a$ sends a list of elements of $\mathbb{Z}/3\mathbb{Z}$ to their sum. Left: the unit law $a \circ \eta = 1$, on the element $2$, which $\eta$ sends to the list $[2]$. Right: the associative law $a \circ \mu = a \circ T(a)$, on the list of lists $[[1, 2], [\,], [2, 2]]$. Along $T(a)$ the members sum to $[0, 0, 1]$, and along $\mu$ the flat list $[1, 2, 2, 2]$ sums to $7 = 1$ in $\mathbb{Z}/3\mathbb{Z}$, so both paths give $1$. The program checks the unit law on the $3$ elements and the associative law on the $65641$ lists of lists with at most $3$ members of length at most $3$.
:::

Four instances follow. The last two are proved in @exr:mnd-maybe-algebras and @exr:mnd-action-algebras.

1. *Free algebras.* For each object $X$, the pair $(T(X), \mu_X)$ is an algebra. Its two laws are the left unit law and the associative law of the monad. For $f \colon X \to Y$, the map $T(f)$ is a morphism of algebras $(T(X), \mu_X) \to (T(Y), \mu_Y)$, by naturality of $\mu$.
2. *Closed elements.* For a closure operator $c$ on a poset, an algebra is an element $x$ with $c(x) \le x$, so $c(x) = x$. The algebras are the closed elements. In @fig:mnd-closure they are the $5$ closed sets.
3. *Pointed sets.* An algebra for the maybe monad is a map $a \colon X + 1 \to X$. The unit law forces $a(x) = x$ for $x \in X$, so $a$ is given by the point $a(\ast)$. A morphism of algebras is a map that preserves these points.
4. *Sets with an action.* An algebra for $G \times -$ is a map $a \colon G \times X \to X$ with $a(e, x) = x$ and $a(gh, x) = a(g, a(h, x))$. This is a [[group-action|group action]] of $G$ on $X$. A morphism of algebras is a map $f$ with $f(g x) = g f(x)$.

## Lists and monoids

::: theorem thm:mnd-list-monoids (List algebras are monoids)
Let $(X, a)$ be an algebra for the list monad. Then $X$ with the unit $e = a([\,])$ and the product $x y = a([x, y])$ is a monoid, and $a([x_1, \dots, x_n]) = x_1 x_2 \cdots x_n$. Each monoid arises in this way from exactly one algebra. The morphisms of algebras are the monoid homomorphisms.
:::

::: proof
The proof uses the associative law $a(\mu_X(L)) = a(T(a)(L))$ for lists of lists $L$, and the unit law $a([x]) = x$. Take $L = [[x, y], [z]]$. Then $\mu_X(L) = [x, y, z]$ and $T(a)(L) = [x y, z]$, so $a([x, y, z]) = (x y) z$. For $L = [[x], [y, z]]$ the same steps give $a([x, y, z]) = x (y z)$. So the product is associative. For $L = [[\,], [x]]$ we get $a([x]) = a([e, x])$, so $x = e x$. In the same way $L = [[x], [\,]]$ gives $x = x e$.

For $n \ge 1$, take $L = [[x_1, \dots, x_{n-1}], [x_n]]$. The law gives $a([x_1, \dots, x_n]) = a([x_1, \dots, x_{n-1}]) \, x_n$. By induction on $n$, $a$ sends each list to the product of its entries, with $e$ for the empty list. So the algebra is determined by its monoid. @exr:mnd-list-monoids shows that the product map of a monoid satisfies the two laws.

Let $f \colon (X, a) \to (Y, b)$ be a morphism of algebras. The equation $f \circ a = b \circ T(f)$ at $[\,]$ and at $[x, y]$ gives $f(e) = e$ and $f(x y) = f(x) f(y)$. Conversely, a monoid homomorphism preserves products of $n$ elements, so $f(a(w)) = b(T(f)(w))$ for each list $w$.
:::

::: lean thm:mnd-list-monoids
:::

So the category of algebras for the list monad is the category $\mathsf{Mon}$ of monoids, up to an isomorphism of categories. Three instances follow.

1. $\mathbb{Z}/3\mathbb{Z}$ under addition gives the structure map of @fig:mnd-algebra.
2. The set $\{0, 1\}$ under multiplication gives the map that sends a list to $1$ when all its entries are $1$. The empty list goes to $1$.
3. For a set $S$, the free algebra $(S^\ast, \mu_S)$ is the free monoid, with concatenation as the product.

## Subsets and complete lattices

For the power set monad, the associative law of an algebra $a \colon \mathcal{P}(X) \to X$ reads
$$ a\Bigl(\bigcup \mathcal{A}\Bigr) = a(\{a(A) : A \in \mathcal{A}\}) $$
for each set $\mathcal{A}$ of subsets of $X$. The unit law reads $a(\{x\}) = x$.

::: proposition prop:mnd-power-set-algebras (Power set algebras are complete lattices) {lean="none: the order from the algebra map, the least upper bounds, the converse and the morphisms each need a separate argument with the associative law on families of sets, over 150 lines in all"}
Let $(X, a)$ be an algebra for the power set monad. Put $x \le y$ when $a(\{x, y\}) = y$. Then $\le$ is a partial order on $X$, and $a(A)$ is the least upper bound of $A$, so $X$ is a complete lattice. Conversely, each complete lattice with $a(A) = \sup A$ is an algebra. The morphisms of algebras are the maps that preserve all least upper bounds.
:::

::: proof
We prove the first part. The relation is reflexive, since $a(\{x, x\}) = a(\{x\}) = x$. It is antisymmetric, since $x \le y$ and $y \le x$ give $y = a(\{x, y\}) = x$. For transitivity, let $x \le y$ and $y \le z$. Apply the associative law to the two sets $\{\{x, y\}, \{z\}\}$ and $\{\{x\}, \{y, z\}\}$, which both have the union $\{x, y, z\}$:
$$ a(\{a(\{x, y\}), z\}) = a(\{x, y, z\}) = a(\{x, a(\{y, z\})\}) . $$
The left side is $a(\{y, z\}) = z$ and the right side is $a(\{x, z\})$. So $x \le z$.

Let $A \subseteq X$. For $x \in A$, the set $\{\{x\}, A\}$ has the union $A$, so $a(A) = a(\{x, a(A)\})$ and $x \le a(A)$. Let $u$ be an upper bound of $A$. The set $\{\{x, u\} : x \in A\} \cup \{\{u\}\}$ and the set $\{A, \{u\}\}$ both have the union $A \cup \{u\}$. The first gives $a(A \cup \{u\}) = a(\{u\}) = u$, since $a(\{x, u\}) = u$. The second gives $a(A \cup \{u\}) = a(\{a(A), u\})$. So $a(\{a(A), u\}) = u$, which says $a(A) \le u$. So $a(A)$ is the least upper bound of $A$. A poset in which each subset has a least upper bound is a complete lattice (@prop:lim-complete-lattice). The converse and the morphisms are @exr:mnd-power-set-algebras.
:::

@fig:mnd-power-set is the free algebra on $\{a, b\}$: the lattice $(\mathcal{P}(X), \subseteq)$ with union as the least upper bound. Three instances follow.

1. The chain $\{0 < 1 < 2\}$ with $a(A) = \max A$ and $a(\varnothing) = 0$ is an algebra.
2. The closed subsets of $\mathbb{R}$, ordered by inclusion, form a complete lattice $X$. Its least upper bound is the closure of the union, so $a(\mathcal{A}) = \overline{\bigcup \mathcal{A}}$ for a set $\mathcal{A}$ of closed sets.
3. The extended line $[-\infty, \infty]$ with $a(A) = \sup A$ and $a(\varnothing) = -\infty$ is an algebra.

## Counting algebras on a finite set

For a monad on finite sets, the package `monad` lists the algebras on $\{0, \dots, n - 1\}$. The unit law fixes $a$ on the image of $\eta_X$, so only the other values of $a$ are free.

::: algorithm alg:mnd-algebras (Algebras of a monad on a finite set)
1. let $t = |T(X)|$, and set $a(\eta_X(x)) = x$ for each $x \in X$
2. for each choice of the other values of $a \colon T(X) \to X$
3. | compute the table of $T(a) \colon T(T(X)) \to T(X)$
4. | if $a(\mu_X(s)) = a(T(a)(s))$ for each $s \in T(T(X))$, record $a$
5. return the recorded maps
:::

::: lean alg:mnd-algebras
:::

There are at most $n^{t - n}$ choices in step 2, and each costs $O(|T(T(X))|)$ steps. For the maybe monad on $3$ points this finds the $3$ choices of a base point. For the power set monad on $2$ points it finds the $2$ orders of the set as a chain. For $\mathbb{Z}/2 \times -$ on $3$ points it finds the $4$ actions of $\mathbb{Z}/2$ on a $3$-set. The list monad is infinite, so the function `ListAlgebras` uses the lists of length at most $3$, and on $2$ points it finds the $4$ monoids. Here is the test of step 4.

```go file=examples/F6/monad/monad.go region=algebras
Ta := T.Map(a, n) // T(a): T(T(X)) → T(X)
for s := range mu {
    if a[mu[s]] != a[Ta[s]] { // a ∘ μ = a ∘ T(a)
        return
    }
}
out = append(out, append([]int{}, a...))
```

::: check chk:mnd-algebras
1. Which monoid structure on $\{0, 1, 2\}$ gives the list algebra with $a(w) = \max w$ and $a([\,]) = 0$?
2. For the power set monad, is $(\mathbb{N}, \max)$ an algebra, with $a(\varnothing) = 0$? Why or why not?
3. Show that the closed elements of a closure operator are closed under the greatest lower bounds that exist in the poset.
:::
