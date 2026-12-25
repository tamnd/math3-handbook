---
title: The unit
---

In the category of sets, $\lambda_1$ and $\rho_1$ are both the map $1 \times 1 \to 1$. For vector spaces, $\lambda_K$ and $\rho_K$ are both the map $K \otimes K \to K$, $c \otimes d \mapsto cd$. In sets we can also compare two maps $(1 \times A) \times B \to A \times B$. We can remove the point from $1 \times A$ at once, or move the brackets first and then remove it from $1 \times (A \times B)$:
$$ ((\ast, a), b) \mapsto (a, b) , \qquad ((\ast, a), b) \mapsto (\ast, (a, b)) \mapsto (a, b) . $$
The results agree. The definition of a monoidal category has no axiom about this. Do we have to add one, or does it follow?

## The unit forgets nothing

A proof about units needs a way to remove an extra factor $I$. The next lemma gives it.

::: lemma lem:mnct-cancel (Cancellation of the unit)
Let $f, g \colon A \to B$ be morphisms of a monoidal category.

1. If $1_I \otimes f = 1_I \otimes g$, then $f = g$.
2. If $f \otimes 1_I = g \otimes 1_I$, then $f = g$.

So the functors $I \otimes -$ and $- \otimes I$ are faithful.
:::

::: proof
The naturality of $\lambda$ says $f \circ \lambda_A = \lambda_B \circ (1_I \otimes f)$. Since $\lambda_A$ is an isomorphism, $f = \lambda_B \circ (1_I \otimes f) \circ \lambda_A^{-1}$. So $1_I \otimes f$ determines $f$. For part 2 use $\rho$ in the same way.
:::

For an object $X$ in the place of $I$ this is false. In the category of $K$-spaces take $X = 0$. Then $1_X \otimes f = 0$ for all $f$.

## Kelly's theorem

