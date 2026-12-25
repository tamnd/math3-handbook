---
title: Monads and comonads
---

This section defines a monad on any category and its dual, a comonad. On a poset, a monad is a closure operator. Each adjunction gives a monad, and the free monoid adjunction gives the list monad.

## The definition

::: definition def:mnd-monad (Monad)
Let $\mathcal{C}$ be a category. A **monad** on $\mathcal{C}$ is a triple $(T, \eta, \mu)$ of a functor $T \colon \mathcal{C} \to \mathcal{C}$ and two natural transformations $\eta \colon 1_{\mathcal{C}} \Rightarrow T$ and $\mu \colon T \circ T \Rightarrow T$, such that for each object $X$
$$ \mu_X \circ T(\mu_X) = \mu_X \circ \mu_{T(X)} , \qquad \mu_X \circ \eta_{T(X)} = 1_{T(X)} = \mu_X \circ T(\eta_X) . $$
The transformation $\eta$ is the unit and $\mu$ is the multiplication. The first equation is the associative law and the other two are the unit laws.
:::

::: lean def:mnd-monad
:::

A monad is a [[functor]] $T$ with two [[natural-transformation|natural transformations]], and the laws compare morphisms out of $T(T(T(X)))$ and $T(X)$. @fig:mnd-laws traces the laws for lists.

::: figure fig:mnd-laws {fig=f6-mnd-laws width=0.95}
The unit laws and the associative law of a monad, traced for the list monad on $X = \{a, b\}$. Left: the unit laws $\mu \circ \eta_T = 1 = \mu \circ T(\eta)$, on the list $[a, b]$. The unit $\eta_T$ wraps the whole list, $T(\eta)$ wraps each letter, and $\mu$ flattens both back to $[a, b]$. Right: the associative law $\mu \circ T(\mu) = \mu \circ \mu_T$, on a list of lists of lists. The map $T(\mu)$ flattens each member, $\mu_T$ flattens the outer level, and both paths give $[a, b, a, b]$. The program checks the unit laws on the $15$ lists of length at most $3$, and the associative law on the $3307$ lists of lists of lists with at most $2$ members at each level.
:::

Three instances follow.

1. The list, maybe, power set and action monads of @sec:mnd-examples are monads on $\mathsf{Set}$.
2. The identity functor with $\eta = 1$ and $\mu = 1$ is the identity monad on any category.
3. Let $M$ be a [[monoid]] with unit $e$. Then $T(X) = M \times X$ with $\eta_X(x) = (e, x)$ and $\mu_X(m, (n, x)) = (mn, x)$ is a monad on $\mathsf{Set}$. The laws of the monad are the laws of $M$. For a group $M = G$ this is the action monad.

The package `monad` stores a monad on finite sets by tables. A set with $n$ elements is $\{0, \dots, n - 1\}$, and the package has the size of $T(X)$, the tables of $\eta_X$ and $\mu_X$, and the table of $T(f)$ for each map $f$. @alg:mnd-laws checks the three laws.

::: algorithm alg:mnd-laws (The monad laws on a finite set)
1. let $t = |T(X)|$, and compute the tables $\eta_X$, $\mu_X$, $\eta_{T(X)}$, $T(\eta_X)$, $\mu_{T(X)}$ and $T(\mu_X)$
2. if $\mu_X \circ \eta_{T(X)} \ne 1$ on the $t$ elements of $T(X)$, stop: the left unit law fails
3. if $\mu_X \circ T(\eta_X) \ne 1$, stop: the right unit law fails
4. if $\mu_X \circ T(\mu_X) \ne \mu_X \circ \mu_{T(X)}$ on $T(T(T(X)))$, stop: the associative law fails
5. return true
:::

::: lean alg:mnd-laws
:::

Steps 2 and 3 take $O(t)$ steps, and step 4 takes $O(|T(T(T(X)))|)$ steps. For the power set monad on $2$ points, $t = 4$ and $|T(T(T(X)))| = 2^{16}$. The function `CheckLaws` also checks naturality on all maps between small sets. Here are the three laws.

```go file=examples/F6/monad/monad.go region=laws
t := T.Size(n)
mu, eta := T.Mult(n), T.Unit(n)
if !equal(then(T.Unit(t), mu), identity(t)) { // μ ∘ η_T = 1
    return fmt.Errorf("monad: the left unit law fails on %d points", n)
}
if !equal(then(T.Map(eta, t), mu), identity(t)) { // μ ∘ T(η) = 1
    return fmt.Errorf("monad: the right unit law fails on %d points", n)
}
left := then(T.Map(mu, t), mu) // μ ∘ T(μ) on T(T(T(X)))
right := then(T.Mult(t), mu)   // μ ∘ μ_T on T(T(T(X)))
if !equal(left, right) {
    return fmt.Errorf("monad: the associative law fails on %d points", n)
}
```

## Comonads

