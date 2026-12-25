---
title: Solutions
---

## Check yourself

::: answer chk:tdrf-opening
1. A map out of $[1, 2] = P_2$ is an element of the space at the vertex $2$. So the dimension is $1$ for $[1, 2]$, $[1, 3]$, $[2, 2]$ and $[2, 3]$, and $0$ for $[1, 1]$ and $[3, 3]$.
2. Yes, because $P_j$ is projective. A homomorphism $f$ is fixed by $f(e_{jj})$, so $\operatorname{Hom}_R(P_j, M) = M_j$.
3. Each $P_i$ has a space of dimension $1$ at the vertex $1$. So the first term has the dimension $\dim M_2 + \dim M_3$ there, and the second term has $\dim M_1 + \dim M_2 + \dim M_3$. The difference is $\dim M_1$.
:::

::: answer chk:tdrf-universal
1. By the property of the quotient $F = \bar{F}Q$. Then $\mathbf{R}F = \bar{F}$ and $\eta = 1$, because natural transformations $F \to GQ$ and $\bar{F} \to G$ are the same.
2. The resolution is $\mathbb{Q}/\mathbb{Z} \xrightarrow{4} \mathbb{Q}/\mathbb{Z}$, where $\mathbb{Z}/4$ is the kernel. So $\mathbf{R}F(\mathbb{Z}/4)$ is $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$ in the degrees $0$ and $1$.
3. The complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2$ is acyclic. $F$ makes $0 \to 0 \to \mathbb{Z}/2$ from it, which is not $0$ in $\mathsf{D}(\mathbb{Z})$.
:::

::: answer chk:tdrf-composites
1. All complexes are an adapted class for $G$, so the hypothesis holds for every adapted class of $F$. Also $\mathbf{R}G = G$, so $\mathbf{R}(GF) \cong G \circ \mathbf{R}F$.
2. There are only the rows $0$ and $1$, so only $d_2\colon E_2^{a,1} \to E_2^{a+2,0}$ can be different from $0$. The sequence is
$$ \dots \to R^nG(H^0(B)) \to H^n(\mathbf{R}G(B)) \to R^{n-1}G(H^1(B)) \xrightarrow{d_2} R^{n+1}G(H^0(B)) \to \dots $$
3. $B$ is $\mathbb{Z}/2$ in degree $0$. So $E_2^{a,0} = \operatorname{Ext}^a(\mathbb{Z}/2, \mathbb{Z}/2)$, which is $\mathbb{Z}/2$ for $a = 0$ and $a = 1$, and all other terms are $0$. These are also the groups $H^a(\mathbf{R}G(\mathbb{Z}/2))$.
:::

::: answer chk:tdrf-hom-tensor
1. It is the complex $\mathbb{Z}/6 \xrightarrow{-4} \mathbb{Z}/6$ in the degrees $0$ and $1$. The kernel and the cokernel have the order $2$, so it is $\mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$.
2. With $P = (\mathbb{Z} \xrightarrow{n} \mathbb{Z})$ in the degrees $-1$ and $0$, the complex $P \otimes C$ is $C[1] \oplus C$ with $d(a, b) = (-da, na + db)$. This is the cone of $n\colon C \to C$.
3. Then $|m| = 0$, and there is no sign.
:::

