---
title: Wreath products
---

Take $n$ copies of a group $G$ and let a group $H$ of permutations shuffle the copies. The result is a semidirect product with a large normal subgroup $G^n$, called a wreath product. It describes the symmetries of the cube in every dimension, the positions of Rubik's cube, and the Sylow subgroups of the symmetric groups.

## The definition

Let $G$ be a group, and let $H$ be a subgroup of $S_n$. Write $G^n = G \times \dots \times G$ for the direct product of $n$ copies of $G$, with elements $g = (g_1, \dots, g_n)$. For $\sigma \in H$, let $\varphi_\sigma$ move the coordinates along $\sigma$:
$$ \varphi_\sigma(g_1, \dots, g_n) = (g_{\sigma^{-1}(1)}, \dots, g_{\sigma^{-1}(n)}) . $$ {#eq:sdp-shuffle}
The entry in place $i$ moves to place $\sigma(i)$. The map $\varphi_\sigma$ is an automorphism of $G^n$, since the product in $G^n$ is taken place by place. For $\sigma, \tau \in H$, the entry of $\varphi_\sigma(\varphi_\tau(g))$ in place $i$ is the entry of $\varphi_\tau(g)$ in place $\sigma^{-1}(i)$, which is $g_{\tau^{-1}(\sigma^{-1}(i))} = g_{(\sigma\tau)^{-1}(i)}$. So $\varphi_\sigma \circ \varphi_\tau = \varphi_{\sigma\tau}$, and $\varphi$ is a homomorphism from $H$ to $\operatorname{Aut}(G^n)$.

::: definition def:sdp-wreath (Wreath product)
Let $G$ be a group and let $H \leq S_n$. The **wreath product** of $G$ by $H$ is the semidirect product
$$ G \wr H = G^n \rtimes_\varphi H , $$
with $\varphi$ given by @eq:sdp-shuffle.
:::

::: lean def:sdp-wreath
:::

By @thm:sdp-semidirect-group, $G \wr H$ is a group of order $|G|^n \, |H|$, and $G^n$ is a normal subgroup with the complement $H$. Its product is
$$ (g, \sigma)(g', \tau) = (g \, \varphi_\sigma(g'), \ \sigma\tau) . $$
Read $(g, \sigma)$ as a recipe: first move the $n$ copies along $\sigma$, then act on the copy in place $i$ by $g_i$. If $G$ acts on a set $X$, then $G \wr H$ acts on $n$ copies of $X$ in this way. In @exr:sdp-wreath-action you check that this rule is an action.

## Signed permutations

A signed permutation matrix is an $n \times n$ matrix with exactly one entry $\pm 1$ in each row and each column, and $0$ elsewhere. Such a matrix sends each unit vector $e_i$ to $\pm e_j$. The signed permutation matrices form a group $B_n$, the **hyperoctahedral group**. For $n = 2$ there are 8 of them, drawn in @fig:sdp-signed-permutations.

::: figure fig:sdp-signed-permutations {fig=a3-sdp-signed-permutations width=0.95}
The eight signed permutation matrices for $n = 2$, each drawn by the images of $e_1$, solid, and $e_2$, dashed. The top row keeps the axes and changes signs; the bottom row exchanges the axes. They are the 8 symmetries of the square.
:::

::: proposition prop:sdp-hyperoctahedral-order (The symmetries of the cube) {lean="none: Lean proves only the order 2^n n! of B_n, which is one step of the proposition. The symmetries of the cube and the wreath product are not formalized"}
Let $C = [-1, 1]^n$ be the cube in $\mathbb{R}^n$.

1. An orthogonal matrix $A$ satisfies $A(C) = C$ if and only if $A \in B_n$.
2. $B_n \cong \mathbb{Z}/2 \wr S_n$, so $|B_n| = 2^n \, n!$.
:::

