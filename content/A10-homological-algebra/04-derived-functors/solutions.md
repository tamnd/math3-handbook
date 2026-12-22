---
title: Solutions
---

## Check yourself

::: answer chk:drvf-opening
1. The elements with $sa = -a$ are the $(u, -u)$. For $a' = (x, y)$, $sa' - a' = (y - x, x - y)$, and this gives all of them. So $T^1(A) = 0$.
2. Let $sa = -a$, and let $a'$ be the element with $2a' = -a$. Then $2(sa' - a') = a + a = 2a$, so $sa' - a' = a$.
:::

::: answer chk:drvf-derived
1. $R^1F(M) \cong M/2M = 0$. Also, $M$ is injective.
2. Let $0 \to P_1 \to P_0 \to M \to 0$ be exact with free groups. By the snake lemma for multiplication by $2$, the kernel of $P_1/2P_1 \to P_0/2P_0$ is $\{m \in M : 2m = 0\}$. So this is $L_1G(M)$, and $L_iG = 0$ for $i \geq 2$.
3. $F$ sends it to a short exact sequence.
:::

::: answer chk:drvf-universal
1. Only the one with $T^i = 0$ for all $i > 0$, by @cor:drvf-universal, since the derived functors of an exact functor are $0$.
2. The complex is $\mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \cdots$. So the groups are $\mathbb{Z}$ in degree $0$, $0$ in the odd degrees, and $\mathbb{Z}/2$ in the even degrees from $2$ on.
3. Only the composite $S^i(B) \to S^i(C) \to S^{i+1}(A)$ must be $0$. Exactness is used for $T$.
:::

::: answer chk:drvf-acyclic
1. Those with $M = 2M$, for instance $\mathbb{Z}[1/2]$, which is not divisible by $3$.
2. Both terms on the right are acyclic, since multiplication by $2$ is onto. $F$ gives $0 \to \mathbb{Z}/2$. So $R^1F(\mathbb{Z}) = \mathbb{Z}/2$, and the other groups are $0$.
3. The proof begins at a place where $Z^i(C) = 0$. For $\cdots \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to \cdots$ over $\mathbb{Z}/4$ and $F = \operatorname{Hom}(\mathbb{Z}/2, -)$ the terms are injective, and $F(C)$ has the terms $\mathbb{Z}/2$ and all maps $0$.
:::

::: answer chk:drvf-lim
1. All maps are isomorphisms, so $\lim = \mathbb{Q}$ and $R^1\lim = 0$.
2. No. $x_n = 8x_{n+3} = 0$ for all $n$.
3. $x_n = -1$ for all $n$.
:::

::: answer chk:drvf-sheaf
1. Every global section of $\mathcal{G}/\mathcal{F}$ is the image of a global section of $\mathcal{G}$.
2. It is $0$. On $U$ the principal logarithm is a continuous logarithm of $z$, and $\delta$ commutes with restriction.
3. A section is $0$ near $x$ only if its germ at $x$ is $0$. The constant section $1$ of $\underline{\mathbb{Z}}$ is not $0$ near any point.
:::

::: answer chk:drvf-flasque
1. No. The section on $(0, 1) \cup (2, 3)$ that is $0$ on the first interval and $1$ on the second does not extend.
2. The groups of $U \cap V = \varnothing$ are $0$. So $H^i(X, \mathcal{F}) \cong H^i(U, \mathcal{F}) \oplus H^i(V, \mathcal{F})$ for all $i$.
3. The stalks of $i_\ast\mathcal{G}$ at the boundary points of $Z$ need not be $0$, and $i_\ast$ need not be exact.
:::

::: answer chk:drvf-circle
1. In the Lebesgue number. It gives a cut into finitely many pieces, so the induction ends.
2. The intersection is the union of two disjoint open arcs, and an open arc is homeomorphic to an open interval. So $H^0(U \cap V, A) = A \oplus A$, and the sequence is the same as for closed arcs. $H^1(S^1, A) \cong A$.
3. Two of the segments form an interval. The third one meets it in a point. By @prop:drvf-mayer-vietoris-closed and the argument for $L_{k+1}$, $H^0(X, A) = A$ and all other groups are $0$.
:::