::: answer chk:tdrf-duality
1. $(P[1])^\vee \cong P^\vee[-1]$.
2. Use @eq:tdrf-evaluation. The functor $P^\vee \otimes_R -$ keeps direct sums.
3. $R$ is an injective $R$-module (@thm:injf-baer), so the dual is $\operatorname{Hom}_R(\mathbb{Z}/2, R) \cong \mathbb{Z}/2$ in degree $0$. The map $\operatorname{ev}$ is an isomorphism of modules. The complex is not perfect. The free resolution with all maps $2$ gives $\operatorname{Tor}_n^R(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$ for all $n \geq 0$, and for a perfect complex these groups are $0$ for large $n$.
:::

::: answer chk:tdrf-sheaves
1. The functor $i_\ast$ is exact, so $\mathbf{R}i_\ast = i_\ast$. Then @eq:tdrf-leray says that $H^n(X, i_\ast\mathcal{F}) \cong H^n(Z, \mathcal{F})$.
2. No. If it did, $H^1(S^1, p_\ast\mathbb{Z}) = \mathbb{Z}$ would be $\mathbb{Z} \oplus \mathbb{Z}/2$.
3. The left side is $\operatorname{Hom}(\mathbb{Z}[-n], \mathcal{F}) = H^n(X, \mathcal{F})$, since $f^{-1}\mathbb{Z} = \mathbb{Z}$. The right side is $H^n(Y, \mathbf{R}f_\ast\mathcal{F})$. This is the isomorphism @eq:tdrf-leray.
:::

::: answer chk:tdrf-tilting
1. Yes, with the resolution $R$ and the sequence $0 \to R \to R \to 0$. An endomorphism is $x \mapsto xs$, so $S = R$.
2. The sequence $0 \to P_1 \to P_2 \to [2, 2] \to 0$ does not split. So $\operatorname{Ext}^1_R([2, 2], [1, 1]) \neq 0$, and condition 2 fails.
3. It is the module with the dimensions $(1, 1, 0)$. As $P_3$ is a summand of $T$, $\Phi(P_3)$ is a summand of $\Phi(T) = S$, so it is projective.
:::

::: answer chk:tdrf-beyond
1. Let $\varepsilon'$ be the composite $\mathbb{Z} \oplus \mathbb{Z}[1] \to \mathbb{Z} \xrightarrow{\varepsilon} \mathbb{Z}[1] \to \mathbb{Z} \oplus \mathbb{Z}[1]$. Take $1$ and $1 + \varepsilon'$.
2. The morphisms $f$ of degree $0$ with $d(f) = 0$. Two of them give the same morphism when their difference is $d(s)$.
3. $\mathbb{Z}[1]$ is not a sheaf. The morphisms $\mathbb{Z} \to \mathbb{Z}[1]$ are classes in $H^1$, and such classes are $0$ over small sets.
:::

## Exercises

::: solution exr:tdrf-integers
The complex $\mathbb{Z}$ in degree $0$ is bounded and free, so it is K-projective. By @prop:tdrf-rhom we can compute with $\operatorname{Hom}^\bullet(\mathbb{Z}, C)$. The map $f \mapsto f(1)$ identifies its term in degree $n$ with $C^n$. Its differential is $f \mapsto d_C f$, because the differential of $\mathbb{Z}$ is $0$. So the complex is $C$.
:::

::: solution exr:tdrf-coprime
With the resolution $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ of $\mathbb{Z}/2$ the two complexes are $\mathbb{Z}/3 \to \mathbb{Z}/3$ with the maps $2$ and $-2$. These maps are isomorphisms, so both complexes are acyclic.
:::

::: solution exr:tdrf-exact
Condition 1 holds with $L = A$. The functor $F$ is exact, so $H^n(F(L)) = F(H^n(L))$, and $F(L)$ is acyclic for each acyclic $L$. This is condition 2. By @thm:tdrf-existence with $s = 1$ we have $\mathbf{R}F(A) = F(A)$, that is, $F$ in each degree, and $\eta = 1$.
:::

::: solution exr:tdrf-dual-free
$R$ is K-projective, so the dual is $\operatorname{Hom}_R(R^n, R)$ in degree $0$. A homomorphism $\xi$ is fixed by the values $\xi(e_1), \dots, \xi(e_n)$, and $r$ multiplies them on the right. So the dual is the right module $R^n$. For $Re$ the map $\xi \mapsto \xi(e)$ is an isomorphism to the right module $eR$, because $\xi(e) = \xi(ee) = e\xi(e)$, and each element $y$ of $eR$ gives $\xi(x) = xy$.
:::

::: solution exr:tdrf-rational
$\mathbb{Q}$ is flat, so $\mathbb{Q} \otimes -$ is exact, and by @exr:tdrf-exact its derived functor is $\mathbb{Q} \otimes C$. By @eq:tdrf-balance this is $\mathbb{Q} \otimes^{\mathbf{L}} C$. The cohomology of an exact functor is $\mathbb{Q} \otimes H^i(C)$. The map is an isomorphism in $\mathsf{D}(\mathbb{Z})$ exactly when all maps $H^i(C) \to \mathbb{Q} \otimes H^i(C)$ are bijective. This says that all groups $H^i(C)$ are vector spaces over $\mathbb{Q}$.
:::

::: solution exr:tdrf-profinite
Use the injective resolution $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ of $\mathbb{Z}$. We have $\operatorname{Hom}(\mathbb{Q}/\mathbb{Z}, \mathbb{Q}) = 0$, because all elements of $\mathbb{Q}/\mathbb{Z}$ have finite order. So the complex is $\operatorname{Hom}(\mathbb{Q}/\mathbb{Z}, \mathbb{Q}/\mathbb{Z})$ in degree $1$. $\mathbb{Q}/\mathbb{Z}$ is the union of its subgroups $C_n$ of the elements $x$ with $nx = 0$, and $C_n$ is cyclic of order $n$. An endomorphism maps each $C_n$ to itself, and it is multiplication by some $a_n \in \mathbb{Z}/n$ there. The condition for $C_m \subset C_n$ with $m \mid n$ is that $a_n$ goes to $a_m$. So the endomorphisms are the limit $\widehat{\mathbb{Z}}$.
:::

::: solution exr:tdrf-adjoint-check
With the resolution $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ we get $\mathbf{L}F(\mathbb{Z}/2) = \mathbb{Z}/2 \oplus \mathbb{Z}/2[1]$ and $\mathbf{R}G(\mathbb{Z}/2) = \mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$. Write $E^n = \operatorname{Hom}_{\mathsf{D}(\mathbb{Z})}(\mathbb{Z}/2, \mathbb{Z}/2[n])$. It is $\mathbb{Z}/2$ for $n = 0$ and $n = 1$, and $0$ otherwise. For $B = \mathbb{Z}/2$ the left side is $E^0 \oplus E^{-1} = \mathbb{Z}/2$, and the right side is $E^0 \oplus E^{-1}$ too. For $B = \mathbb{Z}/2[1]$ both sides are $E^1 \oplus E^0$, of order $4$.
:::

::: solution exr:tdrf-base-change
*Part 1.* In @thm:tdrf-adjunction let $M$ be $S$ as an $(S, R)$-bimodule. As $S$ is free over itself, $\mathbf{R}\operatorname{Hom}_S(S, P) = \operatorname{Hom}^\bullet_S(S, P)$ is $P$ as a complex of $R$-modules. For a finitely generated projective module $P^i$ the $S$-module $S \otimes_R P^i$ is finitely generated and projective. So perfect complexes go to perfect complexes.

*Part 2.* Let $Q \to A$ be a quasi-isomorphism with $Q$ K-projective over $R$. For an acyclic complex $X$ of $S$-modules $\operatorname{Hom}^\bullet_S(S \otimes_R Q, X) = \operatorname{Hom}^\bullet_R(Q, X)$ is acyclic. So $S \otimes_R Q$ is K-projective over $S$. So the left side is $M \otimes_S (S \otimes_R Q) = M \otimes_R Q$, which is the right side.

*Part 3.* Let $E \to N$ be a quasi-isomorphism with $E$ K-projective over $S$, and $Q \to E$ one with $Q$ K-projective over $R$. The right side is $S' \otimes_S E = R' \otimes_R E$, and the left side is $R' \otimes_R Q$. So there is an $R'$-linear map $R' \otimes_R Q \to R' \otimes_R E$, and we show that it is a quasi-isomorphism. Let $L \to R'$ be a free resolution of the $R$-module $R'$. In the square
$$ \begin{array}{ccc} L \otimes_R Q & \to & L \otimes_R E \\ \downarrow & & \downarrow \\ R' \otimes_R Q & \to & R' \otimes_R E \end{array} $$
the upper map and the left map are quasi-isomorphisms, because $L$ and $Q$ are K-projective (@lem:tdrf-flat). The right map is $(L \otimes_R S) \otimes_S E \to S' \otimes_S E$. The complex $L \otimes_R S$ has the cohomology $\operatorname{Tor}^R_i(R', S)$, so by hypothesis $L \otimes_R S \to S'$ is a quasi-isomorphism. $E$ is K-projective over $S$, so the right map is a quasi-isomorphism too. So the lower map is one.
:::

