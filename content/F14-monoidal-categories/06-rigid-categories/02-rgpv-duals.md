---
title: Dual objects
---

We turn the two maps of the opening into a definition. In a category without a braiding $X^* \otimes X$ and $X \otimes X^*$ are different objects, so we must say on which side the dual stands. As in Chapter 3 we leave out $\alpha$, $\lambda$ and $\rho$, which @cor:mlch-diagrams allows.

## Left and right duals

::: definition def:rgpv-dual (Dual object)
Let $X$ be an object of a monoidal category. A *left dual* of $X$ is an object $X^*$ with morphisms
$$ \operatorname{ev}_X \colon X^* \otimes X \to I , \qquad \operatorname{coev}_X \colon I \to X \otimes X^* , $$
the *evaluation* and the *coevaluation*, such that
$$ (1_X \otimes \operatorname{ev}_X) \circ (\operatorname{coev}_X \otimes 1_X) = 1_X , \qquad (\operatorname{ev}_X \otimes 1_{X^*}) \circ (1_{X^*} \otimes \operatorname{coev}_X) = 1_{X^*} . $$ {#eq:rgpv-zigzag}
A *right dual* of $X$ is an object ${}^*X$ of which $X$ is a left dual. So it has morphisms $X \otimes {}^*X \to I$ and $I \to {}^*X \otimes X$. A **dual object** is a left or a right dual, and an object that has one is *dualizable*.
:::

@fig:rgpv-zigzag shows @eq:rgpv-zigzag. A turn at the bottom reads the dual first, and a turn at the top reads the object first. The unit $I$ is its own left and right dual, with identities.

::: pitfall pit:rgpv-sides (Names of the sides)
Books do not agree on which side is left. Mathlib calls our $X^*$ a right dual: its class `ExactPairing X Y` has maps $I \to X \otimes Y$ and $Y \otimes X \to I$, and $Y$ is then the right dual of $X$. Before you use a formula from another text, look at the source of its evaluation.
:::

If we reverse the order of all tensor products, a left dual becomes a right dual. So each statement below about left duals has a mirror image, and we use it without a new proof.

## Bending a strand

::: theorem thm:rgpv-dual-adjunction (A dual gives two adjunctions)
Let $X$ have a left dual $X^*$ in a monoidal category $\mathcal{C}$. Then $- \otimes X$ is left adjoint to $- \otimes X^*$, and $X^* \otimes -$ is left adjoint to $X \otimes -$. So for all objects $A$, $B$, $C$ and $Z$ there are natural bijections
$$ \operatorname{Hom}(A \otimes X, Z) \cong \operatorname{Hom}(A, Z \otimes X^*) , \qquad h \mapsto (h \otimes 1_{X^*}) \circ (1_A \otimes \operatorname{coev}_X) , $$ {#eq:rgpv-bend-right}
$$ \operatorname{Hom}(X^* \otimes B, C) \cong \operatorname{Hom}(B, X \otimes C) , \qquad h \mapsto (1_X \otimes h) \circ (\operatorname{coev}_X \otimes 1_B) . $$ {#eq:rgpv-bend-left}
Their inverses are $k \mapsto (1_Z \otimes \operatorname{ev}_X) \circ (k \otimes 1_X)$ and $k \mapsto (\operatorname{ev}_X \otimes 1_C) \circ (1_{X^*} \otimes k)$.
:::

::: proof
We use @thm:adj-unit-counit. For $L = - \otimes X$ and $R = - \otimes X^*$ let $\eta_A = 1_A \otimes \operatorname{coev}_X \colon A \to A \otimes X \otimes X^*$ and $\varepsilon_Z = 1_Z \otimes \operatorname{ev}_X \colon Z \otimes X^* \otimes X \to Z$. They are natural by the interchange law. The two composites of the triangle identities are
$$ \begin{aligned} \varepsilon_{A \otimes X} \circ (\eta_A \otimes 1_X) &= 1_A \otimes \bigl( (1_X \otimes \operatorname{ev}_X) (\operatorname{coev}_X \otimes 1_X) \bigr) , \\ (\varepsilon_Z \otimes 1_{X^*}) \circ \eta_{Z \otimes X^*} &= 1_Z \otimes \bigl( (\operatorname{ev}_X \otimes 1_{X^*}) (1_{X^*} \otimes \operatorname{coev}_X) \bigr) . \end{aligned} $$
By @eq:rgpv-zigzag both are identities. For $L = X^* \otimes -$ and $R = X \otimes -$ let $\eta_B = \operatorname{coev}_X \otimes 1_B$ and $\varepsilon_C = \operatorname{ev}_X \otimes 1_C$. Now $\varepsilon L \circ L \eta$ is the second equation of @eq:rgpv-zigzag tensored with $1_B$, and $R \varepsilon \circ \eta R$ is the first one tensored with $1_C$. The bijections of @thm:adj-unit-counit are the claimed ones.
:::

In words: a strand $X$ at the right end of the source can turn round to the right end of the target, where it becomes $X^*$. At the left end a strand $X^*$ of the source becomes a strand $X$ of the target. For a right dual the mirror image says that $X \otimes -$ is left adjoint to ${}^*X \otimes -$ and that $- \otimes {}^*X$ is left adjoint to $- \otimes X$.

::: proposition prop:rgpv-dual-unique (Duals are unique)
Let $(X^*, \operatorname{ev}, \operatorname{coev})$ and $(Y, \operatorname{ev}', \operatorname{coev}')$ be left duals of $X$. There is exactly one morphism $u \colon X^* \to Y$ with $\operatorname{ev}' \circ (u \otimes 1_X) = \operatorname{ev}$. It is an isomorphism, and $(1_X \otimes u) \circ \operatorname{coev} = \operatorname{coev}'$.
:::

::: proof
By @eq:rgpv-bend-right for the dual $Y$ and $Z = I$, the map $k \mapsto \operatorname{ev}' \circ (k \otimes 1_X)$ is a bijection $\operatorname{Hom}(A, Y) \to \operatorname{Hom}(A \otimes X, I)$ for each $A$. So there is exactly one $u$ as claimed. In the same way there is exactly one $v \colon Y \to X^*$ with $\operatorname{ev} \circ (v \otimes 1_X) = \operatorname{ev}'$. Then $\operatorname{ev}' \circ (u v \otimes 1_X) = \operatorname{ev}'$, so $u v = 1_Y$, and $v u = 1_{X^*}$ by the same argument. For the last claim, the formula for the inverse gives $u = (\operatorname{ev} \otimes 1_Y) \circ (1_{X^*} \otimes \operatorname{coev}')$. We put this into $(1_X \otimes u) \circ \operatorname{coev}$ and move $\operatorname{coev}'$ above $\operatorname{coev}$:
$$ (1_X \otimes \operatorname{ev} \otimes 1_Y) \circ (\operatorname{coev} \otimes 1_X \otimes 1_Y) \circ \operatorname{coev}' = \operatorname{coev}' . $$
:::

So we may speak of *the* left dual $X^*$. From now on we choose one for each object that has any, with $I^* = I$.

## Mates

The transpose of a matrix has an analogue for each morphism between dualizable objects.

::: proposition prop:rgpv-mates (The mate of a morphism)
Let $X$, $Y$ and $Z$ have left duals. For $f \colon X \to Y$ let
$$ f^* = (\operatorname{ev}_Y \otimes 1_{X^*}) \circ (1_{Y^*} \otimes f \otimes 1_{X^*}) \circ (1_{Y^*} \otimes \operatorname{coev}_X) \colon Y^* \to X^* . $$ {#eq:rgpv-mate}

1. We have
$$ \operatorname{ev}_X \circ (f^* \otimes 1_X) = \operatorname{ev}_Y \circ (1_{Y^*} \otimes f) , \qquad (1_Y \otimes f^*) \circ \operatorname{coev}_Y = (f \otimes 1_{X^*}) \circ \operatorname{coev}_X , $$ {#eq:rgpv-slide}
and $f^*$ is the only morphism with the first equation.
2. The map $f \mapsto f^*$ is a bijection $\operatorname{Hom}(X, Y) \to \operatorname{Hom}(Y^*, X^*)$, with $1_X^* = 1_{X^*}$ and $(g f)^* = f^* g^*$ for $g \colon Y \to Z$.
3. The object $Y^* \otimes X^*$ is a left dual of $X \otimes Y$, with
$$ \operatorname{ev}_{X \otimes Y} = \operatorname{ev}_Y \circ (1_{Y^*} \otimes \operatorname{ev}_X \otimes 1_Y) , \qquad \operatorname{coev}_{X \otimes Y} = (1_X \otimes \operatorname{coev}_Y \otimes 1_{X^*}) \circ \operatorname{coev}_X . $$ {#eq:rgpv-dual-tensor}
With these duals $(f \otimes g)^* = g^* \otimes f^*$ for morphisms $f \colon X \to X'$ and $g \colon Y \to Y'$ between objects with left duals.
:::

The morphism $f^*$ is the *mate* of $f$. In a picture we take the box $f$ on its strand and turn it upside down by two bends (@fig:rgpv-mate). Equation @eq:rgpv-slide says that a box can slide through a turn, and it becomes its mate on the other side.

::: figure fig:rgpv-mate {fig=f14-rgpv-mate width=0.95}
Mates. Left: the mate $f^* \colon Y^* \to X^*$ of $f \colon X \to Y$. The strand of $Y^*$ comes from above, turns up at $\operatorname{ev}$, goes up through the box $f$ and turns down at $\operatorname{coev}$. Right: the mate of $g f$ is $f^* g^*$. The strand between $f$ and $g$ has two more turns, and it can be pulled straight.
:::

::: proof
*Part 1.* By @thm:rgpv-dual-adjunction $k \mapsto \operatorname{ev}_X \circ (k \otimes 1_X)$ is a bijection from $\operatorname{Hom}(Y^*, X^*)$ to $\operatorname{Hom}(Y^* \otimes X, I)$, with the inverse $h \mapsto (h \otimes 1_{X^*}) \circ (1_{Y^*} \otimes \operatorname{coev}_X)$. By @eq:rgpv-mate $f^*$ is the image of $h = \operatorname{ev}_Y \circ (1_{Y^*} \otimes f)$ under this inverse. So it is the only solution of the first equation. For the second equation we put @eq:rgpv-mate into the left side and move $\operatorname{coev}_X$ and $f$ above $\operatorname{coev}_Y$. This gives
$$ (1_Y \otimes \operatorname{ev}_Y \otimes 1_{X^*}) \circ (\operatorname{coev}_Y \otimes 1_Y \otimes 1_{X^*}) \circ (f \otimes 1_{X^*}) \circ \operatorname{coev}_X = (f \otimes 1_{X^*}) \circ \operatorname{coev}_X . $$

*Part 2.* The map is the composite of $f \mapsto \operatorname{ev}_Y \circ (1_{Y^*} \otimes f)$, which is the inverse in @eq:rgpv-bend-left for the dual $Y^*$ with $B = X$ and $C = I$, and of the bijection of part 1. The mate of $1_X$ is the second zigzag. For the composite we use the first equation of @eq:rgpv-slide twice:
$$ \operatorname{ev}_X \circ (f^* g^* \otimes 1_X) = \operatorname{ev}_Y \circ (g^* \otimes f) = \operatorname{ev}_Z \circ (1_{Z^*} \otimes g f) . $$
Since $(gf)^*$ is the only solution of this equation, $(gf)^* = f^* g^*$.

*Part 3.* The arcs in @eq:rgpv-dual-tensor are nested, with $X$ outside in $\operatorname{coev}_{X \otimes Y}$ and $Y$ outside in $\operatorname{ev}_{X \otimes Y}$. In the first zigzag we move $\operatorname{ev}_X$ above $\operatorname{coev}_Y$ and get
$$ \bigl( 1_X \otimes (1_Y \otimes \operatorname{ev}_Y)(\operatorname{coev}_Y \otimes 1_Y) \bigr) \circ \bigl( (1_X \otimes \operatorname{ev}_X)(\operatorname{coev}_X \otimes 1_X) \otimes 1_Y \bigr) = 1_X \otimes 1_Y . $$
The same move in the second zigzag straightens first the strand of $X^*$ and then that of $Y^*$. For the morphisms, @eq:rgpv-slide for $f$ inside and for $g$ outside gives $\operatorname{ev}_{X \otimes Y} \circ (g^* \otimes f^* \otimes 1_{X \otimes Y}) = \operatorname{ev}_{X' \otimes Y'} \circ (1 \otimes f \otimes g)$. By part 1 for $f \otimes g$, the claim follows.
:::

For $\mathsf{Vect}_K$ and dual bases the matrix of $f^*$ is the transpose of that of $f$. The order of the product changes in $(gf)^* = f^* g^*$ and also in $(X \otimes Y)^* \cong Y^* \otimes X^*$.

## Functors keep duals

::: proposition prop:rgpv-functor-dual (Strong monoidal functors keep duals)
Let $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ be a strong monoidal functor, and let $X$ have a left dual. Then $F(X^*)$ is a left dual of $F(X)$ with
$$ \operatorname{ev}^F_X = \varphi_0^{-1} \circ F(\operatorname{ev}_X) \circ \varphi_{X^*, X} , \qquad \operatorname{coev}^F_X = \varphi_{X, X^*}^{-1} \circ F(\operatorname{coev}_X) \circ \varphi_0 . $$ {#eq:rgpv-functor-dual}
:::

::: proof
By @eq:mnct-lax-assoc both ways to join three factors give the same isomorphism
$$ \varphi_3 = \varphi_{X \otimes X^*, X} \circ (\varphi_{X, X^*} \otimes 1) = \varphi_{X, X^* \otimes X} \circ (1 \otimes \varphi_{X^*, X}) \colon F(X) \otimes F(X^*) \otimes F(X) \to F(X \otimes X^* \otimes X) . $$
Since $\varphi$ is natural and compatible with units by @eq:mnct-lax-unit, the first form gives $\varphi_3 \circ (\operatorname{coev}^F_X \otimes 1) = F(\operatorname{coev}_X \otimes 1_X)$. In the same way the second form gives $1 \otimes \operatorname{ev}^F_X = F(1_X \otimes \operatorname{ev}_X) \circ \varphi_3$. So
$$ (1 \otimes \operatorname{ev}^F_X) \circ (\operatorname{coev}^F_X \otimes 1) = F(1_X \otimes \operatorname{ev}_X) \circ \varphi_3 \circ \varphi_3^{-1} \circ F(\operatorname{coev}_X \otimes 1_X) = F(1_X) = 1_{F(X)} . $$
The second zigzag is similar.
:::

::: definition def:rgpv-rigid (Rigid category)
A **rigid category** is a monoidal category in which each object has a left dual and a right dual. An object $X$ of a monoidal category is an **invertible object** if there is an object $Y$ with $X \otimes Y \cong I$ and $Y \otimes X \cong I$.
:::

An invertible object has $Y$ as its left and its right dual (@exr:rgpv-invertible). In a rigid category $X$ is a right dual of $X^*$ by definition, so ${}^*(X^*) \cong X \cong ({}^*X)^*$. But $X^{**}$ need not be isomorphic to $X$.

::: check chk:rgpv-duals
1. Let $f \colon X \to Y$ be an isomorphism between objects with left duals. What is the inverse of $f^*$?
2. Which of the four functors $X \otimes -$, $- \otimes X$, $X^* \otimes -$ and $- \otimes X^*$ have a left adjoint if $X$ has a left dual?
3. The powers of an object with a left dual have left duals. What are $\operatorname{ev}$ and $\operatorname{coev}$ for $X \otimes X$ as pictures?
:::
