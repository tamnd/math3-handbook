---
title: Solutions
---

## Check yourself

::: answer chk:jns-opening

1. The only pair of $\{0, a, c, 1\}$ that is not comparable is $a, c$, and $a \wedge c = 0$ and $a \vee c = 1$ lie in the set. The map $0 \mapsto (0, 0)$, $a \mapsto (1, 0)$, $c \mapsto (0, 1)$, $1 \mapsto (1, 1)$ is an order isomorphism onto $\mathbf{2} \times \mathbf{2}$, so it is a lattice isomorphism.
2. No. Let $\mathcal{V}_1$ be the abelian groups that satisfy $x + x \approx 0$, and $\mathcal{V}_2$ those that satisfy $x + x + x \approx 0$. The product $\mathbb{Z}/2 \times \mathbb{Z}/3$ lies in $\mathsf{V}(\mathcal{V}_1 \cup \mathcal{V}_2)$. Its element $(1, 1)$ has order $6$, so the product lies in neither $\mathcal{V}_1$ nor $\mathcal{V}_2$.
:::

::: answer chk:jns-cd-varieties

1. $t_0 \approx x$, $t_3 \approx z$, $t_i(x, y, x) \approx x$ for $i = 0, 1, 2, 3$, and $t_0(x, x, y) \approx t_1(x, x, y)$, $t_1(x, y, y) \approx t_2(x, y, y)$, $t_2(x, x, y) \approx t_3(x, x, y)$.
2. Yes. A two-element set has only the equivalence relations $\Delta$ and $\nabla$, so $\operatorname{Con} A$ is a chain with at most two elements. No: the group $\mathbb{Z}/2$ has two elements, and $\mathsf{V}(\mathbb{Z}/2)$ contains $\mathbb{Z}/2 \times \mathbb{Z}/2$, the Klein four-group of @ex:jns-groups, whose congruence lattice is $M_3$.
:::

::: answer chk:jns-ultraproducts

1. $\mathcal{F} = \{I\}$ is a filter, since $I \ne \varnothing$. By @prop:jns-filter-congruence and @lem:jns-theta-j (2), $\theta_{\mathcal{F}} = \theta_I = \Delta_P$. So the reduced product is $P / \Delta_P \cong A_1 \times A_2$.
2. The ultrafilter of the sets that contain $2$ lies in $W$, since each such set meets $\{1, 2\}$. The ultrafilter of the sets that contain $3$ contains $\{3\}$, which does not meet $\{1, 2\}$. So it is not inside $W$.
:::

::: answer chk:jns-jonsson-lemma

1. Then $\psi = \nabla_B$, so Step 2 fails: $\psi$ is not meet-irreducible. In Step 3 the set $\varnothing$ then lies in $W$, and the argument that gave $I \ne \varnothing$ fails. For $I = \varnothing$ there is no ultrafilter on $I$ at all. This is one reason why @def:alc-si excludes the one-element algebras.
2. Finite members: in @prop:jns-finite-ultraproduct, where the finitely many sets $S_b$ cover $J$, and in the count of $\mathsf{HS}(\{B\})$. Finite $\mathcal{K}$: in @prop:jns-finite-ultraproduct, where the finitely many sets $J_k$ cover $I$. The last sentence of the proof also uses it, since it joins finitely many finite lists.
:::

::: answer chk:jns-lattice-varieties

1. Lattices form a congruence distributive variety. So by @prop:jns-finite-si and @ex:jns-n5, the subdirectly irreducible members of $\mathsf{V}(N_5)$ are $\mathbf{2}$ and $N_5$, up to isomorphism. The lattice $M_3$ is simple by @ex:jns-m3-simple, so it is subdirectly irreducible. It has five elements, and it has three atoms while $N_5$ has two. So $M_3$ is isomorphic to neither, and $M_3 \notin \mathsf{V}(N_5)$.
2. Yes: a chain is distributive, so $\mathbf{3} \in \mathsf{V}(\mathbf{2})$ by @lem:jns-distributive-variety. It is not subdirectly irreducible. The map $0 \mapsto (0, 0)$, $1 \mapsto (1, 0)$, $2 \mapsto (1, 1)$ embeds it into $\mathbf{2} \times \mathbf{2}$, and its two coordinates are onto $\mathbf{2}$. Their kernels are $\{0\}\{1, 2\}$ and $\{0, 1\}\{2\}$, which meet in $\Delta$.
:::

::: answer chk:jns-arithmetical

1. $p(x, y, x) = 2x - y$, and in $\mathbb{Z}$ with $x = 0$ and $y = 1$ this is $-1 \ne 0$. So $\mathbb{Z} \not\models p(x, y, x) \approx x$.
2. Yes. Here $\gcd(4, 6) = 2$ and $1 \equiv 3 \pmod 2$, so @eq:jns-crt-hyp holds and @ex:jns-integers gives a solution. For example $x = 9$.
:::