::: solution exr:tdrf-progenerator
$R^n$ is free of finite rank, so conditions 1 and 2 hold. The first inclusion gives an exact sequence $0 \to R \to R^n \to R^{n-1} \to 0$, and $R^{n-1}$ is a direct summand of $R^n$. This is condition 3. Write the elements of $R^n$ as rows. The endomorphisms are the maps $x \mapsto xs$ with $n \times n$ matrices $s$, and $S = \operatorname{End}(R^n)^{\mathrm{op}}$ is the ring of matrices $\mathrm{M}_n(R)$. As $R^n$ is projective, $\Phi(X) = \operatorname{Hom}^\bullet_R(R^n, X) = X^n$, the columns with entries in $X$. This is the equivalence of Morita, applied in each degree.
:::

::: solution exr:tdrf-k0
An equivalence keeps direct sums, so it sends compact objects to compact objects. By @thm:dcat-perfect these are the perfect complexes. So it restricts to an equivalence of the triangulated categories of perfect complexes, and these have isomorphic groups $K_0$.

Let $R$ be a finite dimensional algebra with $n$ simple modules. It has $n$ indecomposable projective modules $P_1, \dots, P_n$, and each finitely generated projective module is a sum of them with unique multiplicities. For a bounded complex $X$ of such modules let $\chi(X) \in \mathbb{Z}^n$ be the alternating sum of the multiplicities of its terms $X^i$. A contractible complex is a sum of complexes $P \xrightarrow{1} P$, so $\chi$ is $0$ on it. If $f\colon X \to Y$ is a homotopy equivalence, its cone is contractible, so $\chi(X) = \chi(Y)$. In the same way $\chi$ is additive on the triangle of a cone. So $\chi$ is a homomorphism from $K_0$ to $\mathbb{Z}^n$, and it sends $[P_i]$ to the basis vector $i$. The classes $[P_i]$ generate $K_0$, because a bounded complex is built from its terms by cones. So $\chi$ is an isomorphism.
:::

