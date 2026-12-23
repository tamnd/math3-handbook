---
title: Adjunctions
---

This section defines an adjunction in three ways: by a natural bijection of hom-sets, by a unit and a counit, and by universal arrows. The three definitions give the same notion, and each is easier to use in some examples.

## Natural bijections of hom-sets

The bijection of @prop:adj-free-group has two functors, one in each direction, and a bijection of hom-sets that is natural on both sides. Here is the general form.

::: definition def:adj-adjunction (Adjunction)
Let $\mathcal{C}$ and $\mathcal{D}$ be locally small categories, and let $F \colon \mathcal{C} \to \mathcal{D}$ and $G \colon \mathcal{D} \to \mathcal{C}$ be functors. An **adjunction** between $F$ and $G$ is a family of bijections
$$ \varphi_{X, Y} \colon \mathcal{D}(F(X), Y) \to \mathcal{C}(X, G(Y)) , $$
one for each object $X$ of $\mathcal{C}$ and each object $Y$ of $\mathcal{D}$, that is natural in $X$ and $Y$: for all morphisms $u \colon X' \to X$ in $\mathcal{C}$, $h \colon F(X) \to Y$ and $k \colon Y \to Y'$ in $\mathcal{D}$,
$$ \varphi_{X', Y'}(k \circ h \circ F(u)) = G(k) \circ \varphi_{X, Y}(h) \circ u . $$ {#eq:adj-natural}
Then $F$ is a **left adjoint** of $G$, and $G$ is a **right adjoint** of $F$. We write $F \dashv G$.
:::

::: lean def:adj-adjunction
:::

The morphism $\varphi(h) \colon X \to G(Y)$ is the transpose of $h \colon F(X) \to Y$, and $\varphi^{-1}(f)$ is the transpose of $f$. We often drop the indices of $\varphi$. The left adjoint $F$ is the one that appears on the left of a hom-set, in the first place, and the right adjoint $G$ appears in the second place.

Equation @eq:adj-natural holds with $u = 1_X$ or with $k = 1_Y$, and these two cases imply the general case. So $\varphi$ is natural in $X$ and in $Y$ separately in the sense of Chapter 2: the two functors $\mathcal{D}(F(-), -)$ and $\mathcal{C}(-, G(-))$ from $\mathcal{C}^{\mathrm{op}} \times \mathcal{D}$ to $\mathsf{Set}$ are naturally isomorphic. The inverse bijection is natural too: applying $\varphi^{-1}$ to both sides of @eq:adj-natural gives
$$ \varphi^{-1}(G(k) \circ f \circ u) = k \circ \varphi^{-1}(f) \circ F(u) $$ {#eq:adj-natural-inverse}
for each $f \colon X \to G(Y)$.

Three examples are at hand.

1. The free group functor is left adjoint to the forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$, by @prop:adj-free-group.
2. The free module functor $S \mapsto R^{(S)}$ is left adjoint to $U \colon \mathsf{Mod}_R \to \mathsf{Set}$, and $S \mapsto \mathbb{Z}[S]$ is left adjoint to $U \colon \mathsf{CRing} \to \mathsf{Set}$, by @ex:adj-free-three.
3. The free monoid functor $S \mapsto S^\ast$ is left adjoint to $U \colon \mathsf{Mon} \to \mathsf{Set}$.

@fig:adj-hom-sets shows the bijection of the third example for $S = \{a, b\}$ and the monoid $\mathbb{Z}/2$ under addition. A homomorphism is determined by its values on $a$ and $b$. The four pairs of values give the four homomorphisms: the zero map, the number of letters $a$ modulo $2$, the number of letters $b$ modulo $2$, and the length modulo $2$.

::: figure fig:adj-hom-sets {fig=f6-adj-hom-sets width=0.85}
The natural bijection of hom-sets of the free monoid adjunction, as two columns of arrows. Left: the four monoid homomorphisms from the free monoid on $S = \{a, b\}$ to the monoid $\mathbb{Z}/2$ under addition, where $|w|_a$ is the number of letters $a$ in the word $w$. Right: the four maps from $S$ to $U(\mathbb{Z}/2)$. The bijection sends a homomorphism $h$ to its restriction to the letters, the map $U(h) \circ \eta_S$. The program lists all maps from the words of length at most $3$ to $\mathbb{Z}/2$, and keeps those that send the empty word to $0$ and a concatenation $uv$ to $h(u) + h(v)$. It checks that exactly four remain, that they are the four maps of the left column, and that restriction is a bijection onto the maps $S \to \mathbb{Z}/2$.
:::

## Unit and counit

The bijection $\varphi$ sends identities to two special families of morphisms. For each $X$, the identity of $F(X)$ is a morphism $F(X) \to F(X)$, and its transpose is a morphism $X \to G(F(X))$. For each $Y$, the identity of $G(Y)$ is a morphism $G(Y) \to G(Y)$, and its transpose is a morphism $F(G(Y)) \to Y$.

::: definition def:adj-unit-counit (Unit and counit)
Let $\varphi$ be an adjunction $F \dashv G$. The **unit of the adjunction** is the family
$$ \eta_X = \varphi_{X, F(X)}(1_{F(X)}) \colon X \to G(F(X)) , $$
and the **counit of the adjunction** is the family
$$ \varepsilon_Y = \varphi^{-1}_{G(Y), Y}(1_{G(Y)}) \colon F(G(Y)) \to Y . $$
The **triangle identities** are the two equations
$$ \varepsilon_{F(X)} \circ F(\eta_X) = 1_{F(X)} , \qquad G(\varepsilon_Y) \circ \eta_{G(Y)} = 1_{G(Y)} , $$
for all objects $X$ of $\mathcal{C}$ and $Y$ of $\mathcal{D}$.
:::

::: lean def:adj-unit-counit
:::

For the free group, $\eta_S \colon S \to U(F(S))$ is the inclusion of the letters, as in @sec:adj-free. The counit $\varepsilon_G \colon F(U(G)) \to G$ is the homomorphism whose restriction to the letters is the identity of $U(G)$. The letters of $F(U(G))$ are the elements of $G$, so $\varepsilon_G$ sends a word $g_1^{\pm 1} \cdots g_n^{\pm 1}$ to the product $g_1^{\pm 1} \cdots g_n^{\pm 1}$ computed in $G$. It evaluates words. For the free module, $\varepsilon_N \colon R^{(N)} \to N$ sends a formal combination $\sum r_n e_n$ to the element $\sum r_n n$ of $N$. For the free monoid, $\varepsilon_M$ multiplies out a word of elements of $M$.

The next theorem is the main tool of the chapter. It shows that the unit and the counit determine the adjunction, and that any two natural transformations with the triangle identities come from an adjunction.

::: theorem thm:adj-unit-counit (Adjunctions by unit and counit)
Let $F \colon \mathcal{C} \to \mathcal{D}$ and $G \colon \mathcal{D} \to \mathcal{C}$ be functors.

1. Let $\varphi$ be an adjunction $F \dashv G$, with the unit $\eta$ and the counit $\varepsilon$. Then $\eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F$ and $\varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}}$ are natural transformations, the triangle identities hold, and
$$ \varphi(h) = G(h) \circ \eta_X , \qquad \varphi^{-1}(f) = \varepsilon_Y \circ F(f) $$ {#eq:adj-transpose}
for all $h \colon F(X) \to Y$ and $f \colon X \to G(Y)$.
2. Conversely, let $\eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F$ and $\varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}}$ be natural transformations that satisfy the triangle identities. Then the maps $\varphi(h) = G(h) \circ \eta_X$ form an adjunction $F \dashv G$, with the unit $\eta$ and the counit $\varepsilon$.
:::