::: theorem thm:mnct-kelly (Kelly's theorem on the unit)
Let $A$ and $B$ be objects of a monoidal category. Then
$$ \lambda_{A \otimes B} \circ \alpha_{I, A, B} = \lambda_A \otimes 1_B , $$ {#eq:mnct-kelly-left}
$$ \rho_{A \otimes B} = (1_A \otimes \rho_B) \circ \alpha_{A, B, I} , $$ {#eq:mnct-kelly-right}
$$ \lambda_I = \rho_I . $$ {#eq:mnct-kelly-unit}
:::

The triangle removes a unit from the middle, and @eq:mnct-kelly-left removes a unit from the left end. The plan is to bring the unit into the middle: we multiply by one more object $X$ on the left and use the pentagon for $X, I, A, B$. This proves @eq:mnct-kelly-left with $1_X \otimes -$ in front of both sides, as @fig:mnct-kelly shows. Then we take $X = I$ and cancel. The second equation is the mirror image, and the third follows from the first.

::: figure fig:mnct-kelly {fig=f14-mnct-kelly width=0.95}
The proof of the first equation of Kelly's theorem. The outer arrows form the pentagon for $X$, $I$, $A$ and $B$, written $XA$ for $X \otimes A$. The two objects inside have no unit, and each arrow from the pentagon to one of them removes it. The two triangles marked "triangle" are the triangle axiom, the two faces marked "nat" are naturality of $\alpha$. The face with the question mark is the only one left, so it commutes too. It is $1_X \otimes -$ applied to the first equation of the theorem.
:::

::: proof
*The first equation.* Let $X$ be any object. The pentagon for $X, I, A, B$ is
$$ (1_X \otimes \alpha_{I, A, B}) \circ \alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B) = \alpha_{X, I, A \otimes B} \circ \alpha_{X \otimes I, A, B} . $$ {#eq:mnct-kelly-pentagon}
We compose both sides with $1_X \otimes \lambda_{A \otimes B}$. On the right-hand side we compute
$$ \begin{aligned} (1_X \otimes \lambda_{A \otimes B}) \circ \alpha_{X, I, A \otimes B} \circ \alpha_{X \otimes I, A, B} &= (\rho_X \otimes 1_{A \otimes B}) \circ \alpha_{X \otimes I, A, B} \\ &= \alpha_{X, A, B} \circ ((\rho_X \otimes 1_A) \otimes 1_B) \\ &= \alpha_{X, A, B} \circ ((1_X \otimes \lambda_A) \otimes 1_B) \circ (\alpha_{X, I, A} \otimes 1_B) \\ &= (1_X \otimes (\lambda_A \otimes 1_B)) \circ \alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B) . \end{aligned} $$
The first step is the triangle for $X$ and $A \otimes B$. The second step is the naturality of $\alpha$ for $\rho_X$, $1_A$ and $1_B$, with $1_{A \otimes B} = 1_A \otimes 1_B$. The third step is the triangle for $X$ and $A$, multiplied by $1_B$. The last step is the naturality of $\alpha$ for $1_X$, $\lambda_A$ and $1_B$.

Both sides of the new equation now end with the isomorphism $\alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B)$ on the right. We cancel it and get
$$ 1_X \otimes (\lambda_{A \otimes B} \circ \alpha_{I, A, B}) = 1_X \otimes (\lambda_A \otimes 1_B) . $$
This holds for each $X$. For $X = I$, part 1 of @lem:mnct-cancel gives @eq:mnct-kelly-left.

*The second equation.* The pentagon for $A, B, I, X$ is
$$ (1_A \otimes \alpha_{B, I, X}) \circ \alpha_{A, B \otimes I, X} \circ (\alpha_{A, B, I} \otimes 1_X) = \alpha_{A, B, I \otimes X} \circ \alpha_{A \otimes B, I, X} . $$
We compose both sides with $1_A \otimes (1_B \otimes \lambda_X)$. On the right-hand side, naturality of $\alpha$ and the triangle for $A \otimes B$ and $X$ give
$$ \alpha_{A, B, X} \circ (1_{A \otimes B} \otimes \lambda_X) \circ \alpha_{A \otimes B, I, X} = \alpha_{A, B, X} \circ (\rho_{A \otimes B} \otimes 1_X) . $$
On the left-hand side, the triangle for $B$ and $X$ and then naturality of $\alpha$ give
$$ (1_A \otimes (\rho_B \otimes 1_X)) \circ \alpha_{A, B \otimes I, X} \circ (\alpha_{A, B, I} \otimes 1_X) = \alpha_{A, B, X} \circ \bigl( ((1_A \otimes \rho_B) \circ \alpha_{A, B, I}) \otimes 1_X \bigr) . $$
We cancel $\alpha_{A, B, X}$ on the left, take $X = I$ and use part 2 of @lem:mnct-cancel. This is @eq:mnct-kelly-right.

*The third equation.* The naturality of $\lambda$ for the morphism $\lambda_I \colon I \otimes I \to I$ says $\lambda_I \circ \lambda_{I \otimes I} = \lambda_I \circ (1_I \otimes \lambda_I)$. Since $\lambda_I$ is an isomorphism, $\lambda_{I \otimes I} = 1_I \otimes \lambda_I$. Now use @eq:mnct-kelly-left with $A = B = I$, and then the triangle:
$$ \lambda_I \otimes 1_I = \lambda_{I \otimes I} \circ \alpha_{I, I, I} = (1_I \otimes \lambda_I) \circ \alpha_{I, I, I} = \rho_I \otimes 1_I . $$
By part 2 of @lem:mnct-cancel, $\lambda_I = \rho_I$.
:::

Mac Lane's first list of axioms contained these three equations [@maclane1963natural]. Kelly showed that they follow from the other two [@kelly1964]. For us this means less work: a new example needs a check of the pentagon and of the triangle, and nothing else.

*A pitfall.* The equation $\lambda_I = \rho_I$ compares two maps $I \otimes I \to I$. For another object $A$, the maps $\lambda_A \colon I \otimes A \to A$ and $\rho_A \colon A \otimes I \to A$ start at different objects, so the equation $\lambda_A = \rho_A$ has no meaning.

## How many units are there?

A monoid has only one neutral element, because $e = e e' = e'$ for two of them. For a monoidal category the same argument gives an isomorphism $I \cong I \otimes I' \cong I'$. How many isomorphisms of this kind are there?

::: proposition prop:mnct-unit-unique (The unit is unique)
Let $\mathcal{C}$ be a category with a functor $\otimes$ and an associator $\alpha$. Suppose that $(I, \lambda, \rho)$ and $(I', \lambda', \rho')$ both make it a monoidal category. Then there is exactly one morphism $u \colon I \to I'$ with $\lambda'_A \circ (u \otimes 1_A) = \lambda_A$ for all $A$. It is an isomorphism, and it also satisfies $\rho'_A \circ (1_A \otimes u) = \rho_A$ for all $A$.
:::

::: proof
*Uniqueness.* For $A = I$ the condition says $u \otimes 1_I = \lambda_I'^{-1} \circ \lambda_I$. By @lem:mnct-cancel there is at most one such $u$.

*Existence.* Let $u = \lambda_{I'} \circ \rho_I'^{-1} \colon I \to I \otimes I' \to I'$. It is an isomorphism. The condition on $u$ is equivalent to $\lambda'_A \circ (\lambda_{I'} \otimes 1_A) = \lambda_A \circ (\rho'_I \otimes 1_A)$, an equation of maps $(I \otimes I') \otimes A \to A$. It holds since
$$ \begin{aligned} \lambda'_A \circ (\lambda_{I'} \otimes 1_A) &= \lambda'_A \circ \lambda_{I' \otimes A} \circ \alpha_{I, I', A} \\ &= \lambda_A \circ (1_I \otimes \lambda'_A) \circ \alpha_{I, I', A} = \lambda_A \circ (\rho'_I \otimes 1_A) . \end{aligned} $$
The steps are @eq:mnct-kelly-left for the unit $I$, the naturality of $\lambda$ for $\lambda'_A$, and the triangle for the unit $I'$.

The second condition is equivalent to $\rho'_A \circ (1_A \otimes \lambda_{I'}) = \rho_A \circ (1_A \otimes \rho'_I)$ on $A \otimes (I \otimes I')$. We compose with the isomorphism $\alpha_{A, I, I'}$. The left-hand side becomes $\rho'_A \circ (\rho_A \otimes 1_{I'})$ by the triangle for $I$. The right-hand side becomes $\rho_A \circ \rho'_{A \otimes I}$ by @eq:mnct-kelly-right for the unit $I'$. These are equal by the naturality of $\rho'$ for $\rho_A$.
:::

There can be many isomorphisms $I \to I'$, as there are many isomorphisms $K \to K$. Only one of them respects $\lambda$.

::: check chk:mnct-unit
1. In the proof of @eq:mnct-kelly-left, where do we use that $\alpha$ is an isomorphism?
2. For a set $I' = \{0\}$ with one element, what is the map $u$ of @prop:mnct-unit-unique from $I = \{\ast\}$ to $I'$?
3. Let $I = K$ with the usual maps, and let $I' = K$ with $\lambda'(c \otimes v) = 2cv$ and $\rho'(v \otimes c) = 2cv$, where $2 \neq 0$ in $K$. Check the triangle for $I'$, and find $u$.
:::
