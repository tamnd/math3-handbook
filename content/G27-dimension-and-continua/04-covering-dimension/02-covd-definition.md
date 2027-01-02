---
title: Order and dimension
---

The order of a family counts how many of its members can meet at a point. The covering dimension of a normal space is the least order that refinements of all its finite open covers can reach.

::: definition def:covd-order (Order of a family) {lean="none: Mathlib has no order of a family of sets; exr:covd-order-lean states it with Finset"}
Let $\mathcal{A} = (A_s)_{s \in S}$ be an indexed family of subsets of a set $X$. The **order of a family of sets** $\mathcal{A}$, written $\operatorname{ord}(\mathcal{A})$, is the largest integer $n$ such that some $n + 1$ members with distinct indices have a common point. That is, $\bigcap_{s \in T} A_s \ne \varnothing$ for some $T \subseteq S$ with $\lvert T \rvert = n + 1$. If there is no largest such $n$, then $\operatorname{ord}(\mathcal{A}) = \infty$. If $S = \varnothing$, or if all members are empty, then $\operatorname{ord}(\mathcal{A}) = -1$. A family of sets is indexed by itself.
:::

So $\operatorname{ord}(\mathcal{A}) \le n$ exactly when each point of $X$ lies in at most $n + 1$ members, or when each $n + 2$ members with distinct indices have empty intersection. A family of order at most $0$ is a family of pairwise disjoint sets. Smaller sets give a smaller or equal order: if $B_s \subseteq A_s$ for each $s$, then $\operatorname{ord}(B_s) \le \operatorname{ord}(A_s)$. For a cover $\mathcal{U}$ by nonempty sets, $\operatorname{ord}(\mathcal{U}) \le n$ exactly when each simplex of the nerve $N(\mathcal{U})$ has at most $n + 1$ vertices (@def:pcpt-nerve).

::: example ex:covd-three-intervals (Three intervals)
Cover $I = [0, 1]$ by $U_1 = [0, \tfrac12)$, $U_2 = (\tfrac13, \tfrac56)$ and $U_3 = (\tfrac23, 1]$. Then $U_1 \cap U_2 = (\tfrac13, \tfrac12)$ and $U_2 \cap U_3 = (\tfrac23, \tfrac56)$, while $U_1 \cap U_3 = \varnothing$. So no point lies in three sets, and some point lies in two. The order is $1$ (@fig:covd-order (a)).
:::

::: example ex:covd-square-cover (A cover of the square of order 2)
Cut $[0, 1]^2$ into five bricks: $[0, \tfrac12] \times [0, \tfrac12]$ and $[\tfrac12, 1] \times [0, \tfrac12]$ in the lower row, and $[0, \tfrac14] \times [\tfrac12, 1]$, $[\tfrac14, \tfrac34] \times [\tfrac12, 1]$ and $[\tfrac34, 1] \times [\tfrac12, 1]$ in the upper row. Replace each brick by the set of the points of the square at sup distance less than $\tfrac1{16}$ from it. The five open sets cover the square. Three of them meet near each of the points $(\tfrac14, \tfrac12)$, $(\tfrac12, \tfrac12)$ and $(\tfrac34, \tfrac12)$. Four sets cannot meet. Two bricks that do not touch are at sup distance at least $\tfrac14$, so their open sets are disjoint. Each four of the five bricks include two bricks that do not touch. So the order is $2$ (@fig:covd-order (b)).
:::

::: figure fig:covd-order {fig=g27-covd-order width=0.9}
(a) Three open intervals that cover $[0, 1]$, with order $1$. (b) Five open bricks that cover the square, with order $2$. The dots mark points that lie in three bricks.
:::

## Covering dimension

Recall that a refinement of a cover $\mathcal{U}$ of $X$ is a cover of $X$ each of whose members lies in some member of $\mathcal{U}$ (@def:metz-refinement).

::: definition def:covd-dim (Covering dimension) {lean="none: (new) Mathlib has no covering dimension of a topological space; Order.krullDim is the dimension of a preorder, compared in the notes"}
Let $X$ be a normal space and $n \ge -1$ an integer. We write $\dim X \le n$ when each finite open cover of $X$ has a finite open refinement of order at most $n$. Then $\dim X = n$ when $\dim X \le n$ and not $\dim X \le n - 1$ (for $n = -1$, when $\dim X \le -1$), and $\dim X = \infty$ when $\dim X \le n$ for no $n$. The number $\dim X \in \{ -1, 0, 1, \dots, \infty \}$ is the **covering dimension** of $X$. In this book $\dim$ is defined only for normal spaces.
:::

The empty space has $\dim \varnothing = -1$: each cover of $\varnothing$ has the empty family as a refinement, and its order is $-1$. A nonempty space has $\dim X \ge 0$, since each cover has a nonempty member. A homeomorphism $h \colon X \to Y$ carries finite open covers, refinements and orders of $X$ to the same objects of $Y$, so $\dim X = \dim Y$ (@exr:covd-invariance).