::: answer chk:jns-baker-pixley

1. The median $m(x_1, x_2, x_3)$, read as a term in $x_1, \dots, x_4$, is one, by the remark after @def:jns-nu-term. A symmetric one is the join of the four meets $x_i \wedge x_j \wedge x_k$ with $i < j < k$. With three arguments $x$ and one $y$, one meet is $x$ and the others are $x \wedge y \le x$.
2. No: it sends $(0, 1)$ to $(1, 0)$, which is not in the set. The lattices have a majority term, so @thm:jns-baker-pixley applies with $d = 2$. It says that the complement is not a term operation of the lattice $\mathbf{2}$.
:::

::: answer chk:jns-primal

1. No. The sublattice $\{(0, 0), (0, 1), (1, 1)\}$ of $\mathbf{2}^2$ is neither $\Delta$ nor $\mathbf{2}^2$, and the median is a majority term. So @prop:jns-primal (2) applies. The complement is a unary operation that is not a term operation.
2. $(x \wedge y') \vee (x \wedge y \wedge z) \vee (x' \wedge y' \wedge z)$. If $x = y$, the first meet is $0$ and the other two give $z$. If $x = 1$ and $y = 0$, the first meet is $1$. If $x = 0$ and $y = 1$, all three meets are $0$.
:::

::: answer chk:jns-next

1. Yes. A Pixley term makes the variety arithmetical, so congruence distributive, and each congruence distributive variety is congruence modular.
2. The lattices are congruence distributive and not congruence permutable. The abelian groups are congruence permutable and not congruence distributive.
:::

## Solutions

::: solution exr:jns-s4
By @prop:alc-correspondence, $\operatorname{Con}(A/\theta)$ is isomorphic to the interval of the congruences that contain $\theta$. This interval is a sublattice of $\operatorname{Con} A$, and a sublattice of a distributive lattice is distributive.

By @exr:alc-group-class, the congruence lattice of a group is isomorphic to the lattice of its normal subgroups. A normal subgroup of $S_4$ is a union of conjugacy classes that contains $1$, and its order divides $24$. The classes are those of the cycle types. The identity forms a class with $1$ element. The transpositions form a class with $6$ elements, and the products of two disjoint transpositions a class with $3$. The $3$-cycles form a class with $8$, and the $4$-cycles a class with $6$. The sums that contain $1$ and divide $24$ are $1$, $1 + 3 = 4$, $1 + 3 + 8 = 12$ and $24$. They give $\{1\}$, $V$, $A_4$ and $S_4$, and these are normal subgroups. So the normal subgroups form a chain, and $\operatorname{Con} S_4$ is distributive. The group $V$ is the Klein four-group, and $\operatorname{Con} V \cong M_3$ by @ex:jns-groups.
:::

::: solution exr:jns-rings-not-cd
The ideal $(x^2, xy, y^2)$ is the set of the polynomials with no terms of degree $0$ or $1$. So each element of $R$ is $a + b\bar{x} + c\bar{y}$ for exactly one triple $a, b, c \in \mathbb{F}_2$, and $M = \{ b\bar{x} + c\bar{y} \}$. Products of two elements of $M$ are $0$.

Let $S$ be an additive subgroup of $M$, let $r = a + u$ with $a \in \mathbb{F}_2$ and $u \in M$, and let $s \in S$. Then $rs = as + us = as$, and this is $0$ or $s$. So $S$ is an ideal. The additive group of $M$ is $\mathbb{F}_2^2$. Its subgroups are $0$, the three subgroups $\{0, \bar{x}\}$, $\{0, \bar{y}\}$, $\{0, \bar{x} + \bar{y}\}$ of order $2$, and $M$. Two different subgroups of order $2$ meet in $0$, and their sum is $M$. Meet and join of ideals are intersection and sum, so these five ideals form a sublattice isomorphic to $M_3$.

By @prop:alc-rings-ideals, $\theta \mapsto 0/\theta$ is an order isomorphism of $\operatorname{Con} R$ onto the lattice of the ideals. So $\operatorname{Con} R$ has a sublattice isomorphic to $M_3$, and it is not distributive.
:::

::: solution exr:jns-median-majority
First, $m'(x, x, y) = x \wedge (x \vee y) \wedge (x \vee y) = x$ by absorption. In the same way $m'(x, y, x) = (x \vee y) \wedge x \wedge (y \vee x) = x$ and $m'(y, x, x) = (y \vee x) \wedge (y \vee x) \wedge x = x$.

Each joinand of $m$ is at most each meetand of $m'$. For example, $x \wedge y \le x \le x \vee z$, $x \wedge y \le y \le y \vee z$, and $x \wedge y \le x \vee y$. The other two joinands work in the same way. So $m \le m'$.

In $M_3$ with atoms $u, v, w$: $m(u, v, w) = 0$ and $m'(u, v, w) = 1$. In $N_5$: $m(a, b, c) = a \vee 0 \vee 0 = a$ and $m'(a, b, c) = b \wedge 1 \wedge 1 = b$.

By @exr:mdi-median, each distributive lattice satisfies $m \approx m'$. Conversely, let $L$ satisfy $m \approx m'$, and suppose that $L$ is not distributive. By @thm:mdi-birkhoff-criterion, $L$ has a sublattice $S$ isomorphic to $M_3$ or to $N_5$. The operations of $S$ are those of $L$, so $m$ and $m'$ differ at the elements of $S$ found above. This contradicts $m \approx m'$. So $L$ is distributive.
:::

::: solution exr:jns-principal-filter
$I \in \mathcal{F}$, and $\varnothing \notin \mathcal{F}$ since $J_0 \ne \varnothing$. Supersets and intersections of two sets that contain $J_0$ contain $J_0$. So $\mathcal{F}$ is a filter.

By @prop:jns-filter-congruence, $\theta_{\mathcal{F}} = \bigcup_{J \supseteq J_0} \theta_J$. Each such $\theta_J$ lies in $\theta_{J_0}$ by @lem:jns-theta-j (3), and $\theta_{J_0}$ is one of them. So $\theta_{\mathcal{F}} = \theta_{J_0}$. By @lem:jns-theta-j (1) this is the kernel of the restriction map onto $\prod_{i \in J_0} A_i$, and @thm:alc-isomorphism (1) gives the isomorphism. The restriction map is onto by the axiom of choice, as in @lem:jns-theta-j (1).

Let $J_0 = \{i_0\}$, and let $J \subseteq I$. Then $i_0 \in J$ or $i_0 \in I \setminus J$, so $\mathcal{F}$ contains $J$ or $I \setminus J$. So $\mathcal{F}$ is an ultrafilter, and the ultraproduct is isomorphic to $A_{i_0}$. For $A \in \mathcal{K}$, take $I = \{1\}$ and $A_1 = A$: then $A \in \mathsf{P}_{\mathrm{u}}(\mathcal{K})$. Here $I$ is finite, so the proof needs no choice.
:::

::: solution exr:jns-finitely-many-subvarieties
Let $\mathcal{W}$ be a subvariety, and let $\mathcal{C}$ be the set of the $C_j$ that lie in $\mathcal{W}$. Then $\mathsf{V}(\mathcal{C}) \subseteq \mathcal{W}$. Conversely, let $A \in \mathcal{W}$. By @thm:alc-birkhoff-subdirect, $A$ is a subdirect product of subdirectly irreducible algebras $A / \varphi$. Each of them lies in $\mathcal{W}$, since $\mathcal{W}$ is closed under $\mathsf{H}$. By @prop:jns-finite-si each lies in $\mathsf{HS}(\mathcal{K})$, so it is isomorphic to some $C_j$, and this $C_j$ is in $\mathcal{C}$. So $A \in \mathsf{ISP}(\mathcal{C}) \subseteq \mathsf{V}(\mathcal{C})$. A one-element $A$ is the product of the empty family, so it lies in $\mathsf{V}(\mathcal{C})$ also when $\mathcal{C} = \varnothing$.

So $\mathcal{W} \mapsto \mathcal{C}$ is injective from the subvarieties into the subsets of $\{C_1, \dots, C_r\}$, and there are at most $2^r$ subvarieties.

For $\mathcal{K} = \{N_5\}$, @ex:jns-n5 gives $C_1 = \mathbf{2}$ and $C_2 = N_5$. A subvariety that contains $N_5$ contains its sublattice $\mathbf{2}$. So $\mathcal{C}$ is $\varnothing$, $\{\mathbf{2}\}$ or $\{\mathbf{2}, N_5\}$. The subvarieties are the trivial variety, $\mathsf{V}(\mathbf{2})$ and $\mathsf{V}(N_5)$.
:::

::: solution exr:jns-bounded-size
1. Let $C = \prod_{i \in I} A_i / \mathcal{U}$ with all $A_i \in \mathcal{K}$. Suppose that $[a_0], \dots, [a_N]$ are $N + 1$ different elements of $C$. For $j < k$, $\lVert a_j = a_k \rVert \notin \mathcal{U}$, so its complement $\{ i : a_j(i) \ne a_k(i) \}$ lies in $\mathcal{U}$. The intersection $J$ of these finitely many sets lies in $\mathcal{U}$, so $J \ne \varnothing$. For $i \in J$ the elements $a_0(i), \dots, a_N(i)$ of $A_i$ are pairwise different. This contradicts $|A_i| \le N$.
2. A subalgebra or a homomorphic image of an algebra with at most $N$ elements has at most $N$ elements. So each member of $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$ has at most $N$ elements, and @thm:jns-jonsson-lemma puts each subdirectly irreducible member of $\mathsf{V}(\mathcal{K})$ there.
3. Each algebra with $k \le N$ elements is isomorphic to one on the set $\{1, \dots, k\}$. On this set there are finitely many operations of each arity, and the language has finitely many symbols. So there are finitely many such algebras, and part 2 gives the claim.
:::

::: solution exr:jns-subvariety-lattice
1. $J \in \mathcal{U}_J$, and $\varnothing \notin \mathcal{U}_J$. Supersets in $J$ of members of $\mathcal{U}_J$ lie in $\mathcal{U}$, and so do intersections of two members. For $K \subseteq J$, one of $K$ and $I \setminus K$ lies in $\mathcal{U}$. In the second case $J \setminus K = J \cap (I \setminus K) \in \mathcal{U}_J$. So $\mathcal{U}_J$ is an ultrafilter on $J$. Map $[a] \mapsto [a|_J]$. For $a, b \in P$, $\lVert a = b \rVert \in \mathcal{U}$ exactly when $\lVert a = b \rVert \cap J \in \mathcal{U}$, since $J \in \mathcal{U}$. So the map is well defined and injective. It commutes with the operations, which act coordinatewise. It is onto: extend $b \in \prod_{i \in J} A_i$ to $I$ by elements of the other $A_i$, by the axiom of choice. Now let $J_1 = \{ i : A_i \in \mathcal{W}_1 \}$. By @prop:club-ultrafilter-char (3), $J_1$ or $I \setminus J_1$ lies in $\mathcal{U}$. Take $J$ to be that set. Then all $A_i$ with $i \in J$ lie in one $\mathcal{W}_k$, and $C \in \mathsf{HP}(\mathcal{W}_k) = \mathcal{W}_k$.
2. $\mathcal{W}_1 \vee \mathcal{W}_2 \subseteq \mathcal{V}$ is congruence distributive. By @thm:jns-jonsson-lemma, each subdirectly irreducible member lies in $\mathsf{HSP}_{\mathrm{u}}(\mathcal{W}_1 \cup \mathcal{W}_2)$. By part 1, $\mathsf{P}_{\mathrm{u}}(\mathcal{W}_1 \cup \mathcal{W}_2) \subseteq \mathcal{W}_1 \cup \mathcal{W}_2$, and this union is closed under $\mathsf{H}$ and $\mathsf{S}$.
3. The first claim is the argument of @exr:jns-finitely-many-subvarieties with @thm:alc-birkhoff-subdirect. The second follows from part 2, and $\supseteq$ holds since $\mathcal{W}_k \subseteq \mathcal{W}_1 \vee \mathcal{W}_2$. The third is clear, since $\mathcal{W}_1 \cap \mathcal{W}_2$ is a variety.
4. The meet of two subvarieties is $\mathcal{W}_1 \cap \mathcal{W}_2$, and the join is $\mathcal{W}_1 \vee \mathcal{W}_2$. By part 3, $\operatorname{Si}$ is injective and sends joins to unions and meets to intersections. So both sides of @eq:mdi-d1, applied to three subvarieties, have the same image, since unions and intersections of classes satisfy @eq:mdi-d1. They are equal by injectivity.

Jónsson proves the result [@jonsson1967, Corollary 4.2, p. 116].
:::

::: solution exr:jns-two-covers
Lattices form a congruence distributive variety. By @prop:jns-finite-si, the subdirectly irreducible members of $\mathsf{V}(\{M_3, N_5\})$ lie in $\mathsf{HS}(M_3) \cup \mathsf{HS}(N_5)$. By @ex:jns-n5 they are $\mathbf{2}$, $M_3$ and $N_5$ up to isomorphism. By @exr:jns-finitely-many-subvarieties, a subvariety is $\mathsf{V}(\mathcal{C})$, where $\mathcal{C}$ is the set of these three that it contains. A subvariety that contains $M_3$ or $N_5$ contains $\mathbf{2}$. So $\mathcal{C}$ is one of $\varnothing$, $\{\mathbf{2}\}$, $\{\mathbf{2}, M_3\}$, $\{\mathbf{2}, N_5\}$ and $\{\mathbf{2}, M_3, N_5\}$. These give the five varieties of the exercise. They are different. Indeed, by @prop:jns-finite-si the subdirectly irreducible members of $\mathsf{V}(\mathcal{C})$ lie in $\mathsf{HS}(\mathcal{C})$. So they are, up to isomorphism, the subdirectly irreducible members of $\mathsf{HS}(\mathcal{C})$ other than the one-element lattice. By @ex:jns-two and @ex:jns-n5, these are exactly the members of $\mathcal{C}$. So the five varieties have five different sets of subdirectly irreducible members. The lattice is $\mathbf{2} \times \mathbf{2}$ with a new least element: the trivial variety, then $\mathsf{V}(\mathbf{2})$, then $\mathsf{V}(M_3)$ and $\mathsf{V}(N_5)$, then their join.
:::

::: solution exr:jns-m4
Let $\theta \ne \Delta$ be a congruence of $M_4$. As in @ex:jns-m3-simple, $\theta$ contains $(0, 1)$, or a pair $(0, u)$, or a pair $(u, 1)$ with $u$ an atom. A pair $(u, 1)$ gives $(0, v) = (u \wedge v, 1 \wedge v)$ for an atom $v \ne u$. Let $(0, v) \in \theta$. For each atom $w \ne v$ the join with $w$ gives $(w, 1) \in \theta$, and then the meet with each atom $w' \ne w$ gives $(0, w') \in \theta$. With four atoms, each atom is such a $w'$ for some $w \ne v$. So $0 \mathrel{\theta} w'$ for each atom $w'$, and also $w \mathrel{\theta} 1$ for each atom $w$. So $(0, 1) \in \theta$, and $\theta = \nabla$ since classes are convex (@prop:alc-lattice-classes).

