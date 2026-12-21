---
title: The Riemann existence theorem
---

Section 2.3 read a list of permutations off a branched covering of $\mathbb{P}^1$. This section goes the other way. Any list that satisfies the conditions of @prop:brc-monodromy-product comes from a compact Riemann surface, and the surface is unique. So branched coverings of $\mathbb{P}^1$ can be built, and counted, by group theory.

## Surfaces from permutations

Let $B = \{ b_1, \dots, b_m \}$ be a finite subset of $\mathbb{P}^1$, and fix $y_0 \notin B$ and standard loops $\gamma_1, \dots, \gamma_m$ as in Section 2.3. Since $\pi_1(\mathbb{P}^1 \setminus B, y_0)$ is free on $\gamma_1, \dots, \gamma_{m-1}$, a homomorphism $\rho$ from it to $S_n$ is the same as a list of permutations $\sigma_1, \dots, \sigma_m$ with $\sigma_1 \cdots \sigma_m = 1$, where $\sigma_i = \rho[\gamma_i]$.

::: theorem thm:brc-existence (Riemann existence theorem)
Let $\rho \colon \pi_1(\mathbb{P}^1 \setminus B, y_0) \to S_n$ be a homomorphism whose image is transitive on $\{ 1, \dots, n \}$. There is a compact Riemann surface $X$ with a branched covering $f \colon X \to \mathbb{P}^1$ of degree $n$, with branch locus in $B$, and a numbering of $f^{-1}(y_0)$ for which the monodromy of $f$ is $\rho$. If $f' \colon X' \to \mathbb{P}^1$ is another one, there is a biholomorphic map $\varphi \colon X \to X'$ with $f' \circ \varphi = f$.
:::

::: proof
The proof has four steps.

1. Build a covering of $\mathbb{P}^1 \setminus B$ with monodromy $\rho$, by the classification of coverings.
2. Give it charts from $\mathbb{P}^1$.
3. Fill each puncture with one point, as in Section 2.5.
4. Prove uniqueness by the classification again.

*The covering.* The space $Y_0 = \mathbb{P}^1 \setminus B$ is a connected open surface, so it is path-connected, locally path-connected and semilocally simply connected. Let $\pi = \pi_1(Y_0, y_0)$ act on $\{ 1, \dots, n \}$ on the right through $\rho$, and let $H$ be the stabilizer of $1$. The action is transitive, so $H$ has index $n$. By part 1 of @thm:covr-classification there is a path-connected covering $p \colon (X_0, x_0) \to (Y_0, y_0)$ with $p_* \pi_1(X_0, x_0) = H$, and it has $n$ sheets. By @prop:covr-sheets the map $H [\gamma] \mapsto x_0 \cdot [\gamma]$ is a bijection from the right cosets of $H$ to $p^{-1}(y_0)$, and it carries right multiplication to the action on the fibre. The map $H [\gamma] \mapsto 1^{\rho [\gamma]}$ is a bijection from the right cosets to $\{ 1, \dots, n \}$ with the same property. Number $p^{-1}(y_0)$ by the composite, so that the monodromy of $p$ is $\rho$.

*Charts.* Let $V \subset Y_0$ be an evenly covered disc in a chart $w$ of $\mathbb{P}^1$. On each sheet over $V$ use $w \circ p$ as a chart. Two such charts differ by a transition map of $\mathbb{P}^1$, so they form a holomorphic atlas on $X_0$, and $p$ is holomorphic. The space $X_0$ is Hausdorff, since points in different fibres have disjoint preimages of disjoint discs and points in one fibre lie in disjoint sheets. It has a countable base, since it is covered by $n$ sheets over each of countably many discs.

*Filling the punctures.* Let $b \in B$, with a chart $w$, $w(b) = 0$, and a punctured disc $D^\ast = \{ 0 < |w| < \delta \}$ with no point of $B$. The preimage of $D^\ast$ is a covering with $n$ sheets. By the fact of Section 2.5 about the coverings of a punctured disc, each of its components has a holomorphic coordinate $t$ with $w = t^k$ for some $k$. Add a point at $t = 0$ to each component, with the chart $t$, and do this for each $b \in B$. As in the proof of @thm:brc-algebraic-function, the result $X$ is a compact connected Riemann surface, and $p$ extends to a holomorphic map $f \colon X \to \mathbb{P}^1$ that is $t \mapsto t^k$ at the new points. Its fibres over $Y_0$ have $n$ points with multiplicity $1$, so $\deg f = n$, and it has no branch point outside $B$.

*Uniqueness.* Let $f'$ be another such map, and $X'_0 = X' \setminus f'^{-1}(B)$. The fibre actions of $X_0$ and $X'_0$ over $y_0$ are both $\rho$, so the stabilizers of the points numbered $1$ are both $H$. By part 2 of @thm:covr-classification there is a homeomorphism $\varphi \colon X_0 \to X'_0$ with $p' \circ \varphi = p$. Locally $\varphi$ is the inverse of a sheet of $p'$ composed with $p$, so it is holomorphic. At a new point of $X$ with chart $t$, the map $\varphi$ sends a punctured disc $0 < |t| < r$ onto a component of the preimage of $D^\ast$ in $X'_0$, with a chart $t'$. Both $t^k$ and $t'^{k'}$ equal $w$, and $k = k'$ since both count the sheets of this component. So $t' \circ \varphi / t$ is a continuous $k$th root of unity on a connected set, hence a constant, and $\varphi$ extends by $t \mapsto \zeta t$. The extended map has the inverse built in the same way from $\varphi^{-1}$.
:::