::: proof
1. A signed permutation matrix permutes the coordinates of a vector and changes some of their signs. So it is orthogonal and it maps $C$ onto $C$. Conversely, let $A$ be orthogonal with $A(C) = C$, and let $a = A e_i$ be a column of $A$. Since $A^{-1} = A^{\mathsf{T}}$ also maps $C$ onto $C$, for every $x \in C$ we get
$$ |\langle a, x \rangle| = |\langle e_i, A^{\mathsf{T}} x \rangle| \leq 1 . $$
Take $x$ with $x_j = 1$ when $a_j \geq 0$ and $x_j = -1$ when $a_j < 0$. Then $\langle a, x \rangle = \sum_j |a_j| \leq 1$. So each $|a_j| \leq 1$, hence $a_j^2 \leq |a_j|$, and
$$ 1 = \sum_j a_j^2 \leq \sum_j |a_j| \leq 1 . $$
Equality holds throughout, so $a_j^2 = |a_j|$ for each $j$, and each $a_j$ is $0$ or $\pm 1$. A unit vector of this form is $\pm e_j$. So each column of $A$ is $\pm e_j$ for some $j$, and the columns are different since $A$ is invertible. Hence $A \in B_n$.
2. Let $N$ be the diagonal matrices with entries $\pm 1$, a group isomorphic to $(\mathbb{Z}/2)^n$, and let $P$ be the permutation matrices $P_\sigma e_i = e_{\sigma(i)}$, a group isomorphic to $S_n$. A matrix in $B_n$ is $D P_\sigma$ in exactly one way: $\sigma$ records where the $\pm 1$ entries sit, and $D$ records their signs. So $B_n = NP$ and $N \cap P = \{I\}$. For $D = \operatorname{diag}(d_1, \dots, d_n)$,
$$ P_\sigma D P_\sigma^{-1} e_{\sigma(i)} = P_\sigma D e_i = d_i \, e_{\sigma(i)} , $$
so $P_\sigma D P_\sigma^{-1}$ is the diagonal matrix with $d_{\sigma^{-1}(j)}$ in place $j$. Hence $N$ is normal in $B_n$, and conjugation by $P_\sigma$ is the shuffle @eq:sdp-shuffle. By @thm:sdp-internal-semidirect, $B_n \cong (\mathbb{Z}/2)^n \rtimes_\varphi S_n = \mathbb{Z}/2 \wr S_n$.
:::

For $n = 2$ we get $|B_2| = 8$, and $B_2$ is the dihedral group $D_4$ of the square. For $n = 3$ we get the 48 symmetries of the cube, rotations and reflections together. The rotations are the 24 matrices in $B_3$ with determinant 1. The name hyperoctahedral comes from the cross-polytope, the convex hull of the points $\pm e_i$, which has the same symmetries as the cube; for $n = 3$ it is the octahedron.

The test `TestHyperoctahedral` in the package `products` writes the elements of $B_n$ as permutations of the $2n$ points $\pm e_i$. It gives the generators $(e_i\ e_{i+1})(-e_i\ -e_{i+1})$ for $i < n$, and the sign change $(e_1\ -e_1)$, to the Schreier-Sims program of @sec:alt-schreier-sims. For $n \leq 6$ it finds the order $2^n n! = 2 \cdot 4 \cdot 6 \cdots 2n$.

## Sylow subgroups of symmetric groups

The group $S_4$ has order $24 = 2^3 \cdot 3$, so its Sylow 2-subgroups have order 8. Split $\{1, 2, 3, 4\}$ into the pairs $\{1, 2\}$ and $\{3, 4\}$. The permutations that keep this split are generated by $(1\ 2)$ and $(3\ 4)$, which act inside the pairs, and by $(1\ 3)(2\ 4)$, which exchanges the pairs. They form the group
$$ \langle (1\ 2), (3\ 4) \rangle \rtimes \langle (1\ 3)(2\ 4) \rangle \cong \mathbb{Z}/2 \wr \mathbb{Z}/2 , $$
with $\mathbb{Z}/2 = S_2$ acting on two places. It has order $2^2 \cdot 2 = 8$, so it is a Sylow 2-subgroup of $S_4$, and it is isomorphic to $B_2 \cong D_4$. Label the corners of a square $1, 3, 2, 4$ in order round the square: the symmetries of the square are exactly these 8 permutations.