A sublattice $S$ of $M_4$ with two atoms contains $0$ and $1$. So $S$ is $\{0, 1\}$ with two, three or four atoms: a copy of $\mathbf{2} \times \mathbf{2}$, of $M_3$ or of $M_4$. A sublattice with at most one atom is a chain. Its images are chains, which are distributive. The images of $\mathbf{2} \times \mathbf{2}$ are distributive, and $M_3$ and $M_4$ are simple. By @ex:jns-two the distributive subdirectly irreducible lattices are copies of $\mathbf{2}$. With @prop:jns-finite-si, the subdirectly irreducible members of $\mathsf{V}(M_4)$ are $\mathbf{2}$, $M_3$ and $M_4$.

A subvariety that contains $M_4$ contains its sublattice $M_3$, and one that contains $M_3$ contains $\mathbf{2}$. By @exr:jns-finitely-many-subvarieties, the subvarieties are $\mathsf{V}(\varnothing)$, $\mathsf{V}(\mathbf{2})$, $\mathsf{V}(M_3)$ and $\mathsf{V}(M_4)$. They are different, since their sets of subdirectly irreducible members differ. So they form a chain with four elements.
:::

::: solution exr:jns-m3-n5-identity
Write $s = x \wedge (y \vee z)$, $g = x \wedge (y \vee (x \wedge z))$ and $h = x \wedge (z \vee (x \wedge y))$. From $x \wedge z \le z$ we get $g \le s$, and in the same way $h \le s$. So $g \vee h \le s$ in each lattice.

