---
title: Simple and indecomposable modules
---

In this section $k$ is a field of characteristic $p$, and all modules are finite dimensional. Without Maschke's theorem, two kinds of building blocks part ways: the simple modules, the factors of a composition series, and the indecomposable modules, the summands of a direct sum.

## Indecomposable summands

By A6, @thm:flen-krull-schmidt, each $k[G]$-module is a direct sum of indecomposable modules, and the summands are unique up to isomorphism and order. By A6, @thm:flen-jordan-holder, the composition factors are unique too. For $p \nmid |G|$ the two lists agree. For $p \mid |G|$ they differ: the module $J_p$ of @prop:modr-cyclic-p is indecomposable with $p$ trivial composition factors.

## The radical

Let $J = J(k[G])$ be the radical of A6, @def:jrad-jacobson-radical. By A6, @thm:jrad-characterizations, $J$ is the set of the elements that act as $0$ on every simple module. By A6, @thm:jrad-semisimple-quotient, $k[G]/J$ is semisimple. So the simple $k[G]$-modules are the simple modules of $k[G]/J$.

If $p \mid |G|$, then $J \ne 0$. Indeed, $N = \sum_{g \in G} g$ spans a two-sided ideal with $N^2 = |G| N = 0$ (@prop:msk-converse), so $N \in J$ by A6, @prop:jrad-nil-in-radical. If $p \nmid |G|$, then $k[G]$ is semisimple (@cor:msk-semisimple), and $J = 0$. For a cyclic group, A6, @prop:jrad-group-algebra computes $J$: for $C_p$ it is the ideal $(g - 1)$.

The algebra $\mathbb{F}_2[S_3]$ shows the radical at work (@fig:modr-loewy). Let $r = (1\,2\,3)$ and $s = (1\,2)$. The element $e = 1 + r + r^2$ is central, and $re = e$, so $e^2 = 3e = e$ in characteristic $2$. The ideal $P_1 = k[G]e$ has the basis $e, se$. Here $r$ acts as $1$ and $s$ swaps the two vectors, so $P_1$ is the module $J_2$ of $S_3/C_3 \cong C_2$. On the plane $V_0$ of @sec:modr-opening, $e$ acts as $0$, since $r^2 + r + 1 = 0$ there. The six matrices of $S_3$ on $V_0$ are the six elements of $\mathrm{GL}_2(\mathbb{F}_2)$, and they span $M_2(\mathbb{F}_2)$. So $k[G](1 - e) \cong M_2(\mathbb{F}_2)$, which is the sum of two copies of $V_0$. The action on $k \oplus V_0$ maps $k[G]$ onto $k \times M_2(\mathbb{F}_2)$, of dimension $5$. This quotient is semisimple, so $J$ lies in the kernel, which is the line $kN$ with $N = e(1 + s)$. Since $N^2 = 0$, we get $J = kN$ and $J^2 = 0$.

::: figure fig:modr-loewy {fig=a8-modr-loewy width=0.9}
The algebra $\mathbb{F}_2[S_3]$ as a sum of indecomposable left ideals, by layers. The ideal $P_1 = k[G]e$ has the top layer $P_1/JP_1$ and the bottom layer $JP_1 = kN$, both trivial. The two copies of $V_0$ have one layer each, and $J$ kills them.
:::

## Groups of prime power order

For a $p$-group the radical is as large as it can be. Let $\varepsilon: k[G] \to k$ send $\sum a_gg$ to $\sum a_g$. Its kernel $I$ is the augmentation ideal, with the basis $g - 1$ for $g \ne 1$.

::: proposition prop:modr-p-group (Groups of order a power of $p$) {lean="none: the proof needs a fixed vector of a p-group in characteristic p and the Jacobson radical of k[G], which is long and left to a later pass"}
Let $\operatorname{char} k = p$.

1. If $G$ is a $p$-group, then the trivial module is the only simple $k[G]$-module.
2. If $G$ is a $p$-group, then $J(k[G]) = I$, of dimension $|G| - 1$.
3. For any $G$, a normal $p$-subgroup $P$ acts as the identity on every simple $k[G]$-module.
:::

::: proof
1. We use induction on $|G|$. Let $S$ be a simple module, and let $G \ne 1$. By A3, @prop:act-p-group-center, $Z(G) \ne 1$, so it has an element $z$ of order $p$. On $S$, $(z - 1)^p = z^p - 1 = 0$, so $z - 1$ has a kernel $K \ne 0$. Since $z$ is central, $K$ is a submodule, so $K = S$ and $z$ acts as $1$. So $S$ is a simple module of $G/\langle z \rangle$, and it is trivial by induction.

2. By part 1 and A6, @thm:jrad-characterizations, $J$ is the set of the elements that act as $0$ on the trivial module, that is, $J = \ker \varepsilon = I$.

3. Let $S$ be simple. By part 1, a simple $k[P]$-submodule of $S$ is trivial, so the space $S^P$ of the vectors fixed by $P$ is not $0$. For $g \in G$ and $v \in S^P$, $x(gv) = g(g^{-1}xg)v = gv$ for $x \in P$, since $P$ is normal. So $S^P$ is a submodule, and $S^P = S$.
:::

For $S_4$ and $p = 2$, part 3 applies to the normal subgroup $V_4$ of order $4$. So the simple $\mathbb{F}_2[S_4]$-modules are the simple modules of $S_4/V_4 \cong S_3$: the trivial module and the plane $V_0$.

How many simple modules are there? Since $k[G]/J$ is semisimple, @cor:artw-closed of A6 gives $k[G]/J \cong M_{n_1}(k) \times \dots \times M_{n_l}(k)$ when $k$ is algebraically closed, with $l$ simple modules of dimensions $n_1, \dots, n_l$. The next section shows that $l$ is the number of $p$-regular classes, so $l$ is at most the number of classes.

::: check chk:modr-indecomposable
1. Find the dimension of $J(\mathbb{F}_2[C_2 \times C_2])$, and a basis.
2. Why does $\mathbb{F}_2[S_3]$ have dimension $6 = 2 + 2 \cdot 2$ in @fig:modr-loewy?
3. Let $G = \langle g \rangle \cong C_6$ and $k = \mathbb{F}_3$. Use part 3 of @prop:modr-p-group with $P = \langle g^2 \rangle$ to find the simple $k[G]$-modules.
:::