::: proof
1. Put $u = 1_X$ and $h = 1_{F(X)}$ in @eq:adj-natural, and rename $k$ as $h$: this gives $\varphi(h) = G(h) \circ \varphi(1_{F(X)}) = G(h) \circ \eta_X$. In the same way, @eq:adj-natural-inverse with $k = 1_Y$, with $1_{G(Y)}$ in the place of $f$ and with $f \colon X \to G(Y)$ in the place of $u$, gives $\varphi^{-1}(f) = \varepsilon_Y \circ F(f)$.

For the naturality of $\eta$, let $u \colon X \to X'$. By @eq:adj-transpose with $h = F(u)$, $\varphi(F(u)) = G(F(u)) \circ \eta_X$. By @eq:adj-natural with $h = 1_{F(X')}$, $\varphi(1_{F(X')} \circ F(u)) = \eta_{X'} \circ u$. So $G(F(u)) \circ \eta_X = \eta_{X'} \circ u$. The naturality of $\varepsilon$ follows in the same way from the second formula: both $k \circ \varepsilon_Y$ and $\varepsilon_{Y'} \circ F(G(k))$ equal $\varphi^{-1}(G(k))$ for $k \colon Y \to Y'$.

For the triangle identities, apply the formulas to identities:
$$ 1_{F(X)} = \varphi^{-1}(\eta_X) = \varepsilon_{F(X)} \circ F(\eta_X) , \qquad 1_{G(Y)} = \varphi(\varepsilon_Y) = G(\varepsilon_Y) \circ \eta_{G(Y)} . $$

2. Let $\psi(f) = \varepsilon_Y \circ F(f)$ for $f \colon X \to G(Y)$. For $h \colon F(X) \to Y$, the naturality of $\varepsilon$ and the first triangle identity give
$$ \psi(\varphi(h)) = \varepsilon_Y \circ F(G(h)) \circ F(\eta_X) = h \circ \varepsilon_{F(X)} \circ F(\eta_X) = h . $$
For $f \colon X \to G(Y)$, the naturality of $\eta$ and the second triangle identity give
$$ \varphi(\psi(f)) = G(\varepsilon_Y) \circ G(F(f)) \circ \eta_X = G(\varepsilon_Y) \circ \eta_{G(Y)} \circ f = f . $$
So $\varphi$ and $\psi$ are inverse bijections. For @eq:adj-natural, let $u \colon X' \to X$ and $k \colon Y \to Y'$. By the naturality of $\eta$,
$$ \varphi(k \circ h \circ F(u)) = G(k) \circ G(h) \circ G(F(u)) \circ \eta_{X'} = G(k) \circ G(h) \circ \eta_X \circ u = G(k) \circ \varphi(h) \circ u . $$
Finally $\varphi(1_{F(X)}) = \eta_X$ and $\psi(1_{G(Y)}) = \varepsilon_Y$, so the unit and the counit of $\varphi$ are $\eta$ and $\varepsilon$.
:::

::: lean thm:adj-unit-counit
:::

So an adjunction is a quadruple $(F, G, \eta, \varepsilon)$ with the triangle identities, and we can check an adjunction without writing down any bijection. @fig:adj-triangles draws the two identities. For the free monoid on a set $X$, the morphism $F(\eta_X)$ turns a word $x_1 \cdots x_n$ into the word $(x_1) \cdots (x_n)$ of one-letter words, and $\varepsilon_{F(X)}$ concatenates them back into $x_1 \cdots x_n$. For a monoid $M$, the map $\eta_{U(M)}$ turns $m$ into the one-letter word $(m)$, and $U(\varepsilon_M)$ multiplies it out to $m$.

::: figure fig:adj-triangles {fig=f6-adj-triangles width=0.9}
The two triangle identities, checked for the free monoid adjunction. Left: $F(\eta_X)$ followed by $\varepsilon_{F(X)}$ is the identity of $F(X)$. Right: $\eta_{G(Y)}$ followed by $G(\varepsilon_Y)$ is the identity of $G(Y)$. Here $F$ sends a set to its free monoid of words, $G$ forgets, $\eta_X$ sends a letter to the word of length one, and $\varepsilon_M$ multiplies out a word of elements of a monoid $M$. The program checks the left identity on all words of length at most $3$ over $X = \{a, b\}$: $F(\eta_X)$ turns a word into the word of its one-letter words, and $\varepsilon_{F(X)}$ concatenates them back. It checks the right identity for the monoid $\mathbb{Z}/3$ under addition and for $\{0, 1\}$ under multiplication: an element $m$ becomes the word $(m)$, which multiplies out to $m$.
:::

## Checking the triangle identities by machine

For finite categories, @thm:adj-unit-counit turns the question "is this an adjunction?" into a finite check. The package `galois` stores a finite category by the tables of @sec:cat-definition, a functor by its two tables, and a natural transformation by the list of its components. The method `Check` of the type `Adjunction` first tests that $F$ and $G$ are functors. It then tests that each $\eta_x$ goes from $x$ to $G(F(x))$ and each $\varepsilon_y$ from $F(G(y))$ to $y$, that $\eta$ and $\varepsilon$ are natural, and that the two triangle identities hold.

::: algorithm alg:adj-triangles (Triangle identities of an adjunction between finite categories)
1. check that $F$ and $G$ are functors, and that the components of $\eta$ and $\varepsilon$ have the right ends
2. for each morphism $f \colon x \to x'$ of $\mathcal{C}$, check that $G(F(f)) \circ \eta_x = \eta_{x'} \circ f$
3. for each morphism $g \colon y \to y'$ of $\mathcal{D}$, check that $g \circ \varepsilon_y = \varepsilon_{y'} \circ F(G(g))$
4. for each object $x$ of $\mathcal{C}$
5. | check that $\varepsilon_{F(x)} \circ F(\eta_x) = 1_{F(x)}$
6. for each object $y$ of $\mathcal{D}$
7. | check that $G(\varepsilon_y) \circ \eta_{G(y)} = 1_{G(y)}$
:::

::: lean alg:adj-triangles
:::

The last two loops are these lines of the package.

```go file=examples/F6/galois/galois.go region=triangles
for x := 0; x < C.Objects; x++ {
    if D.Comp[a.Counit[F.Ob[x]]][F.Mor[a.Unit[x]]] != D.Id[F.Ob[x]] {
        return fmt.Errorf("galois: the left triangle fails at %d", x)
    }
}
for y := 0; y < D.Objects; y++ {
    if C.Comp[G.Mor[a.Counit[y]]][a.Unit[G.Ob[y]]] != C.Id[G.Ob[y]] {
        return fmt.Errorf("galois: the right triangle fails at %d", y)
    }
}
```

The test `TestTriangles` takes a category $\mathcal{C}$ with the objects $0$, $1$ and $2$, and morphisms $u \colon 0 \to 1$, $v \colon 0 \to 2$ and $p, q \colon 1 \to 2$ with $p \circ u = q \circ u = v$. The object $0$ is initial. Let $\mathsf{1}$ be the category with one object and one morphism, let $F \colon \mathsf{1} \to \mathcal{C}$ pick the object $0$, and let $G \colon \mathcal{C} \to \mathsf{1}$ be the only functor. The counit at $y$ is the morphism $0 \to y$, and `Check` accepts the adjunction $F \dashv G$. When $F$ picks the object $1$ instead, there is no morphism $1 \to 0$ to serve as a counit, so no choice can pass, and `Check` rejects the choice that the test tries. In general, a functor $\mathsf{1} \to \mathcal{C}$ that picks an object $X$ is left adjoint to $\mathcal{C} \to \mathsf{1}$ exactly when $X$ is initial. Indeed, the bijection $\mathcal{C}(X, Y) \cong \mathsf{1}(\ast, \ast)$ says that there is exactly one morphism $X \to Y$ for each $Y$.

## Universal arrows

The free group $F(S)$ with the map $\eta_S$ is a universal arrow: every map from $S$ to a group factors through it in exactly one way. A left adjoint is a choice of one universal arrow for each object.

::: definition def:adj-universal-arrow (Universal arrow)
Let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor, and let $X$ be an object of $\mathcal{C}$. A **universal arrow** from $X$ to $G$ is a pair $(A, \eta)$ of an object $A$ of $\mathcal{D}$ and a morphism $\eta \colon X \to G(A)$ with the following property. For each object $Y$ of $\mathcal{D}$ and each $f \colon X \to G(Y)$ there is exactly one $h \colon A \to Y$ with $G(h) \circ \eta = f$. Dually, a universal arrow from a functor $F \colon \mathcal{C} \to \mathcal{D}$ to an object $Y$ of $\mathcal{D}$ is a pair $(B, \varepsilon)$ with $\varepsilon \colon F(B) \to Y$, such that each $f \colon F(X) \to Y$ is $\varepsilon \circ F(h)$ for exactly one $h \colon X \to B$.
:::

::: lean def:adj-universal-arrow
:::

A universal arrow from $X$ to $G$ is a universal element of the functor $\mathcal{C}(X, G(-)) \colon \mathcal{D} \to \mathsf{Set}$, as in @def:yon-universal-element: the element is $\eta \in \mathcal{C}(X, G(A))$, and the functor sends $h$ to $f \mapsto G(h) \circ f$. So by @thm:yon-unique, two universal arrows $(A, \eta)$ and $(A', \eta')$ from $X$ to $G$ are related by exactly one $h \colon A \to A'$ with $G(h) \circ \eta = \eta'$, and $h$ is an isomorphism. Three examples:

1. $(F(S), \eta_S)$ is a universal arrow from the set $S$ to $U \colon \mathsf{Grp} \to \mathsf{Set}$, by @thm:pres-universal.
2. For a group $G$, the quotient map $\pi \colon G \to G/G'$ is a universal arrow from $G$ to the inclusion $\mathsf{Ab} \to \mathsf{Grp}$, by A3, @prop:hom-abelianization.
3. For a completely regular space $X$, the embedding $\iota \colon X \to \beta X$ is a universal arrow from $X$ to the inclusion of the compact Hausdorff spaces into $\mathsf{Top}$, by G1, @def:tych-stone-cech.

::: theorem thm:adj-universal-arrows (Left adjoints from universal arrows)
Let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor. Then $G$ has a left adjoint exactly when each object $X$ of $\mathcal{C}$ has a universal arrow $(A_X, \eta_X)$ to $G$. In this case there is exactly one way to make $X \mapsto A_X$ a functor $F$ with $\eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F$ natural, and then $F \dashv G$ with the unit $\eta$.
:::

::: proof
Let $\varphi$ be an adjunction $F \dashv G$ with unit $\eta$. By @thm:adj-unit-counit, $\varphi(h) = G(h) \circ \eta_X$. Since $\varphi$ is a bijection, each $f \colon X \to G(Y)$ equals $G(h) \circ \eta_X$ for exactly one $h$. So $(F(X), \eta_X)$ is a universal arrow.

Conversely, choose a universal arrow $(A_X, \eta_X)$ for each $X$, and put $F(X) = A_X$. For $u \colon X \to X'$, the morphism $\eta_{X'} \circ u \colon X \to G(F(X'))$ factors as $G(h) \circ \eta_X$ for exactly one $h \colon F(X) \to F(X')$, and we put $F(u) = h$. So $G(F(u)) \circ \eta_X = \eta_{X'} \circ u$, which is the naturality of $\eta$, and the uniqueness shows that no other choice of $F(u)$ makes $\eta$ natural. $F$ is a functor: $1_{F(X)}$ factors $\eta_X$, and $F(u') \circ F(u)$ factors $\eta_{X''} \circ u' \circ u$, so by uniqueness they are $F(1_X)$ and $F(u' \circ u)$.

