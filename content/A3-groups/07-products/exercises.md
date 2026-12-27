---
title: Exercises
---

::: exercise exr:sdp-orders {level=1}
1. Find the orders of $(1, 1)$, $(2, 3)$ and $(3, 2)$ in $\mathbb{Z}/4 \times \mathbb{Z}/6$. What is the largest order of an element?
2. Is $\mathbb{Z}/2 \times \mathbb{Z}/4$ cyclic? Is $\mathbb{Z}/4 \times \mathbb{Z}/9$ cyclic?
3. Find an element of order 6 in $S_3 \times \mathbb{Z}/2$.
:::

::: exercise exr:sdp-recognise {level=1}
Decide whether $G$ is the internal direct product of $H$ and $K$. If it is not, say which condition of @def:sdp-internal-direct fails.

1. $G = \mathbb{Z}/10$, $H = \langle 2 \rangle$, $K = \langle 5 \rangle$.
2. $G = \mathbb{Z}/8$, $H = \langle 2 \rangle$, $K = \langle 4 \rangle$.
3. $G = S_3$, $H = A_3$, $K = \langle (1\ 2) \rangle$.
4. $G = V_4$ as a group of permutations of $\{1, 2, 3, 4\}$, $H = \langle (1\ 2)(3\ 4) \rangle$, $K = \langle (1\ 3)(2\ 4) \rangle$.
:::

::: exercise exr:sdp-small-semidirect {level=1}
The unit $2$ has order 4 in $U(5)$, so $\varphi_h = \mu_{2^h}$ is an action of $\mathbb{Z}/4$ on $\mathbb{Z}/5$. In $G = \mathbb{Z}/5 \rtimes_\varphi \mathbb{Z}/4$:

1. compute $(1, 1)(2, 1)$ and $(2, 1)(1, 1)$;
2. find the orders of $(0, 1)$ and $(1, 1)$;
3. find the inverse of $(1, 1)$.
:::

::: exercise exr:sdp-split-or-not {level=1}
Decide whether the extension splits, and give a complement when it does.

1. $\mathbb{Z}/6$ over $\langle 2 \rangle$.
2. $\mathbb{Z}/4 \times \mathbb{Z}/2$ over $\langle (1, 0) \rangle$.
3. $\mathbb{Z}/4 \times \mathbb{Z}/2$ over $\langle (2, 0) \rangle$.
4. $\mathbb{Z}/8$ over $\langle 4 \rangle$.
:::

::: exercise exr:sdp-units-16 {level=2}
1. Show that $U(16) = \langle -1 \rangle \times \langle 5 \rangle$ as an internal direct product, so $U(16) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$.
2. Use @cor:sdp-units-crt to show that $U(20) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$ as well.
3. Is $U(16) \cong U(15)$?
:::

::: exercise exr:sdp-dihedral-product {level=2}
Let $n = 2m$ with $m \geq 3$ odd. In $D_n$, let $H = \langle r^2, s \rangle$ and $K = \{e, r^m\}$.

1. Show that $H$ has order $2m$ and is isomorphic to $D_m$.
2. Show that $H$ and $K$ are normal and that $H \cap K = \{e\}$.
3. Conclude that $D_n \cong D_m \times \mathbb{Z}/2$. Why does the argument fail when $m$ is even?
:::

::: exercise exr:sdp-compute {level=2 compute=true}
Use the package `products` to build $G = \mathbb{Z}/3 \rtimes \mathbb{Z}/4$, with the generator of $\mathbb{Z}/4$ acting on $\mathbb{Z}/3$ by $x \mapsto -x$. The action is `Power(3, 4, 2)`.

1. Find the number of elements of each order in $G$, and the order of the center.
2. Use the counts to show that $G$ is not isomorphic to $\mathbb{Z}/12$, $\mathbb{Z}/6 \times \mathbb{Z}/2$, $D_6$ or $A_4$.
3. Show by hand that $(0, 1)$ has order 4 and that $(0, 2)$ is central.
:::

::: exercise exr:sdp-aut-v4 {level=2}
1. Show that every automorphism of $V_4 = \{e, a, b, c\}$ permutes $a$, $b$ and $c$, and that every permutation of $a$, $b$ and $c$ gives an automorphism. Conclude that $\operatorname{Aut}(V_4) \cong S_3$.
2. Use @chk:sdp-extensions to show that $S_4 \cong V_4 \rtimes_\varphi S_3$, where $\varphi$ is this isomorphism.
:::