The definition uses finite covers and asks for finite refinements. The next two lemmas let us change the refinement to an open or a closed one with the same index set, which the proofs need.

::: lemma lem:covd-swelling (Swelling a finite closed family) {lean="none: Mathlib has no order of a family; not yet tied"}
Let $X$ be a normal space, let $F_1, \dots, F_k$ be closed and let $O_1, \dots, O_k$ be open with $F_j \subseteq O_j$. Then there are open sets $G_j$ with $F_j \subseteq G_j \subseteq \overline{G_j} \subseteq O_j$ such that for each $T \subseteq \{ 1, \dots, k \}$, the intersection $\bigcap_{j \in T} \overline{G_j}$ is empty whenever $\bigcap_{j \in T} F_j$ is empty. In particular $\operatorname{ord}(\overline{G_j}) = \operatorname{ord}(F_j)$.
:::

::: proof
We replace the sets one at a time. Suppose that $G_1, \dots, G_{i-1}$ are chosen, and that the family $H = (\overline{G_1}, \dots, \overline{G_{i-1}}, F_i, \dots, F_k)$ has the same empty intersections as $(F_1, \dots, F_k)$. Let $E$ be the union of the sets $\bigcap_{j \in T} H_j$ over the sets $T \subseteq \{ 1, \dots, k \} \setminus \{ i \}$ for which $\bigcap_{j \in T} H_j$ misses $F_i = H_i$. Then $E$ is closed, as a finite union of closed sets, and $E \cap F_i = \varnothing$. By part 2 of @prop:sax-regular-nbhd there is an open $G_i$ with $F_i \subseteq G_i \subseteq \overline{G_i} \subseteq O_i \setminus E$.

Replace $H_i = F_i$ by $\overline{G_i}$. Let $T$ contain $i$ with $\bigcap_{j \in T} H_j = \varnothing$. Then $\bigcap_{j \in T \setminus \{ i \}} H_j$ misses $F_i$, so it lies in $E$, and it misses $\overline{G_i}$. So the intersection over $T$ stays empty. Intersections over sets $T$ without $i$ do not change, and nonempty intersections stay nonempty because the sets grow. After $k$ steps the family $(\overline{G_j})$ has the same empty intersections as $(F_j)$.
:::

::: lemma lem:covd-shrink-order (Five forms of $\dim X \le n$) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a normal space and $n \ge -1$. The following are equivalent.

1. $\dim X \le n$.
2. Each finite open cover of $X$ has an open refinement of order at most $n$.
3. Each finite open cover $(U_1, \dots, U_k)$ of $X$ has an open shrinking $(V_1, \dots, V_k)$ of order at most $n$; that is, the $V_i$ are open, they cover $X$, and $\overline{V_i} \subseteq U_i$ (@def:pcpt-shrinking).
4. Each finite open cover $(U_1, \dots, U_k)$ of $X$ has a closed shrinking of order at most $n$: closed sets $F_i \subseteq U_i$ that cover $X$.
5. Each finite open cover of $X$ has a finite closed refinement of order at most $n$.
:::

::: proof
1 implies 2 because a finite refinement is a refinement.