Let $\varphi(h) = G(h) \circ \eta_X$ for $h \colon F(X) \to Y$. It is a bijection by the universal property. It is natural in $Y$, since $\varphi(k \circ h) = G(k) \circ \varphi(h)$. It is natural in $X$: for $u \colon X' \to X$,
$$ \varphi(h \circ F(u)) = G(h) \circ G(F(u)) \circ \eta_{X'} = G(h) \circ \eta_X \circ u = \varphi(h) \circ u . $$
So $\varphi$ is an adjunction, and $\varphi(1_{F(X)}) = \eta_X$ is its unit.
:::

::: lean thm:adj-universal-arrows
:::

The proof chooses one universal arrow for each object. When the objects form a proper class, as in $\mathsf{Set}$, this uses a form of the axiom of choice for classes, and books on foundations treat this point. In the examples of this chapter there is a natural choice, such as the group of reduced words. By duality, $F \colon \mathcal{C} \to \mathcal{D}$ has a right adjoint exactly when each $Y$ has a universal arrow $(B_Y, \varepsilon_Y)$ from $F$.

::: check chk:adj-definition
1. For the free abelian group adjunction $\mathbb{Z}^{(-)} \dashv U$, describe the counit $\varepsilon_A \colon \mathbb{Z}^{(U(A))} \to A$, and compute $\varepsilon_A(3 e_1 - 2 e_5)$ for $A = \mathbb{Z}/7$.
2. Check the first triangle identity of the free group adjunction on the letter $s$: compute $F(\eta_S)(s)$ and then $\varepsilon_{F(S)}$ of it.
3. In the free group adjunction, let $f \colon S \to U(G)$ be a map. Show that $\varepsilon_G \circ F(f)$ is the homomorphism $\bar f$ of @thm:pres-universal, as @eq:adj-transpose predicts.
:::