Reverse the arrows. A **comonad** on $\mathcal{C}$ is a triple $(T, \varepsilon, \delta)$ of a functor $T \colon \mathcal{C} \to \mathcal{C}$ and natural transformations $\varepsilon \colon T \Rightarrow 1_{\mathcal{C}}$ and $\delta \colon T \Rightarrow T \circ T$ with
$$ T(\delta_X) \circ \delta_X = \delta_{T(X)} \circ \delta_X , \qquad \varepsilon_{T(X)} \circ \delta_X = 1_{T(X)} = T(\varepsilon_X) \circ \delta_X . $$
A comonad on $\mathcal{C}$ is a monad on the opposite category $\mathcal{C}^{\mathrm{op}}$. Three instances follow.

1. The interior of a topology on $X$ is a comonad on the poset of subsets of $X$, since $\mathrm{int}(A) \subseteq A$ and $\mathrm{int}(A) \subseteq \mathrm{int}(\mathrm{int}(A))$.
2. On $\mathsf{Top}$, let $T(X)$ be the set of $X$ with the discrete topology. The identity map $T(X) \to X$ is continuous, and it is $\varepsilon_X$. The map $\delta_X$ is the identity of $T(X)$.
3. On $\mathsf{Set}$, fix a set $A$. Then $T(X) = X \times A$ with $\varepsilon_X(x, a) = x$ and $\delta_X(x, a) = ((x, a), a)$ is a comonad. A map $T(X) \to Y$ is a map $X \to Y$ that may read a value from $A$.

## Monads on a poset

A poset $P$ is a category with one morphism $x \to y$ when $x \le y$ (@def:cat-preorder). Recall that a closure operator on $P$ is a monotone map $c$ with $x \le c(x)$ and $c(c(x)) = c(x)$.

::: proposition prop:mnd-closure-operator (Monads on a poset are closure operators)
Let $P$ be a poset. A monad on $P$ is the same as a monotone map $c \colon P \to P$ with $x \le c(x)$ and $c(c(x)) \le c(x)$ for each $x$. Such a map satisfies $c(c(x)) = c(x)$, so it is a closure operator.
:::

::: proof
A functor $c \colon P \to P$ is a map on objects that sends $x \le y$ to $c(x) \le c(y)$, since each hom-set has at most one element. A natural transformation $1 \Rightarrow c$ is a family of morphisms $x \to c(x)$, so it exists exactly when $x \le c(x)$ for all $x$, and then it is unique. The naturality squares commute, since two morphisms with the same ends are equal. In the same way, a natural transformation $c \circ c \Rightarrow c$ exists exactly when $c(c(x)) \le c(x)$ for all $x$. The three laws are equations between morphisms with the same ends, so they hold. Last, $c(x) \le c(c(x))$ by $x \le c(x)$ at the element $c(x)$, so $c(c(x)) = c(x)$.
:::

::: lean prop:mnd-closure-operator
:::

Three instances follow.

1. Let $X$ be a topological space. The closure $A \mapsto \overline{A}$ on the poset $(\mathcal{P}(X), \subseteq)$ satisfies $A \subseteq \overline{A}$ and $\overline{\overline{A}} = \overline{A}$. It preserves finite unions, so it is monotone (@thm:tsp-closure-axioms). So each [[kuratowski-closure-operator|closure operator]] of Kuratowski is a monad on $\mathcal{P}(X)$. @fig:mnd-closure shows one on $3$ points.
2. Let $G$ be a group. The map that sends a subset $A$ to the subgroup $\langle A \rangle$ that it generates is a monad on $(\mathcal{P}(G), \subseteq)$. It is the closure operator of the [[galois-connection|Galois connection]] between subsets and subgroups (@prop:adj-galois-closure).
3. On the poset $(\mathbb{R}, \le)$, the ceiling map $x \mapsto \lceil x \rceil$ is a monad, since $x \le \lceil x \rceil$ and $\lceil \lceil x \rceil \rceil = \lceil x \rceil$.

::: figure fig:mnd-closure {fig=f6-mnd-closure width=0.85}
The closure of a topology on $3$ points, as a monad on the poset of the $8$ subsets. The space $X = \{a, b, c\}$ has the open sets $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ and $X$, so its closed sets are $X$, $\{b, c\}$, $\{a, c\}$, $\{c\}$ and $\varnothing$. The poset of subsets is drawn by its Hasse diagram, with the closed sets in colour, and a dashed arrow goes from each of the $3$ sets that are not closed to its closure. The unit is $A \subseteq \mathrm{cl}(A)$ and the multiplication is $\mathrm{cl}(\mathrm{cl}(A)) \subseteq \mathrm{cl}(A)$. The program checks that $\mathrm{cl}$ is monotone with these two properties, and that the algebras, the sets $A$ with $\mathrm{cl}(A) \subseteq A$, are the $5$ closed sets.
:::

## Monads from adjunctions