Now let two of $x, y, z$ be comparable. We show $s \le g \vee h$ in each case.

- $x \le y$: then $g = x \ge s$. The case $x \le z$ is the same with $h$.
- $y \le x$: then $x \wedge y = y$, so $h = x \wedge (z \vee y) = s$. The case $z \le x$ is the same with $g$.
- $y \le z$: then $x \wedge y \le z$, so $h = x \wedge z$, and $s = x \wedge z$. The case $z \le y$ is the same with $g$.

In $N_5$ the only incomparable pairs are $a, c$ and $b, c$, and $a < b$. So $N_5$ has no three pairwise incomparable elements, and the identity holds in $N_5$. By @lem:hsp-identities-preserved it holds in $\mathsf{V}(N_5)$. In $M_3$, with the atoms $u_1, u_2, u_3$ for $x, y, z$, we get $s = u_1$ and $g = h = 0$. So the identity fails in $M_3$, and $M_3 \notin \mathsf{V}(N_5)$.
:::

::: solution exr:jns-compute
The package `examples/A14/jonsson` does this in Go. It builds a lattice from its order and computes its sublattices, their congruences and their quotients. It sorts the quotients into isomorphism classes, and it tests each for subdirect irreducibility through its monolith. On $N_5$ it finds six members of $\mathsf{HS}(N_5)$ up to isomorphism, of which $\mathbf{2}$ and $N_5$ are subdirectly irreducible, as in @fig:jns-hs. On $M_3$ it finds $\mathbf{2}$ and $M_3$, and on $M_4$ it finds $\mathbf{2}$, $M_3$ and $M_4$. It also checks the identity of @exr:jns-m3-n5-identity at all $125$ triples of $N_5$. In $M_3$ it finds the triple of atoms where the identity fails.
:::

