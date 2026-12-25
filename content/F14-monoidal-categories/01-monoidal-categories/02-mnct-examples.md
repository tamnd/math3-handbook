---
title: The definition and its examples
---

F6 has the definition that we need. This section recalls it and then goes through eleven examples. Four of them have a proof in F6. Three of the others come back again and again in this volume: bimodules, representations and graded spaces.

## The definition

A monoidal category (@def:mcc-monoidal) is a category $\mathcal{C}$ with a functor $\otimes \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$, a unit object $I$ and natural isomorphisms
$$ \alpha_{A, B, C} \colon (A \otimes B) \otimes C \to A \otimes (B \otimes C) , \qquad \lambda_A \colon I \otimes A \to A , \qquad \rho_A \colon A \otimes I \to A . $$
The associator $\alpha$ and the unit maps $\lambda$ and $\rho$ satisfy two equations. The pentagon @eq:mcc-pentagon compares the two routes from $((A \otimes B) \otimes C) \otimes D$ to $A \otimes (B \otimes (C \otimes D))$. The triangle @eq:mcc-triangle says
$$ (1_A \otimes \lambda_B) \circ \alpha_{A, I, B} = \rho_A \otimes 1_B . $$

We write $1_A$ for the identity of $A$, and $1$ when the object is clear. We often write $\mathcal{C}$ for the whole list $(\mathcal{C}, \otimes, I, \alpha, \lambda, \rho)$. That $\otimes$ is a functor means that $1_A \otimes 1_B = 1_{A \otimes B}$ and
$$ (f' \circ f) \otimes (g' \circ g) = (f' \otimes g') \circ (f \otimes g) . $$ {#eq:mnct-interchange}
This is the *interchange law*. With identities in two places it gives $f \otimes g = (f \otimes 1) \circ (1 \otimes g) = (1 \otimes g) \circ (f \otimes 1)$.

## Eleven examples

The table has the first ten. In each row the maps are given on elements, and in the rows with $\otimes$ on elements that generate the space or the group.

| Category | Product | Unit | $\alpha$ | $\lambda$ and $\rho$ |
| --- | --- | --- | --- | --- |
| sets | $X \times Y$ | $\{\ast\}$ | $((x, y), z) \mapsto (x, (y, z))$ | $(\ast, x) \mapsto x$, $(x, \ast) \mapsto x$ |
| sets | $X + Y$ | $\varnothing$ | moves labels, see @ex:mnct-union | removes the label |
| $K$-spaces | $V \otimes W$ | $K$ | $(u \otimes v) \otimes w \mapsto u \otimes (v \otimes w)$ | $c \otimes v \mapsto cv$, $v \otimes c \mapsto cv$ |
| $R$-modules, $R$ commutative | $M \otimes_R N$ | $R$ | the same | the same |
| $(R, R)$-bimodules | $M \otimes_R N$ | $R$ | the same | $r \otimes m \mapsto rm$, $m \otimes r \mapsto mr$ |
| functors $\mathcal{C} \to \mathcal{C}$ | $F \circ G$ | $1_{\mathcal{C}}$ | identity | identities |
| representations of $G$ | $V \otimes W$ | $K$ | as for $K$-spaces | as for $K$-spaces |
| $G$-graded spaces | $V \otimes W$ | $K$ in degree $1$ | as for $K$-spaces | as for $K$-spaces |
| matrices | $m \cdot n$ | $1$ | identity | identities |
| relations | $X \times Y$ | $\{\ast\}$ | graph of $\alpha$ for sets | graphs of $\lambda$, $\rho$ for sets |

The eleventh is small. Each monoid $M$ is a monoidal category whose objects are the elements of $M$ and whose morphisms are identities only. The product of objects is the product of $M$. Here $\alpha$, $\lambda$ and $\rho$ must be identities, so the pentagon and the triangle say nothing. A monoidal category in which these three maps are identities is called strict.

F6 checks the rows with sets, spaces, functors and matrices (@sec:mcc-monoidal). We look at the others.

::: example ex:mnct-union (The unit maps of the disjoint union)
Let $X + Y$ be the set of the pairs $(0, x)$ with $x \in X$ and $(1, y)$ with $y \in Y$. The associator $(X + Y) + Z \to X + (Y + Z)$ is
$$ (0, (0, x)) \mapsto (0, x) , \qquad (0, (1, y)) \mapsto (1, (0, y)) , \qquad (1, z) \mapsto (1, (1, z)) . $$
The unit is the empty set. The set $\varnothing + X$ has the elements $(1, x)$ only, and $\lambda_X(1, x) = x$. The set $X + \varnothing$ has the elements $(0, x)$, and $\rho_X(0, x) = x$. For the triangle we follow the elements of $(X + \varnothing) + Y$. Under $\alpha$ and then $1_X + \lambda_Y$,
$$ (0, (0, x)) \mapsto (0, x) \mapsto (0, x) , \qquad (1, y) \mapsto (1, (1, y)) \mapsto (1, y) , $$
and $\rho_X + 1_Y$ has the same values. In the pentagon both routes send an element $x$, $y$, $z$ or $t$ of the four sets to the same element with the labels of $X + (Y + (Z + T))$.
:::

*Bimodules.* Let $R$ be a ring. For $(R, R)$-bimodules $M$ and $N$ the group $M \otimes_R N$ is a bimodule with $r(m \otimes n)s = rm \otimes ns$ (@prop:tnsm-bimodule). The associator exists for the following reason. Fix $p \in P$. The map $(m, n) \mapsto m \otimes (n \otimes p)$ is additive in $m$ and in $n$, and it sends $(mr, n)$ and $(m, rn)$ to the same element. So it gives a homomorphism $M \otimes_R N \to M \otimes_R (N \otimes_R P)$ (@thm:tnsm-universal). It is additive in $p$, and it takes $(t r, p)$ and $(t, rp)$ to the same element for $t = m \otimes n$, since $nr \otimes p = n \otimes rp$. By the same theorem we get $\alpha$ on $(M \otimes_R N) \otimes_R P$. The inverse is built in the same way. The pentagon and the triangle are equations between homomorphisms, and it is enough to check them on elements such as $(m \otimes r) \otimes n$. There the triangle reads $m \otimes rn = mr \otimes n$. For a commutative ring $R$, each $R$-module is a bimodule with $mr = rm$, so this covers the row of $R$-modules too. The order of the factors matters now: for bimodules in general $M \otimes_R N$ and $N \otimes_R M$ are not isomorphic.

*Relations.* The category $\mathsf{Rel}$ has sets as objects, and a morphism $X \to Y$ is a subset $S \subseteq X \times Y$. The composite of $S \subseteq X \times Y$ and $T \subseteq Y \times Z$ is the set of the pairs $(x, z)$ for which some $y$ has $(x, y) \in S$ and $(y, z) \in T$. A map is a relation through its graph. For $S \subseteq X \times Y$ and $S' \subseteq X' \times Y'$ let $S \otimes S'$ be the set of the pairs $((x, x'), (y, y'))$ with $(x, y) \in S$ and $(x', y') \in S'$. The interchange law holds, since a pair of middle elements $y$ and $y'$ is the same as one middle element $(y, y')$. The pentagon and the triangle hold, since they hold for the graphs of maps. The object $X \times Y$ is not a product of $X$ and $Y$ in the sense of limits here: the product of $X$ and $Y$ in $\mathsf{Rel}$ is $X + Y$.

## Representations

Now we add a group. Let $G$ be a group and $K$ a field. We recall representations from A8, but allow $G$ to be infinite.

::: definition def:mnct-rep (The category of representations)
Let $G$ be a group and $K$ a field. The category $\operatorname{Rep}_K(G)$ has as objects the finite-dimensional representations of $G$ over $K$. A morphism $f \colon V \to W$ is a linear map with $f(gv) = g f(v)$ for all $g \in G$ and $v \in V$. The product $V \otimes W$ is the tensor product of the spaces with
$$ g(v \otimes w) = gv \otimes gw , $$
and the unit object is $K$ with $gc = c$ for all $g \in G$ and $c \in K$. The maps $\alpha$, $\lambda$ and $\rho$ are those of vector spaces.
:::

Two things need a check. If $f$ and $f'$ are morphisms, then $f \otimes f'$ is one, since $(f \otimes f')(gv \otimes gw) = g f(v) \otimes g f'(w)$. And $\alpha$, $\lambda$ and $\rho$ must commute with $G$. For $\alpha$ both ways give $gu \otimes (gv \otimes gw)$. For $\lambda$ we have $\lambda(gc \otimes gv) = c \cdot gv = g(cv)$. The last equation shows why $G$ acts on the unit by the identity. The pentagon and the triangle hold because they hold for vector spaces. This argument works each time we add structure to objects: if the maps respect the structure, the equations come for free.

## Graded spaces

::: definition def:mnct-graded (Graded vector spaces)
Let $G$ be a group with neutral element $1$. A $G$-graded vector space is a vector space $V$ with subspaces $V_a$, one for each $a \in G$, such that $V = \bigoplus_{a \in G} V_a$. The elements of $V_a$ have degree $a$. A morphism $f \colon V \to W$ is a linear map with $f(V_a) \subseteq W_a$ for all $a$. This category is $\mathsf{Vect}_K(G)$. It is monoidal with
$$ (V \otimes W)_c = \bigoplus_{ab = c} V_a \otimes W_b , $$
the sum over all pairs $(a, b)$ with $ab = c$, with the unit object $K$ in degree $1$, and with the maps $\alpha$, $\lambda$ and $\rho$ of vector spaces.
:::

The degrees multiply. For $u$, $v$ and $w$ of degrees $a$, $b$ and $c$, the vectors $(u \otimes v) \otimes w$ and $u \otimes (v \otimes w)$ have the degrees $(ab)c$ and $a(bc)$, which are equal. So $\alpha$ is a morphism because the product of $G$ is associative.

Let $K_a$ be the field $K$ in degree $a$, with $0$ in all other degrees. The map $c \otimes d \mapsto cd$ is an isomorphism $K_a \otimes K_b \to K_{ab}$. So the objects $K_a$ multiply as the elements of the group. Each graded space is a direct sum of such objects. For $G = \mathbb{Z}/2$ a graded space is a pair of spaces, the even part and the odd part.

::: example ex:mnct-basis (The associator on a vector with two terms)
Let $U$, $V$ and $W$ have the bases $e_1, e_2$ and $f_1, f_2$ and $g_1, g_2$. The space $(U \otimes V) \otimes W$ has dimension $8$, and $\alpha$ sends the basis vector $(e_i \otimes f_j) \otimes g_k$ to $e_i \otimes (f_j \otimes g_k)$. By linearity
$$ (e_1 \otimes f_2 + 2 e_2 \otimes f_1) \otimes g_1 \mapsto e_1 \otimes (f_2 \otimes g_1) + 2 e_2 \otimes (f_1 \otimes g_1) . $$
The first factor of the vector on the left is not of the form $u \otimes v$, so we must write the vector as a sum before we can move the brackets. Now let $x$ be a vector of a fourth space. The short route of the pentagon sends $((e_1 \otimes f_2) \otimes g_1) \otimes x$ to $(e_1 \otimes f_2) \otimes (g_1 \otimes x)$ and then to $e_1 \otimes (f_2 \otimes (g_1 \otimes x))$. The long route visits $(e_1 \otimes (f_2 \otimes g_1)) \otimes x$ and $e_1 \otimes ((f_2 \otimes g_1) \otimes x)$, and it ends at the same vector.
:::

@fig:mnct-examples puts the examples on a map. The arrows are functors that respect the products, and @sec:mnct-functors says in which sense.

::: figure fig:mnct-examples {fig=f14-mnct-examples width=0.95}
Eight examples and functors between them. A solid arrow keeps the product up to an isomorphism, and the dashed arrow has only a map $U(V) \times U(W) \to U(V \otimes W)$, the map $(v, w) \mapsto v \otimes w$. The functors on the left forget the action, the degrees or the choice of a basis. The functor from sets to spaces sends a set to the space with this set as a basis. The functor from sets to relations sends a map to its graph. A bimodule $M$ gives the functor $M \otimes_R -$ from left $R$-modules to themselves.
:::

## Linear monoidal categories

In many examples we can add morphisms and multiply them by scalars from a field.

::: definition def:mnct-linear (Linear monoidal category)
Let $K$ be a field. A category is $K$-linear if each set $\operatorname{Hom}(A, B)$ is a vector space over $K$ and composition is bilinear. A **linear monoidal category** over $K$ is a monoidal category $\mathcal{C}$ that is $K$-linear and in which $\otimes$ is bilinear on morphisms:
$$ (cf + f') \otimes g = c (f \otimes g) + f' \otimes g , \qquad f \otimes (cg + g') = c (f \otimes g) + f \otimes g' $$
for all $c \in K$ and all morphisms $f, f' \colon A \to B$ and $g, g' \colon C \to D$.
:::

Vector spaces, representations, graded spaces and matrices are linear monoidal categories. A $K$-linear category is preadditive (@def:abc-preadditive). The word "linear" has two parts here, and the second is a condition on $\otimes$. To see an example with the first part and not the second, take the category of complex vector spaces with $V \otimes W$ replaced by $V \oplus W$. It is monoidal and $\mathbb{C}$-linear, but $2f \oplus g$ and $2 (f \oplus g)$ are different if $g \neq 0$.

::: check chk:mnct-examples
1. In $\mathsf{Rel}$ the unit is $I = \{\ast\}$. List the morphisms $I \to I$ and compose them.
2. Let $G = \mathbb{Z}/2$, and let $V$ have dimension $2$ in degree $0$ and dimension $1$ in degree $1$. Find the dimensions of the two parts of $V \otimes V$.
3. Let $V$ be a representation of $G$ in $\operatorname{Rep}_K(G)$ of dimension $1$. Then $gv = \chi(g) v$ for a homomorphism $\chi \colon G \to K^\times$. Which homomorphism belongs to $V \otimes W$ if $W$ has dimension $1$ and the homomorphism $\psi$?
:::