## Exercises

::: solution exr:drvf-exact
$F(\mathbb{Q}) = \mathbb{Q}$ and $F(\mathbb{Q}/\mathbb{Z}) = 0$. So $R^0F(\mathbb{Z}) = \mathbb{Q} = F(\mathbb{Z})$, and all other $R^iF(\mathbb{Z})$ are $0$. The functor is exact, since $\mathbb{Q}$ is flat, and for an exact functor $F(I)$ is a resolution of $F(A)$.
:::

::: solution exr:drvf-injective
1. The complex with $I$ in degree $0$ is an injective resolution of $I$. So $R^0F(I) = F(I)$ and $R^iF(I) = 0$ for $i > 0$.
2. $R^iF$ is additive, so $R^iF(A)$ is a direct summand of $R^iF(A \oplus A') = 0$.
:::

::: solution exr:drvf-constant-tower
With the maps $1$ the limit is $M$, and $R^1\lim = 0$, since the maps are onto. With the maps $0$, $\Delta$ is the identity of $\prod M_n$. So both groups are $0$.
:::

::: solution exr:drvf-flasque-sections
1. The composite $\mathcal{F}(X) \to \mathcal{F}(V) \to \mathcal{F}(U)$ is onto, so the second map is.
2. By the sheaf condition there is a section on $U \cup V$ that extends both. It extends to $X$, since $\mathcal{F}$ is flasque.
:::

::: solution exr:drvf-hom
$F(M) = \{m \in M : nm = 0\} \oplus M$. The second summand is an exact functor of $M$, and derived functors are additive in $F$. For the first summand we argue as in @ex:drvf-two-torsion with $n$ in place of $2$. So $R^1F(M) \cong M/nM$, and $R^iF(M) = 0$ for $i \geq 2$.
:::

::: solution exr:drvf-shifting
Let $C^0 = A$, let $C^j$ be the image of $Q^{j-1} \to Q^j$ for $0 < j < n$, and let $C^n = C$. Then $0 \to C^j \to Q^j \to C^{j+1} \to 0$ is exact for $0 \leq j < n$. In @eq:drvf-long the terms $R^iF(Q^j)$ with $i \geq 1$ are $0$. So $R^iF(C^{j+1}) \cong R^{i+1}F(C^j)$ for $i \geq 1$. After $n$ steps $R^iF(C) \cong R^{i+n}F(A)$. After $n - 1$ steps $R^nF(A) \cong R^1F(C^{n-1})$, and this is the cokernel of $F(Q^{n-1}) \to F(C)$.
:::

::: solution exr:drvf-mittag-leffler
Let $M'_n$ be the image of $M_k \to M_n$ for all large $k$. Take $k$ large for both $n$ and $n + 1$. Then $M_k \to M'_{n+1} \to M'_n$ is onto, so the maps of the tower $M'$ are onto and $R^1\lim M'_n = 0$ by @thm:drvf-lim.

Let $N_n = M_n/M'_n$. For each $n$ the map $N_k \to N_n$ is $0$ for all large $k$. For given $y$ let $x_n$ be the sum of the images of $y_n, y_{n+1}, y_{n+2}, \dots$ in $N_n$. The sum is finite, and $x_n - f_n(x_{n+1}) = y_n$. So $R^1\lim N_n = 0$. Now $R^1\lim M'_n \to R^1\lim M_n \to R^1\lim N_n$ is exact by @eq:drvf-lim-sequence, so $R^1\lim M_n = 0$.
:::

::: solution exr:drvf-skyscraper
The restriction from $X$ to $U$ is the identity of $E$ if $x \in U$, and the map $E \to 0$ if not. Both are onto. So $H^0(X, x_\ast E) = E$ and $H^i(X, x_\ast E) = 0$ for $i > 0$. We did not use that $x$ is closed.
:::

::: solution exr:drvf-irreducible
A nonempty open set $U$ is connected, since it is not the union of two disjoint nonempty open sets. So a locally constant function on $U$ is constant, $\underline{A}(U) = A$, and the restriction from $X$ to $U$ is the identity. For $U = \varnothing$ the target is $0$. So $H^0(X, A) = A$ and $H^i(X, A) = 0$ for $i > 0$.
:::

::: solution exr:drvf-discrete
By @prop:shv-discrete, $\mathcal{F}(X) = \prod_x \mathcal{F}_x$. This is an exact functor of $\mathcal{F}$. So $H^0(X, \mathcal{F}) = \prod_x \mathcal{F}_x$, and the other groups are $0$.
:::

::: solution exr:drvf-figure-eight
Let $Z_1$ and $Z_2$ be the circles. They are closed and meet in a point $p$. The map $H^0(Z_1, \mathbb{Z}) \oplus H^0(Z_2, \mathbb{Z}) \to H^0(\{p\}, \mathbb{Z})$ is $(x, y) \mapsto x - y$. It is onto, with kernel $\mathbb{Z}$. So by @eq:drvf-mayer-vietoris-closed and @prop:drvf-circle, $H^0(X, \mathbb{Z}) = \mathbb{Z}$, $H^1(X, \mathbb{Z}) \cong \mathbb{Z}^2$ and $H^i(X, \mathbb{Z}) = 0$ for $i \geq 2$. For $n$ circles add one circle at a time. The same argument gives $H^1 \cong \mathbb{Z}^n$.
:::

::: solution exr:drvf-finite-dimensional
1. The images in $M_n$ form a descending chain of subspaces of a finite dimensional space, so the chain is constant from some place on. Use @prop:drvf-mittag-leffler.
2. By part 1, $R^1\lim H^{i-1}(C_n) = 0$. Use @eq:drvf-milnor.
3. Let $V$ have the basis $e_0, e_1, \dots$, and let $M_n$ be the span of the $e_j$ with $j \geq n$, with the inclusions. The sequence $0 \to M_n \to V \to V/M_n \to 0$ shows that $R^1\lim M_n$ is the cokernel of $V \to \lim V/M_n$. The limit consists of all infinite sums $\sum c_je_j$, and $V$ of the finite ones.
:::

::: solution exr:drvf-extension-by-zero
1. The second map is onto on stalks: at $x \in Z$ it is the identity of $\mathcal{F}_x$, and at $x \in U$ its target is $0$. So the stalk of the kernel is $\mathcal{F}_x$ for $x \in U$ and $0$ for $x \in Z$.
2. With @prop:drvf-closed it is $\cdots \to H^n(X, j_!(\mathcal{F}|_U)) \to H^n(X, \mathcal{F}) \to H^n(Z, \mathcal{F}) \to H^{n+1}(X, j_!(\mathcal{F}|_U)) \to \cdots$.
3. Here $Z = \{0, 1\}$, and the sequence contains $\mathbb{Z} \to \mathbb{Z}^2 \to H^1(X, j_!(\mathcal{F}|_U)) \to H^1([0, 1], \mathbb{Z}) = 0$, where the first map is $x \mapsto (x, x)$. So the group is $\mathbb{Z}$. But $H^1(U, \mathbb{Z}) = 0$ by @thm:drvf-interval. The functor $j_!$ does not keep the cohomology.
:::

::: solution exr:drvf-products
Let $A_j \to I_j$ be injective resolutions. A product of injective objects is injective, and products are exact, so $\prod A_j \to \prod I_j$ is an injective resolution. So $R^iF(\prod A_j) = H^i(\prod F(I_j)) = \prod H^i(F(I_j))$, since products are exact in $\mathcal{B}$. If products are not exact in $\mathcal{A}$, then $\prod I_j$ need not be a resolution.
:::

::: solution exr:drvf-countable
1. There is an $n$ for which the images $A_k$ of $M_{n+k}$ in $G = M_n$ do not become constant. The tower $k \mapsto M_{n+k}$ has the same $\lim$ and $R^1\lim$ as $M$, since we may choose the finitely many missing $x_j$ afterwards. It maps onto the tower $A$. Since $R^2\lim = 0$, $R^1\lim$ keeps surjections.
2. The constant tower $G$ has $R^1\lim = 0$. So @eq:drvf-lim-sequence for $0 \to A_k \to G \to G/A_k \to 0$ gives the cokernel. The maps $G/A_{k+1} \to G/A_k$ are onto, and infinitely many of them have a kernel different from $0$. So at infinitely many steps there are at least two choices for the next component of an element of the limit, and $\lim G/A_k$ is uncountable. The image of $G$ is countable. So the cokernel is uncountable. If the condition holds, use @prop:drvf-mittag-leffler.
3. Let $(g_n)$ act on $(x_n)$ by $g_n x_n f_n(g_{n+1})^{-1}$. The orbits form a set with a base point. Part 1 needs that this set keeps surjections, which one checks by hand. In part 2 the subgroups $A_k$ need not be normal, so one works with the sets $G/A_k$ of cosets and the action of $G$ on their limit. The counting argument remains.
:::

::: solution exr:drvf-directed
1. If $m$ is the largest element, then $\lim M = M_m$, and this is exact in $M$.
2. Restriction is exact, since exactness is tested at each place, and it keeps the limit. For a tower $N$ let $(LN)_i = N_{n(i)}$, where $n(i)$ is the least $n$ with $i \leq i_n$. For $i \leq i'$ we have $n(i) \leq n(i')$, which gives the maps. A morphism $LN \to M$ is the same as a morphism from $N$ to the restriction of $M$: send $N_{n(i)}$ to $M_{i_{n(i)}}$ and then to $M_i$. So $L$ is left adjoint to restriction, and it is exact. By @prop:resl-adjoint restriction keeps injective systems. By @prop:drvf-exact-composite, $R^i\lim$ over $I$ is $R^i\lim$ of the restricted tower, and this is $0$ for $i \geq 2$ by @thm:drvf-lim.
3. Let $\aleph_n$ be the smallest size of a subset such that each element of $I$ is below one of its elements. Theorem A of the paper says that $n + 1$ is the last degree in which $R^i\lim$ is not $0$ for some system of modules, over every nonzero ring. Part 2 is the case $n = 0$. If this size is the continuum, then the answer depends on the place of the continuum among the cardinals, and the usual axioms do not decide this. Your report must say how the paper finds a system that reaches the degree $n + 1$.
:::

::: solution exr:drvf-compute-finite
A sheaf depends only on the partial order of the open sets. If two points have the same open neighborhoods, then removing one of them does not change this order. So we may assume that different points have different sets $U_x$. There are $1$, $2$, $5$ and $16$ partial orders with $1$, $2$, $3$ and $4$ points, up to isomorphism. The test `TestSmallSpaces` lists them. Only one has a group of positive degree that is not $0$: the circle of @ex:drvf-finite-circle, with $H^1 = \mathbb{F}_2$. In all cases $\dim H^0$ is the number of connected components.
:::

::: solution exr:drvf-lean-zero
Mathlib has this isomorphism.

```lean
import Mathlib

open CategoryTheory

example {C D : Type*} [Category C] [Category D] [Abelian C] [Abelian D]
    [EnoughInjectives C] (F : C ⥤ D) [F.Additive]
    [Limits.PreservesFiniteLimits F] :
    Nonempty (F.rightDerived 0 ≅ F) :=
  ⟨F.rightDerivedZeroIsoSelf⟩
```
:::