In terms of the permutations, the theorem says: for each list $\sigma_1, \dots, \sigma_m$ in $S_n$ with $\sigma_1 \cdots \sigma_m = 1$ that generates a transitive group, there is one branched covering of $\mathbb{P}^1$ with these local monodromies. By part 1 of @prop:brc-monodromy-product its multiplicities over $b_i$ are the cycle lengths of $\sigma_i$, so its genus follows from @eq:brc-riemann-hurwitz before the surface is built. Renumbering the fibre conjugates all the $\sigma_i$ by one permutation $\tau$. So the branched coverings of degree $n$ with branch locus in $B$, up to isomorphism over $\mathbb{P}^1$, correspond to the transitive lists with product $1$, up to simultaneous conjugation. This is Hurwitz's form of the theorem [@hurwitz1891a].

::: example ex:brc-existence-torus (A torus with three sheets)
Take $n = 3$, four points $b_1, \dots, b_4$, and $\sigma_1 = \sigma_2 = (1 \, 2)$, $\sigma_3 = (1 \, 2 \, 3)$, $\sigma_4 = (1 \, 3 \, 2)$. The product is $1$, and $(1 \, 2)$ and $(1 \, 2 \, 3)$ generate $S_3$, which is transitive. The cycle types give $e = 2, 1$ over $b_1$ and $b_2$, and $e = 3$ over $b_3$ and $b_4$. So $2g - 2 = 3(-2) + 1 + 1 + 2 + 2 = 0$, and the theorem gives a torus with a map of degree $3$ to $\mathbb{P}^1$, branched over the four points.
:::

## Groups as monodromy

Let $G$ be a finite group, with elements $g_1, \dots, g_m$ that generate it and satisfy $g_1 \cdots g_m = 1$. Let $\pi$ act on $G$ on the right by $x \cdot [\gamma_i] = x g_i$. This is transitive, since the $g_i$ generate $G$. The theorem gives a branched covering $f \colon X \to \mathbb{P}^1$ of degree $|G|$ whose fibre over $y_0$ is $G$. Right multiplication by $g_i$ has all its cycles of length the order $m_i$ of $g_i$, so each of the $|G| / m_i$ points over $b_i$ has $e = m_i$, and
$$ 2g - 2 = |G| \Big( -2 + \sum_{i=1}^{m} \Big( 1 - \frac{1}{m_i} \Big) \Big) . $$ {#eq:brc-regular-genus}

Each point of $G$ has the same stabilizer in $\pi$, the kernel of the action. So for $h \in G$, part 2 of @thm:covr-classification with the basepoints $1$ and $h$ gives a deck transformation of $X_0$ over $\mathbb{P}^1 \setminus B$ that sends $1$ to $h$. By @eq:covr-deck-commutes it is left multiplication by $h$ on the fibre. As in the uniqueness part of the proof, this extends to an automorphism of $X$ with $f \circ h = f$. So $G$ acts on $X$ by automorphisms, and it permutes each fibre of $f$ transitively.

For the group of order $168$ with generators of orders $2$, $3$ and $7$ whose product is $1$, @eq:brc-regular-genus gives $2g - 2 = 168 (-2 + \frac{1}{2} + \frac{2}{3} + \frac{6}{7}) = 4$, so $g = 3$. Such a group exists, and Section 2.7 meets its surface, the Klein quartic. The tests of the Go package build the $168$-point permutations from $2 \times 2$ matrices modulo $7$, and check this count with @alg:brc-genus.

The theorem builds $X$ by topology, and it does not show that $X$ is the surface of an algebraic function as in Section 2.5. That needs a nonconstant meromorphic function $y$ on $X$ that separates the points of a general fibre of $f$. Chapter 8 finds such functions with the Riemann-Roch theorem, and so proves the algebraic form of the existence theorem: each compact Riemann surface is the surface of some irreducible $F(x, y) = 0$.

::: check chk:brc-existence
1. Is there a branched covering of $\mathbb{P}^1$ with local monodromies $(1 \, 2)$, $(1 \, 2)$, $(3 \, 4)$, $(3 \, 4)$? Why or why not?
2. Find the genus of the covering with local monodromies $(1 \, 2 \, 3 \, 4)$, $(1 \, 2 \, 3 \, 4)$, $(1 \, 2 \, 3 \, 4)$, $(1 \, 2 \, 3 \, 4)$.
3. Apply @eq:brc-regular-genus to a cyclic group of order $n$ with generator $c$, and $g_1 = c$, $g_2 = c^{-1}$. Which surface and map do you get?
:::
