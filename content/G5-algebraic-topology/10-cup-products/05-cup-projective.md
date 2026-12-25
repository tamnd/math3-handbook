---
title: Projective spaces
---

This section shows that each class of a projective space is a power of the class of lowest degree.

::: theorem thm:cup-projective (The rings of the projective spaces) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $n \ge 1$.

1. $H^*(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2[\alpha] / (\alpha^{n+1})$, with $\alpha$ of degree $1$.
2. $H^*(\mathbb{C}P^n) \cong \mathbb{Z}[\alpha] / (\alpha^{n+1})$, with $\alpha$ of degree $2$.

In both cases the inclusion of $\mathbb{R}P^{n-1}$ or $\mathbb{C}P^{n-1}$ sends $\alpha$ to $\alpha$.
:::

The groups are known: $H^k(\mathbb{C}P^n) \cong \mathbb{Z}$ for even $k$ from $0$ to $2 n$ and $0$ otherwise (@prop:cell-cpn, @prop:coh-free-case), and $H^k(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2$ for $0 \le k \le n$ (@prop:coh-rpn). The theorem says that $\alpha^k$ generates $H^{2k}(\mathbb{C}P^n)$ for $k \le n$, and the same for $\mathbb{R}P^n$ with degree $k$. We prove part 2. Part 1 has the same proof with real coordinates and $\mathbb{Z}/2$ coefficients, and it is @exr:cup-rpn-proof.

## Restriction to a smaller projective space

By @prop:cw-projective, $\mathbb{C}P^{n-1}$ is the $(2n-2)$-skeleton of $\mathbb{C}P^n$, and $\mathbb{C}P^n / \mathbb{C}P^{n-1} \cong S^{2n}$. The pair is good, so by @prop:exc-good-pair-quotient and @cor:coh-quasi-iso, $H^k(\mathbb{C}P^n, \mathbb{C}P^{n-1}) \cong \tilde{H}^k(S^{2n})$, which is $0$ for $k < 2 n$. The sequence of the pair then shows that the restriction $H^k(\mathbb{C}P^n) \to H^k(\mathbb{C}P^{n-1})$ is an isomorphism for $k \le 2 n - 2$. Composing such maps, the restriction to $\mathbb{C}P^i$ is an isomorphism in the degrees $k \le 2 i$.

So by induction on $n$ it is enough to prove the following. Let $n \ge 2$ and $1 \le i \le n - 1$, and let $a \in H^{2i}(\mathbb{C}P^n)$ and $b \in H^{2n-2i}(\mathbb{C}P^n)$ be generators. Then $a \smile b$ generates $H^{2n}(\mathbb{C}P^n)$. Indeed, let $\alpha \in H^2(\mathbb{C}P^n)$ restrict to the generator of $H^2(\mathbb{C}P^{n-1})$. Restriction is a ring map, so by the induction hypothesis $\alpha^k$ generates $H^{2k}(\mathbb{C}P^n)$ for $k \le n - 1$. Then $\alpha^n = \alpha \smile \alpha^{n-1}$ generates $H^{2n}$, and $\alpha^{n+1} = 0$, since $H^{2n+2}(\mathbb{C}P^n) = 0$. The case $n = 1$ is $\mathbb{C}P^1 = S^2$, where $\alpha^2 \in H^4(S^2) = 0$.

## A local product

For pairs $(X, A)$ and $(Y, B)$ with $A$ open in $X$ and $B$ open in $Y$, the relative cross product of $a \in H^p(X, A; R)$ and $b \in H^q(Y, B; R)$ is $a \times b = p_1^* a \smile p_2^* b$. It lies in $H^{p+q}(X \times Y, A \times Y \cup X \times B; R)$, by @eq:cup-relative.

::: lemma lem:cup-local (The local cross product) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $p, q \ge 1$, and let $a$ and $b$ generate $H^p(\mathbb{R}^p, \mathbb{R}^p \setminus 0) \cong \mathbb{Z}$ and $H^q(\mathbb{R}^q, \mathbb{R}^q \setminus 0) \cong \mathbb{Z}$. Then $a \times b$ generates $H^{p+q}(\mathbb{R}^{p+q}, \mathbb{R}^{p+q} \setminus 0) \cong \mathbb{Z}$.
:::

::: proof
Let $S^p = \mathbb{R}^p \cup \{ \infty \}$. The set $S^p \setminus 0$ is contractible, so $H^p(S^p, S^p \setminus 0) \to H^p(S^p)$ is an isomorphism. Excising $\infty$ gives an isomorphism $H^p(S^p, S^p \setminus 0) \to H^p(\mathbb{R}^p, \mathbb{R}^p \setminus 0)$ (@thm:coh-cohomology-axioms). So $a$ and $b$ come from classes $a''$ and $b''$ of the spheres, which map to generators $a'$ and $b'$ of $H^p(S^p)$ and $H^q(S^q)$.

Let $Z = S^p \times S^q$ and $o = (0, 0)$. Then $a'' \times b'' \in H^{p+q}(Z, Z \setminus o)$. Its image in $H^{p+q}(Z)$ is $a' \times b'$, a generator by @thm:cup-kunneth. Its restriction to $(\mathbb{R}^{p+q}, \mathbb{R}^{p+q} \setminus 0)$ is $a \times b$, and this restriction is an isomorphism by excision of the closed set $S^p \vee S^q = Z \setminus \mathbb{R}^{p+q}$.

It remains to see that $H^{p+q}(Z, Z \setminus o) \to H^{p+q}(Z)$ is an isomorphism. The space $Z$ is $S^p \vee S^q$ with one $(p+q)$-cell, and $o$ lies in that cell. So $Z \setminus o$ deformation retracts onto $S^p \vee S^q$, as in the proof of @thm:svk-attach-cell. By @prop:cup-wedge, $H^{p+q}(S^p \vee S^q) = 0$, and $H^{p+q-1}(Z) \to H^{p+q-1}(S^p \vee S^q)$ is onto, since $a' \times 1$ and $1 \times b'$ restrict to the classes of the two spheres. The sequence of the pair $(Z, Z \setminus o)$ gives the claim.
:::

## The proof

Let $X = \mathbb{C}P^n$, with the points $[z_0 : \cdots : z_n]$, and let $1 \le i \le n - 1$. Consider the linear subspaces
$$ P = \{ z_{i+1} = \cdots = z_n = 0 \} \cong \mathbb{C}P^i , \qquad Q = \{ z_0 = \cdots = z_{i-1} = 0 \} \cong \mathbb{C}P^{n-i} . $$
They meet in the one point $x = [e_i]$, where only $z_i$ is not $0$. Let $A = X \setminus Q$ and $B = X \setminus P$, which are open, with $A \cup B = X \setminus x$. Scaling some coordinates by $t \in [0, 1]$ gives deformation retractions:

1. $A$ onto $\{ z_i = \cdots = z_n = 0 \} \cong \mathbb{C}P^{i-1}$, scaling $z_i, \ldots, z_n$;
2. $B$ onto $\{ z_0 = \cdots = z_i = 0 \} \cong \mathbb{C}P^{n-i-1}$, scaling $z_0, \ldots, z_i$;
3. $X \setminus x$ onto $\Pi = \{ z_i = 0 \} \cong \mathbb{C}P^{n-1}$, scaling $z_i$.

Let $U = \{ z_i \ne 0 \} = X \setminus \Pi$. Setting $z_i = 1$ identifies $U$ with $\mathbb{C}^n = V \times W$, where $V = \mathbb{C}^i$ has the coordinates $z_0, \ldots, z_{i-1}$ and $W = \mathbb{C}^{n-i}$ has the others. Then $U \cap A = (V \setminus 0) \times W$, $U \cap B = V \times (W \setminus 0)$ and $U \cap (A \cup B) = \mathbb{C}^n \setminus 0$. The relative cup products of @eq:cup-relative and their naturality give a commutative diagram
$$ \begin{array}{ccccc} H^{2i}(X) & \times & H^{2n-2i}(X) & \to & H^{2n}(X) \\ \uparrow & & \uparrow & & \uparrow \\ H^{2i}(X, A) & \times & H^{2n-2i}(X, B) & \to & H^{2n}(X, X \setminus x) \\ \downarrow & & \downarrow & & \downarrow \\ H^{2i}(U, U \cap A) & \times & H^{2n-2i}(U, U \cap B) & \to & H^{2n}(U, U \setminus x) \end{array} $$ {#eq:cup-projective-diagram}
with the restrictions as vertical maps. We show that all six vertical maps are isomorphisms. Then a product of generators in the top row corresponds to a product of generators in the bottom row, which generates by @lem:cup-local, and the proof is complete.

*Upward maps.* By the sequence of the pair $(X, A)$, the map $H^{2i}(X, A) \to H^{2i}(X)$ is an isomorphism if $H^{2i-1}(A) = H^{2i}(A) = 0$. This holds since $A$ has the homotopy type of $\mathbb{C}P^{i-1}$, of dimension $2 i - 2$. The same argument works for $B$ and for $X \setminus x$, by the retractions 2 and 3.

*Downward map on the right.* The closed set $\Pi$ lies in the open set $X \setminus x$, so excising $\Pi$ gives an isomorphism.

*Downward maps on the left.* Here $\Pi$ does not lie in $A$, so we compare through $P$. Restriction gives maps
$$ H^{2i}(X, A) \to H^{2i}(U, U \cap A) \to H^{2i}(U \cap P, U \cap P \setminus x) , $$
whose composite is also the composite $H^{2i}(X, A) \to H^{2i}(P, P \setminus x) \to H^{2i}(U \cap P, U \cap P \setminus x)$. In the second route the first map is an isomorphism. Indeed, $P \setminus x$ retracts onto a copy of $\mathbb{C}P^{i-1}$, so as for the upward maps both groups equal $H^{2i}(X)$ and $H^{2i}(P)$, and the restriction to $P = \mathbb{C}P^i$ is an isomorphism. The second map is an excision of $P \cap \Pi$. In the first route the second map is the restriction from $(V \times W, (V \setminus 0) \times W)$ to $(V \times 0, (V \setminus 0) \times 0)$, a homotopy equivalence of pairs. So the first map of the first route is an isomorphism. The map for $B$ is the same with $Q$ in place of $P$.

The bottom row of @eq:cup-projective-diagram is the relative cross product of @lem:cup-local, with $p = 2 i$ and $q = 2 n - 2 i$, pulled back along the projections of $V \times W$. These projections are homotopy equivalences of pairs, so they send generators to generators.

## Consequences

The ring is finer than the groups. The space $S^2 \vee S^4$ has the same groups as $\mathbb{C}P^2$, but by @prop:cup-wedge the square of each class of degree $2$ in it lies in the image of $H^4(S^2) = 0$. In $\mathbb{C}P^2$ the square $\alpha^2$ generates $H^4$, so the two spaces are not homotopy equivalent.

Over $\mathbb{Z}/2$, $\alpha^k \ne 0$ for $k \le n$, so $\alpha^n$ is the generator of $H^n(\mathbb{R}P^n; \mathbb{Z}/2)$. This is the fact that Section 10.6 uses. A map $f \colon \mathbb{R}P^m \to \mathbb{R}P^n$ with $f^* \alpha = \alpha$ must have $m \le n$: otherwise $\alpha^{n+1} = 0$ in the ring of $\mathbb{R}P^n$, but $f^* \alpha^{n+1} = \alpha^{n+1} \ne 0$ in the ring of $\mathbb{R}P^m$.

::: check chk:cup-projective
1. Use @thm:cup-projective to find all $k$ with $\alpha^k \ne 0$ in $H^*(\mathbb{R}P^5; \mathbb{Z}/2)$, and the integers $k$ with $H^k(\mathbb{C}P^3) \ne 0$.
2. In the proof, for $n = 2$ and $i = 1$, name the subspaces $P$, $Q$ and $\Pi$ and the point $x$.
3. Show that each map $\mathbb{C}P^2 \to \mathbb{C}P^2$ sends $\alpha$ to $d \alpha$ for some integer $d$, and $\alpha^2$ to $d^2 \alpha^2$.
:::
