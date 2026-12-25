---
title: The group of homotopy spheres
---

How many exotic spheres are there? A list has no structure. But two spheres have a connected sum, and it is again a sphere. Kervaire and Milnor saw that this makes the set of all homotopy spheres of one dimension a group [@kervairemilnor1963].

A connected sum depends on orientations. So all homotopy spheres are now oriented, and $-\Sigma$ is $\Sigma$ with the other orientation. An *oriented h-cobordism* from $\Sigma$ to $\Sigma'$ is an oriented [[h-cobordism]] $W$ with $\partial W = \Sigma' - \Sigma$.

::: definition def:exot-theta (The group $\Theta_n$) {lean="none: Mathlib has no cobordism relation and no connected sum"}
Let $n \geq 3$. $\Theta_n$ is the set of all oriented homotopy spheres of dimension $n$ up to oriented h-cobordism. With the connected sum it is the **group of homotopy spheres** of dimension $n$.
:::

::: theorem thm:exot-group (Kervaire and Milnor) {lean="none: Mathlib has no cobordism relation and no connected sum"}
Let $n \geq 3$.

1. $[\Sigma] + [\Sigma'] = [\Sigma \# \Sigma']$ is well defined on $\Theta_n$. It makes $\Theta_n$ a commutative group with the neutral element $[S^n]$, and $-[\Sigma] = [-\Sigma]$.
2. $[\Sigma] = 0$ exactly if $\Sigma$ is the boundary of a compact simply connected manifold with the homology of a point.
3. For $n \geq 5$ two oriented homotopy spheres have the same class exactly if there is a diffeomorphism between them that preserves the orientation. For $n \geq 5$ the class $[\Sigma]$ is $0$ exactly if $\Sigma$ is diffeomorphic to $S^n$.
:::

The proof takes most of this section. The steps are: the relation, the sum of cobordisms, the laws, and the inverse.

## The sum of two cobordisms

*Connected sums of homotopy spheres are homotopy spheres.* Both pieces of $\Sigma \# \Sigma'$ are simply connected by @exr:hcob-minus-disc, and they meet in $S^{n-1}$. So $\Sigma \# \Sigma'$ is simply connected. By @prop:tubn-sum-homology it has the cohomology of $S^n$, and by duality the homology of $S^n$.

