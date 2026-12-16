---
title: Solutions
---

## Check yourself

::: answer chk:grd-greedy
1. By finish time the order is $[1, 2)$, $[0, 3)$, $[3, 5)$, $[2, 6)$, $[4, 7)$, $[5, 8)$. The algorithm picks $[1, 2)$, $[3, 5)$ and $[5, 8)$.
2. Any three disjoint intervals will do. The rule is @alg:grd-interval-scheduling for the times $-t$: reversing time turns the last start into the first finish. So it is optimal by @thm:grd-interval-scheduling.
3. In the inequality $s_{j_r} \ge f_{j_{r-1}}$, which holds because $j_{r-1}$ and $j_r$ are disjoint and $j_r$ finishes later.
:::

::: answer chk:grd-exchange
1. The depth is 3, at the time $2.5$ or $3.5$. The rooms are $\{[0, 4), [5, 7)\}$, $\{[1, 3), [3, 6)\}$ and $\{[2, 5)\}$.
2. EDF runs the jobs with the deadlines $2, 3, 4$ in this order. They finish at $1, 4, 6$, with the lateness $0, 1, 2$. So $L_{\max} = 2$.
3. The ratios are 3 and $\frac12$, so the second job runs first. The finish times are 1 and 4, and the sum is $2 \cdot 1 + 1 \cdot 4 = 6$. The other order gives 11.
:::

::: answer chk:grd-huffman
1. The first is a prefix code with the Kraft sum $\frac12 + \frac14 + \frac18 + \frac18 = 1$. The second is not, since $0$ is a prefix of $01$, although its Kraft sum is $\frac12 + \frac14 + \frac14 = 1$. The inequality is necessary for a prefix code, not sufficient.
2. The algorithm makes two trees of weight 2 and joins them. Each code word has length 2, and the cost is 8.
3. No. The Kraft sum is $\frac12 + \frac14 + \frac14 + \frac18 = \frac98 > 1$.
:::

::: answer chk:grd-mst
1. The edge $bc$, the heaviest edge of the cycle $a, b, c$.
2. In phase 1 the vertices pick the edges $12$, $23$, $23$, $45$, $45$, which leaves the components $\{1, 2, 3\}$ and $\{4, 5\}$. Phase 2 adds $34$. So it takes two phases.
3. A triangle with three edges of weight 1 has three minimum spanning trees.
:::

::: answer chk:grd-matroids
1. Yes. It is the uniform matroid $U_{n,n}$ for $n = |E|$, and its only base is $E$.
2. The bases are the spanning trees of $K_4$. By Cayley's formula there are $4^2 = 16$, and the rank is 3.
3. It keeps the elements of weight 4 and 3, and the output weighs 7.
:::

::: answer chk:grd-failures
1. Greedy pays $4 + 4 + 1 + 1$, four coins. The least number is three, $4 + 3 + 3$.
2. Take the first two items whole and $\frac23$ of the third. The value is $60 + 100 + 80 = 240$.
3. Greedy takes $\{1, 2, 3\}$, then one of $\{1, 4\}$ and $\{2, 4\}$, which each cover the one new element 4. Two sets is optimal, since no single set covers $U$.
:::

## Exercises

::: solution exr:grd-intervals-hand
By finish time the algorithm picks $[1, 4)$, $[5, 7)$, $[8, 11)$ and $[12, 16)$, four intervals. The depth is 6: the time $8.5$ lies in $[3, 9)$, $[5, 9)$, $[6, 10)$, $[8, 11)$, $[8, 12)$ and $[2, 14)$. @alg:grd-interval-partitioning opens six rooms: $\{[0, 6), [6, 10)\}$, $\{[1, 4), [5, 7), [8, 11)\}$, $\{[2, 14)\}$, $\{[3, 5), [5, 9), [12, 16)\}$, $\{[3, 9)\}$ and $\{[8, 12)\}$.
:::

::: solution exr:grd-huffman-hand
The merges are $f + e = 14$, $c + b = 25$, $14 + d = 30$, $25 + 30 = 55$ and $a + 55 = 100$. One Huffman code is $a = 0$, $c = 100$, $b = 101$, $d = 111$, $f = 1100$, $e = 1101$. Its cost is $45 + 3(12 + 13 + 16) + 4(5 + 9) = 224$. A fixed code needs 3 bits per letter, so it costs 300.
:::

