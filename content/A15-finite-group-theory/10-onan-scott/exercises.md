---
title: Exercises
---

::: exercise exr:onan-natural-types {level=1}

1. Of which type is $S_n$ on $n$ points, for each $n \ge 2$?
2. Show that $\mathrm{PGL}_2(7)$ on the 8 points of the projective line is of almost simple type. Use that $x \mapsto -x$ fixes only two points.
:::

::: exercise exr:onan-two-minimal-sixty {level=1}
Show that a primitive group with two minimal normal subgroups has at least 60 points. How many such groups are there for degree 60, up to permutation isomorphism?
:::

::: exercise exr:onan-cube-degree {level=1}
Let $H$ be a primitive group of degree $m$ and order $h$ that is not regular. Find the degree of $H \wr S_3$ in product action, its order, and the order of a point stabilizer. What is the smallest degree that arises in this way?
:::

::: exercise exr:onan-solvable {level=1}
Deduce from @thm:onan-scott that a solvable primitive group is of affine type. Then find the largest order of a solvable primitive group of degree 4 and of degree 7.
:::

::: exercise exr:onan-goursat-count {level=2}
Use @lem:onan-goursat to count the subgroups of $S_3 \times S_3$. How many of them are subdirect products of $S_3$ and $S_3$?
:::

::: exercise exr:onan-normal-products {level=2}
Let $N = T_1 \times \dots \times T_k$ with nonabelian simple groups $T_i$, which need not be isomorphic. Show that each normal subgroup of $N$ is the product of some of the $T_i$. Where does the proof fail for $(\mathbb{Z}/p)^2$?
:::

::: exercise exr:onan-lattice-graph {level=2}
Let $m \ge 2$. Show that $S_m \wr S_2$ has rank 3 on the $m^2$ points of the product action. Describe the two orbital graphs other than the diagonal. Then find out with @thm:prim-higman for which $m$ the group is primitive.
:::

::: exercise exr:onan-cube-corners {level=2}
Let $S_2 \wr S_3$ act on the 8 corners of a cube by the product action. Find all block systems.
:::

::: exercise exr:onan-two-transitive {level=2}
Show that a 2-transitive group is of affine or of almost simple type.
:::

::: exercise exr:onan-squarefree {level=2}
Let $n > 1$ be squarefree. Show that a primitive group of degree $n$ is of almost simple type, or $n$ is a prime and the group is of affine type.
:::

::: exercise exr:onan-degree-two-p {level=2}
Let $p$ be an odd prime. Show that a primitive group of degree $2p$ is not solvable and that its socle is a nonabelian simple group. Is this true for $p = 2$?
:::

::: exercise exr:onan-diagonal-stabilizer {level=2}
Let $W = W(T, k)$, and let $x = [1, \dots, 1]$. By @prop:onan-normalizer $W_x \cong \operatorname{Aut}(T) \times S_k$.

1. Let $k = 2$, and identify $X$ with $T$. Show that $u, v \in T$ lie in one orbit of $W_x$ if and only if $v = a(u)$ or $v = a(u^{-1})$ for some $a \in \operatorname{Aut}(T)$.
2. Find the rank of $W(A_5, 2)$ and of $W(A_6, 2)$.
3. Find $|W(A_5, 3)|$ and the order of a point stabilizer.
:::

::: exercise exr:onan-socle-five {level=3}
Find all primitive groups with socle $A_5 \times A_5$ up to permutation isomorphism. How many are there for each degree?
:::

::: exercise exr:onan-cyclic-regular {level=3}

1. Let $|Y| = m \ge 3$ and $l \ge 2$. Show that no element of $\operatorname{Sym}(Y) \wr S_l$ in product action is a single cycle of length $m^l$.
2. Show that a primitive group with a regular cyclic subgroup is neither of product type nor of twisted wreath type.
3. Assume the theorem of Burnside and Schur: a primitive group with a regular cyclic subgroup is 2-transitive, or its degree is a prime [@evdokimov2005]. Show that a primitive group with a regular cyclic subgroup is of affine or of almost simple type.
:::

::: exercise exr:onan-trivial-twist {level=3}
Let $T$ be a nonabelian simple group, $L \le K$ and $k = |K : L|$. Let $\varphi \colon L \to \operatorname{Aut}(T)$ be the trivial homomorphism.

1. Show that the base group is $T^k$, and that $K$ acts on it by permuting the coordinates as it permutes the cosets of $L$.
2. Show that $T \wr_\varphi K$ is not primitive on the cosets of $K$.
:::

::: exercise exr:onan-agl-maximal {level=3}
Show that $\mathrm{AGL}_3(2)$, as a group of permutations of the 8 vectors of $\mathbb{F}_2^3$, is contained in $A_8$. Then show that it is a maximal subgroup of $A_8$. Is it maximal in $S_8$?
:::

::: exercise exr:onan-random-pairs {level=4 compute=true}
Write a program with the following task. The input is a pair of permutations of $n$ points, $5 \le n \le 12$. The output is a list of the primitive groups of degree $n$, up to conjugacy, that have a conjugate containing both permutations. For each group the program gives the type. How often does each primitive group of degree 8 other than $A_8$ and $S_8$ appear for random pairs?
:::

::: exercise exr:onan-lean-goursat {level=2 lean=true}
Let $A$ and $B$ be simple groups, and let $D$ be a subgroup of $A \times B$ that maps onto $A$ and onto $B$.

1. Show that $D = A \times B$, or $D$ is the graph of an isomorphism $A \to B$.
2. Prove this in Lean with Mathlib. The groups $A_0$ and $B_0$ of @lem:onan-goursat are `Subgroup.goursatFst` and `Subgroup.goursatSnd`.
:::