::: solution exr:jns-pixley-from-two
1. Put $r_1 = p(x, m(x, y, z), z)$. Then $r_1(x, y, y) = p(x, y, y) = x$, $r_1(x, y, x) = p(x, x, x) = x$ and $r_1(x, x, y) = p(x, x, y) = y$. Here $p(x, x, x) \approx x$ follows from $p(x, x, y) \approx y$. Put $r_2 = m(x, p(x, y, z), z)$. Then $r_2(x, y, y) = m(x, x, y) = x$, $r_2(x, y, x) = m(x, p(x, y, x), x) = x$ and $r_2(x, x, y) = m(x, y, y) = y$. Burris and Sankappanavar use $r_1$ [@burrissankappanavar1981, Chapter II, Theorem 12.5, p. 80].
2. Call the term $r$. With $z = y$: $r = (x \wedge y) \vee (x \wedge y') \vee 0 = x$. With $z = x$: $r = x \vee 0 \vee 0 = x$. With $y = x$: $r = (x \wedge z) \vee 0 \vee (x' \wedge z) = z$. This is the term of Burris and Sankappanavar [@burrissankappanavar1981, Chapter II, §12, Examples, p. 80].
:::

::: solution exr:jns-ring-crt
$a_1 - a_2 = -x = 2 - (x + 2) \in I_1 + I_2$, and $a_2 - a_3 = x \in I_2 + I_3$, and $a_1 - a_3 = 0$.

