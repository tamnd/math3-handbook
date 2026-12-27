---
title: Quotients by free actions
---

Let a Lie group $G$ act smoothly on a manifold $P$. All actions are from the left, as in Chapter 5, and we write $gx$ for $g \cdot x$ and $\theta_g$ for the map $x \mapsto gx$. The set of the orbits is $P/G$, with the [[quotient-topology|quotient topology]], and $\pi \colon P \to P/G$ is the projection. The action is *free* if $gx = x$ for one point $x$ implies $g = e$. In this section we give $P/G$ charts and decide which forms go down to it.

## Slices

::: theorem thm:redu-quotient (Quotients by free actions) {lean="none: Mathlib has no quotient manifolds of Lie group actions"}
Let a compact Lie group $G$ act smoothly and freely on a nonempty manifold $P$. Then $P/G$ has exactly one smooth structure for which $\pi \colon P \to P/G$ is a [[submersion]]. Its dimension is $\dim P - \dim G$. Each point of $P/G$ has an open neighborhood $V$ and a diffeomorphism
$$ \Phi \colon G \times V \to \pi^{-1}(V) , \qquad \pi(\Phi(g, v)) = v , \quad \Phi(hg, v) = h\,\Phi(g, v) . $$ {#eq:redu-local-product}
:::

The group does not have to be connected. A finite group is the case $\dim G = 0$.

The proof builds the charts from small pieces that cross the orbits. A *slice* at $x$ is an embedded submanifold $S \ni x$ such that the map $F \colon G \times S \to P$, $F(g, s) = gs$, is a diffeomorphism onto an open set. So $S$ meets each orbit in one point at most. @fig:redu-slice shows a slice.

::: figure fig:redu-slice {fig=g16-redu-slice width=0.85}
(a) The orbit of $x$ with a slice $S$. The set $GS$ is a neighborhood of the whole orbit. Each orbit in it meets $S$ in one point. (b) The quotient near $\pi(x)$. The projection maps $S$ onto an open set $V$, and $S$ is a chart of the quotient.
:::

::: proof
*Step 1: a slice at each point.* Let $x \in P$. If $\xi_P(x) = 0$ for some $\xi \in \mathfrak{g}$, then the integral curve $\exp(t\xi)x$ of $\xi_P$ is constant. The action is free, so $\exp(t\xi) = e$ for all $t$, and $\xi = 0$. So the vectors $\xi_P(x)$ form a space of the dimension $\dim G$. In a chart at $x$ take a piece $S_0$ of an affine subspace through $x$ whose directions are a complement of this space. The derivative of $F(g, s) = gs$ at $(e, x)$ is $(\xi, v) \mapsto \xi_P(x) + v$, an isomorphism.

The points $s \in S_0$ for which $dF_{(e,s)}$ is an isomorphism form an open set $S_1 \ni x$. Since $F(hg, s) = \theta_h(F(g, s))$, the derivative is an isomorphism on all of $G \times S_1$. So $F$ is a local diffeomorphism there (@thm:tgt-inverse-function).

We claim that $F$ is injective on $G \times S$ for a neighborhood $S \subseteq S_1$ of $x$. If not, there are points $s_k \to x$ and $s_k' \to x$ in $S_1$ and group elements with $g_ks_k = g_k's_k'$ and $(g_k, s_k) \ne (g_k', s_k')$. Let $h_k = (g_k')^{-1}g_k$. Then $h_ks_k = s_k'$ and $h_k \ne e$. As $G$ is compact, we may assume $h_k \to h$. In the limit $hx = x$, so $h = e$. Now $(h_k, s_k)$ and $(e, s_k')$ are different points near $(e, x)$ with the same image. This contradicts the inverse function theorem at $(e, x)$. So $F$ is an injective local diffeomorphism on $G \times S$, hence a diffeomorphism onto its open image.

*Step 2: the topology.* If $W \subseteq P$ is open, then $\pi^{-1}(\pi(W))$ is the union of the open sets $gW$, so $\pi(W)$ is open. So $\pi$ is an open map, and the images of a countable base of $P$ are a countable base of $P/G$. The quotient is Hausdorff. If two orbits $Gx \ne Gy$ had no disjoint neighborhoods, there would be $x_k \to x$, $y_k \to y$ and $g_k \in G$ with $g_kx_k = y_k$. For a subsequence $g_k \to g$, and $gx = y$. This is a contradiction.

