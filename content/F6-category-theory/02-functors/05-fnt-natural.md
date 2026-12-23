---
title: Natural transformations
---

Two functors with the same source and target can be compared object by object. A natural transformation is such a comparison that commutes with every morphism. It makes precise the word "natural" that A2 used for the map from a space to its double dual.

## The definition

::: definition def:fnt-natural (Natural transformation)
Let $F, G \colon \mathcal{C} \to \mathcal{D}$ be functors. A **natural transformation** $\alpha \colon F \Rightarrow G$ assigns to each object $X$ of $\mathcal{C}$ a morphism $\alpha_X \colon F(X) \to G(X)$ of $\mathcal{D}$, such that for each morphism $f \colon X \to Y$ of $\mathcal{C}$
$$ G(f) \circ \alpha_X = \alpha_Y \circ F(f) . $$
The morphism $\alpha_X$ is the component of $\alpha$ at $X$. The equation is the naturality square of $f$.
:::

::: lean def:fnt-natural
:::

The left half of @fig:fnt-naturality draws the square. Going right and then down, or down and then right, gives the same morphism $F(X) \to G(Y)$. The components are chosen one object at a time, and the squares tie the choices together.

::: figure fig:fnt-naturality {fig=f6-fnt-naturality width=0.9}
Left: the naturality square of a morphism $f \colon X \to Y$ for $\alpha \colon F \Rightarrow G$. Right: the square for the singleton map $\eta_X \colon X \to \mathcal{P}(X)$, $x \mapsto \{x\}$, from the identity functor of $\mathsf{Set}$ to the power set functor. Both paths send $x$ to $\{f(x)\}$. The program checks the square for every map between sets with at most three elements.
:::

The right half of the figure is the first example. The singleton maps $\eta_X \colon X \to \mathcal{P}(X)$ form a natural transformation $\eta \colon 1_{\mathsf{Set}} \Rightarrow \mathcal{P}$, since $\mathcal{P}(f)(\{x\}) = \{f(x)\} = \eta_Y(f(x))$. The second example is from group theory.

::: proposition prop:fnt-abelianization-natural (The quotient map is natural)
The quotient maps $q_G \colon G \to G/G'$ form a natural transformation from the identity functor of $\mathsf{Grp}$ to the functor $G \mapsto G/G'$ of @ex:fnt-functors, seen as a functor to $\mathsf{Grp}$.
:::

::: proof
Let $f \colon G \to H$ be a homomorphism, and $\bar f$ the induced map $gG' \mapsto f(g)H'$. Then $\bar f(q_G(g)) = f(g) H' = q_H(f(g))$ for each $g \in G$.
:::

::: lean prop:fnt-abelianization-natural
:::

Naturality is a strong condition. The natural transformations from the identity functor of $\mathsf{B}G$ to itself are the elements $a \in G$ with $g a = a g$ for all $g$, so they form the center of $G$. For $S_3$ there is one, the unit. Most families of maps are not natural.

## The double dual