Suppose that $b - a_i \in I_i$ for all $i$. Then $b \in (2) \cap (x)$, so all coefficients of $b$ are even and its constant term is $0$. Division by the monic $x + 2$ shows that $g \in (x + 2)$ exactly when $g(-2) = 0$. So $b(-2) = -2$. But $b = \sum_{k \ge 1} 2 c_k x^k$, so $b(-2)$ is divisible by $4$. This is a contradiction.

By @prop:jns-crt, $\mathbb{Z}[x]$ is not arithmetical. Rings are congruence permutable, so $\operatorname{Con} \mathbb{Z}[x]$ is not distributive. The proof of @prop:jns-crt points to the ideals: $(x) \cap ((2) + (x + 2)) = (x) \cap (2, x) = (x)$. But $(x) \cap (2) = (2x)$ and $(x) \cap (x + 2) = (x^2 + 2x)$. Their sum is $(2x, x^2 + 2x) = (2x, x^2)$. It does not contain $x$, because the $x$-coefficient of each of its elements is even.
:::

::: solution exr:jns-majority-nu
1. For $n = 2$, @eq:jns-jonsson-identities gives $t_1(x, y, x) \approx x$. For $i = 0$ it gives $x \approx t_1(x, x, y)$. For $i = 1$ it gives $t_1(x, y, y) \approx t_2(x, y, y) = y$. Exchange $x$ and $y$ in the last identity: $t_1(y, x, x) \approx x$. These are the three identities of @eq:jns-majority, so $t_1$ is a majority term.
2. $t_0 = u_k = t(x, \dots, x) \approx x$ and $t_{2k} = u_0 = t(z, \dots, z) \approx z$. With $z = x$, each $u_j$ becomes $t(x, \dots, x)$ and each $v_j$ becomes a term with one $y$ among $x$'s. So $t_i(x, y, x) \approx x$ by @eq:jns-nu. For the even steps,
$$ t_{2i}(x, x, y) = t(\underbrace{x, \dots, x}_{k-i}, \underbrace{y, \dots, y}_{i}) = t_{2i+1}(x, x, y) , $$
since $v_{k-1-i}$ has $x$ in its first $k - 1 - i$ places, and its variable $y$ in place $k - i$ becomes $x$. For the odd steps,
$$ t_{2i+1}(x, y, y) = t(\underbrace{x, \dots, x}_{k-1-i}, \underbrace{y, \dots, y}_{i+1}) = u_{k-1-i}(x, y, y) = t_{2i+2}(x, y, y) . $$
:::

::: solution exr:jns-nu-not-majority
1. If all four arguments are equal to $a$, then $f = a$, since four $1$s give $1$ and four $0$s give $0$. With three arguments $1$ and one $0$, at least two are $1$, so $f = 1$. With three arguments $0$ and one $1$, at most one is $1$, so $f = 0$. So $f$ satisfies @eq:jns-nu, and $\mathsf{V}(A)$ is congruence distributive by @prop:jns-nu-cd.
2. Let $r_1, \dots, r_4 \in R$. Each $r_j$ has a coordinate equal to $1$. For each $j$, choose one such coordinate. We make four choices among three coordinates, so we choose some coordinate $i$ twice. Then at least two of $r_1(i), \dots, r_4(i)$ are $1$, so $f(r_1, \dots, r_4)$ has $1$ in place $i$, and lies in $R$.
3. Two of any three elements of $\{0, 1\}$ are equal, so a majority operation must take that common value everywhere. So there is only one. It sends the columns $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$ of $R$ to $(0, 0, 0) \notin R$. A majority term $m$ would make $m^A$ this operation. But $m^{A^3}$ maps $R^3$ into $R$, by @prop:hsp-term-preserved (3) and (4). So there is no majority term.
:::

