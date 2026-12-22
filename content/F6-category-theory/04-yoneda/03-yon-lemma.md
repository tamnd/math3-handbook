---
title: The Yoneda lemma
---

A natural transformation out of a hom-functor looks like a large object: a map at every object of the category, with a square for every morphism. This section shows that it is one element. The result is the **Yoneda lemma**. The proof follows the element $1_X$ through one square, as in the proof of @thm:yon-cayley.

## The lemma

Let $F$ be a presheaf on $\mathcal{C}$, and let $X$ be an object. A natural transformation $\alpha \colon \operatorname{Hom}(-, X) \Rightarrow F$ has a component $\alpha_X \colon \operatorname{Hom}(X, X) \to F(X)$, and $\operatorname{Hom}(X, X)$ has a special element, $1_X$.

::: theorem thm:yon-lemma (The Yoneda lemma)
Let $\mathcal{C}$ be a locally small category, let $F$ be a presheaf on $\mathcal{C}$, and let $X$ be an object of $\mathcal{C}$.

1. The map
$$ \theta \colon \operatorname{Nat}(\operatorname{Hom}(-, X), F) \to F(X) , \qquad \alpha \mapsto \alpha_X(1_X) , $$
is a bijection. Its inverse sends $x \in F(X)$ to the transformation $\alpha^x$ with the components $\alpha^x_Y(f) = F(f)(x)$, for $f \colon Y \to X$.
2. Let $\mathcal{C}$ be small. Then $\theta$ is natural in $X$ and in $F$. For $h \colon X' \to X$, and for a morphism of presheaves $\beta \colon F \Rightarrow G$,
$$ \theta(\alpha \circ \operatorname{Hom}(-, h)) = F(h)(\theta(\alpha)) , \qquad \theta(\beta \circ \alpha) = \beta_X(\theta(\alpha)) . $$
:::

::: lean thm:yon-lemma
:::