The same idea works for $S_{p^2}$. Split $p^2$ points into $p$ blocks of $p$. The $p$-cycles inside the blocks and a $p$-cycle of the blocks generate $\mathbb{Z}/p \wr \mathbb{Z}/p$, of order $p^p \cdot p = p^{p+1}$. The largest power of $p$ that divides $(p^2)!$ is $p^{p+1}$, since among $1, \dots, p^2$ there are $p$ multiples of $p$ and one of them is $p^2$. So $\mathbb{Z}/p \wr \mathbb{Z}/p$ is a Sylow $p$-subgroup of $S_{p^2}$. Kaloujnine [@kaloujnine1948] described the Sylow $p$-subgroups of $S_{p^k}$ as iterated wreath products in the same way. @exr:sdp-sylow-symmetric looks at $S_9$, and @exr:sdp-sylow-iterated at $S_{p^k}$.

## Rubik's cube

In @sec:alt-puzzles the moves of Rubik's cube permute the 8 corner cubes and the 12 edge cubes, and turn them in their places. Record a position by four pieces of data. For the corners, take their permutation $\sigma \in S_8$ and their twists $t \in (\mathbb{Z}/3)^8$ in their new places. For the edges, take their permutation $\tau \in S_{12}$ and their flips $f \in (\mathbb{Z}/2)^{12}$. With a suitable choice of a reference facelet on each cube and in each place, doing one move after another multiplies these data as in the wreath product [@joyner2008]. So the cube group $G$ is a subgroup of
$$ W = (\mathbb{Z}/3 \wr S_8) \times (\mathbb{Z}/2 \wr S_{12}) , \qquad |W| = 3^8 \, 8! \cdot 2^{12} \, 12! . $$
We do not check the choice of reference facelets here. @fig:sdp-rubik-twists shows the twists of the corners for two moves, with one such choice. A turn of the top face twists no corner, and a turn of the front face twists the four front corners by $1, 2, 1, 2$ thirds of a turn.

::: figure fig:sdp-rubik-twists {fig=a3-sdp-rubik-twists width=0.8}
The corner twists made by a quarter turn of a face. Left: the top face turns, and every corner twist is $0$. Right: the front face turns, and the four front corners get the twists $1, 2, 1, 2$, read from the top left going clockwise. Their sum is $6$, which is divisible by 3.
:::

The wreath product explains the three invariants of @sec:alt-puzzles. The map $(t, \sigma) \mapsto t_1 + \dots + t_8$ is a homomorphism from $\mathbb{Z}/3 \wr S_8$ to $\mathbb{Z}/3$. In the product $(t, \sigma)(t', \sigma') = (t + \varphi_\sigma(t'), \sigma\sigma')$, the shuffle $\varphi_\sigma$ only moves the entries of $t'$. So the sum of the entries is the sum for $t$ plus the sum for $t'$. In the same way the sum of the flips is a homomorphism from $\mathbb{Z}/2 \wr S_{12}$ to $\mathbb{Z}/2$. Together with the signs of $\sigma$ and $\tau$ we get a homomorphism
$$ \Theta \colon W \to \mathbb{Z}/3 \times \mathbb{Z}/2 \times \{\pm 1\}, \qquad \Theta(t, \sigma, f, \tau) = \Big(\sum_i t_i, \ \sum_j f_j, \ \operatorname{sgn} \sigma \operatorname{sgn} \tau\Big) . $$
It is onto, since a single twist, a single flip and a single exchange of two corners reach the three factors. By the first isomorphism theorem (@thm:hom-first-isomorphism), its kernel $K$ has index 12 in $W$. The three invariants say exactly that $\Theta$ is trivial on the six face turns, so $G \leq K$. In @sec:alt-schreier-sims the computer found $|G| = |W|/12 = |K|$. Hence $G = K$. A position of the cube can be reached if and only if the twists sum to $0$ modulo 3, the flips sum to $0$ modulo 2, and the two permutations have the same sign. The group $W$ is the group of positions you get when you take the cube apart and put it together again, so only 1 in 12 of these can be solved by turning the faces.

::: check chk:sdp-wreath
1. What is the order of $S_3 \wr S_2$, and of $\mathbb{Z}/3 \wr S_8$?
2. Which signed permutation matrix in $B_2$ is the rotation of the square by a quarter turn, and which is the reflection in the line $y = x$?
3. In $\mathbb{Z}/2 \wr S_3$, compute $\big((1, 0, 0), (1\ 2\ 3)\big)\big((1, 1, 0), e\big)$.
:::