::: solution exr:tdrf-center
Let $E = \operatorname{End}_R(T)$, so a left $E$-module is a right $S$-module. For $T'$ in $\operatorname{add} T$ the $E$-module $\operatorname{Hom}_R(T', T)$ is finitely generated and projective, since this holds for $T' = T$. The natural map
$$ T' \to \operatorname{Hom}_E(\operatorname{Hom}_R(T', T), T), \qquad x \mapsto (f \mapsto f(x)) $$
is an isomorphism for $T' = T$, so it is one for all $T'$ in $\operatorname{add} T$.

All modules in the sequence of condition 3 and all its kernels $Z$ have $\operatorname{Ext}^i_R(Z, T) = 0$ for $i > 0$. This follows from the right to the left. So $\operatorname{Hom}_R(-, T)$ keeps the sequence exact. In particular $\operatorname{Hom}_R(T^1, T) \to \operatorname{Hom}_R(T^0, T) \to T \to 0$ is exact, where $T = \operatorname{Hom}_R(R, T)$. Now apply $\operatorname{Hom}_E(-, T)$. This gives the exact sequence $0 \to \operatorname{Hom}_E(T, T) \to T^0 \to T^1$. The kernel of $T^0 \to T^1$ is $R$. So each $E$-linear endomorphism of $T$ is $x \mapsto rx$ for exactly one $r \in R$.

The endomorphisms of $T$ that are linear over $R$ and over $S$ form a ring $C$. They are the maps $x \mapsto rx$ that commute with $R$, so $C$ is the center of $R$. They are also the elements of $E$ that commute with $E$, so $C$ is the center of $E$, which is the center of $S$.
:::

::: solution exr:tdrf-five
The sequence $0 \to P_{i-1} \to P_j \to [i, j] \to 0$ gives $\operatorname{Ext}^1_R([i, j], X) = \operatorname{coker}(X_j \to X_{i-1})$. For $X = [i', j']$ it is not $0$ exactly when $i' \leq i - 1 \leq j'$ and $X_j = 0$. The second condition says $j' < j$, because $i' \leq j$ holds.

So $\operatorname{Ext}^1_R(M, N) \neq 0$ for these pairs $(M, N)$ only:

- $M = [2, 2]$ and $N = [1, 1]$;
- $M = [2, 3]$ and $N = [1, 1]$ or $[1, 2]$;
- $M = [3, 3]$ and $N = [1, 2]$ or $[2, 2]$.

