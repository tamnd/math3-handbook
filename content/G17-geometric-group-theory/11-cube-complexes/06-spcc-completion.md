---
title: Finite covers by completion
---

A finite complex with a local isometry to $S_\Gamma$ is a cover with some parts missing. We add the missing edges without new vertices. This gives finite quotients of $A_\Gamma$ that are made for a given element. An example is in @fig:spcc-completion.

::: definition def:spcc-separable (Separable subgroup)
A subgroup $H$ of a group $G$ is a **separable subgroup** if for each $g \in G \setminus H$ there is a subgroup $K$ of finite index in $G$ with $H \leq K$ and $g \notin K$.
:::

Let $K$ be such a subgroup. The action of $G$ on the finite set $G/K$ is a homomorphism $\varphi$ to a finite group. The elements of $H$ fix the coset $K$ and $g$ does not, so $\varphi(g) \notin \varphi(H)$. Conversely a homomorphism $\varphi$ to a finite group with $\varphi(g) \notin \varphi(H)$ gives $K = \varphi^{-1}(\varphi(H))$. So $H$ is separable exactly if finite quotients can show for each $g \notin H$ that $g \notin H$. The trivial subgroup is separable exactly if $G$ is residually finite (@def:wmet-residually-finite).

## The completion

::: theorem thm:spcc-completion (Completion)
Let $X$ be a compact cube complex with $N$ vertices and a local isometry $\varphi \colon X \to S_\Gamma$. Then $X$ is a subcomplex of a connected covering space $\bar S$ of $S_\Gamma$ with $N$ sheets. All vertices of $\bar S$ are in $X$, and the covering map extends $\varphi$.
:::

::: figure fig:spcc-completion {fig=g17-spcc-completion width=1.0}
(a) A complex $X$ of two squares with six vertices for the path $a, b, c$, with the letters on its edges. (b), (c), (d) The three letters in turn. The solid arrows are in $X$, and the dashed arrows close each longest path. A path that is one vertex gets a loop. Each letter becomes a permutation of the six vertices.
:::

::: proof
*Partial arrows.* Let $P$ be the set of the vertices of $X$. For a letter $x$ let $\sigma_x(p) = q$ if an edge with the letter $x$ goes from $p$ to $q$. By the first property of a local isometry $\sigma_x$ is a map from a part of $P$ to $P$. It is injective, and its inverse is $\sigma_{x^{-1}}$. For $v \in V$ the arrows of $v$ form cycles and paths. A *$v$-path* is a longest sequence $p_0, \dots, p_k$ with $\sigma_v(p_{i-1}) = p_i$ that is not a cycle. So no arrow of $v$ ends in $p_0$ or starts in $p_k$. The case $k = 0$ is a vertex without an arrow of $v$. Let
$$ \tau_v(p) = \sigma_v(p) \ \text{ if this is defined,} \qquad \tau_v(p_k) = p_0 \ \text{ for each } v\text{-path } p_0, \dots, p_k . $$
Then $\tau_v$ is a permutation of $P$. Let $u$ and $v$ be joined. We show that $\tau_u\tau_v = \tau_v\tau_u$.

*Squares.* Let $x$ be $u$ or $u^{-1}$, and let $y$ be $v$ or $v^{-1}$. If $\sigma_x(p)$ and $\sigma_y(p)$ are defined, then by the second property the two edges are sides of a square. Opposite sides have the same letter. So $\sigma_y\sigma_x(p)$ and $\sigma_x\sigma_y(p)$ are defined and equal.