::: solution exr:grd-kraft-sum
The sum is $\frac14 + \frac14 + \frac18 + \frac18 + \frac18 = \frac78$. No word is a prefix of another, so it is a prefix code. The word $111$ adds $\frac18$, and the sum becomes 1. The tree is full. The root has the children $0$ and $1$, and the node $0$ has the leaves $00$ and $01$. The node $1$ has the children $10$ and $11$, with the leaves $100$, $101$, $110$, $111$ below them.
:::

::: solution exr:grd-earliest-start
For $[0, 10)$, $[1, 2)$, $[3, 4)$ the rule takes $[0, 10)$ and stops, while $[1, 2)$ and $[3, 4)$ are compatible. The factor has no bound: one long interval $[0, n)$ and $n - 1$ disjoint short intervals inside it give 1 against $n - 1$.
:::

::: solution exr:grd-shortest
For $[0, 5)$, $[4, 7)$, $[6, 11)$ the shortest interval $[4, 7)$ overlaps both others, so the rule accepts one interval against two.

For the bound, let $O$ be an optimal set. Each interval of $O$ is either chosen or removed when a chosen interval $i$ overlaps it. At that moment $i$ is the shortest remaining interval, so the intervals of $O$ removed with it are at least as long as $i$. Suppose three disjoint intervals of $O$ overlap $i$. The middle one lies strictly between the left one, which ends after $s_i$, and the right one, which starts before $f_i$. So it is shorter than $i$, a contradiction. So each chosen interval accounts for at most two intervals of $O$, and $|O| \le 2|A|$.
:::

::: solution exr:grd-smith-exchange
1. With $w_j = 1$ the ratio is $p_j$, so the shortest job runs first. The mean finish time is $\frac1n \sum_j C_j$, which is the sum divided by a constant.
2. The jobs $(p, d) = (10, 10)$ and $(1, 11)$: EDF runs the long job first, with $\sum C_j = 10 + 11 = 21$, and the other order gives $1 + 11 = 12$. The jobs $(1, 10)$ and $(5, 5)$: the shortest job first gives the lateness 1 for the second job, and EDF gives $L_{\max} = 0$.
3. The jobs $(4, 4)$, $(2, 5)$, $(2, 6)$: EDF finishes them at $4, 6, 8$, with two late jobs. The order $(2, 5)$, $(2, 6)$, $(4, 4)$ finishes at $2, 4, 8$, with one late job.
:::

::: solution exr:grd-coins-us
Take a way to pay $a$ with the fewest coins. It has at most four coins of 1, since five could be one coin of 5. It has at most one coin of 5, since two could be one 10. It has at most two coins of 10, since three could be $25 + 5$, and not two coins of 10 with a coin of 5, which could be one 25. So the coins other than 25 sum to at most $20 + 4 = 24$ or $10 + 5 + 4 = 19$, less than 25. Thus the number of coins of 25 is $\lfloor a / 25 \rfloor$, as in greedy. The same argument for the rest $r < 25$ gives $\lfloor r / 10 \rfloor$ coins of 10, since the coins of 5 and 1 sum to at most 9, and then the coins of 5 and 1 as in greedy. So greedy gives the optimal way.
:::

::: solution exr:grd-reverse-delete
Let $T$ be the minimum spanning tree. We show that the remaining graph always contains $T$ and stays connected. An edge $f$ that the algorithm keeps lies on no cycle at that time, and so on no later cycle, since edges are only removed. Let $e$ be removed, as it lies on a cycle $C$ of the remaining graph. The other edges of $C$ are not yet considered, as the kept edges lie on no cycle. So they are lighter than $e$, and $e$ is the heaviest edge of $C$. By @prop:grd-cycle-property $e \notin T$. At the end no edge lies on a cycle, so the remaining graph is a connected forest that contains $T$, and it equals $T$.
:::

