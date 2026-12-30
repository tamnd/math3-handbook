---
title: Selecting ranks
---

An EL-labelling counts more than the value $\mu(\hat{0}, \hat{1})$. If we keep only the elements of some ranks, the falling chains are replaced by the chains with a given set of descents. The section ends with what the same shellings say about homology, in words and without proof.

In this section $P$ is a bounded graded poset of rank $n \ge 1$ with the rank function $\rho$. For $S \subseteq [n-1]$, the *rank-selected* poset is
$$ P_S = \{ x \in P : \rho(x) \in S \} \cup \{ \hat{0}, \hat{1} \} . $$
Let $\alpha(S)$ be the number of maximal chains of $P_S$. Such a chain has one element of each rank in $S$, so $\alpha(S)$ counts the chains of $\overline{P}$ whose set of ranks is exactly $S$. Put
$$ \beta(S) = \sum_{T \subseteq S} (-1)^{|S \setminus T|} \alpha(T) . $$
So $\alpha(\varnothing) = \beta(\varnothing) = 1$, and $\alpha(S) = \sum_{T \subseteq S} \beta(T)$ by Möbius inversion in the Boolean lattice of subsets of $S$ (@thm:mob-boolean). For a maximal chain $c$ of $P$, let $\operatorname{Des}(c)$ be the set of weak descents of its word, the positions $r \in [n-1]$ with $\lambda_r \ge \lambda_{r+1}$. D2 Section 3.3 has the same word for permutations (@def:pst-descent).

::: proposition prop:ocx-rank-selection (Rank selection) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $P$ be a bounded graded poset of rank $n \ge 1$, and let $S \subseteq [n-1]$.

1. $\beta(S) = (-1)^{|S| - 1} \mu_{P_S}(\hat{0}, \hat{1})$.
2. If $P$ has an EL-labelling, then $\beta(S)$ is the number of maximal chains $c$ of $P$ with $\operatorname{Des}(c) = S$. In particular $\beta(S) \ge 0$.
:::

::: proof
Part 1. The proper part of $P_S$ has the elements of $\overline{P}$ with ranks in $S$. Its chains with the set of ranks $T$ are $\alpha(T)$ faces with $|T|$ elements, of dimension $|T| - 1$; for $T = \varnothing$ this is the empty face. By @thm:ocx-hall,
$$ \mu_{P_S}(\hat{0}, \hat{1}) = \sum_{T \subseteq S} (-1)^{|T| - 1} \alpha(T) . $$
Multiply by $(-1)^{|S| - 1}$, and note $(-1)^{|S| + |T|} = (-1)^{|S \setminus T|}$.

Part 2. Fix $T \subseteq [n-1]$. We show that $\alpha(T)$ is the number of maximal chains $c$ of $P$ with $\operatorname{Des}(c) \subseteq T$. Let $\hat{0} = y_0 < y_1 < \dots < y_k = \hat{1}$ be a chain with the set of ranks $T$ between $\hat{0}$ and $\hat{1}$. Fill each interval $[y_{i-1}, y_i]$ with its increasing maximal chain. The result is a maximal chain of $P$, whose word increases strictly inside each part, so its weak descents lie at the ranks of $y_1, \dots, y_{k-1}$, that is, in $T$. Conversely, let $c$ be a maximal chain with $\operatorname{Des}(c) \subseteq T$, and keep its elements with ranks in $T$, and $\hat{0}$ and $\hat{1}$. Between two kept elements the word of $c$ has no weak descent, so this part of $c$ is increasing. By @def:ocx-el-labelling it is the increasing chain of its interval. So the two maps are inverse to each other. Now $\alpha(T) = \sum_{U \subseteq T} \#\{ c : \operatorname{Des}(c) = U \}$, and Möbius inversion as above gives Part 2.
:::

The proof of Part 2 uses only that each interval has exactly one increasing maximal chain. For $S = \varnothing$, Part 1 reads $1 = (-1)^{-1} \cdot (-1)$, since $P_\varnothing$ is a chain with two elements. For $S = [n-1]$, $P_S = P$, and Part 2 counts the falling chains, as in @thm:ocx-labelling. For $n = 1$, only $S = \varnothing$ is possible. Stanley introduced $\alpha$ and $\beta$, and proves Part 1 as [@stanley2012, Equation 3.54]; Part 2 is in [@stanley2012, Section 3.14] for his R-labellings and in [@wachs2007, Section 3.4] for EL-labellings, where it is credited to Björner and Wachs [@bjornerwachs1983].