*From paths to paths.* Let $O$ be a cycle or a path of $v$, and let $\sigma_x(p)$ be defined for one $p \in O$. By the last step it is defined for the neighbours of $p$ in $O$, so on all of $O$, and $\sigma_x$ sends arrows of $v$ to arrows of $v$. Hence $\sigma_x(O)$ lies in one cycle or path $O'$. The same holds for $\sigma_{x^{-1}}$ and $O'$. So $\sigma_x \colon O \to O'$ is a bijection that preserves the arrows in both directions. A path is sent to a path of the same length, the first vertex to the first and the last to the last. So
$$ \sigma_x\tau_v = \tau_v\sigma_x \ \text{ on } O , \qquad \text{and the domain of } \sigma_x \text{ is a union of sets } O . $$ {#eq:spcc-orbits}

*The new arrows of $u$.* Let $p_0, \dots, p_k$ be a $u$-path. By @eq:spcc-orbits for $x = u$ we have $\sigma_u\tau_v(p_{i-1}) = \tau_v(p_i)$. The vertex $p_k$ is not in the domain of $\sigma_u$. This domain is a union of sets $O$, so it does not contain $\tau_v(p_k)$. In the same way $\tau_v(p_0)$ is not in the domain of $\sigma_{u^{-1}}$. So $\tau_v(p_0), \dots, \tau_v(p_k)$ is again a $u$-path, and
$$ \tau_u\tau_v(p_k) = \tau_v(p_0) = \tau_v\tau_u(p_k) . $$
At all other vertices $\tau_u = \sigma_u$, and @eq:spcc-orbits gives the claim.

*The cover.* By @thm:pres-dyck the group $A_\Gamma$ acts on $P$ from the right with $p \cdot v = \tau_v(p)$. Take a cube $[0, 1]^\sigma$ for each $p \in P$ and each clique $\sigma$ of $\Gamma$. Glue its corner with the coordinates $\varepsilon_v \in \{0, 1\}$ to the vertex $p \cdot \prod_{v \in \sigma} v^{\varepsilon_v}$, where the order does not matter. Glue its faces in direction $v$ to the cubes of $p$ and of $p \cdot v$ for the clique $\sigma \setminus \{v\}$. This is a cube complex $\bar S$, and forgetting $p$ gives a map $\bar S \to S_\Gamma$. At each vertex of $\bar S$ each corner of a cube of $S_\Gamma$ has exactly one lift. So the map is a covering with $|P| = N$ sheets.

*The embedding.* A cube of $X$ has pairwise joined letters $v \in \sigma$, and one corner $p$ from which its edges start with the letters $v$ and not $v^{-1}$. Send it to the cube of $\bar S$ for $p$ and $\sigma$. Two cubes of $X$ with the same $p$ and $\sigma$ have the same edges at $p$, so they are equal, since the link of $p$ is a simplicial complex. Hence $X$ is a subcomplex of $\bar S$. It is connected and contains all vertices, so $\bar S$ is connected.
:::

The full image on links was used in the step on squares. Without it the closed arrows need not commute.

## Separating an element from a subgroup

To separate $g$ from $H$ we need a complex that contains a path for $g$. We add edges one after another.

::: lemma lem:spcc-attach (Adding an edge)
Let $\varphi \colon X \to S_\Gamma$ be a local isometry with $X$ compact. Let $q$ be a vertex of $X$ and $z$ a letter such that no edge with the letter $z$ starts in $q$. Then $X$ is a subcomplex of a compact cube complex $X'$ with a local isometry to $S_\Gamma$ that extends $\varphi$. In $X'$ an edge with the letter $z$ starts in $q$, and $X$ is a deformation retract of $X'$.
:::

::: proof
Take the cubes of $X$ whose letters are all joined to $z$, together with all vertices. Let $Z$ be the component of $q$ in this subcomplex. Glue $Z \times [0, 1]$ to $X$ along $Z \times \{0\} = Z$. This is $X'$. The edges $\{p\} \times [0, 1]$ get the letter $z$, and the edges in $Z \times \{1\}$ keep their letters. Pushing $[0, 1]$ to $0$ retracts $X'$ to $X$.

No edge of $X$ with the letter $z$ starts in a vertex $p$ of $Z$. Otherwise the step on squares in the last proof, along a path in $Z$ from $p$ to $q$, gives such an edge at $q$. Also $z^{\pm1}$ is not joined to $z$, so it is not a letter of $Z$. So at each vertex of $X'$ different edges have different letters.

Let two edges with joined letters start in a vertex of $X'$. If both are in $X$, they are sides of a square of $X$. If one is the new edge at $p \in Z$, the other one is an edge $f$ of $X$ whose letter is joined to $z$. So $f$ is in $Z$, and both are sides of $f \times [0, 1]$. At a vertex $(p, 1)$ two edges of $Z \times \{1\}$ with joined letters are sides of a square, since this holds in $X$ and the square is in $Z$. The edge back to $p$ and an edge $f \times \{1\}$ are sides of $f \times [0, 1]$.

The new links are flag: the link of $(p, 1)$ is a cone over the link of $p$ in $Z$. The link of $p$ in $X'$ is the link in $X$ with such a cone attached, and the link of $p$ in $Z$ is a full subcomplex of the link in $X$.
:::

::: corollary cor:spcc-separable (Separable subgroups)
Let $X$ be a compact cube complex with a local isometry $\varphi \colon X \to S_\Gamma$, and let $x$ be a vertex.

1. The subgroup $H = \varphi_*\pi_1(X, x)$ is separable in $A_\Gamma$.
2. $A_\Gamma$ is residually finite. So each of its subgroups is residually finite, for example the fundamental group of a compact special cube complex.
:::

::: proof
1\. Let $g \notin H$, and let $w$ be a word of $g$. We read $w$ from $x$. If an edge is missing, we add it by @lem:spcc-attach. After finitely many steps we have a compact complex $Y \supseteq X$ with a local isometry to $S_\Gamma$ and an edge path with the word $w$ from $x$ to a vertex $y$. Since $X$ is a deformation retract of $Y$, the image of $\pi_1(Y, x)$ is still $H$. As $g \notin H$, the path is not closed, so $y \neq x$. Now complete $Y$ by @thm:spcc-completion, and let $K$ be the stabilizer of $x$ in the action of $A_\Gamma$ on the finite set of vertices. Its index is finite. It contains $H$, since the words of loops in $Y$ lead from $x$ to $x$. And $x \cdot g = y$, so $g \notin K$.

2\. Let $X$ be one vertex. Then $H = 1$. A subgroup of a residually finite group is residually finite, by restriction of the homomorphisms.
:::

The universal cover of $X$ is a convex subcomplex of $X_\Gamma$ on which $H$ acts with a compact quotient. So these subgroups are called *convex cocompact*. In a free group each finitely generated subgroup is of this kind.

::: example ex:spcc-free (Free groups)
Let $\Gamma$ have no edges, so $A_\Gamma = F_n$ and $S_\Gamma$ is a bouquet of $n$ circles. Let $H$ be generated by finitely many words. Take one closed path for each word, all starting in $x$. If two edges with the same letter start in one vertex, glue them together. The words of closed paths at $x$ still give $H$, since a path that jumps from the end of $e$ to the end of $e'$ can take the detour $\bar e\,e'$ instead, with a word $y^{-1}y$. The number of edges goes down, so this ends with a finite graph that has the first property of a local isometry, and the second one is empty. So each finitely generated subgroup of a free group is separable.
:::

::: example ex:spcc-ab (A completion in the free group)
Let $H = \langle a^2, b \rangle \leq F_2$. Its complex $X$ has two vertices $0$ and $1$, the arrows $0 \to 1 \to 0$ of $a$ and the loop $b$ at $0$.

1. *The completion of $X$.* Only the arrow of $b$ at $1$ is missing. It becomes a loop, so $\tau_a = (0\ 1)$ and $\tau_b = \operatorname{id}$. The stabilizer $K$ of $0$ consists of the words with an even number of letters $a^{\pm1}$. It has index $2$, contains $H$ and does not contain $ab$. So $ab \notin H$.
2. *The index of $H$ is infinite.* For $k \neq l$ the reduced word $a\,b^{k-l}a^{-1}$ leaves $X$ at the vertex $1$. By @cor:spcc-embedding it is not in $H$, so the cosets $Hab^k$ are different.
3. *A larger index.* The element $aba^{-1}$ is not in $H$. But a subgroup $K \geq H$ of index $2$ is normal and contains $b$, so it contains $aba^{-1}$. We read the word: $a$ leads to $1$, and we add an arrow of $b$ from $1$ to $2$ and an arrow of $a$ from $3$ to $2$. The completion has $\tau_a = (0\ 1)(2\ 3)$ and $\tau_b = (1\ 2)$. It has index $4$, and the word leads from $0$ to $3$. The smallest index is $3$, with $\tau_a = (0\ 1)$ and $\tau_b = (1\ 2)$.
:::

::: check chk:spcc-completion
1. In @fig:spcc-completion (b), (c) and (d), write the three permutations as products of cycles. Check that those of $a$ and $b$ commute. Do those of $a$ and $c$?
2. Let $X$ be a path of one edge with the letter $a$ and $\Gamma$ one vertex. What is the completion?
:::