Here $\operatorname{Hom}(-, h) \colon \operatorname{Hom}(-, X') \Rightarrow \operatorname{Hom}(-, X)$ is the transformation $g \mapsto h \circ g$. It is natural, since $h \circ (g \circ f) = (h \circ g) \circ f$.

::: proof
The proof has five steps.

1. *$\alpha^x$ is natural.* Let $x \in F(X)$ and $g \colon Y' \to Y$. For $f \colon Y \to X$,
$$ F(g)(\alpha^x_Y(f)) = F(g)(F(f)(x)) = F(f \circ g)(x) = \alpha^x_{Y'}(f \circ g) , $$
since $F$ reverses composites. The right side is $\alpha^x_{Y'}$ applied to $\operatorname{Hom}(g, X)(f)$, so the square of $g$ commutes.
2. *$\theta(\alpha^x) = x$.* By the definition, $\theta(\alpha^x) = \alpha^x_X(1_X) = F(1_X)(x) = x$.
3. *Every $\alpha$ is $\alpha^x$ for $x = \theta(\alpha)$.* Let $\alpha$ be natural, and let $f \colon Y \to X$. The square of $\alpha$ for $f$ says $\alpha_Y(h \circ f) = F(f)(\alpha_X(h))$ for all $h \in \operatorname{Hom}(X, X)$. Take $h = 1_X$:
$$ \alpha_Y(f) = F(f)(\alpha_X(1_X)) = F(f)(\theta(\alpha)) = \alpha^{\theta(\alpha)}_Y(f) . $$
4. *$\theta$ is a bijection.* Steps 2 and 3 say that $x \mapsto \alpha^x$ is a right and a left inverse of $\theta$.
5. *Naturality.* For $h \colon X' \to X$, the transformation $\alpha \circ \operatorname{Hom}(-, h)$ sends $1_{X'}$ to $\alpha_{X'}(h)$. By step 3 this is $F(h)(\theta(\alpha))$. For $\beta \colon F \Rightarrow G$, the transformation $\beta \circ \alpha$ sends $1_X$ to $\beta_X(\alpha_X(1_X)) = \beta_X(\theta(\alpha))$.
:::

Step 3 is the whole idea, and @fig:yon-lemma draws it. The square of $\alpha$ for $f$ carries the element $1_X$ to $f$ on one side and to $\theta(\alpha)$ on the other. Since the square commutes, $\alpha_Y(f)$ is determined by $\theta(\alpha)$. The right multiplications in the proof of @thm:yon-cayley play the part of the maps $\operatorname{Hom}(f, X)$.

::: figure fig:yon-lemma {fig=f6-yon-lemma width=0.85}
The square of the proof. Left: the naturality square of $\alpha \colon \operatorname{Hom}(-, X) \Rightarrow F$ for $f \colon Y \to X$. Right: the same square on elements. The identity $1_X$ goes to $x = \alpha_X(1_X)$ along the top and to $f$ down the left side, so $\alpha_Y(f) = F(f)(x)$. The program takes $200$ random graphs as presheaves on the parallel pair, lists every natural transformation from $\operatorname{Hom}(-, 0)$ and from $\operatorname{Hom}(-, 1)$, and checks this equation for each of them.
:::

The two equations of part 2 say that two squares commute, one for a morphism $h$ and one for a morphism of presheaves $\beta$. @fig:yon-naturality draws them. In words: $\theta$ does not depend on how the objects and the presheaves are named.

::: figure fig:yon-naturality {fig=f6-yon-naturality width=0.9}
The naturality of $\theta$. Left: in $X$, for $h \colon X' \to X$. Right: in $F$, for $\beta \colon F \Rightarrow G$. The vertical maps on the left of each square compose with $\operatorname{Hom}(-, h)$ and with $\beta$. The program checks both squares for random graphs as presheaves on the parallel pair, for $h = u$ and $h = v$, and for $10$ morphisms $\beta$ between random graphs, found by a search.
:::

## Examples

The lemma takes a different form in each category.

::: example ex:yon-lemma (The Yoneda lemma in four categories)
1. *Groups.* Let $\mathcal{C} = \mathsf{B}G$, and let $F$ be a right action of $G$ on a set $Y$, as in @ex:yon-presheaves. The presheaf $\operatorname{Hom}(-, \ast)$ is $G$ with right multiplication, and a natural transformation is a map $\sigma \colon G \to Y$ with $\sigma(h g) = \sigma(h) \cdot g$. The lemma says that $\sigma$ is determined by $\sigma(1)$, by $\sigma(g) = \sigma(1) \cdot g$, and that each $y \in Y$ gives one. For $Y = G$ this is @thm:yon-cayley.
2. *Posets.* Let $P$ be a poset and $D$ a down-set. Let $F(y)$ have one element when $y \in D$, and no element otherwise. Since $D$ is a down-set, this is a presheaf. A natural transformation $\operatorname{Hom}(-, x) \Rightarrow F$ is a map from a set with one element to $F(y)$ for each $y \le x$. There is one when $\mathord{\downarrow} x \subseteq D$, and none otherwise. The lemma says that there is one exactly when $x \in D$.
3. *Graphs.* On the parallel pair, $\operatorname{Hom}(-, 0)$ is the graph with one vertex and no edge, and $\operatorname{Hom}(-, 1)$ is the graph with one edge between two different vertices. A morphism from the first graph to a graph $F$ picks a vertex of $F$. A morphism from the second picks an edge, together with its ends. The lemma says the same: $F(0)$ is the set of the vertices, and $F(1)$ is the set of the edges.
4. *Sets.* Let $\mathcal{C} = \mathsf{Set}$ and $F = \mathcal{P}$. The natural transformations $\operatorname{Hom}(-, X) \Rightarrow \mathcal{P}$ match the subsets $S \subseteq X$. The one for $S$ sends $f \colon Y \to X$ to $f^{-1}(S)$.
:::

The case $F = \operatorname{Hom}(-, Y)$ is important enough to state apart. It is the base of the next section.

::: corollary cor:yon-hom (Transformations between hom-functors)
Let $\mathcal{C}$ be a locally small category. Each natural transformation $\alpha \colon \operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, Y)$ is $\operatorname{Hom}(-, h)$, the composite with $h$, for exactly one morphism $h \colon X \to Y$, namely $h = \alpha_X(1_X)$.
:::

::: proof
By @thm:yon-lemma, $\alpha = \alpha^h$ for exactly one $h \in \operatorname{Hom}(X, Y)$, namely $h = \alpha_X(1_X)$. For $f \colon Z \to X$, $\alpha^h_Z(f) = \operatorname{Hom}(f, Y)(h) = h \circ f$. So $\alpha^h = \operatorname{Hom}(-, h)$.
:::

::: lean cor:yon-hom
:::

## The covariant form

Every statement about $\mathcal{C}$ has a dual statement about $\mathcal{C}^{\mathrm{op}}$ (@thm:cat-duality). A functor $G \colon \mathcal{C} \to \mathsf{Set}$ is a presheaf on $\mathcal{C}^{\mathrm{op}}$, and $\operatorname{Hom}_{\mathcal{C}^{\mathrm{op}}}(-, A) = \operatorname{Hom}_{\mathcal{C}}(A, -)$. So the lemma has a second form.

::: corollary cor:yon-covariant (The covariant Yoneda lemma)
Let $\mathcal{C}$ be a locally small category, let $G \colon \mathcal{C} \to \mathsf{Set}$ be a functor, and let $A$ be an object. The map $\alpha \mapsto \alpha_A(1_A)$ is a bijection from $\operatorname{Nat}(\operatorname{Hom}(A, -), G)$ to $G(A)$. Its inverse sends $a \in G(A)$ to the transformation with the components $f \mapsto G(f)(a)$, for $f \colon A \to Y$.
:::

::: proof
Apply @thm:yon-lemma to the presheaf $G$ on $\mathcal{C}^{\mathrm{op}}$ and the object $A$. A morphism $f \colon A \to Y$ of $\mathcal{C}$ is a morphism $Y \to A$ of $\mathcal{C}^{\mathrm{op}}$, and $G$ sends it to $G(f)$.
:::

::: lean cor:yon-covariant
:::

The covariant form answers a question about operations. Let $U \colon \mathsf{Grp} \to \mathsf{Set}$ be the forgetful functor. A natural transformation $\tau \colon U \Rightarrow U$ is a map $\tau_G \colon G \to G$ for each group, with $\psi(\tau_G(g)) = \tau_{G'}(\psi(g))$ for each homomorphism $\psi$. The maps $g \mapsto g^n$ are such operations. Are there others? By @ex:yon-representable, $U \cong \operatorname{Hom}(\mathbb{Z}, -)$. So the operations match the elements of $U(\mathbb{Z}) = \mathbb{Z}$ by @cor:yon-covariant, and the operation for $n$ is $g \mapsto g^n$. Every operation of one variable on all groups that commutes with all homomorphisms is a power.

::: check chk:yon-lemma
1. For the presheaf $\mathcal{P}$ on $\mathsf{Set}$ and $X = \{1, 2, 3\}$, write the transformation $\alpha^S$ for $S = \{1, 2\}$ at the map $f \colon \{a, b\} \to X$, $f(a) = 1$, $f(b) = 3$.
2. Let $F$ be the graph with one vertex and two loops. How many morphisms of graphs from $\operatorname{Hom}(-, 1)$ to $F$ are there?
3. By @cor:yon-covariant, how many natural transformations from the forgetful functor $\mathsf{CRing} \to \mathsf{Set}$ to itself are there? Describe them.
:::
