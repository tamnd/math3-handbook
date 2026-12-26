---
title: Actions
---

The rotations of a cube move its faces, its corners and its edges. The symmetries of a square move its corners. An invertible matrix moves the vectors of $\mathbb{R}^n$. In each case the elements of a group move the points of a set, and two moves done one after the other give the move of the product. This is an action.

## Groups that move a set

::: definition def:act-action (Action)
Let $G$ be a group and $X$ a set. An **action** of $G$ on $X$ is a map $G \times X \to X$, written $(g, x) \mapsto g \cdot x$, such that for all $x \in X$ and $g, h \in G$:

1. $e \cdot x = x$;
2. $g \cdot (h \cdot x) = (gh) \cdot x$.

We then say that $G$ acts on $X$.
:::

::: lean def:act-action
:::

The second rule says that acting by $h$ and then by $g$ is the same as acting by the product $gh$, read from right to left as in the rest of the book. When the action is clear we write $gx$ for $g \cdot x$.

::: example ex:act-examples (Actions)
1. $S_n$ acts on $\{1, 2, \dots, n\}$ by $\sigma \cdot i = \sigma(i)$. The rules hold since $\sigma(\tau(i)) = (\sigma\tau)(i)$. In the same way $S_X$ acts on any set $X$.
2. $D_n$ acts on the $n$ corners of a regular $n$-gon, and also on its $n$ sides and on the plane.
3. $\mathrm{GL}_n(\mathbb{R})$ acts on $\mathbb{R}^n$ by $A \cdot \mathbf{v} = A\mathbf{v}$. The second rule is $A(B\mathbf{v}) = (AB)\mathbf{v}$, the associative law of the matrix product.
4. A group $G$ acts on itself by left multiplication, $g \cdot x = gx$. The second rule is the associative law.
5. A group $G$ acts on itself by conjugation, $g \cdot x = gxg^{-1}$. Here $e \cdot x = x$, and $g \cdot (h \cdot x) = g(hxh^{-1})g^{-1} = (gh)x(gh)^{-1}$.
6. Let $H$ be a subgroup of $G$. Then $G$ acts on the set of left cosets of $H$ by $g \cdot aH = gaH$. The rule is well defined: if $aH = bH$, then $b = ah$ for some $h \in H$, so $gbH = gahH = gaH$.
7. The 24 rotations of a cube act on its 6 faces, its 8 corners, its 12 edges and its 4 long diagonals, the lines through two opposite corners.
8. Every group acts on every set by $g \cdot x = x$. This is the trivial action.
:::

::: pitfall pit:act-right-multiplication (Right multiplication)
The rule $g \cdot x = xg$ is not an action of $G$ on itself unless $G$ is abelian. It gives $g \cdot (h \cdot x) = xhg$, while $(gh) \cdot x = xgh$. The rule $g \cdot x = xg^{-1}$ is an action, since $xh^{-1}g^{-1} = x(gh)^{-1}$.
:::

## An action is a homomorphism

Fix $g$ and look at the map $x \mapsto g \cdot x$ on $X$. Acting by $g^{-1}$ undoes it, since $g^{-1} \cdot (g \cdot x) = e \cdot x = x$. So each element of $G$ gives a permutation of $X$, an element of the symmetric group $S_X$ (@def:grp-symmetric-group).

::: proposition prop:act-action-hom (Actions and homomorphisms)
Let $G$ act on $X$. For $g \in G$ let $\sigma_g : X \to X$ be the map $\sigma_g(x) = g \cdot x$. Then:

1. each $\sigma_g$ is a bijection, with inverse $\sigma_{g^{-1}}$;
2. the map $g \mapsto \sigma_g$ is a homomorphism $G \to S_X$.

Conversely, a homomorphism $\rho : G \to S_X$ gives an action $g \cdot x = \rho(g)(x)$.
:::

::: proof
1. $\sigma_{g^{-1}}(\sigma_g(x)) = g^{-1} \cdot (g \cdot x) = (g^{-1}g) \cdot x = x$, and in the same way $\sigma_g(\sigma_{g^{-1}}(x)) = x$.
2. $\sigma_{gh}(x) = (gh) \cdot x = g \cdot (h \cdot x) = \sigma_g(\sigma_h(x))$, so $\sigma_{gh} = \sigma_g \sigma_h$.

For the converse, $\rho(e)$ is the identity of $S_X$ by @prop:hom-basic, and $\rho(gh) = \rho(g)\rho(h)$ is the second rule of an action.
:::

::: lean prop:act-action-hom
:::

So an action of $G$ on a set of $n$ points is the same as a homomorphism $G \to S_n$, once the points are numbered. The kernel of this homomorphism is the set of elements that fix every point.

::: definition def:act-faithful (Faithful action)
The kernel of an action of $G$ on $X$ is the set of $g \in G$ with $g \cdot x = x$ for every $x \in X$. The action is **faithful** when its kernel is $\{e\}$, that is, when different elements of $G$ move $X$ in different ways.
:::

::: lean def:act-faithful
:::

The kernel is the kernel of the homomorphism $G \to S_X$, so it is a normal subgroup of $G$ (@prop:hom-kernel-normal). By the first isomorphism theorem (@thm:hom-first-isomorphism), $G$ divided by the kernel is isomorphic to a subgroup of $S_X$. A faithful action makes $G$ itself isomorphic to a group of permutations of $X$.

::: example ex:act-kernels (Kernels of actions)
1. $D_n$ acting on the corners of the $n$-gon is faithful: a symmetry that fixes every corner is the identity.
2. $\mathrm{GL}_n(\mathbb{R})$ acting on $\mathbb{R}^n$ is faithful: $A\mathbf{e}_j = \mathbf{e}_j$ for all $j$ says that $A = I$.
3. The kernel of the action of $G$ on itself by conjugation is the set of $g$ with $gxg^{-1} = x$ for all $x$, the center $Z(G)$. It is faithful exactly when $Z(G) = \{e\}$, as for $S_3$.
4. $\mathrm{GL}_2(\mathbb{R})$ also acts on the set of lines through the origin of $\mathbb{R}^2$. The kernel is the set of matrices $cI$ with $c \neq 0$, since a matrix that keeps every line has every nonzero vector as an eigenvector.
:::

::: check chk:act-actions
1. Does $g \cdot x = g^{-1}x$ define an action of $G$ on itself?
2. The group $\mathbb{Z}$ acts on $\mathbb{R}$ by $k \cdot x = x + k$. Check the two rules, and find the kernel.
3. Write the homomorphism $D_4 \to S_4$ of the action on the corners of a square for the elements $r$ and $s$.
4. Find the kernel of the action of $D_4$ on the two diagonals of the square.
:::