*Step 3: the charts.* Let $S$ be a slice that lies in one chart of $S_0$. If $s$ and $s'$ in $S$ lie in one orbit, then $F(g, s) = F(e, s')$ for some $g$, and $s = s'$. So $\pi|_S$ is injective. It is open: for $S' \subseteq S$ open in $S$, the set $GS' = F(G \times S')$ is open and $\pi(S') = \pi(GS')$. So $\pi|_S$ is a homeomorphism onto an open set $V$. Let $\sigma \colon V \to S$ be its inverse. We take $\sigma$ as a chart. For a second slice $S'$ with the map $F'$ and the inverse $\sigma'$, the change of charts $\sigma' \circ \pi|_S$ is $(F')^{-1}$, followed by the projection to $S'$. So it is smooth.

In these charts $\pi$ is $F^{-1}$, followed by the projection to $S$, so it is a submersion. The map $\Phi(g, v) = g\,\sigma(v)$ has the properties @eq:redu-local-product.

*Uniqueness.* For two such structures the identity of $P/G$ is smooth in both directions by @cor:sie-characteristic.
:::

Compactness was used twice, and both times it gave a limit of group elements. For the free action of $\mathbb{R}$ on the torus by a dense line no such limit exists.

::: example ex:redu-hopf-quotient (Spheres and projective spaces)
The circle $\mathbb{R}/\mathbb{Z}$ acts freely on the unit sphere $S^{2n+1} \subset \mathbb{C}^{n+1}$ by $t \cdot z = e^{-2\pi it}z$. The orbits are the fibers of the projection $S^{2n+1} \to \mathbb{C}P^n$, which is a submersion. By the uniqueness the quotient is $\mathbb{C}P^n$ with its usual charts. For $n = 1$ the [[hopf-map|Hopf map]] $S^3 \to S^2$ is a submersion with the same fibers (@prop:sie-hopf-map). So $\mathbb{C}P^1$ and $S^2$ are diffeomorphic. The group $\{1, -1\}$ acts freely on $S^n$, and its quotient is the real projective space.
:::

## Forms that go down

For a form $\beta$ on $P/G$ the pullback $\pi^*\beta$ is a form on $P$. Which forms on $P$ arise in this way? A pullback does not change along the orbits, and it does not see the directions of the orbits. These two conditions are enough.

::: lemma lem:redu-basic-forms (Basic forms) {lean="none: Mathlib has no quotient manifolds of Lie group actions"}
Let $G$, $P$ and $\pi$ be as in @thm:redu-quotient. A $k$-form $\alpha$ on $P$ is $\pi^*\beta$ for a $k$-form $\beta$ on $P/G$ if and only if

1. $\theta_g^*\alpha = \alpha$ for every $g \in G$, and
2. $\alpha(\xi_P, \cdot, \dots, \cdot) = 0$ for every $\xi \in \mathfrak{g}$.

Then $\beta$ is unique, and $d\alpha = \pi^*d\beta$. In particular $\alpha$ is closed exactly if $\beta$ is closed.
:::

A form with the two properties is called *basic*. For $k = 0$ condition 2 is empty, and the lemma says that invariant functions are functions on the quotient. If $G$ is not connected, condition 1 is needed for every $g$, and not only for the flows of the fields $\xi_P$.

::: proof
Let $\alpha = \pi^*\beta$. Then $\pi \circ \theta_g = \pi$ gives condition 1, and $d\pi(\xi_P) = 0$ gives condition 2. As $d\pi_x$ is onto at each $x$, the pullback $\pi^*$ is injective, so $\beta$ is unique. By @thm:dfm-pullback-d $d\alpha = \pi^*d\beta$, and this is $0$ exactly if $d\beta = 0$.

Conversely let $\alpha$ satisfy the conditions. Let $V$ and $\sigma \colon V \to P$ be as in the last proof, and put $\beta_V = \sigma^*\alpha$. We show $\pi^*\beta_V = \alpha$ on $\pi^{-1}(V)$. Let $x \in \pi^{-1}(V)$ and $v = \pi(x)$. Then $\sigma(v) = gx$ for some $g$. For $a_1, \dots, a_k \in T_xP$ let $b_i = d\sigma(d\pi\,a_i)$ and $c_i = d\theta_g(a_i)$, both in $T_{gx}P$. They have the same image under $d\pi$, so $b_i - c_i$ lies in the kernel of $d\pi_{gx}$. This kernel has the dimension of $G$ and contains the vectors $\xi_P(gx)$, so it consists of them. By condition 2 we may replace the $b_i$ by the $c_i$, one after the other:
$$ (\pi^*\beta_V)(a_1, \dots, a_k) = \alpha(b_1, \dots, b_k) = \alpha(c_1, \dots, c_k) = (\theta_g^*\alpha)(a_1, \dots, a_k) = \alpha(a_1, \dots, a_k) . $$
By the uniqueness the forms $\beta_V$ agree where two sets $V$ overlap, so they are one form $\beta$.
:::

The proof used only that $\pi$ is a surjective submersion with the orbits as fibers, and that the vectors $\xi_P(x)$ fill the kernel of $d\pi_x$. We will need this for the translations, which are not a compact group.

::: check chk:redu-quotient
1. Let $\mathbb{R}/\mathbb{Z}$ act on the torus $T^2$ by $t \cdot (x, y) = (x + t, y)$. Which of the forms $dx$, $dy$ and $f(y)\,dy$ are basic?
2. Let $\mathbb{R}/\mathbb{Z}$ act on $\mathbb{C}$ by $t \cdot z = e^{-2\pi it}z$. Is there a slice at the point $0$?
3. Where does the proof of @thm:redu-quotient use that the action is free?
:::