::: solution exr:jns-zp-primal
By @thm:rcrt-interpolation with the $p$ points of $\mathbb{Z}/p$, there is a polynomial $l_a$ with $l_a(a) = 1$ and $l_a(b) = 0$ for $b \ne a$. For $n = 1$, $f = \sum_a f(a) \, l_a$. For $n \ge 2$, put $f_a(x_1, \dots, x_{n-1}) = f(x_1, \dots, x_{n-1}, a)$. By induction each $f_a$ is a polynomial function, and
$$ f(x_1, \dots, x_n) = \sum_{a \in \mathbb{Z}/p} l_a(x_n) \, f_a(x_1, \dots, x_{n-1}) . $$
Each coefficient $c \in \mathbb{Z}/p$ is the term $1 + \dots + 1$ or $0$. So each polynomial function is a term operation, and $\mathbb{Z}/p$ is primal.
:::

::: solution exr:jns-lattice-two-clone
1. Projections are monotone and satisfy $f(a, \dots, a) = a$. Both properties pass from $g$ and $h$ to $g \wedge h$ and $g \vee h$, since $\wedge$ and $\vee$ are monotone and idempotent. Induction on terms gives the claim.
2. Let $T = \{ a : f(a) = 1 \}$. It contains $(1, \dots, 1)$. For $a \in T$ the set $\{ i : a(i) = 1 \}$ is not empty, since $f(0, \dots, 0) = 0$. Put
$$ g = \bigvee_{a \in T} \ \bigwedge_{a(i) = 1} x_i . $$
If $f(b) = 1$, then the joinand for $a = b$ is $1$ at $b$. If $f(b) = 0$ and $a \in T$, then $a \not\le b$, since $f$ is monotone. So some $i$ has $a(i) = 1$ and $b(i) = 0$, and the joinand for $a$ is $0$ at $b$. So $g^{\mathbf{2}} = f$.
3. By parts 1 and 2, the ternary term operations are the monotone $f$ with $f(0, 0, 0) = 0$ and $f(1, 1, 1) = 1$. The set of the minimal points with value $1$, an antichain of $\{0, 1\}^3$, determines a monotone $f$. The antichains of the subsets of $\{1, 2, 3\}$ number $1 + 8 + 9 + 2 = 20$, by size $0$, $1$, $2$ and $3$. Remove the empty antichain, for the constant $0$, and $\{\varnothing\}$, for the constant $1$. This leaves $18$.
4. The values changed from $a \wedge b$ are at $(0, 2)$ and $(2, 0)$, from $0$ to $1$. The points below $(0, 2)$ are $(0, 0)$ and $(0, 1)$, with value $0$. The points above are $(1, 2)$ and $(2, 2)$, with values $1$ and $2$. The same holds at $(2, 0)$, so $f$ is monotone. No point of the diagonal changed, so $f(a, a) = a \wedge a = a$. The set $S = \{(0, 0), (2, 1)\}$ is a sublattice of $\{0, 1, 2\}^2$, since it is a chain. But $f((0, 0), (2, 1)) = (f(0, 2), f(0, 1)) = (1, 0) \notin S$. By @prop:hsp-term-preserved (3) and (4) a term operation preserves $S$, so $f$ is not one.
:::

::: solution exr:jns-majority-count
1. By @exr:jns-lattice-two-clone (1), $f$ is monotone. From $x \wedge y \le x$, $x \wedge y \le y$ and the majority law we get
   $$ x \wedge y = f(x \wedge y, x \wedge y, z) \le f(x, y, z) . $$
   In the same way, $x \wedge z = f(x \wedge z, y, x \wedge z) \le f(x, y, z)$ and $y \wedge z = f(x, y \wedge z, y \wedge z) \le f(x, y, z)$. So $m \le f$. The dual argument, with $x \vee y$, $x \vee z$ and $y \vee z$, gives $f \le m'$.
2. By @exr:mdi-median, $m = m'$ in a distributive lattice, so each majority term operation is $m$. The median is one, by @prop:jns-majority-cd. So there is exactly one.
3. At a point with two equal arguments, each majority operation takes the repeated value. Now let $a, b, c \in M_3$ be distinct. If $a = 0$, then $m(0, b, c) = b \wedge c$ and $m'(0, b, c) = b \wedge c \wedge (b \vee c) = b \wedge c$. If $a = 1$, then $m(1, b, c) = b \vee c = m'(1, b, c)$. By symmetry the same holds when $b$ or $c$ is $0$ or $1$. The other points are the $6$ orderings of the atoms $u, v, w$, where $m = 0$ and $m' = 1$. So by part 1 each majority term operation $f$ agrees with $m$ outside these six points.

   Each permutation $\sigma$ of the atoms, with $\sigma(0) = 0$ and $\sigma(1) = 1$, is an automorphism of $M_3$. By @prop:hsp-term-preserved (1), $f(\sigma a, \sigma b, \sigma c) = \sigma f(a, b, c)$. Each ordering of the atoms is $(\sigma u, \sigma v, \sigma w)$ for exactly one $\sigma$. So the value $e = f(u, v, w)$ determines $f$, and there are at most $5$ majority term operations. All five values of $e$ occur. The median gives $e = 0$, and $m'$ gives $e = 1$. The terms $m \vee (x \wedge m')$, $m \vee (y \wedge m')$ and $m \vee (z \wedge m')$ give $e = u$, $e = v$ and $e = w$. They are majority terms. At a point with a repeated value $s$, we have $m = m' = s$. So each of them takes the value $s \vee (t \wedge s) = s$ there, with $t$ the value of its variable. So $M_3$ has exactly $5$ majority term operations.

