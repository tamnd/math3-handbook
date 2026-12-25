---
title: The category of elements
---

A universal element of $F$ is an element with exactly one morphism from each element. This sounds like a terminal object, and it is one, in a category made from the elements of $F$.

::: definition def:yon-elements (Category of elements)
Let $F$ be a presheaf on $\mathcal{C}$. The **category of elements** $\operatorname{el}(F)$ has as objects the pairs $(X, x)$ with $X$ an object of $\mathcal{C}$ and $x \in F(X)$. A morphism $(Y, y) \to (X, x)$ is a morphism $f \colon Y \to X$ of $\mathcal{C}$ with $F(f)(x) = y$. Composites and identities are those of $\mathcal{C}$. For a functor $G \colon \mathcal{C} \to \mathsf{Set}$, the category $\operatorname{el}(G)$ has the same objects, and a morphism $(X, x) \to (Y, y)$ is an $f \colon X \to Y$ with $G(f)(x) = y$.
:::

::: lean def:yon-elements
:::

The composite is a morphism of $\operatorname{el}(F)$. If $F(f)(x) = y$ and $F(g)(y) = z$ for $g \colon Z \to Y$, then $F(f \circ g)(x) = F(g)(F(f)(x)) = z$. The identity $1_X$ is a morphism $(X, x) \to (X, x)$ since $F(1_X) = 1_{F(X)}$. The laws hold because they hold in $\mathcal{C}$. The map $(X, x) \mapsto X$, $f \mapsto f$ is a functor $\operatorname{el}(F) \to \mathcal{C}$.

Recall from @sec:eqv-invariance that an object is *terminal* when each object has exactly one morphism to it, and *initial* when it has exactly one morphism to each object.

::: theorem thm:yon-elements (Representations are terminal elements) {lean="none: this library has only the form for a covariant functor, not the criterion for representability"}
Let $F$ be a presheaf on a locally small category $\mathcal{C}$. The terminal objects of $\operatorname{el}(F)$ are exactly the universal elements of $F$. So $F$ is representable exactly when $\operatorname{el}(F)$ has a terminal object. For a functor $G \colon \mathcal{C} \to \mathsf{Set}$, the initial objects of $\operatorname{el}(G)$ are exactly the universal elements of $G$.
:::

::: proof
The morphisms $(Y, y) \to (A, a)$ of $\operatorname{el}(F)$ are the morphisms $f \colon Y \to A$ with $F(f)(a) = y$. So $(A, a)$ is terminal exactly when, for each $(Y, y)$, there is exactly one such $f$. This is @def:yon-universal-element. By @prop:yon-universal, $F$ is representable exactly when it has a universal element. The covariant case is the same with the arrows of $\operatorname{el}(G)$ turned round.
:::

With @thm:yon-elements, @thm:yon-unique is a case of a simple fact: two terminal objects of a category are isomorphic by exactly one isomorphism. Each of them has exactly one morphism to the other and exactly one to itself, the identity.

::: example ex:yon-elements (Categories of elements)
1. *Power sets.* For the presheaf $\mathcal{P}$ on $\mathsf{Set}$, an object of $\operatorname{el}(\mathcal{P})$ is a set with a subset $(Y, T)$. A morphism $(Y, T) \to (X, S)$ is a map $f$ with $f^{-1}(S) = T$. The object $(\{0, 1\}, \{1\})$ is terminal, as @prop:yon-power-set says.
2. *Group actions.* Let $F$ be a right action of a group $G$ on a set $X$, a presheaf on $\mathsf{B}G$. The objects of $\operatorname{el}(F)$ are the points of $X$, and a morphism $y \to x$ is an element $g$ with $x \cdot g = y$. Each morphism has an inverse, $g^{-1}$, so $\operatorname{el}(F)$ is a groupoid. It is called the *action groupoid*. Two points are isomorphic exactly when they are in one orbit, and the automorphisms of $x$ form the stabilizer of $x$. A point $x$ is terminal when each $y$ is $x \cdot g$ for exactly one $g$, so $F$ is representable exactly when the action is transitive and all stabilizers are trivial. Then $X$ is a copy of $G$ acting on itself, $\operatorname{Hom}(-, \ast)$.
3. *Graphs.* Let $F$ be a graph, as a presheaf on the parallel pair $u, v \colon 0 \to 1$. The objects of $\operatorname{el}(F)$ are the vertices $(0, p)$ and the edges $(1, e)$. Beside the identities, there are two morphisms from vertices to each edge $e$: $u$ from its source and $v$ from its target. A vertex $(0, p)$ is terminal only when it is the only element, so that $F$ is the graph $\operatorname{Hom}(-, 0)$, with one vertex and no edge. An edge is terminal when it has exactly one morphism from each vertex, and from each edge. This holds only when $F$ is the graph $\operatorname{Hom}(-, 1)$, with two vertices and one edge between them.
:::

@fig:yon-elements draws the action groupoid of $S_3$ acting on three points. It has three objects, all isomorphic, and two morphisms between each pair. No object is terminal, so this action is not representable. Its stabilizers have two elements, so it is not $S_3$ acting on itself.

::: figure fig:yon-elements {fig=f6-yon-elements width=0.85}
The category of elements of the action of $S_3$ on $\{1, 2, 3\}$ by $x \cdot g = g^{-1}(x)$. Left: the action, as a presheaf on $\mathsf{B}S_3$, with $s = (1\,2)$ and $t = (1\,2\,3)$. Right: the action groupoid, with its three objects and the morphisms $s$ in ink and $t$ in the accent colour. A morphism $g \colon y \to x$ means $x \cdot g = y$. The program builds the category of elements, and finds $18$ morphisms, each invertible, with two morphisms between each pair of objects and no terminal object. For $S_3$ acting on itself it finds $36$ morphisms and six terminal objects.
:::

The category of elements of a presheaf on $\mathcal{C}$ is the place where its elements and the morphisms of $\mathcal{C}$ meet. Chapter 5 uses it to build every presheaf from representable presheaves, as a colimit.

::: check chk:yon-elements
1. In the category of elements of the graph $\operatorname{Hom}(-, 1)$, which object is terminal?
2. For the forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$, show that $(\mathbb{Z}, 1)$ is initial in $\operatorname{el}(U)$.
3. Let $G = \mathbb{Z}/4$ act on itself on the right, and on the set $\{0, 1\}$ by $x \cdot g = x + g \bmod 2$. How many objects of each category of elements are terminal?
:::