::: solution exr:grd-ternary-huffman
A full ternary tree with $k$ inner nodes has $2k + 1$ leaves, an odd number. An optimal tree can be made full except for missing leaves at the largest depth, which we fill with letters of frequency 0. Add one such letter if $n$ is even. Then the three letters of least frequency are siblings at the largest depth in some optimal tree, by the swaps of @lem:grd-siblings. The algorithm merges three trees at a time. The induction of @thm:grd-huffman goes through with $\mathrm{cost}(T) = \mathrm{cost}(T') + f_x + f_y + f_z$. For the frequencies $1, 1, 1, 1$ without the extra letter, merging three letters first gives the lengths $2, 2, 2, 1$ and the cost 7. With a letter of frequency 0, the first merge joins it with two letters, and the cost is $1 + 1 + 2 + 2 = 6$.
:::

::: solution exr:grd-any-weights
An independent set of largest weight may drop its elements of negative weight, since each subset of an independent set is independent. The elements of weight at least 0 form a matroid, the restriction of $M$, and @thm:grd-rado-edmonds applies to it. The modified algorithm is greedy on this restriction.

Without the change, the algorithm returns a base, as in the proof of @thm:grd-rado-edmonds. Add a constant $c$ that makes all weights at least 0. The order of the elements does not change, so the output is the same. All bases have $r$ elements, so each base gains $rc$, and a base of largest weight for $w + c$ has the largest weight for $w$. The greedy output is such a base. For a base of least weight, run the algorithm with $-w$, that is, in increasing order of $w$. With the graphic matroid this is Kruskal's algorithm.
:::

::: solution exr:grd-uniform-transversal
1. Subsets of a set of size at most $k$ have size at most $k$, and if $|I| < |J| \le k$, any element of $J \setminus I$ can be added. The rank is $r(A) = \min(|A|, k)$.
2. A partial transversal is a set of elements that a matching of the bipartite graph between $E$ and $\{1, \dots, k\}$ covers. A subset of it is covered by a part of the matching. Let $I$ and $J$ be covered by the matchings $M_I$ and $M_J$, with $|I| < |J|$. The symmetric difference $M_I \triangle M_J$ consists of paths and cycles whose edges alternate. Since $|M_J| > |M_I|$, some path has one more edge of $M_J$ than of $M_I$. Its ends lie on different sides, and its end $e$ in $E$ is covered by $M_J$ but not by $M_I$, so $e \in J \setminus I$. Exchanging the edges of the path in $M_I$ gives a matching that covers $I \cup \{e\}$.
:::

::: solution exr:grd-unit-jobs
If $A$ can finish on time, the jobs of $A$ with deadlines at most $t$ need $t$ slots, so there are at most $t$ of them. Conversely, run $A$ in the order of deadlines. If the job in position $k$ were late, all $k$ jobs up to it would have deadlines at most $d < k$, and the condition fails at $t = d$.

Write $N_t(A) = |\{j \in A : d_j \le t\}|$. Subsets keep the condition. For the exchange axiom let $|I| < |J|$, and let $t$ be the largest time with $N_t(J) \le N_t(I)$; the time $t = 0$ qualifies. Then $J$ has more jobs than $I$ with deadlines after $t$, so some $e \in J \setminus I$ has $d_e > t$. For $s < d_e$, $N_s(I \cup \{e\}) = N_s(I) \le s$. For $s \ge d_e > t$, $N_s(I \cup \{e\}) = N_s(I) + 1 \le N_s(J) \le s$. So $I \cup \{e\}$ is independent.

The total penalty is $\sum_j w_j$ minus the weight of the set of jobs on time. So it is least when that set is an independent set of largest weight, and @thm:grd-rado-edmonds says that greedy by decreasing $w_j$ finds it. The other jobs run after it, in any order.
:::

::: solution exr:grd-boruvka-tight
Take the path $1, 2, \dots, n$ and give the edge $\{j, j + 1\}$ the weight $n \nu(j) + j$, where $\nu(j)$ is the exponent of 2 in $j$. An odd vertex $j$ has the edge to $j + 1$ with $\nu(j) = 0$ and the edge to $j - 1$ with $\nu(j - 1) \ge 1$, so it picks the edge to $j + 1$. An even vertex picks the edge to $j - 1$ in the same way. So phase 1 joins exactly the pairs $\{2i - 1, 2i\}$. The contracted path has the same form with the weights for $\nu(j) \ge 1$, and by induction each phase halves the number of components. So there are exactly $k$ phases.

After a phase, contract each component to a vertex, drop the loops, and keep the lightest of the parallel edges. Radix sorting of the edges by their ends does this in $O(n + m)$ steps. The contracted graph is planar and simple, so it has at most $3n' - 6$ edges for $n' \ge 3$ vertices. Phase $p$ then takes $O(n / 2^{p-1})$ steps, and the sum over all phases is $O(n)$.
:::

::: solution exr:grd-huffman-paper
Huffman lists the conditions that an optimum code must satisfy. A more probable message never has a longer code word. The two least probable messages have code words of the same, largest length. Two code words of the largest length differ only in the last digit, which is @lem:grd-siblings. Every sequence of digits one shorter than the largest length is used as a code word or as a prefix of one, which says that the tree is full. Then he merges the two least probable messages into one and repeats, which is the induction of @thm:grd-huffman.

For $D$ digits, the first merge joins $n_0$ messages, where $2 \le n_0 \le D$ and $(N - n_0)/(D - 1)$ is an integer, and the later merges join $D$ messages each. For $D = 3$ and $N = 4$ this gives $n_0 = 2$. This matches the extra letter of frequency 0 in @exr:grd-ternary-huffman, which joins two real letters in the first merge.
:::

::: solution exr:grd-edmonds-paper
Edmonds solves the linear program $\max \sum_e w_e x_e$ over the polytope by the greedy algorithm. He builds a feasible solution of the dual program with the same value, and so proves that the greedy set is optimal also among the fractional points. Since this holds for each $w$, each vertex of the polytope is the incidence vector of an independent set.

For $U_{1,2}$ the inequalities are $x_1, x_2 \ge 0$, $x_1 \le 1$, $x_2 \le 1$ and $x_1 + x_2 \le 1$. The polygon is the triangle with the vertices $(0, 0)$, $(1, 0)$ and $(0, 1)$, the vectors of the independent sets $\emptyset$, $\{1\}$ and $\{2\}$.
:::

::: solution exr:grd-rado-paper
For the last part, let $|I| < |J|$. By property 2, a subset $J'$ of $J$ with $|I| + 1$ elements is independent. The special case gives an $e \in J' \setminus I \subseteq J \setminus I$ with $I \cup \{e\}$ independent. So the special case implies property 3, and the converse is clear.

Rado's result is the direction "matroid implies greedy is optimal" of @thm:grd-rado-edmonds. The proof in the text uses only the exchange axiom and property 2, as any proof of it must. Edmonds proved the converse [@edmonds1971], and the theorem now carries both names.
:::

::: solution exr:grd-gale-paper
Gale's theorem is the claim $w(g_r) \ge w(b_r)$ in the proof of @thm:grd-rado-edmonds, stated for any independent set $B$ in place of a base. The proof is the same exchange argument. If $w'$ is another weight with the same order of the elements, greedy for $w'$ picks the same set $G$. So $G$ also dominates each independent set for $w'$ term by term, and it has the largest weight for $w'$. Gale applies this to the assignment of people to jobs in order of priority, where the matched sets form a transversal matroid (@exr:grd-uniform-transversal).
:::

::: solution exr:grd-mst-history
Graham and Hell describe Borůvka's method as follows. Each fragment takes its shortest edge to another fragment, the fragments merge, and the step repeats, which is @alg:grd-boruvka. They describe the method of Jarník from 1930, which grows one tree and which Prim found again later. They also describe Kruskal's method, and the faster algorithms of the 1970s. The algorithms of Yao (1975) and of Cheriton and Tarjan (1976) run in $O(m \log \log n)$ steps.
:::

::: solution exr:grd-english-compute
We used the novel "Pride and Prejudice" from Project Gutenberg, without the licence text. We counted the 26 letters and each run of white space as one space, $N = 691\,086$ letters in all. The space has the frequency $0.184$ and gets 3 bits, as does $e$ with $0.105$. The rare letters $j$, $q$, $x$, $z$ get 10 bits. The Huffman code costs $2\,857\,851$ bits, or $4.135$ bits per letter. The fixed code needs 5 bits, so Huffman saves about 17 percent. The entropy is $H = 4.101$ bits, and $H \le L < H + 1$ holds with a gap of only $0.034$.
:::