The module $[1, 3]$ is in no pair. For the other five modules, five of the ten pairs are left, and they form a pentagon: $[1, 1]$, $[1, 2]$, $[2, 2]$, $[2, 3]$, $[3, 3]$ and back to $[1, 1]$. So a sum of different modules that satisfies condition 2 has at most three summands. By @exr:tdrf-k0 a tilting module needs three, because $S$ has as many simple modules as $T$ has different summands. So $T$ is $[1, 3]$ with two neighbors of the pentagon. All five sums satisfy condition 3, by the following sequences for the summands of $R$ that are missing in $T$. The dimensions of $\operatorname{Hom}_R([i, j], [i', j'])$ are $1$ for $i \leq i' \leq j \leq j'$ and $0$ otherwise.

| Neighbors | Sequences | $\operatorname{End}_R(T)$ |
|---|---|---|
| $[1,1]$, $[1,2]$ | none | dimension $6$, a row with nonzero composite |
| $[1,2]$, $[2,2]$ | $[1,1] \to [1,2] \to [2,2]$ | dimension $5$, two arrows out of $[1,2]$ |
| $[2,2]$, $[2,3]$ | $[1,1] \to [1,3] \to [2,3]$ and $[1,2] \to [1,3] \oplus [2,2] \to [2,3]$ | dimension $5$, two arrows into $[2,3]$ |
| $[2,3]$, $[3,3]$ | $[1,1] \to [1,3] \to [2,3]$ and $[1,2] \to [1,3] \to [3,3]$ | dimension $6$, a row with nonzero composite |
| $[3,3]$, $[1,1]$ | $[1,2] \to [1,3] \to [3,3]$ | dimension $5$, a row with composite $0$ |

The last line is the module of @ex:tdrf-tilting.
:::

::: solution exr:tdrf-duality-groups
A finitely generated group has a resolution by two free groups of finite rank, so it is a perfect complex. By @thm:dcat-hereditary $C$ is the direct sum of the complexes $H^i(C)[-i]$. Only finitely many of them are different from $0$, so $C$ is perfect, and $C \cong C^{\vee\vee}$ by @thm:tdrf-perfect-dual.

The dual of $H[-i]$ is $\mathbf{R}\operatorname{Hom}(H, \mathbb{Z})[i]$. It has the cohomology $\operatorname{Hom}(H, \mathbb{Z})$ in degree $-i$ and $\operatorname{Ext}^1(H, \mathbb{Z})$ in degree $1 - i$. So degree $n$ gets the first group from $i = -n$ and the second one from $i = 1 - n$.
:::

::: solution exr:tdrf-global-dimension
Let $\mathcal{F}(R)$ be the class of the objects $X$ in the hint. For $P = R$ the condition says that the cohomology of $X$ has finite total dimension. If this holds, the condition holds for all perfect $P$, because $P$ is built from $R$ by finitely many shifts, cones and direct summands. A derived equivalence keeps perfect complexes (@thm:dcat-perfect), so it sends $\mathcal{F}(R)$ to $\mathcal{F}(S)$.

We claim that $\operatorname{gl.dim} R$ is finite exactly when for all $X$ and $Y$ in $\mathcal{F}(R)$ the space $\operatorname{Hom}_{\mathsf{D}(R)}(X, Y[n])$ is $0$ for all large $n$. The second condition does not change under the equivalence, so the claim gives the result.

If $\operatorname{gl.dim} R = d$ is finite, let $X$ and $Y$ be in $\mathcal{F}(R)$. By truncation they are built by finitely many cones from shifted modules. For modules $\operatorname{Hom}(M, N[n]) = \operatorname{Ext}^n_R(M, N) = 0$ for $n > d$. So the condition holds. For the converse let $X = Y$ be the direct sum of the simple modules. Then $\operatorname{Ext}^n_R(X, X) = 0$ for $n > d$, for some $d$. Each finite dimensional module $N$ has a finite filtration with simple layers. So $\operatorname{Ext}^{d+1}_R(M, N) = 0$ for all finite dimensional $M$ and $N$. Let $P_\bullet \to M$ be a resolution by finitely generated projective modules, and let $0 \to N \to P_d \to K \to 0$ be its part in degree $d$, where $K$ is the image in $P_{d-1}$ (in $M$ if $d = 0$). Then $\operatorname{Ext}^1_R(K, N) \cong \operatorname{Ext}^{d+1}_R(M, N) = 0$. So the sequence splits, $K$ is projective, and $\operatorname{pd} M \leq d$. By @thm:exto-cyclic-test the global dimension is at most $d$.
:::