::: exercise exr:sdp-wreath-action {level=2}
Let $G$ act on a set $X$, and let $H \leq S_n$. For $(g, \sigma) \in G \wr H$ and a point $x$ in copy $i$ of $X$, put
$$ (g, \sigma) \cdot (i, x) = (\sigma(i), \ g_{\sigma(i)} \cdot x) . $$

1. Show that this is an action of $G \wr H$ on the set $\{1, \dots, n\} \times X$.
2. Show that the action is faithful when the action of $G$ on $X$ is faithful.
3. Conclude that $\mathbb{Z}/2 \wr S_n$ embeds in $S_{2n}$, and compare with the test `TestHyperoctahedral`.
:::

::: exercise exr:sdp-normal-sylow {level=2}
Let $P$ be a normal Sylow $p$-subgroup of a finite group $G$, and suppose that $[G : P] = q^b$ for a prime $q \neq p$. Show that every Sylow $q$-subgroup of $G$ is a complement of $P$. Apply this to a group of order $p^a q$ in which the Sylow $p$-subgroup is normal.
:::

::: exercise exr:sdp-cube-rotations {level=2}
Let $R$ be the subgroup of $B_3$ of the matrices with determinant 1, the rotations of the cube.

1. Show that $-I$ lies in the center of $B_3$ and that $\det(-I) = -1$.
2. Show that $B_3$ is the internal direct product of $R$ and $\{I, -I\}$.
3. The rotation group of the cube is isomorphic to $S_4$. Conclude that $B_3 \cong S_4 \times \mathbb{Z}/2$.
:::

::: exercise exr:sdp-rubik-positions {level=2}
Use the result $G = K$ of @sec:sdp-wreath to decide which positions of Rubik's cube can be reached from the solved cube. In each case every cube not named is in its home place and not turned.

1. One corner twisted by $1$ and another corner twisted by $2$.
2. All twelve edges flipped.
3. Two corners exchanged.
4. Two corners exchanged and two edges exchanged.
:::

::: exercise exr:sdp-coprime-split {level=3}
Let $G$ be an abelian group of order $mn$ with $\gcd(m, n) = 1$. Let $H = \{g \in G : g^m = e\}$ and $K = \{g \in G : g^n = e\}$.

1. Show that $H$ and $K$ are subgroups and that $H \cap K = \{e\}$.
2. Write $1 = um + vn$ with integers $u$ and $v$. Show that $g = g^{um} g^{vn}$ with $g^{um} \in K$ and $g^{vn} \in H$, so $G = HK$.
3. Use Cauchy's theorem to show that $|H| = m$ and $|K| = n$.
:::

::: exercise exr:sdp-projection {level=3}
Let $G = N \rtimes_\varphi H$. Show that the following are equivalent.

1. The action $\varphi$ is trivial: $\varphi_h$ is the identity for every $h$.
2. The subgroup $\{(e, h) : h \in H\}$ is normal in $G$.
3. The map $(n, h) \mapsto n$ is a homomorphism from $G$ to $N$.

Conclude that $G$ is the internal direct product of its copies of $N$ and $H$ exactly when $\varphi$ is trivial.
:::

::: exercise exr:sdp-eight-by-two {level=3}
For $a \in U(8)$, let $G_a = \mathbb{Z}/8 \rtimes \mathbb{Z}/2$ with $(n, h)(n', h') = (n + a^h n', h + h')$.

1. Show that $(n, 1)^2 = ((1 + a) n, 0)$.
2. Count the elements of order 2 in $G_a$ for $a = 1, 3, 5, 7$.
3. Find the center of $G_a$ for $a = 1, 3, 5, 7$.
4. Conclude that the four groups are pairwise not isomorphic.
:::

::: exercise exr:sdp-many-factors {level=3}
Let $H_1, \dots, H_k$ be normal subgroups of $G$ with $G = H_1 H_2 \cdots H_k$, and suppose that for each $i$
$$ H_i \cap H_1 \cdots H_{i-1} H_{i+1} \cdots H_k = \{e\} . $$
Show that $(h_1, \dots, h_k) \mapsto h_1 h_2 \cdots h_k$ is an isomorphism from $H_1 \times \dots \times H_k$ to $G$. Show by an example in $V_4$ that $H_i \cap H_j = \{e\}$ for all $i \neq j$ is not enough.
:::

