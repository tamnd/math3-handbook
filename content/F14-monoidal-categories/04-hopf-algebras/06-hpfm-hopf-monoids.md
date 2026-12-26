---
title: Hopf monoids
---

The axioms of a Hopf algebra are pictures. They use $\otimes$, the unit object and one crossing. So we can read them in any symmetric monoidal category. What do they say in sets?

## The definition

::: definition def:hpfm-hopf-monoid (Hopf monoid)
Let $\mathcal{C}$ be a symmetric monoidal category with the symmetry $\sigma$. A **Hopf monoid** in $\mathcal{C}$ is an object $H$ with a monoid structure $(\mu, \eta)$, a comonoid structure $(\Delta, \varepsilon)$ and a morphism $S \colon H \to H$ such that
$$ \Delta \circ \mu = (\mu \otimes \mu) \circ (1 \otimes \sigma \otimes 1) \circ (\Delta \otimes \Delta) , \quad \Delta \circ \eta = \eta \otimes \eta , \quad \varepsilon \circ \mu = \varepsilon \otimes \varepsilon , \quad \varepsilon \circ \eta = 1_I , $$ {#eq:hpfm-bimonoid}
$$ \mu \circ (S \otimes 1) \circ \Delta = \eta \circ \varepsilon = \mu \circ (1 \otimes S) \circ \Delta . $$ {#eq:hpfm-hopf-monoid}
:::

A Hopf monoid in vector spaces is a Hopf algebra. The convolution monoid of @prop:hpfm-convolution exists in each monoidal category. So the proof of @thm:hpfm-antipode, written with pictures, holds for each Hopf monoid.

::: proposition prop:hpfm-set-hopf (Hopf monoids in sets are groups)
Let $\mathcal{C}$ be a category with finite products, with $\otimes = \times$ and $I = 1$. A Hopf monoid in $\mathcal{C}$ is the same as a monoid object $H$ with a morphism $S \colon H \to H$ such that
$$ \mu \circ (S, 1_H) = \eta \circ \varepsilon = \mu \circ (1_H, S) \colon H \to H . $$
For $\mathcal{C} = \mathsf{Set}$ these are the groups.
:::

::: proof
By @prop:hpfm-set-comonoid the object $H$ has one comonoid structure, with the diagonal $\Delta$, and each morphism is a morphism of comonoids. The object $H \times H$ also has only one, so $(1 \otimes \sigma \otimes 1) \circ (\Delta \otimes \Delta)$ is its diagonal. So $\mu$ and $\eta$ are morphisms of comonoids, and these are the four equations @eq:hpfm-bimonoid. They hold for each monoid object. Since $(S \times 1) \circ \Delta = (S, 1_H)$, the axiom @eq:hpfm-hopf-monoid is the displayed one. In sets it reads $S(h) h = 1 = h S(h)$.
:::

A monoid object with such an $S$ is called a *group object*. In topological spaces the group objects are the topological groups. The proposition explains the step from groups to Hopf algebras. In sets each object can be copied in one way, so nobody writes $\Delta$. In vector spaces there is no such copying, and $\Delta$ becomes part of the data.

The axioms do not change if we turn all pictures upside down. So a Hopf monoid in $\mathcal{C}$ is also one in $\mathcal{C}^{\mathrm{op}}$, with the roles of $\mu, \eta$ and $\Delta, \varepsilon$ exchanged. @sec:hpfm-frobenius uses this for dual spaces.

## The antipode as an inverse map

To check that a finite monoid is a group, you can look at its table: each row must be a permutation. In one map this is $(x, y) \mapsto (x, xy)$. For a group it is a bijection of $G \times G$, a shear, and @fig:hpfm-shear shows it for $\mathbb{Z}/5$.

::: figure fig:hpfm-shear {fig=f14-hpfm-shear width=0.95}
The map $(x, y) \mapsto (x, x + y)$ on $\mathbb{Z}/5 \times \mathbb{Z}/5$. Column $x$ is moved up by $x$ steps, and what leaves at the top comes back at the bottom. The colours mark the rows of the left square.
:::

::: theorem thm:hpfm-shear (Hopf means that the shear is bijective)
Let $H$ be a bialgebra, and let
$$ \beta \colon H \otimes H \to H \otimes H , \qquad \beta(x \otimes y) = \sum x_1 \otimes x_2 y . $$ {#eq:hpfm-shear}
Then $H$ is a Hopf algebra exactly if $\beta$ is bijective. In this case $\beta^{-1}(x \otimes y) = \sum x_1 \otimes S(x_2) y$ and $S(x) = (\varepsilon \otimes 1)(\beta^{-1}(x \otimes 1))$.
:::

::: proof
*From $S$ to $\beta^{-1}$.* Let $\gamma(x \otimes y) = \sum x_1 \otimes S(x_2) y$. Then
$$ \beta(\gamma(x \otimes y)) = \sum x_1 \otimes x_2 S(x_3) y = \sum x_1 \otimes \varepsilon(x_2) y = x \otimes y , $$
and $\gamma(\beta(x \otimes y)) = \sum x_1 \otimes S(x_2) x_3 y = x \otimes y$ in the same way. So $\beta$ is bijective.

*From $\beta^{-1}$ to $S$.* Let $\beta$ have the inverse $\gamma$. The plan: two properties of $\beta$ pass to $\gamma$, and they force $\gamma$ to have the form above for some $S$. Then we read off the axiom.

The map $\beta$ respects the product with $z$ on the right side of the second factor: $\beta(x \otimes yz) = \beta(x \otimes y)(1 \otimes z)$. It also respects $\Delta$ on the first factor. By coassociativity both sides of the following equation send $x \otimes y$ to $\sum x_1 \otimes x_2 \otimes x_3 y$:
$$ (\Delta \otimes 1) \circ \beta = (1 \otimes \beta) \circ (\Delta \otimes 1) . $$
Compose the two properties with $\gamma$ on both sides. We get $\gamma(x \otimes yz) = \gamma(x \otimes y)(1 \otimes z)$ and
$$ (\Delta \otimes 1) \circ \gamma = (1 \otimes \gamma) \circ (\Delta \otimes 1) . $$ {#eq:hpfm-shear-colinear}
Let $S(x) = (\varepsilon \otimes 1)(\gamma(x \otimes 1))$. Apply $1 \otimes \varepsilon \otimes 1$ to @eq:hpfm-shear-colinear at $x \otimes 1$. The left side becomes $\gamma(x \otimes 1)$ by the counit law. The right side becomes $\sum x_1 \otimes S(x_2)$. With the first property,
$$ \gamma(x \otimes y) = \sum x_1 \otimes S(x_2) y . $$
Now $\beta(\gamma(x \otimes 1)) = x \otimes 1$ says $\sum x_1 \otimes x_2 S(x_3) = x \otimes 1$. Apply $\varepsilon \otimes 1$ to get $\sum x_1 S(x_2) = \varepsilon(x) 1$. In the same way $\gamma(\beta(x \otimes 1)) = x \otimes 1$ gives $\sum S(x_1) x_2 = \varepsilon(x) 1$. So $S$ is an antipode.
:::

::: example ex:hpfm-shear (Two coproducts on one algebra)
1. Let $x$ be primitive in $K[x]$. In $K[x] \otimes K[x] \cong K[x, y]$ the map $\beta$ sends $f(x, y)$ to $f(x + y, y)$. This is a change of variables with the inverse $f(x, y) \mapsto f(x - y, y)$. So $\beta$ is bijective.
2. Let $x$ be group-like in $K[x]$. Then $\beta(x^m \otimes x^n) = x^m \otimes x^{m + n}$. The element $x \otimes 1$ is not in the image, and there is no antipode.
:::

The theorem does not mention $S$ in its condition. So it is a test for a bialgebra whose antipode is not known. For a finite-dimensional $H$ the map $\beta$ is a square matrix, and the test is a determinant. The proof uses only the axioms, so it holds in each symmetric monoidal category, with "isomorphism" in place of "bijective".

::: check chk:hpfm-hopf-monoids
1. Where does the proof of @prop:hpfm-set-hopf use that $\otimes$ is the product?
2. For $H = K[G]$ write $\beta$ and $\beta^{-1}$ on the basis.
3. For the monoid $M = \{0, 1\}$ with multiplication, find two different basis vectors of $K[M] \otimes K[M]$ with the same image under $\beta$.
:::