2 implies 3. Let $\mathcal{V}$ be an open refinement of $(U_1, \dots, U_k)$ of order at most $n$. For each $V \in \mathcal{V}$ choose $i(V)$ with $V \subseteq U_{i(V)}$, and put $V'_i = \bigcup \{ V \in \mathcal{V} : i(V) = i \}$. The sets $V'_i$ are open, they cover $X$, and $V'_i \subseteq U_i$. If $x \in V'_i$ for each $i$ in a set $T$, then for each $i \in T$ some $V_i \ni x$ has $i(V_i) = i$. These members of $\mathcal{V}$ are distinct, so $\lvert T \rvert \le n + 1$, and $\operatorname{ord}(V'_i) \le n$. By @lem:ury-shrinking there is an open cover $(V_i)$ with $\overline{V_i} \subseteq V'_i \subseteq U_i$, and its order is at most $n$ because $V_i \subseteq V'_i$.

3 implies 4. Take an open shrinking $(V_i)$ of order at most $n$, and by @lem:ury-shrinking an open cover $(W_i)$ with $\overline{W_i} \subseteq V_i$. The sets $F_i = \overline{W_i}$ are closed, they cover $X$, $F_i \subseteq V_i \subseteq U_i$, and their order is at most $\operatorname{ord}(V_i) \le n$.

4 implies 5 because a closed shrinking is a finite closed refinement.

5 implies 1. Let $(U_1, \dots, U_k)$ be a finite open cover and $F_1, \dots, F_m$ a closed refinement of order at most $n$. Choose $i(j)$ with $F_j \subseteq U_{i(j)}$. By @lem:covd-swelling with $O_j = U_{i(j)}$ there are open sets $G_j$ with $F_j \subseteq G_j \subseteq U_{i(j)}$ and $\operatorname{ord}(G_j) \le \operatorname{ord}(\overline{G_j}) = \operatorname{ord}(F_j) \le n$. The $G_j$ cover $X$ because the $F_j$ do. So $(G_j)$ is a finite open refinement of order at most $n$.
:::

In the step from 3 to 4 we shrink twice because the closures of an open family can have a larger order than the family. The disjoint sets $(0, 1)$ and $(1, 2)$ have closures with the common point $1$.

## The Cantor set and the interval

::: example ex:covd-cantor (The Cantor set has dimension 0)
The Cantor set $C$ is a compact metric space, so it is normal. Let $\mathcal{U}$ be a finite open cover of $C$. Since $C$ is sequentially compact (@thm:cpt-sequential-equivalence), $\mathcal{U}$ has a Lebesgue number $\lambda > 0$ (@thm:cpt-lebesgue-number). Choose $k$ with $3^{-k} < \lambda$. By @prop:cpt-cantor-digits the stage $C_k$ is the union of $2^k$ disjoint closed intervals $I_w$ of length $3^{-k}$. The sets $C \cap I_w$ are closed in $C$, pairwise disjoint, and they cover $C$. Each is also open in $C$, since its complement in $C$ is the union of the other finitely many closed sets $C \cap I_{w'}$. If $a \in C \cap I_w$, then $C \cap I_w$ lies in the ball $B(a, \lambda)$ of $C$, which lies in a member of $\mathcal{U}$. So the nonempty sets $C \cap I_w$ form a finite open refinement of order $0$. As $C \ne \varnothing$, $\dim C = 0$.
:::

::: example ex:covd-interval (The interval has dimension 1)
Let $I = [0, 1]$, a compact metric space. First $\dim I \le 1$. Let $\mathcal{U}$ be a finite open cover with a Lebesgue number $\lambda$, and choose $N$ with $1/N < \lambda$. Each interval $J_k = [k/N, (k + 1)/N]$ with $0 \le k < N$ lies in a ball $B(k/N, \lambda)$, so in a member of $\mathcal{U}$. A point $x$ lies in $J_k$ only if $Nx - 1 \le k \le Nx$, which holds for at most two consecutive integers $k$. So $(J_k)$ is a finite closed refinement of order at most $1$, and part 5 of @lem:covd-shrink-order gives $\dim I \le 1$.

Next $\dim I \ge 1$. Suppose the cover $\{ [0, \tfrac23), (\tfrac13, 1] \}$ had a finite open refinement $\mathcal{V}$ of order $0$, made of pairwise disjoint sets, which we may take nonempty. The complement of a member $V$ is the union of the other members, so it is open, and $V$ is clopen. The interval is connected (@thm:mcon-intervals), so $V = I$ (@prop:tcon-clopen). But $I$ lies in neither set of the cover. So $\dim I = 1$.
:::

The same proof gives $\dim J = 1$ for each closed interval $J = [a, b]$ with $a < b$, since $J$ is homeomorphic to $I$.

## Closed subspaces

A closed subspace $F$ of a normal space $X$ is normal. Disjoint closed sets of $F$ are closed in $X$, so they lie in disjoint open sets of $X$, and we intersect these with $F$.

::: proposition prop:covd-closed (Closed subspaces) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $X$ be a normal space and $F \subseteq X$ a closed subspace. Then $\dim F \le \dim X$.
:::

::: proof
There is nothing to prove if $\dim X = \infty$. Let $\dim X \le n$, and let $(W_1, \dots, W_k)$ be a finite open cover of $F$. Choose open sets $U_i$ of $X$ with $W_i = F \cap U_i$. The sets $U_1, \dots, U_k, X \setminus F$ form a finite open cover of $X$, so it has a finite open refinement $\mathcal{V}$ of order at most $n$. A member $V$ that meets $F$ does not lie in $X \setminus F$, so it lies in some $U_i$, and $V \cap F \subseteq W_i$. The sets $V \cap F$ with $V \in \mathcal{V}$ form a finite open refinement of $(W_i)$, and their order is at most $\operatorname{ord}(\mathcal{V}) \le n$. So $\dim F \le n$.
:::

For example, each closed subset of $C$ has dimension at most $0$, and each closed subset of $I$ has dimension at most $1$. A subset that is not closed needs care. Its dimension is defined only when it is normal, and @exr:covd-rationals shows that $\mathbb{Q}$ and $\mathbb{R} \setminus \mathbb{Q}$ both have dimension $0$.

::: check chk:covd-definition
1. What is the order of the family $([0, 1], [1, 2], [2, 3])$? What is the order of $([0, 1], [0, 1], [0, 1])$, a family with three indices?
2. Why does $\dim X \le -1$ hold only for $X = \varnothing$?
3. In the proof of $\dim I \ge 1$, why can we not use the cover $\{ I \}$ instead?
:::
