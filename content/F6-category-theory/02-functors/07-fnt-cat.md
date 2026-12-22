---
title: The category of categories
---

Functors compose, and each category has an identity functor. So the categories are the objects of a category in their turn. This section also takes functors of two variables, such as $\operatorname{Hom}$, which is contravariant in one place and covariant in the other.

## Cat

The **category of small categories** $\mathsf{Cat}$ has the small categories as objects and the functors between them as morphisms. The composite of functors is the composite of @sec:fnt-functors, and the identity of $\mathcal{C}$ is the identity functor $1_{\mathcal{C}}$. Composition is associative, since $H(G(F(f)))$ does not depend on how it is read. The categories must be small for $\mathsf{Cat}$ to be locally small: the functors between two small categories form a set.

$\mathsf{Cat}$ is large, so it is not one of its own objects. Inside it, an isomorphism is a functor $F$ with a functor $G$ such that $G \circ F$ and $F \circ G$ are identity functors. The functor $\mathrm{Mat}_K \to \mathsf{Vect}_K$ of @prop:fnt-mat-vect is not an isomorphism of categories, even when it is restricted to the spaces of finite dimension. Chapter 3 replaces the equations $G \circ F = 1$ and $F \circ G = 1$ by natural isomorphisms.

Some constructions of Chapter 1 are functors on $\mathsf{Cat}$. The opposite category gives a functor $\mathsf{Cat} \to \mathsf{Cat}$, since a functor $F \colon \mathcal{C} \to \mathcal{D}$ is also a functor $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$. The rule $\mathcal{C} \mapsto \operatorname{ob} \mathcal{C}$ is a forgetful functor $\mathsf{Cat} \to \mathsf{Set}$. The rule $M \mapsto \mathsf{B}M$ is a functor $\mathsf{Mon} \to \mathsf{Cat}$, and it is fully faithful by part 4 of @ex:fnt-functors.

## Functors of two variables

A functor of two variables is a functor $F \colon \mathcal{C} \times \mathcal{D} \to \mathcal{E}$ out of a product category, also called a bifunctor. It sends a pair of morphisms $(f, g)$ to $F(f, g)$. Fixing one variable gives a functor in the other: $F(X, -) \colon \mathcal{D} \to \mathcal{E}$ sends $g$ to $F(1_X, g)$. The main example is $\operatorname{Hom}$.

::: example ex:fnt-hom-bifunctor (The hom bifunctor)
Let $\mathcal{C}$ be locally small. The rule
$$ (X, Y) \mapsto \operatorname{Hom}(X, Y) , \qquad (f, g) \mapsto \bigl(h \mapsto g \circ h \circ f\bigr) $$
is a functor $\operatorname{Hom} \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathsf{Set}$. Here $f \colon X' \to X$ and $g \colon Y \to Y'$, so $g \circ h \circ f$ goes from $X'$ to $Y'$. Fixing $X$ gives the hom-functor $\operatorname{Hom}(X, -)$ of @def:fnt-hom-functors, and fixing $Y$ gives $\operatorname{Hom}(-, Y)$.
:::

@fig:fnt-hom-bifunctor draws $\operatorname{Hom}(f, g)$ as composition before and after.

::: figure fig:fnt-hom-bifunctor {fig=f6-fnt-hom-bifunctor width=0.75}
The map $\operatorname{Hom}(f, g)$ sends $h \colon X \to Y$ to $g \circ h \circ f \colon X' \to Y'$: $f$ is composed before $h$ and $g$ after it. The program checks the functor laws of $\operatorname{Hom} \colon \mathsf{Set}^{\mathrm{op}} \times \mathsf{Set} \to \mathsf{Set}$ for all maps between sets with at most two elements.
:::

A functor of two variables is fixed by its two families of functors of one variable. The next theorem says which families come from a functor.