::: exercise exr:sdp-sylow-symmetric {level=3}
In $S_9$, let $a = (1\ 2\ 3)$, $b = (4\ 5\ 6)$, $c = (7\ 8\ 9)$ and $d = (1\ 4\ 7)(2\ 5\ 8)(3\ 6\ 9)$, and let $P = \langle a, b, c, d \rangle$.

1. Show that $d a d^{-1} = b$ and $d b d^{-1} = c$, and that $P \cong \mathbb{Z}/3 \wr \mathbb{Z}/3$.
2. Show that $|P| = 81$ and that $P$ is a Sylow 3-subgroup of $S_9$.
3. Show that $ad$ is a 9-cycle.
4. Show that the center of $P$ is $\langle abc \rangle$, of order 3.
:::

::: exercise exr:sdp-order-eight {level=3}
Let $G$ be a group of order 8. Show that $G$ is isomorphic to one of $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$, $(\mathbb{Z}/2)^3$, $D_4$ and $Q_8$, as follows.

1. If $G$ has an element of order 8, it is cyclic. If every element other than $e$ has order 2, show that $G$ is abelian and that $G \cong (\mathbb{Z}/2)^3$.
2. Otherwise let $a$ have order 4 and let $b \notin \langle a \rangle$. Show that $b a b^{-1} \in \{a, a^{-1}\}$ and that $b^2 \in \{e, a^2\}$.
3. Identify $G$ in each of the four cases. In the case $b a b^{-1} = a$ and $b^2 = a^2$, replace $b$ by $ab$.
:::

::: exercise exr:sdp-schur-zassenhaus-abelian {level=4 source=rotman1995}
Prove the Schur-Zassenhaus theorem when $N$ is abelian. Let $|N| = m$ and $[G : N] = k$ with $\gcd(m, k) = 1$. A transversal is a set $S$ with exactly one element $s_Q$ in each coset $Q$ of $N$. For transversals $S$ and $T$, put $d(S, T) = \prod_Q s_Q t_Q^{-1}$, a product in $N$.

1. Show that $d(S, T) \, d(T, U) = d(S, U)$, and that $d(nS, S) = n^k$ for $n \in N$.
2. Call $S$ and $T$ equivalent when $d(S, T) = e$. Show that $G$ acts on the classes by left multiplication, using $d(gS, gT) = g \, d(S, T) \, g^{-1}$.
3. Use $\gcd(m, k) = 1$ to show that $N$ acts on the classes freely and transitively.
4. Show that the stabilizer of a class is a complement of $N$.
:::

::: exercise exr:sdp-order-twelve {level=4 source=dummitfoote2004}
Show that there are exactly five groups of order 12 up to isomorphism.

1. If the Sylow 3-subgroup is normal, use @ex:sdp-order-12 and show that the four groups found there are different.
2. If it is not normal, show that there are four Sylow 3-subgroups, that the elements outside them form a normal Sylow 2-subgroup $V$, that $G \cong V \rtimes \mathbb{Z}/3$ with an action that is not trivial, and that $V \cong V_4$.
3. Show that all actions of $\mathbb{Z}/3$ on $V_4$ that are not trivial give isomorphic groups, and that $A_4$ is one of them.
:::

::: exercise exr:sdp-sylow-iterated {level=4 source=kaloujnine1948}
Let $p$ be a prime. Put $P_1 = \langle (1\ 2\ \cdots\ p) \rangle \leq S_p$, and let $P_k = P_{k-1} \wr \mathbb{Z}/p$ act on $p$ blocks of $p^{k-1}$ points, as in @exr:sdp-wreath-action.

1. Show that $|P_k| = p^{1 + p + \dots + p^{k-1}}$.
2. Show that the largest power of $p$ dividing $(p^k)!$ is $p^{1 + p + \dots + p^{k-1}}$, and conclude that $P_k$ is a Sylow $p$-subgroup of $S_{p^k}$.
3. Write $n = a_0 + a_1 p + \dots + a_r p^r$ in base $p$. Show that a product of $a_i$ copies of $P_i$ for each $i$, on disjoint sets of points, is a Sylow $p$-subgroup of $S_n$. Here $P_0$ is the trivial group on one point.
:::
