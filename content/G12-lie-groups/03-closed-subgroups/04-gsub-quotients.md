---
title: Coset spaces
---

Let $H$ be a subgroup of a Lie group $G$, and let $\pi \colon G \to G/H$, $\pi(g) = gH$, be the map to the set of [[coset|cosets]]. We give $G/H$ the quotient topology: a set $V \subseteq G/H$ is open exactly if $\pi^{-1}(V)$ is open. Then $\pi$ is an open map. Indeed, if $U \subseteq G$ is open, then $\pi^{-1}(\pi(U)) = UH$ is a union of the open sets $Uh$.

::: example ex:gsub-rq (A quotient that is not a Hausdorff space)
Let $G = \mathbb{R}$ and $H = \mathbb{Q}$. A nonempty open set $V$ of $\mathbb{R}/\mathbb{Q}$ has an inverse image that contains an interval. This inverse image is a union of cosets $x + \mathbb{Q}$, and each coset meets the interval. So $V$ is the whole space. Two different points have no disjoint neighborhoods, and $\mathbb{R}/\mathbb{Q}$ is not a Hausdorff space. It has as many points as $\mathbb{R}$.
:::

## The theorem

::: theorem thm:gsub-quotient (The quotient manifold) {lean="none: Mathlib has no smooth structure on the quotient G/H"}
Let $H$ be a closed subgroup of a Lie group $G$.

1. $G/H$ is a Hausdorff space, and it has exactly one smooth structure for which $\pi \colon G \to G/H$ is a [[submersion|submersion]]. Its dimension is $\dim G - \dim H$.
2. The action $G \times G/H \to G/H$, $(g, xH) \mapsto gxH$, is smooth and transitive.
3. $d\pi_e$ is onto with the kernel $\mathfrak{h}$. So $T_{eH}(G/H) = \mathfrak{g}/\mathfrak{h}$.
:::

::: proof
*The topology.* The images of a countable base of $G$ form a countable base of $G/H$, since $\pi$ is open. Let $xH \ne yH$. The set $\{ (a, b) \in G \times G : a^{-1}b \in H \}$ is closed because $H$ is closed, and $(x, y)$ is not in it. So there are open sets $A \ni x$ and $B \ni y$ such that $a^{-1}b \notin H$ for $a \in A$, $b \in B$. Then $\pi(A)$ and $\pi(B)$ are open and disjoint.