Let $F \dashv G$ be an [[adjunction]] with $F \colon \mathcal{C} \to \mathcal{D}$ and $G \colon \mathcal{D} \to \mathcal{C}$. Its [[adjunction-unit|unit]] is $\eta \colon 1 \Rightarrow G F$ and its [[adjunction-counit|counit]] is $\varepsilon \colon F G \Rightarrow 1$. They satisfy the [[triangle-identities|triangle identities]] $\varepsilon_{F(X)} \circ F(\eta_X) = 1$ and $G(\varepsilon_Y) \circ \eta_{G(Y)} = 1$ (@thm:adj-unit-counit).

::: theorem thm:mnd-from-adjunction (The monad of an adjunction)
Let $F \dashv G$ be an adjunction with unit $\eta$ and counit $\varepsilon$, where $F \colon \mathcal{C} \to \mathcal{D}$. Then $T = G F$ with the unit $\eta$ and the multiplication $\mu_X = G(\varepsilon_{F(X)})$ is a monad on $\mathcal{C}$. Dually, $F G$ with the counit $\varepsilon$ and $\delta_Y = F(\eta_{G(Y)})$ is a comonad on $\mathcal{D}$.
:::

::: proof
The family $\mu_X = G(\varepsilon_{F(X)})$ is natural in $X$. For $f \colon X \to X'$, naturality of $\varepsilon$ at the morphism $F(f)$ gives $\varepsilon_{F(X')} \circ F G F(f) = F(f) \circ \varepsilon_{F(X)}$. Applying $G$ gives $\mu_{X'} \circ T(T(f)) = T(f) \circ \mu_X$.

The left unit law is the second triangle identity at $Y = F(X)$:
$$ \mu_X \circ \eta_{T(X)} = G(\varepsilon_{F(X)}) \circ \eta_{G(F(X))} = 1_{G(F(X))} . $$
The right unit law is $G$ applied to the first triangle identity:
$$ \mu_X \circ T(\eta_X) = G(\varepsilon_{F(X)}) \circ G(F(\eta_X)) = G(\varepsilon_{F(X)} \circ F(\eta_X)) = 1 . $$
For the associative law, apply naturality of $\varepsilon$ to the morphism $\varepsilon_{F(X)} \colon F G F(X) \to F(X)$. This gives $\varepsilon_{F(X)} \circ F G(\varepsilon_{F(X)}) = \varepsilon_{F(X)} \circ \varepsilon_{F G F(X)}$. Applying $G$ gives
$$ \mu_X \circ T(\mu_X) = G(\varepsilon_{F(X)}) \circ G(\varepsilon_{F G F(X)}) = \mu_X \circ \mu_{T(X)} . $$
The comonad part is the same proof with the roles of $\eta$ and $\varepsilon$ exchanged, and @exr:mnd-from-adjunction writes it out.
:::

::: lean thm:mnd-from-adjunction
:::

Three instances follow.

1. *Lists.* Let $F \colon \mathsf{Set} \to \mathsf{Mon}$ send $S$ to the free monoid $S^\ast$, and let $G$ forget. Then $G F(S) = S^\ast$, and $\eta_S(s) = [s]$. The counit $\varepsilon_M$ multiplies out a list of elements of a monoid $M$. At $M = S^\ast$ it concatenates a list of lists, so $\mu_S$ flattens. This is the list monad.
2. *Maybe.* Let $F$ send a set $X$ to the pointed set $(X + 1, \ast)$, and let $G$ forget the base point. A map of pointed sets $X + 1 \to Y$ is a map $X \to Y$, since $\ast$ must go to the base point. The counit $\varepsilon_{(Y, y_0)} \colon G(Y) + 1 \to Y$ is the identity on $Y$ and sends $\ast$ to $y_0$. At $F(X)$ it merges the two new points. This is the maybe monad.
3. *Discrete spaces.* For $D \dashv U$ (@prop:adj-discrete-indiscrete), $U D(S) = S$ and both $\eta$ and $\mu$ are identities. The monad on $\mathsf{Set}$ is the identity monad. The comonad $D U$ on $\mathsf{Top}$ is the second comonad above.

Two monads of @sec:mnd-examples also come from adjunctions. The action monad comes from the free $G$-set $G \times X$ and the forgetful functor. The power set monad comes from the free complete join-semilattice, as @sec:mnd-algebras shows. A Galois connection $f \dashv g$ between posets gives the closure operator $g \circ f$, which is the monad of the adjunction.

::: check chk:mnd-definition
1. What is the monad $G F$ of the adjunction $- \times Y \dashv (-)^Y$ on $\mathsf{Set}$? Write $\eta_X$.
2. On the poset $\{0 < 1 < 2\}$, is the map $c$ with $c(0) = 1$, $c(1) = 1$ and $c(2) = 2$ a monad? Is the map with $c(0) = 2$, $c(1) = 1$ and $c(2) = 2$?
3. For the free group adjunction, describe $\mu_S$ on a word of words.
:::
