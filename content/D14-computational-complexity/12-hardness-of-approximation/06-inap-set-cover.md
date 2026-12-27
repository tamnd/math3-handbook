---
title: Set cover
---

An instance of the set cover problem is a finite family of sets with the union $\Omega$. A solution is a subfamily with the same union, and its value is the number of its sets. The greedy rule takes again and again a set with the most points that are not yet covered. It needs at most $H_n$ times the least number of sets, for $n = |\Omega|$ and $H_n = 1 + \frac12 + \dots + \frac1n \leq 1 + \ln n$ (@sec:grd-failures). We show that no constant ratio is possible if $\mathrm{P} \neq \mathrm{NP}$.

## A set system that punishes guesses

::: lemma lem:inap-set-system (Only opposite pairs help) {lean="none: only used for a reduction that is not in this library"}
Let $k \geq 1$, let $B = \{0, 1\}^k$, and let $C_i = \{x \in B : x_i = 1\}$ for $1 \leq i \leq k$. Let $\mathcal{F}$ be a family of some of the $2k$ sets $C_i$ and $B \setminus C_i$. Then the union of $\mathcal{F}$ is $B$ if and only if $\mathcal{F}$ contains $C_i$ and $B \setminus C_i$ for some $i$.
:::

::: proof
An opposite pair covers $B$. If there is none, define $x$ by $x_i = 0$ if $C_i \in \mathcal{F}$, and $x_i = 1$ if not. Then $x$ is in no set of $\mathcal{F}$.
:::

So two sets that fit together cover everything, and even $k$ sets without an opposite pair fail. In @fig:inap-set-system we have $k = 3$ and eight points. The sets $C_1$, $B \setminus C_2$ and $C_3$ leave out the point $010$.

::: figure fig:inap-set-system {fig=d14-inap-set-system width=0.95}
The eight points of $\{0, 1\}^3$. Left: the opposite pair $C_1$ and $B \setminus C_1$ covers all points. Right: the three sets $C_1$, $B \setminus C_2$ and $C_3$ miss the marked point $010$.
:::

## From labels to sets

::: theorem thm:inap-set-cover (Label cover becomes set cover) {lean="none: only used for a gap that is not in this library"}
There is an algorithm that turns each label cover instance $\Gamma$ with the edge set $E$ into a set cover instance, in time polynomial in $|\Gamma|$ and $2^{|\Sigma_V|}$, with these properties.

1. If $\mathrm{val}(\Gamma) = 1$, then there is a cover with $2|E|$ sets.
2. Let $r > 0$ be a real number. If $\mathrm{val}(\Gamma) < 2/r^2$, then each cover has more than $\frac{r}{2} |E|$ sets.
:::

::: proof
*Plan.* For each edge we take a copy of the set system with one coordinate for each label in $\Sigma_V$. A label at $u$ and a label at $v$ give an opposite pair in it if and only if they satisfy the edge. A cover with few sets is a short list of labels at most vertices. A random choice from these lists satisfies many edges.

*The instance.* Remove the vertices without edges, and let $d_u$ and $d_v$ be the degrees. We take $d_u$ copies of each left vertex $u$ and $d_v$ copies of each right vertex $v$. The points are all $(e, i, j, x)$ with
$$
e = (u, v) \in E, \quad 1 \leq i \leq d_u, \quad 1 \leq j \leq d_v, \quad x \in \{0, 1\}^{\Sigma_V} .
$$
The points with the same $(e, i, j)$ are a *block*. There are two kinds of sets:
$$
S_{u, i, a} = \{(e, i, j, x) : e \text{ starts at } u,\ x_{\pi_e(a)} = 0\}, \qquad T_{v, j, b} = \{(e, i, j, x) : e \text{ ends at } v,\ x_b = 1\}
$$
for $a \in \Sigma_U$ and $b \in \Sigma_V$. The family is indexed by these names: two sets with different names are two members, also if they have the same points. This changes no least cover. There are at most $|E|^3 \cdot 2^{|\Sigma_V|}$ points.

In the block $(e, i, j)$ with $e = (u, v)$ the set $S_{u, i, a}$ is the complement of the set $C_{\pi_e(a)}$ of @lem:inap-set-system, and $T_{v, j, b}$ is the set $C_b$. Other sets do not meet this block or belong to other copies. So a subfamily covers the block if and only if it contains some $S_{u, i, a}$ and $T_{v, j, b}$ with $\pi_e(a) = b$. All sets together cover all points.

*Part 1.* Let $\ell$ be a labelling that satisfies all edges. Take $S_{u, i, \ell(u)}$ for all copies of all $u$, and $T_{v, j, \ell(v)}$ for all copies of all $v$. Each block is covered. The number of sets is $\sum_u d_u + \sum_v d_v = 2|E|$.