::: solution exr:tdrf-broue
Let $k$ be an algebraically closed field of characteristic $2$. The number of simple modules of a group algebra over $k$ is the number of conjugacy classes of elements of odd order.

The group $A_4$ has the normal subgroup $V$ of order $4$. A normal $2$-subgroup acts as $1$ on each simple module in characteristic $2$. So the simple modules are those of $A_4/V$, the cyclic group of order $3$. There are three, of dimension $1$. The centralizer of $V$ in $A_4$ is $V$. A group algebra in characteristic $2$ has only one block when a normal $2$-subgroup contains its centralizer.

The group $A_5$ has four classes of elements of odd order: the identity, the elements of order $3$, and two classes of order $5$. So there are four simple modules. $A_5$ is isomorphic to $\mathrm{SL}_2(\mathbb{F}_4)$, and they have the dimensions $1$, $2$, $2$ and $4$. The one of dimension $4$ is projective, since $4$ is the full power of $2$ in the group order $60$. So it is a block of its own. The ordinary characters of degree $3$ restrict to $1 + 2$, so the two modules of dimension $2$ are in the principal block. This block has three simple modules.

Both blocks have the group $K_0 = \mathbb{Z}^3$, as @exr:tdrf-k0 demands. For $p = 2$ and this group the conjecture is a known theorem. The cited paper has the conjecture and more examples.
:::

::: solution exr:tdrf-two-enhancements
Every homogeneous element of $F$ different from $0$ is $at^m$ with $a \in K^\times$, so it is invertible. As over a field, a maximal set of homogeneous elements without linear relations is a basis. So each graded module is free. The multiplication by $t$ gives $F[n] \cong F$, so $\mathcal{T}$ is the category of graded $K$-vector spaces in $n$ periodic degrees, of finite rank. It is abelian, and all short exact sequences split.

In a triangulated structure let $f\colon X \to Y$. Write $X = \ker f \oplus X'$ and $Y = f(X) \oplus Y'$. The triangle of $f$ is the sum of the triangles of $\ker f \to 0$, of the isomorphism $X' \to f(X)$ and of $0 \to Y'$. By TR1 and TR2 these three are fixed by the shift. So the class of distinguished triangles is the same in every triangulated structure.

In both enhancements the complex of endomorphisms of $F$ is a dg algebra with the graded algebra $F$ as its cohomology, because $\operatorname{Hom}_{\mathcal{T}}(F, F[m])$ is $F$ in degree $m$. The difference is in the higher products that a dg algebra leaves on its cohomology. In the example of the paper one algebra has none, and the other one has a product of $n + 2$ factors that no change of the choices removes. For this $K$ must be large. The paper takes the field $K = k(x_1, \dots, x_{n+1})$ of rational functions.
:::

::: solution exr:tdrf-dimensions
The program is in `examples/A10/tdrf`. Over $R$ all groups $\operatorname{Ext}^i$ with $i \geq 2$ are $0$. The dimensions of $\operatorname{Hom}$ and $\operatorname{Ext}^1$ are those of @exr:tdrf-five, so there are $15$ pairs with $\operatorname{Hom} \neq 0$ and $5$ with $\operatorname{Ext}^1 \neq 0$. For the summands $[1, 1]$, $[1, 3]$, $[3, 3]$ of $T$ all groups $\operatorname{Ext}^1$ are $0$. Over $R/ke_{13}$ the program finds in addition $\operatorname{Ext}^2(S_3, S_1) = k$, and no other group in degree $2$.
:::

::: solution exr:tdrf-lean
```lean
import Mathlib

open CategoryTheory

variable {C D H : Type*} [Category C] [Category D] [Category H]

theorem right_derived_unique {F : C ⥤ H} {L : C ⥤ D} (W : MorphismProperty C)
    [L.IsLocalization W] (RF RF' : D ⥤ H) (α : F ⟶ L ⋙ RF) (β : F ⟶ L ⋙ RF')
    [RF.IsRightDerivedFunctor α W] [RF'.IsRightDerivedFunctor β W] :
    Nonempty (RF ≅ RF') :=
  ⟨Functor.rightDerivedUnique RF RF' α β W⟩
```
The class says that $\alpha$ makes `RF` the left Kan extension of $F$ along the localization functor `L`. The isomorphism is the one that the universal property gives.
:::
