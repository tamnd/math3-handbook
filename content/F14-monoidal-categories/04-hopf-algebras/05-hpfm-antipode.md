---
title: The antipode
---

A bialgebra has the parts of a monoid. What replaces the inverse $g \mapsto g^{-1}$ of a group? On $K[G]$ let $S$ be the linear map with $S(g) = g^{-1}$. The left side of $g^{-1} g = 1$ is not linear in $g$, since $g$ occurs twice. But $\Delta(g) = g \otimes g$ supplies the two copies. So we can write it as an equation of linear maps: first $\Delta$, then $S \otimes 1$, then $\mu$.

## The definition

For a bialgebra $H$ the space $\operatorname{Hom}(H, H)$ is an algebra under convolution (@prop:hpfm-convolution). Its unit is $\eta \circ \varepsilon$ and not the identity map $1_H$.

::: definition def:hpfm-hopf-algebra (Hopf algebra)
A **Hopf algebra** is a bialgebra $H$ in which $1_H$ has an inverse $S \colon H \to H$ under convolution. The map $S$ is the **antipode of a Hopf algebra** $H$. So $S$ is linear and for all $x \in H$
$$ \sum S(x_1) x_2 = \varepsilon(x) 1 = \sum x_1 S(x_2) . $$ {#eq:hpfm-antipode}
:::

In @fig:hpfm-antipode the strand of $x$ splits, and its two parts meet again after $S$ has acted on one of them.

::: figure fig:hpfm-antipode {fig=f14-hpfm-antipode width=0.95}
The axiom of the antipode. Split, apply $S$ to one of the two strands, and multiply. The result is the counit followed by the unit, so the strand is cut.
:::

To test a map $S$ it is enough to look at generators.

::: lemma lem:hpfm-generators (Testing on generators)
Let $H$ be a bialgebra and let $S \colon H \to H$ be linear with $S(1) = 1$ and $S(xy) = S(y) S(x)$. If @eq:hpfm-antipode holds on a set that generates $H$ as an algebra, then it holds on $H$.
:::

::: proof
The elements $x$ with @eq:hpfm-antipode form a subspace that contains 1. If $x$ and $y$ are in it, then so is $xy$, since
$$ \sum S(x_1 y_1) x_2 y_2 = \sum S(y_1) S(x_1) x_2 y_2 = \varepsilon(x) \sum S(y_1) y_2 = \varepsilon(x) \varepsilon(y) 1 , $$
and the second equation is the same. So the subspace is a subalgebra, and it contains the generators.
:::

::: example ex:hpfm-antipodes (Four antipodes)
1. *Group algebras.* On $K[G]$ the map $S(g) = g^{-1}$ satisfies @eq:hpfm-antipode on the basis $G$.
2. *Functions.* For a finite group $G$ the bialgebra $K^G$ of @ex:hpfm-bialgebras has $S(f)(g) = f(g^{-1})$. The map $f \mapsto \sum S(f_1) f_2$ sends $f$ to the function $g \mapsto f(g^{-1} g) = f(1)$.
3. *Polynomials.* On $K[x]$ with $x$ primitive, let $S(f)(x) = f(-x)$. For the generator, $S(x) \cdot 1 + S(1) \cdot x = -x + x = 0 = \varepsilon(x)$.
4. *Laurent polynomials.* The algebra $K[x, x^{-1}]$ is $K[\mathbb{Z}]$ with $x$ as the generator of $\mathbb{Z}$. So $\Delta(x) = x \otimes x$ and $S(x) = x^{-1}$, and the antipode sends $3x^2 - x^{-1}$ to $3x^{-2} - x$.
:::

## What follows from the axiom

In a group $(gh)^{-1} = h^{-1} g^{-1}$ and $(g^{-1})^{-1} = g$. The first law holds in each Hopf algebra. The second one needs a condition, and @sec:hpfm-taft shows that it can fail.

::: theorem thm:hpfm-antipode (Properties of the antipode)
Let $H$ be a Hopf algebra with the antipode $S$.

1. $S$ is the only linear map with @eq:hpfm-antipode.
2. $S(xy) = S(y) S(x)$ and $S(1) = 1$.
3. $\Delta(S(x)) = \sum S(x_2) \otimes S(x_1)$ and $\varepsilon(S(x)) = \varepsilon(x)$.
4. If $f \colon H \to H'$ is a map of bialgebras between Hopf algebras, then $f \circ S = S' \circ f$.
5. If $H$ is commutative or cocommutative, then $S \circ S = 1_H$.
:::

::: proof
All five parts use one fact on monoids. If $L * m = e$ and $m * R = e$ for the unit $e$, then $L = L * (m * R) = (L * m) * R = R$. So a left inverse and a right inverse of the same element are equal. In each part we choose a convolution monoid and two inverses in it.

*Part 1.* An inverse of $1_H$ in the monoid $\operatorname{Hom}(H, H)$ is unique.

*Part 2.* The space $H \otimes H$ is a coalgebra by @eq:hpfm-tensor-coalgebra. In $\operatorname{Hom}(H \otimes H, H)$ let $L(x \otimes y) = S(xy)$ and $R(x \otimes y) = S(y) S(x)$. Both are inverses of $\mu$, since
$$ (L * \mu)(x \otimes y) = \sum S(x_1 y_1) x_2 y_2 = \sum S((xy)_1) (xy)_2 = \varepsilon(xy) 1 = \varepsilon(x) \varepsilon(y) 1 , $$
$$ (\mu * R)(x \otimes y) = \sum x_1 y_1 S(y_2) S(x_2) = \sum x_1 \varepsilon(y) S(x_2) = \varepsilon(x) \varepsilon(y) 1 . $$
The right sides are the unit of $\operatorname{Hom}(H \otimes H, H)$, so $L = R$. The axiom at $x = 1$ says $S(1) \cdot 1 = 1$.

*Part 3.* In $\operatorname{Hom}(H, H \otimes H)$ let $L(x) = \Delta(S(x))$ and $R(x) = \sum S(x_2) \otimes S(x_1)$. Both are inverses of $\Delta$. Since $\Delta$ is a homomorphism, $(L * \Delta)(x) = \Delta\bigl( \sum S(x_1) x_2 \bigr) = \varepsilon(x) \, 1 \otimes 1$. In the other product four factors occur, and we first use the axiom for the two in the middle:
$$ (\Delta * R)(x) = \sum x_1 S(x_4) \otimes x_2 S(x_3) = \sum x_1 S(x_3) \otimes \varepsilon(x_2) 1 = \sum x_1 S(x_2) \otimes 1 = \varepsilon(x) \, 1 \otimes 1 . $$
So $L = R$. For the counit apply $\varepsilon$ to $\sum S(x_1) x_2 = \varepsilon(x) 1$. The left side is $\varepsilon\bigl( S\bigl( \sum x_1 \varepsilon(x_2) \bigr) \bigr) = \varepsilon(S(x))$.

*Part 4.* In $\operatorname{Hom}(H, H')$ both maps are inverses of $f$. By @prop:hpfm-convolution, $(f \circ S) * f = f \circ (S * 1_H)$ and $f * (S' \circ f) = (1_{H'} * S') \circ f$, and both are the unit.

*Part 5.* Let $H$ be commutative. Then $S$ is a homomorphism of algebras by part 2. So $S * (S \circ S) = S \circ (1_H * S)$ is the unit of $\operatorname{Hom}(H, H)$. Let $H$ be cocommutative. Then $S$ is a morphism of coalgebras by part 3, and $S * (S \circ S) = (1_H * S) \circ S$ is the unit again. In both cases $S \circ S$ is a right inverse of $S$. The map $1_H$ is a left inverse of $S$. So $S \circ S = 1_H$.
:::

Part 1 says that a bialgebra is a Hopf algebra or it is not. The antipode is a property and not a choice, like inverses in a monoid. For monoid algebras the two properties are the same.

::: proposition prop:hpfm-monoid-algebra (Which monoid algebras are Hopf algebras)
Let $M$ be a monoid. The bialgebra $K[M]$ is a Hopf algebra exactly if $M$ is a group.
:::

::: proof
If $M$ is a group, then use @ex:hpfm-antipodes. Conversely let $S$ be an antipode and $m \in M$. The axiom at $m$ is $S(m) m = 1 = m S(m)$. By part 3 of @thm:hpfm-antipode, $\Delta(S(m)) = S(m) \otimes S(m)$ and $\varepsilon(S(m)) = 1$. So $S(m)$ is group-like, and by @prop:hpfm-grouplike it is an element of $M$. Hence $m$ has an inverse in $M$.
:::

The argument shows more. In each Hopf algebra the monoid $G(H)$ is a group, with $g^{-1} = S(g)$. For a primitive $x$ the axiom gives $S(x) + x = 0$. So $S$ is the inverse on group-like elements and the negative on primitive elements.

For $M = \mathbb{N}$ the algebra $K[M]$ is $K[x]$ with $\Delta(x) = x \otimes x$. It has no antipode, since $x$ has no inverse. The same algebra with $x$ primitive has one. So the coproduct matters.

::: check chk:hpfm-antipode
1. What is $S$ on the tensor algebra $T(V)$, on a product $v w$ of two vectors?
2. Which part of @thm:hpfm-antipode shows that the group algebra of a group that is not abelian has $S \circ S = 1$?
3. Compute $\sum S(x_1) x_2 S(x_3)$ in a Hopf algebra.
:::