*The relation is an equivalence relation.* The cylinder $[0, 1] \times \Sigma$ shows $\Sigma \sim \Sigma$. If $W$ goes from $\Sigma$ to $\Sigma'$, then $-W$ goes from $\Sigma'$ to $\Sigma$. Let $W$ go from $\Sigma$ to $\Sigma'$ and $W'$ from $\Sigma'$ to $\Sigma''$. Then $W \cup_{\Sigma'} W'$ is simply connected by van Kampen. By excision $H_*(W \cup W', W) \cong H_*(W', \Sigma') = 0$, and $H_*(W, \Sigma) = 0$. So $H_*(W \cup W', \Sigma) = 0$, and @prop:hcob-homology-form shows that the union is an h-cobordism.

::: lemma lem:exot-sum-cobordism (An h-cobordism plus a sphere) {lean="none: Mathlib has no cobordism relation and no connected sum"}
Let $n \geq 3$, let $W$ be an oriented h-cobordism from $\Sigma_0$ to $\Sigma_1$, and let $\Sigma'$ be an oriented homotopy sphere. All spheres have the dimension $n$. Then there is an oriented h-cobordism from $\Sigma_0 \# \Sigma'$ to $\Sigma_1 \# \Sigma'$.
:::

::: proof
*Plan.* A connected sum removes a disc and glues in the rest of $\Sigma'$. We do this for all times $t \in [0, 1]$ together, along an arc through $W$.

*The tube.* $W$ is connected and has the dimension $n + 1 \geq 4$. So there is a smooth embedded arc $c \colon [0, 1] \to W$ from a point of $\Sigma_0$ to a point of $\Sigma_1$ that is perpendicular to the boundary at its ends and otherwise lies inside. For we can take a path that is straight in collars of both ends, and in dimension at least $3$ a path in general position has no double points. The normal bundle of an arc is trivial. So a tube around the arc is an embedding
$$ A \colon D^n \times [0, 1] \to W , \qquad A(\mathbf{0}, t) = c(t) , \qquad A(D^n \times i) \subset \Sigma_i \ \text{ for } i = 0, 1 . $$ {#eq:exot-tube}
Choose $A$ such that the direction of $t$, followed by a positive frame of $D^n$, is positive in $W$. Since $\partial W = \Sigma_1 - \Sigma_0$, both $A(\cdot, 0)$ and $A(\cdot, 1)$ then preserve the orientation.

*The gluing.* Let $g \colon D^n \to \Sigma'$ be an embedding that reverses the orientation. Let $V$ be the union of $X = W \setminus c([0, 1])$ and $Y = (\Sigma' \setminus g(\mathbf{0})) \times [0, 1]$, glued by
$$ A(\rho u, t) \sim \bigl( g((1 - \rho)u), \, t \bigr) , \qquad 0 < \rho < 1 , \ u \in S^{n-1} . $$ {#eq:exot-sum-gluing}
Orient $Y$ also by the direction of $t$ first, followed by the orientation of $\Sigma'$. We glue open sets by a diffeomorphism, so there are no corners. It preserves the orientation, since both $g$ and $\rho \mapsto 1 - \rho$ reverse it. $V$ is the union of two compact parts, where $\rho \geq \frac12$ in the first and $\rho \leq \frac12$ in the second, and they meet where $\rho = \frac12$. So $V$ is a compact Hausdorff space. For $t = 0$ and $t = 1$ we see by @cor:tubn-cut that the two ends are $V_0 = \Sigma_0 \# \Sigma'$ and $V_1 = \Sigma_1 \# \Sigma'$. Hence $\partial V = V_1 - V_0$. @fig:exot-sum-tube shows the pieces.

*$V$ is simply connected.* The arc has the codimension $n \geq 3$. So the inside of $X$ is simply connected by part 2 of @prop:trnv-complement, and with a collar $X$ is too. $Y$ is simply connected by @exr:hcob-minus-disc. The set $Z = X \cap Y$ is $S^{n-1} \times (0, 1) \times [0, 1]$, which is path connected. By @thm:svk-van-kampen $V$ is simply connected.

*The homology.* We write $X_0$, $Y_0$, $Z_0$ for the parts of $X$, $Y$, $Z$ with $t = 0$, that is, the parts in $V_0$. The inclusions $Y_0 \to Y$ and $Z_0 \to Z$ are homotopy equivalences. We compare two pairs of Mayer-Vietoris sequences.

First, $W$ is the union of $X$ and the open tube, with the intersection $Z$. In the same way $\Sigma_0$ is the union of $X_0$ and an open disc, with the intersection $Z_0$. The inclusion induces isomorphisms for $\Sigma_0 \to W$, for the disc and the tube, and for $Z_0 \to Z$. By the five lemma it induces isomorphisms $H_*(X_0) \cong H_*(X)$.

Second, $V = X \cup Y$ and $V_0 = X_0 \cup Y_0$ with the intersections $Z$ and $Z_0$. Now we know the isomorphisms for $X$, $Y$ and $Z$. By the five lemma $H_*(V_0) \cong H_*(V)$. So $H_*(V, V_0) = 0$, and $V$ is an h-cobordism by @prop:hcob-homology-form.
:::

## The laws and the inverse

::: proof of="thm:exot-group"
*The sum is well defined.* Let $\Sigma_0 \sim \Sigma_1$ and $\Sigma'_0 \sim \Sigma'_1$. By @lem:exot-sum-cobordism and part 2 of @thm:tubn-connected-sum
$$ \Sigma_0 \# \Sigma'_0 \sim \Sigma_1 \# \Sigma'_0 \cong \Sigma'_0 \# \Sigma_1 \sim \Sigma'_1 \# \Sigma_1 \cong \Sigma_1 \# \Sigma'_1 . $$ {#eq:exot-sum-defined}
Here a diffeomorphism $\alpha \colon \Sigma \to \Sigma'$ that preserves the orientation gives an h-cobordism: the cylinder $[0, 1] \times \Sigma$, where we identify the end $1 \times \Sigma$ with $\Sigma'$ by $\alpha$.

*The laws.* By @thm:tubn-connected-sum the sum is commutative and associative, and $\Sigma \# S^n \cong \Sigma$.

*Part 2.* Let $\Sigma = \partial P$, where $P$ is compact and simply connected and has the homology of a point. Remove the inside of a small disc $D$ from the inside of $P$. The rest $V$ is simply connected by @prop:trnv-complement, since a point has the codimension $n + 1 \geq 3$. By excision $H_*(V, \partial D) \cong H_*(P, D) = 0$. We orient $P$ such that $\partial V = \Sigma - \partial D$. So $V$ is an h-cobordism from $S^n$ to $\Sigma$, and $[\Sigma] = 0$. Conversely, let $V$ be an h-cobordism from $S^n$ to $\Sigma$. Then $P = D^{n+1} \cup V$ is simply connected, and $H_*(P, D^{n+1}) \cong H_*(V, S^n) = 0$.

*The inverse.* Let $f \colon D^n \to \Sigma$ be an embedding that preserves the orientation, and let $\Sigma^\circ = \Sigma \setminus f(\operatorname{int} D^n)$. Let $P$ be the product $\Sigma^\circ \times [0, 1]$ with smooth corners, as in @prop:tubn-corners. Its boundary consists of two copies of $\Sigma^\circ$ and the strip $\partial\Sigma^\circ \times [0, 1]$ between them. The strip is a collar. So by @cor:tubn-cut $\partial P$ is the [[double-of-manifold|double]] of $\Sigma^\circ$. One of the two copies has the other orientation.

The same double is $\Sigma \# (-\Sigma)$: as an embedding into $-\Sigma$ the map $f$ reverses the orientation, so we may take $g = f$ in @eq:tubn-connected-sum, and the gluing map $g \circ f^{-1}$ is the identity. By @exr:hcob-minus-disc $\Sigma^\circ$ is simply connected and has the homology of a point, and so has $P$. By part 2 $[\Sigma \# (-\Sigma)] = 0$.

*Part 3.* This is part 2 of @cor:hcob-diffeomorphic. A diffeomorphism between $\Sigma$ and $S^n$ that reverses the orientation becomes one that preserves it after a reflection of $S^n$.
:::

::: figure fig:exot-sum-tube {fig=g9-exot-sum-tube width=1.0}
The proof of @lem:exot-sum-cobordism, one dimension of the spheres drawn. (a) The h-cobordism $W$ with the arc $c$ and the tube $A$. (b) The product of $\Sigma'$ without a disc with $[0, 1]$. (c) The result $V$ goes from $\Sigma_0 \# \Sigma'$ to $\Sigma_1 \# \Sigma'$.
:::

*Dimension 7.* Since $\Omega_7 = 0$, as we said in @sec:exot-invariant, the number $\ell$ is defined for each oriented homotopy 7-sphere. By @cor:hcob-diffeomorphic two of them in the same class are diffeomorphic by a map that preserves the orientation, so they have the same $\ell$. By @thm:exot-milnor-invariant $\ell$ is a homomorphism $\Theta_7 \to \mathbb{Z}/7$. The elements $[M_{h,j}]$ with $h + j = 1$ and $[\Sigma_E]$ lie in $\Theta_7$.

*Small dimensions.* For $n = 2$ each homotopy sphere is $S^2$ by @thm:hndl-surfaces. For $n = 3$ each one is $S^3$, by the theorem of Perelman [@perelman2002]. So $\Theta_3 = 0$. For $n = 4$ Kervaire and Milnor proved $\Theta_4 = 0$ [@kervairemilnor1963]. This says that each homotopy 4-sphere is h-cobordant to $S^4$. It does not say that it is diffeomorphic to $S^4$, because the h-cobordism theorem needs $\dim W \geq 6$.

## Twisted spheres

By Smale's theorem a homotopy sphere consists of two discs. So the whole information lies in the gluing map.

::: definition def:exot-twisted-sphere (Twisted sphere) {lean="none: Mathlib has no gluing of manifolds with boundary"}
Let $\varphi$ be a diffeomorphism of $S^{n-1}$ that preserves the orientation, $n \geq 2$. The oriented closed manifold
$$ \Sigma_\varphi = D^n \cup_\varphi (-D^n) $$ {#eq:exot-twisted}
is the **twisted sphere** of $\varphi$. A point $x$ of the boundary of the first disc is identified with the point $\varphi(x)$ of the second.
:::

The boundary of $-D^n$ is $-S^{n-1}$. So $\varphi$ reverses the boundary orientations, and by part 4 of @prop:tubn-gluing the orientations of the two discs fit.

::: proposition prop:exot-twisted (Twisted spheres) {lean="none: Mathlib has no gluing of manifolds with boundary"}
1. $\Sigma_\varphi$ is homeomorphic to $S^n$.
2. There is a diffeomorphism $\Sigma_\varphi \to S^n$ that preserves the orientation exactly if $\varphi$ extends to a diffeomorphism of $D^n$.
3. Let $n \geq 6$. For each oriented homotopy sphere $\Sigma$ of dimension $n$ there is a $\varphi$ and a diffeomorphism $\Sigma \cong \Sigma_\varphi$ that preserves the orientation.
:::

::: proof
*Part 1.* This is @eq:hcob-cone.

*Part 2.* Let $\Phi$ be a diffeomorphism of $D^n$ that extends $\varphi$. It preserves the orientation, since $\varphi$ does. The identity on the first disc and $\Phi^{-1}$ on the second disc fit together, and part 2 of @prop:tubn-isotopic-gluing gives a diffeomorphism from $\Sigma_\varphi$ to $\Sigma_{\mathrm{id}} = S^n$.

Conversely, let $F \colon \Sigma_\varphi \to S^n = D^n \cup_{\mathrm{id}} (-D^n)$ be a diffeomorphism that preserves the orientation. The restriction of $F$ to the first disc and the inclusion of the first disc of $S^n$ are two embeddings $D^n \to S^n$ that preserve the orientation. By @thm:tubn-disc a diffeomorphism of $S^n$ takes one to the other. We compose $F$ with it. So we may assume that $F$ is the identity from the first disc to the first disc. Then $F$ maps the second disc to the second disc by a diffeomorphism $\beta$ of $D^n$. Let $x \in S^{n-1}$ be a point of the first boundary. In $\Sigma_\varphi$ it is the point $\varphi(x)$ of the second disc, and in $S^n$ it is the point $x$ of the second disc. So $\beta(\varphi(x)) = x$, and $\beta^{-1}$ extends $\varphi$.

*Part 3.* Let $f \colon D^n \to \Sigma$ be an embedding that preserves the orientation. By part 1 of @thm:hcob-poincare there is a diffeomorphism $g$ from $D^n$ onto $\Sigma \setminus f(\operatorname{int} D^n)$. If $g$ preserves the orientation, compose it with a reflection of $D^n$. So $g$ reverses it. Let $\varphi = g^{-1} \circ f$ on $S^{n-1}$. By @cor:tubn-cut $\Sigma$ is the union of the two discs with the gluing map $\varphi$, and the second disc has the orientation of $-D^n$.
:::

@fig:exot-twisted shows the two sides of part 2. For $n = 5$ part 3 is true too, because each homotopy 5-sphere is diffeomorphic to $S^5$, as we said in @sec:hcob-spheres.

::: figure fig:exot-twisted {fig=g9-exot-twisted width=1.0}
A twisted sphere. (a) Two discs and a diffeomorphism $\varphi$ between their boundaries. (b) If $\varphi$ extends to a diffeomorphism $\Phi$ of the disc, then $\Phi^{-1}$ removes the twist from the second disc. (c) Rays from the centre always give an extension. It is a homeomorphism, but in general it has no derivative at the centre.
:::

::: corollary cor:exot-diffeomorphism-s6 (A diffeomorphism of $S^6$) {lean="none: it needs an exotic sphere, and Mathlib has none"}
There is a diffeomorphism of $S^6$ that preserves the orientation and does not extend to a diffeomorphism of $D^7$.
:::

::: proof
By part 3 of @prop:exot-twisted $M_{2,-1} \cong \Sigma_\varphi$ for some diffeomorphism $\varphi$ of $S^6$. If $\varphi$ extended to $D^7$, then $M_{2,-1}$ would be diffeomorphic to $S^7$. This contradicts @thm:exot-seven-spheres.
:::

By part 3 of @exr:hcob-linear-gluing such a $\varphi$ is also not isotopic to the identity. So exotic spheres of dimension $n$ tell us about the diffeomorphisms of $S^{n-1}$. @exr:exot-mapping-class goes one step further.

::: check chk:exot-group
1. Let $\Sigma$ be an oriented homotopy sphere of dimension $7$ that has a diffeomorphism to itself that reverses the orientation. What follows for $[\Sigma] \in \Theta_7$?
2. Where does the proof of @lem:exot-sum-cobordism use $n \geq 3$?
3. Show that $[M_{2,-1}] + [M_{4,-3}]$ has the number $\ell = 0$. Does it follow that the sum is $S^7$?
4. Let $\varphi$ and $\psi$ be diffeomorphisms of $S^{n-1}$ that preserve the orientation, and let $\psi$ extend to $D^n$. Show that $\Sigma_{\varphi\psi} \cong \Sigma_\varphi$.
:::