*A slice.* Take $\mathfrak{m}$, $\Phi$ and $W$ from the proof of @thm:gsub-closed-subgroup. So $\Phi(Y, X) = \exp Y\exp X$ is a diffeomorphism of $U_{\mathfrak{m}} \times U_{\mathfrak{h}}$ onto $W$, and $H \cap W = \exp U_{\mathfrak{h}}$. Let $V \subseteq U_{\mathfrak{m}}$ be a ball about $0$ that is so small that $\exp(-Y')\exp Y \in W$ for $Y, Y' \in V$. We claim that
$$ \Psi \colon V \times H \to G , \qquad \Psi(Y, h) = (\exp Y)h $$ {#eq:gsub-tube}
is a diffeomorphism onto an open set of $G$.

It is injective. Let $(\exp Y)h = (\exp Y')h'$. Then $\exp(-Y')\exp Y = h'h^{-1}$ is in $H \cap W$, so it is $\exp X$ with $X \in U_{\mathfrak{h}}$. Hence $\Phi(Y, 0) = \exp Y = \exp Y'\exp X = \Phi(Y', X)$. As $\Phi$ is injective, $Y = Y'$ and $X = 0$, and then $h = h'$. The differential of $\Psi$ is invertible at the points $(Y, e)$, because there $\Psi$ is $\Phi$ in the coordinates $h = \exp X$. Since $\Psi(Y, hh') = \Psi(Y, h)h'$, it is invertible at all points. An injective map with invertible differentials is a diffeomorphism onto an open set.

*Charts.* For $g \in G$ let $\varphi_g \colon V \to G/H$, $\varphi_g(Y) = g(\exp Y)H$. It is continuous. It is injective, since $\Psi$ is. If $V' \subseteq V$ is open, then $\varphi_g(V') = \pi(g\Psi(V' \times H))$ is open. So $\varphi_g$ is a homeomorphism onto an open set $N_g$ that contains $gH$. For $x \in \pi^{-1}(N_g) = g\Psi(V \times H)$ let $\sigma_g(x) \in V$ be the first component of $\Psi^{-1}(g^{-1}x)$. This is a smooth map, and
$$ \varphi_g^{-1}(xH) = \sigma_g(x) . $$ {#eq:gsub-chart}
So the change of charts is $\varphi_{g'}^{-1}\varphi_g(Y) = \sigma_{g'}(g\exp Y)$, which is smooth. The charts $\varphi_g^{-1}$ form a smooth atlas of dimension $\dim \mathfrak{m} = \dim G - \dim H$. In these charts $\pi$ is $\sigma_g$, a diffeomorphism followed by a projection. So $\pi$ is a submersion.

*Uniqueness.* Suppose that $\pi$ is a submersion for two smooth structures. The identity from the first to the second, composed with $\pi$, is $\pi$, which is smooth. So the identity is smooth by @cor:sie-characteristic. The same holds for its inverse.

*Parts 2 and 3.* The map $\mathrm{id} \times \pi \colon G \times G \to G \times G/H$ is a surjective submersion. The action composed with it is $(g, x) \mapsto \pi(gx)$, which is smooth. So the action is smooth by @cor:sie-characteristic. It is transitive, since $g(eH) = gH$. Finally, $d\pi_e$ is onto, and it is $0$ on $\mathfrak{h}$ because $\pi$ is constant on $H$. The dimensions show that the kernel is $\mathfrak{h}$.
:::

The manifold $G/H$ is called a **coset space of a Lie group**. The set $\exp V$ is a slice across the cosets (@fig:gsub-slice). It must be small. In the figure a segment across $H$ that is longer than $1/\sqrt{13}$ meets some coset twice. A map $f$ from $G/H$ to a manifold is smooth exactly if $f \circ \pi$ is smooth on $G$, by @cor:sie-characteristic.

::: figure fig:gsub-slice {fig=g12-gsub-slice width=1.0}
A slice for $G = T^2$ and $H = L_{2/3}$. (a) The slice $\exp V$ is the thick segment. It crosses each coset near $H$ once, so $V \times H$ is a band on the torus. (b) In $G/H$, a circle, each coset is one point, and the slice is an arc. It is a chart about the point $eH$.
:::

## Quotient groups

::: corollary cor:gsub-quotient-group (Quotient groups and homomorphisms) {lean="none: the proof needs the smooth structure on the quotient G/H, which Mathlib does not have"}
Let $G$ be a Lie group and $N$ a closed normal subgroup.

1. $G/N$ is a Lie group. The Lie algebra $\mathfrak{n}$ of $N$ is an ideal of $\mathfrak{g}$, and the Lie algebra of $G/N$ is $\mathfrak{g}/\mathfrak{n}$.
2. Let $F \colon G \to G'$ be a homomorphism of Lie groups. Then $G/\ker F$ is isomorphic to the image $F(G)$, a Lie subgroup of $G'$. If $F$ is onto and $G$ has a countable base, then $G/\ker F \cong G'$.
3. Let $H$ be a closed subgroup with a countable base, such that $HN$ is closed. Then $H/(H \cap N) \cong HN/N$.
4. Let $M \supseteq N$ be a closed normal subgroup of $G$, where $G$ has a countable base. Then $(G/N)/(M/N) \cong G/M$.
:::

::: proof
1\. The product of $G/N$ composed with the surjective submersion $\pi \times \pi$ is $(x, y) \mapsto \pi(xy)$, which is smooth. So the product is smooth by @cor:sie-characteristic, and in the same way the inverse. Now $\pi$ is a homomorphism of Lie groups, and $d\pi_e$ is a homomorphism of Lie algebras. It is onto with the kernel $\mathfrak{n}$, so $\mathfrak{n}$ is an ideal and $\mathfrak{g}/\mathfrak{n}$ is the Lie algebra of $G/N$.

2\. Let $N = \ker F$, which is closed. The map $\bar F \colon G/N \to G'$, $gN \mapsto F(g)$, is well defined and injective, and $\bar F \circ \pi = F$ is smooth. So $\bar F$ is an injective homomorphism of Lie groups, and its image is a Lie subgroup. If $F$ is onto, then $\bar F$ is bijective, and @cor:gliea-bijective applies.

3\. The group $HN$ is closed, so it is a Lie group with the closed normal subgroup $N$. Each coset in $HN/N$ has the form $hN$. So the homomorphism $H \to HN/N$, $h \mapsto hN$, is onto. Its kernel is $H \cap N$. Use part 2.

4\. The homomorphism $G/N \to G/M$, $gN \mapsto gM$, is smooth and onto, with the kernel $M/N$. Use part 2.
:::

::: example ex:gsub-quotients (Three quotients)
The homomorphism $t \mapsto e^{2\pi it}$ gives $\mathbb{R}/\mathbb{Z} \cong U(1)$. The determinant $U(n) \to U(1)$ gives $U(n)/SU(n) \cong U(1)$. The homomorphism of @thm:lgp-su2-so3 from $SU(2)$ onto $SO(3)$ gives $SU(2)/\{\pm I\} \cong SO(3)$.
:::

::: pitfall pit:gsub-hn
In part 3 the set $HN$ need not be closed. In $\mathbb{R}$ let $H = \mathbb{Z}$ and $N = \sqrt 2 \, \mathbb{Z}$. Both are closed, but $H + N$ is dense and countable. If one of $H$ and $N$ is compact, then $HN$ is closed.
:::

::: check chk:gsub-quotients
1. What are the points and the dimension of $GL(n, \mathbb{R})/SL(n, \mathbb{R})$? Name the group.
2. Let $H$ be open in $G$. Describe the manifold $G/H$.
3. Which homomorphism shows that $\mathbb{C}^*/\{ z : |z| = 1 \}$ is isomorphic to $\mathbb{R}_{>0}$?
:::