A2 defined the evaluation map $E_V \colon V \to V^{**}$, $E_V(v)(\varphi) = \varphi(v)$, and proved that it is an isomorphism when $V$ has finite dimension (A2, @thm:dual-double-dual). The double dual is a covariant functor $\mathsf{Vect}_K \to \mathsf{Vect}_K$: it is the dual space functor applied twice, and it sends $T$ to $T'' = (T')'$.

::: theorem thm:fnt-double-dual (The double dual is natural)
The maps $E_V$ form a natural transformation $E$ from the identity functor of $\mathsf{Vect}_K$ to the double dual functor. On the spaces of finite dimension each $E_V$ is an isomorphism.
:::

::: proof
Let $T \colon V \to W$ be linear, $v \in V$ and $\varphi \in W^{*}$. Then
$$ T''(E_V(v))(\varphi) = E_V(v)(T'(\varphi)) = (\varphi \circ T)(v) = \varphi(T v) = E_W(T v)(\varphi) . $$
So $T'' \circ E_V = E_W \circ T$. The second claim is the theorem of A2.
:::

::: lean thm:fnt-double-dual
:::

@fig:fnt-double-dual draws the square for a map $\mathbb{Q}^2 \to \mathbb{Q}^3$, and the program checks it on vectors and functionals.

::: figure fig:fnt-double-dual {fig=f6-fnt-double-dual width=0.6}
The square $A'' \circ E_V = E_W \circ A$ for a linear map $A \colon \mathbb{Q}^2 \to \mathbb{Q}^3$. The program checks, for test vectors $v$ and a grid of functionals $\varphi$ on $\mathbb{Q}^3$, that both paths give the same number $\varphi(Av)$.
:::

A space of finite dimension is also isomorphic to its dual, but no choice of isomorphisms is natural. To compare $V$ with $V^{*}$ we need one functor of each, and $V \mapsto V^{*}$ is contravariant. On isomorphisms there is a covariant form: send $T \colon V \to W$ to $(T')^{-1} \colon V^{*} \to W^{*}$. Then a natural family $\theta_V \colon V \to V^{*}$ must satisfy $\theta_W \circ T = (T')^{-1} \circ \theta_V$, that is $T' \circ \theta_W \circ T = \theta_V$, for each isomorphism $T \colon V \to W$.

::: theorem thm:fnt-no-natural-dual (No natural isomorphism with the dual)
Let $\mathcal{V}$ be the category of the vector spaces of finite dimension over $\mathbb{Q}$ and their isomorphisms. There is no family of isomorphisms $\theta_V \colon V \to V^{*}$ with $T' \circ \theta_W \circ T = \theta_V$ for every isomorphism $T \colon V \to W$ of $\mathcal{V}$.
:::

::: proof
Suppose that such a family exists. Take $V = W = \mathbb{Q}$ and $T(x) = 2x$. For $\psi \in V^{*}$, $T'(\psi) = \psi \circ T = 2\psi$. So for $v \in V$,
$$ T'(\theta_V(T v)) = 2\, \theta_V(2v) = 4\, \theta_V(v) . $$
Naturality gives $4\, \theta_V(v) = \theta_V(v)$, so $\theta_V(v) = 0$ for every $v$. Then $\theta_V$ is not an isomorphism, a contradiction.
:::

::: lean thm:fnt-no-natural-dual
:::

The proof uses one space and one scalar. In terms of a bilinear form $B(v, w) = \theta_V(v)(w)$, naturality says that $B(Tv, Tw) = B(v, w)$ for every isomorphism $T$, and the scalar $2$ multiplies $B$ by $4$. This is the precise form of the remark of A2 that the map $V \to V^{*}$ "depends on the basis".

## The determinant

Let $n \ge 1$. The general linear group gives a functor $\mathrm{GL}_n \colon \mathsf{CRing} \to \mathsf{Grp}$. It sends $R$ to the group $\mathrm{GL}_n(R)$ of the $n \times n$ matrices over $R$ with an inverse, and a ring homomorphism $f$ to the map that applies $f$ to each entry. The group of units gives a functor $\mathsf{CRing} \to \mathsf{Grp}$, $R \mapsto R^{\times}$, with $f$ going to its restriction to the units.

::: proposition prop:fnt-determinant (The determinant is natural)
The maps $\det_R \colon \mathrm{GL}_n(R) \to R^{\times}$ form a natural transformation from $\mathrm{GL}_n$ to the functor of units.
:::

::: proof
Each $\det_R$ is a homomorphism of groups, by $\det(AB) = \det A \det B$, and it takes values in $R^{\times}$, since $\det A \det A^{-1} = 1$. The determinant is a polynomial in the entries with integer coefficients, the sum over permutations of A1. A ring homomorphism $f$ respects sums, products and the integers. So $f(\det A) = \det f(A)$, where $f(A)$ applies $f$ to the entries.
:::

::: lean prop:fnt-determinant
:::

@fig:fnt-determinant draws the square for $f \colon \mathbb{Z} \to \mathbb{Z}/5$.

::: figure fig:fnt-determinant {fig=f6-fnt-determinant width=0.6}
The determinant square $\det \circ \mathrm{GL}_2(f) = f^{\times} \circ \det$ for the reduction $f \colon \mathbb{Z} \to \mathbb{Z}/5$. Reducing the entries and then taking the determinant gives the same unit of $\mathbb{Z}/5$ as taking the determinant and then reducing it. The program checks this for every matrix of $\mathrm{GL}_2(\mathbb{Z})$ with entries between $-3$ and $3$.
:::

## Natural isomorphisms

::: definition def:fnt-natural-iso (Natural isomorphism)
A natural transformation $\alpha \colon F \Rightarrow G$ is a **natural isomorphism** when each component $\alpha_X$ is an isomorphism. Then we write $F \cong G$.
:::

::: lean def:fnt-natural-iso
:::

The double dual map is a natural isomorphism on the spaces of finite dimension. The test of an isomorphism is one object at a time, and the inverses are natural with no extra work.

::: theorem thm:fnt-componentwise-iso (Inverses of natural isomorphisms)
Let $\alpha \colon F \Rightarrow G$ be a natural transformation. Then $\alpha$ is a natural isomorphism exactly when there is a natural transformation $\beta \colon G \Rightarrow F$ with $\beta_X \circ \alpha_X = 1_{F(X)}$ and $\alpha_X \circ \beta_X = 1_{G(X)}$ for each $X$.
:::

::: proof
If such a $\beta$ exists, each $\alpha_X$ has the inverse $\beta_X$. Conversely, let each $\alpha_X$ be an isomorphism, and let $\beta_X = \alpha_X^{-1}$. For $f \colon X \to Y$, compose the square $G(f) \circ \alpha_X = \alpha_Y \circ F(f)$ with $\alpha_Y^{-1}$ on the left and $\alpha_X^{-1}$ on the right. This gives $\alpha_Y^{-1} \circ G(f) = F(f) \circ \alpha_X^{-1}$, which is the naturality square of $\beta$.
:::

::: lean thm:fnt-componentwise-iso
:::

## Listing natural transformations

Between functors of finite categories, the natural transformations can be listed. Choose a component for each object, from the finite hom-set $\mathcal{D}(F(x), G(x))$, and keep the choices for which every square commutes.

::: algorithm alg:fnt-natural (List the natural transformations from F to G)
1. for each choice of $a_x \in \mathcal{D}(F(x), G(x))$, one for each object $x$
2. | if $G(f) \circ a_x = a_y \circ F(f)$ for each $f \colon x \to y$, output $(a_x)$
:::

::: lean alg:fnt-natural
:::

```go file=examples/F6/functors/functors.go region=natural
var out [][]int
a := make([]int, C.Objects)
var choose func(x int)
choose = func(x int) {
    if x == C.Objects {
        for f := range C.Src {
            s, t := C.Src[f], C.Tgt[f]
            if D.Comp[G.Mor[f]][a[s]] != D.Comp[a[t]][F.Mor[f]] {
                return // the naturality square of f does not commute
            }
        }
        out = append(out, append([]int{}, a...))
        return
    }
    for _, m := range D.Hom(F.Ob[x], G.Ob[x]) {
        a[x] = m
        choose(x + 1)
    }
}
choose(0)
```

The search tries every choice, so its time is the product of the sizes of the hom-sets. The test `TestCenterAsNaturalTransformations` lists the natural transformations from the identity functor of $\mathsf{B}G$ to itself: there is $1$ for $S_3$ and there are $4$ for $\mathbb{Z}/4$, the orders of the centers. The function `SetNats` counts the natural transformations between two functors into finite sets, where a component is a map of finite sets.

::: check chk:fnt-natural
1. Write the naturality square of $\eta \colon 1_{\mathsf{Set}} \Rightarrow \mathcal{P}$ for the map $f \colon \{1, 2\} \to \{a\}$ and the element $1$.
2. Is the family of the identity maps $X \to X$ a natural transformation from $1_{\mathsf{Set}}$ to itself? Is the family of the maps $X \to \{\ast\}$ a natural transformation from $1_{\mathsf{Set}}$ to the constant functor with value $\{\ast\}$?
3. Compute both paths of the determinant square for the matrix with rows $(2, 1)$ and $(1, 1)$ and $f \colon \mathbb{Z} \to \mathbb{Z}/5$.
:::