::: theorem thm:fnt-bifunctor (Functors of two variables)
Let $\mathcal{C}$, $\mathcal{D}$ and $\mathcal{E}$ be categories. Suppose that for each object $X$ of $\mathcal{C}$ there is a functor $L_X \colon \mathcal{D} \to \mathcal{E}$, and for each object $Y$ of $\mathcal{D}$ a functor $M_Y \colon \mathcal{C} \to \mathcal{E}$, with $L_X(Y) = M_Y(X)$. Suppose that for all $f \colon X \to X'$ and $g \colon Y \to Y'$
$$ L_{X'}(g) \circ M_Y(f) = M_{Y'}(f) \circ L_X(g) . $$
Then there is exactly one functor $F \colon \mathcal{C} \times \mathcal{D} \to \mathcal{E}$ with $F(X, -) = L_X$ and $F(-, Y) = M_Y$ for all $X$ and $Y$. It is given by $F(f, g) = L_{X'}(g) \circ M_Y(f)$.
:::

::: proof
In $\mathcal{C} \times \mathcal{D}$, $(f, g) = (f, 1_{Y'}) \circ (1_X, g) = (1_{X'}, g) \circ (f, 1_Y)$. So a functor $F$ with the given restrictions must have $F(X, Y) = L_X(Y)$ and $F(f, g) = L_{X'}(g) \circ M_Y(f)$, and $F$ is unique. Define $F$ in this way. Then $F(1_X, g) = L_X(g) \circ M_Y(1_X) = L_X(g)$ and $F(f, 1_Y) = L_{X'}(1_Y) \circ M_Y(f) = M_Y(f)$, so $F$ has the given restrictions, and $F(1_X, 1_Y) = 1$. For $(f_2, g_2) \circ (f_1, g_1)$, with $f_1 \colon X \to X'$, $f_2 \colon X' \to X''$, $g_1 \colon Y \to Y'$ and $g_2 \colon Y' \to Y''$,
$$ F(f_2, g_2) \circ F(f_1, g_1) = L_{X''}(g_2) \circ M_{Y'}(f_2) \circ L_{X'}(g_1) \circ M_Y(f_1) . $$
The hypothesis for $f_2$ and $g_1$ replaces the middle pair by $L_{X''}(g_1) \circ M_Y(f_2)$. Then the laws of $L_{X''}$ and $M_Y$ give $L_{X''}(g_2 \circ g_1) \circ M_Y(f_2 \circ f_1) = F(f_2 \circ f_1, g_2 \circ g_1)$.
:::

::: lean thm:fnt-bifunctor
:::

For $\operatorname{Hom}$, the hypothesis is associativity: composing with $g$ after and with $f$ before can be done in either order. The theorem has a companion for natural transformations. Let $F, G \colon \mathcal{C} \times \mathcal{D} \to \mathcal{E}$ be functors and $\alpha_{X, Y} \colon F(X, Y) \to G(X, Y)$ a family of morphisms. If $\alpha$ is natural in $X$ for each fixed $Y$, and natural in $Y$ for each fixed $X$, then it is natural as a transformation $F \Rightarrow G$. The square for $(f, g)$ splits as the square for $(f, 1)$ beside the square for $(1, g)$, by the factorization in the proof. So "natural in each variable" and "natural" mean the same.

::: check chk:fnt-cat
1. How many functors are there from $\mathsf{2}$ to $\mathsf{2}$? Which of them are isomorphisms of $\mathsf{Cat}$?
2. For $\mathcal{C} = \mathsf{Set}$, compute $\operatorname{Hom}(f, g)(h)$ for $f \colon \{0\} \to \{0, 1\}$, $f(0) = 1$, $g = 1_{\mathbb{N}}$, and $h \colon \{0, 1\} \to \mathbb{N}$, $h(x) = x + 5$.
3. Is the product $(X, Y) \mapsto X \times Y$ a functor $\mathsf{Set} \times \mathsf{Set} \to \mathsf{Set}$? What does it do to a pair of maps?
:::