4. Part 3 showed in each lattice that $m = m'$ at the points where an argument is $0$ or $1$ or two arguments are equal. In $N_5$ the other points are the $6$ orderings of $a, b, c$. There $m = a$ and $m' = b$, as in @exr:jns-median-majority. By part 1, a majority term operation agrees with $m$ outside these six points. At each of them it takes a value in $\{a, b\}$. So there are at most $2^6 = 64$.

   Let $q = x \wedge m' \wedge (y \vee (x \wedge z))$ and $g = m \vee q$. At a point with a repeated value $s$, we have $m = m' = s$ and $q \le m'$, so $g = s$. So $g$ is a majority term. At the six orderings, $q = x \wedge b \wedge (y \vee (x \wedge z))$. If $x = c$, then $q \le c \wedge b = 0$. If $x = a$, then $q \le a$. At $(b, a, c)$ we get $q = b \wedge (a \vee 0) = a$. At $(b, c, a)$ we get $q = b \wedge (c \vee a) = b$. So $g$ takes the value $b$ at $(b, c, a)$ and the value $a$ at the other five orderings.

   A permutation of the variables of $g$ gives a majority term again, and it moves the point where the value is $b$. So for each ordering $\tau$ there is a majority term $g_\tau$ with the value $b$ at $\tau$ only. For a set $T$ of orderings, let $g_T$ be the join of $m$ and of the $g_\tau$ with $\tau \in T$. It is a majority term, with the value $b$ exactly on $T$. So all $64$ choices occur.

5. A lattice with $n \ge 2$ elements has a least element, a greatest element, and $n - 2$ elements between them. Up to isomorphism, the ordered sets with at most three elements are these nine. There is the empty one, one point, the chain and the antichain of two points, and five with three points. Among these five are the chain and the antichain. The other three are a chain of two with one more point, one point below two, and two points below one. A least and a greatest element added to each give a lattice. So there are $10$ lattices with at most five elements. They are the chains with $1$ to $5$ elements, $\mathbf{2} \times \mathbf{2}$, $M_3$ and $N_5$. The other two are $\mathbf{2} \times \mathbf{2}$ with a new least element and $\mathbf{2} \times \mathbf{2}$ with a new greatest element.

   The other eight lattices have no sublattice isomorphic to $M_3$ or to $N_5$, since such a sublattice has five elements. So they are distributive by @thm:mdi-birkhoff-criterion, and each has exactly one majority term operation by part 2. The lattice $M_3$ has $5$, and $N_5$ has $64$. The test `TestMajorityCount` in `examples/A14/jonsson` computes the ternary term operations of the ten lattices, and it finds these numbers.
:::

::: solution exr:jns-lean
In each case `le_antisymm` splits the equation into two inequalities. The lemmas `sup_le`, `inf_le_left` and `inf_le_right` give the first, and `le_sup_of_le_left`, `le_sup_of_le_right` and `le_inf` give the second.

```lean
import Mathlib.Order.Lattice

/-- The median term of lattices. -/
def median {α : Type*} [Lattice α] (x y z : α) : α := (x ⊓ y) ⊔ (y ⊓ z) ⊔ (z ⊓ x)

example {α : Type*} [Lattice α] (x y : α) : median x x y = x := by
  unfold median
  apply le_antisymm
  · exact sup_le (sup_le inf_le_left inf_le_left) inf_le_right
  · exact le_sup_of_le_left (le_sup_of_le_left (le_inf le_rfl le_rfl))

example {α : Type*} [Lattice α] (x y : α) : median x y x = x := by
  unfold median
  apply le_antisymm
  · exact sup_le (sup_le inf_le_left inf_le_right) inf_le_left
  · exact le_sup_of_le_right (le_inf le_rfl le_rfl)

example {α : Type*} [Lattice α] (x y : α) : median y x x = x := by
  unfold median
  apply le_antisymm
  · exact sup_le (sup_le inf_le_right inf_le_left) inf_le_left
  · exact le_sup_of_le_left (le_sup_of_le_right (le_inf le_rfl le_rfl))
```
:::