::: example ex:ocx-ranks (Boolean lattices)
In $B_3$, with the labels of @ex:ocx-boolean-labels, the words are the six arrangements of $123$, and the weak descents are the usual descents. The sets $\operatorname{Des}$ of $123$, $132$, $213$, $231$, $312$, $321$ are $\varnothing$, $\{2\}$, $\{1\}$, $\{2\}$, $\{1\}$, $\{1, 2\}$. So
$$ \beta(\varnothing) = 1, \quad \beta(\{1\}) = 2, \quad \beta(\{2\}) = 2, \quad \beta(\{1, 2\}) = 1 . $$
Directly, $\alpha(\{1\}) = 3$, and $\beta(\{1\}) = 3 - 1 = 2$. In $B_4$, take $S = \{1, 3\}$. Then $P_S$ has the four sets with one element and the four sets with three elements, and $\alpha(S) = 4 \cdot 3 = 12$. So
$$ \beta(\{1, 3\}) = 12 - 4 - 4 + 1 = 5 , $$
and the five arrangements of $1234$ with descent set $\{1, 3\}$ are $2143$, $3142$, $3241$, $4132$, $4231$. Part 1 gives $\mu_{P_S}(\hat{0}, \hat{1}) = -5$. In @fig:ocx-ranks the order complex of the proper part of $P_S$ is a graph with $8$ vertices and $12$ edges, and $-1 + 8 - 12 = -5$.
:::

::: figure fig:ocx-ranks {fig=d13-ocx-ranks width=0.55}
The rank-selected poset $P_S$ of $B_4$ for $S = \{1, 3\}$. A set with one element lies below a set with three elements when it is contained in it. The $12$ lines in the middle are the $12$ chains counted by $\alpha(S)$.
:::

## Homology, in words

Algebraic topology attaches to a complex $\Delta$ its *reduced homology groups*, one for each dimension $i \ge -1$. They are abelian groups that do not change under a homeomorphism. Their ranks, the reduced Betti numbers, have the alternating sum $\tilde{\chi}(\Delta)$; this is the Euler-Poincaré formula [@wachs2007, Theorem 1.2.8]. With Hall's theorem, it shows that $\mu(x, y)$ depends only on the topology of the open interval $(x, y)$ [@wachs2007, Section 1.2]. This chapter does not define homology; we state three facts from [@wachs2007] and use none of them.

- A shellable complex has the homotopy type of a wedge of spheres, with one sphere of dimension $i$ for each closing facet of dimension $i$ [@wachs2007, Theorem 3.1.3]. For a pure complex of dimension $d$, all these spheres have dimension $d$, and their number is $|\tilde{\chi}|$ by @prop:ocx-shelling-euler.
- If $P$ has an EL-labelling, then $\Delta(\overline{P})$ has the homotopy type of a wedge of spheres, one for each falling chain [@wachs2007, Theorem 3.2.4].
- Folkman's theorem: let $L$ be a geometric lattice of rank $n$, that is, a semimodular lattice in which each element is a join of atoms. Then the reduced homology of $\Delta(\overline{L})$ is zero in each dimension except $n - 2$ [@wachs2007, Section 1.3]. J. Folkman proved it in 1966.

For $\Pi_4$, these facts say that the proper part has the homotopy type of a wedge of six circles, one for each chain in @fig:ocx-labels.

::: check chk:ocx-ranks

1. For $B_3$, compute $\alpha(\{1, 2\})$ and check $\beta(\{1, 2\}) = 6 - 3 - 3 + 1$.
2. For a chain $P = \{0 < 1 < \dots < n\}$, find $\alpha(S)$ and $\beta(S)$ for all $S \subseteq [n-1]$.
3. Check $\sum_S \beta(S) = 18$ for $\Pi_4$. Why must the sum be the number of maximal chains?
:::