*Part 2.* Let $\mathcal{C}$ be a cover with at most $\frac r2 |E|$ sets. We show $\mathrm{val}(\Gamma) \geq 2/r^2$. Let $A_{u, i}$ be the set of the labels $a$ with $S_{u, i, a} \in \mathcal{C}$, and let $B_{v, j}$ be the set of the labels $b$ with $T_{v, j, b} \in \mathcal{C}$. Choose for each $u$ a random copy $i(u)$ and for each $v$ a random copy $j(v)$, independent and uniform. Then choose labels, uniformly and independently
$$
\ell(u) \in A_{u, i(u)}, \qquad \ell(v) \in B_{v, j(v)} .
$$
These sets are not empty, since each vertex has an edge and all blocks are covered.

Now let $e = (u, v)$ be a random edge, independent of all this, and let $X = |A_{u, i(u)}| + |B_{v, j(v)}|$. The vertex $u$ is the end of $e$ with the probability $d_u/|E|$, and each copy of it is chosen with the probability $1/d_u$. So each $A_{u, i}$ has the probability $1/|E|$, and the same holds for each $B_{v, j}$. Hence the mean of $X$ is
$$
\frac{1}{|E|} \Bigl( \sum_{u, i} |A_{u, i}| + \sum_{v, j} |B_{v, j}| \Bigr) = \frac{|\mathcal{C}|}{|E|} \leq \frac r2 .
$$
By @thm:markov-inequality $X \leq r$ holds with a probability of at least $\frac12$. In this case the two sets have at most $\frac{r^2}{4}$ pairs of labels, because $pq \leq (p + q)^2/4$. At least one pair satisfies $e$, since the block $(e, i(u), j(v))$ is covered. So the random labels satisfy $e$ with a probability of at least $4/r^2$. Together, the random labelling satisfies the random edge with a probability of at least $\frac12 \cdot \frac{4}{r^2} = \frac{2}{r^2}$. So some labelling satisfies at least this part of the edges.
:::

::: example ex:inap-set-cover (The game with two edges)
For the first game of @ex:inap-label-cover the degrees are $1$, $1$ and $2$, and $|\Sigma_V| = 2$. Each edge has two blocks with four points, so there are $16$ points. There are $1 + 1 + 2 \cdot 2 = 6$ sets. The value of the game is $\frac12$. A search over all subfamilies shows that the least cover needs all $6$ sets, which is more than $2|E| = 4$. If both edges demand the same label, then $4$ sets are enough.
:::

::: corollary cor:inap-set-cover (Set cover has no constant ratio) {lean="none: rests on a theorem of Raz that is stated without proof"}
By Raz's theorem (@thm:inap-raz) the following holds. If $\mathrm{P} \neq \mathrm{NP}$, then for no constant $\rho \geq 1$ there is an approximation algorithm for set cover with the ratio $\rho$.
:::

::: proof
Let $r = 4\rho$ and $\eta = 1/r^2$. By @cor:inap-label-cover there are alphabets for which it is $\mathrm{NP}$-hard to distinguish $\mathrm{val}(\Gamma) = 1$ from $\mathrm{val}(\Gamma) \leq \eta < 2/r^2$. The alphabets are fixed, so the algorithm of the theorem needs polynomial time. It keeps the gap, with a cover of $c = 2|E|$ sets against more than $s = \frac r2 |E| = \rho c$ sets. Use @lem:inap-gap.
:::

## The factor of the greedy rule

The set system has $2^{|\Sigma_V|}$ points, so the reduction is polynomial only if $|\Sigma_V|$ is at most a constant times $\log |\Gamma|$. In the corollary the alphabets have a constant size, and this gives all constant factors. With smaller set systems and a better label cover problem the factor grows with $n$. For each $\varepsilon > 0$ it is $\mathrm{NP}$-hard to approximate set cover on $n$ points within the factor $(1 - \varepsilon) \ln n$. Feige proved this under a stronger assumption than $\mathrm{P} \neq \mathrm{NP}$ [@feige1998], and Dinur and Steurer proved it in this form [@dinursteurer2014]. We state it without proof.

The greedy rule has the ratio $H_n \leq 1 + \ln n$, and $(1 + \ln n)/\ln n \to 1$. So the upper and the lower bound have the same leading term. If $\mathrm{P} \neq \mathrm{NP}$, then no approximation algorithm has a ratio of $(1 - \varepsilon) \ln n$ for a constant $\varepsilon > 0$. The greedy rule itself needs about $0.72 \ln n$ times the optimum on some inputs (@exr:inap-greedy-cover).

::: check chk:inap-set-cover
1. For $k = 3$, how many sets of the system can we take without covering $B$? How many points does such a largest family miss?
2. Where does part 2 of the proof use the copies of the vertices?
3. How many points does the set cover instance have if $\Gamma$ is the second game of @ex:inap-label-cover?
:::
