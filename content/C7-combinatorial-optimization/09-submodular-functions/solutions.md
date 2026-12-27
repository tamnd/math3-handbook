---
title: Solutions
---

## Check yourself

::: answer chk:subm-opening
1. The extra cost for project 3 is 9 after $\emptyset$, 5 after $\{1\}$, 9 after $\{2\}$ and 5 after $\{1, 2\}$.
2. The cut has the arc $(s, 2)$ with 5 and the arcs of the machines A, B, C with $6 + 4 + 5$. The sum is $20 = 17 + 3$.
3. The extra cost after $\{1, 2\}$ is 5. So the gain must be at least 5.
4. No. The extra value rises from 4 to 5, but in the workshop it can only fall.
:::

::: answer chk:subm-submodular
1. Only for $n \le 2$. For $n = 1$ each function is submodular, and for $n = 2$ we have $1 + 1 \ge 0 + 0$. For $n \ge 3$ the inequality fails for $\{1, 2\}$ and $\{2, 3\}$: $0 + 0 < 1 + 1$.
2. The first and the third one. The second one is supermodular, and it is submodular only if $f$ is modular.
3. We have $f(S \cup T) \le f(S) + f(T) - f(\emptyset) \le f(S) + f(T)$.
4. Take the modular functions with the values $0, 1, 0, 1$ and $0, 0, 1, 1$ on $\emptyset$, 1, 2, 12. The minimum is $0, 0, 0, 1$, and $0 + 0 < 1 + 0$.
:::

::: answer chk:subm-base
1. Project 2 pays 6, then project 1 pays 4, and project 3 pays 5. So $x = (4, 6, 5)$.
2. The weights rise in the order 2, 3, 1. The greedy vector is $(1, 3, 2)$ with $wx = 5 + 3 + 8 = 16$.
3. Exactly the modular functions with $f(\emptyset) = 0$. If $B(f)$ is one point $x$, then all orders give $x$. Each set $S$ is the start of some order, so $f(S) = x(S)$.
4. Take the greedy vector of a falling order, and replace the entries with a negative weight by 0. The elements with a weight of at least 0 come first. So the value is the sum of $w_e x_e$ over these elements, and no point of the polymatroid can have more.
:::

::: answer chk:subm-lovasz-extension
1. For $(0.2, 0.9, 0.5)$ the order is 2, 3, 1 with the extra values $2, -1, -1$, so the value is $1.8 - 0.5 - 0.2 = 1.1$. For $(-1, 2, 0)$ the order is the same, and the value is $4 - 0 + 1 = 5$.
2. The linear function $w \mapsto wx$.
3. By @eq:subm-support there is an $x \in B(f)$ with $\hat f(w + w') = (w + w') x = wx + w'x \le \hat f(w) + \hat f(w')$.
4. The set $\{3\}$ with the value 1, and the sets $\emptyset$ and $\{1, 2, 3\}$ with the value 0. The set $\{1, 3\}$ has the value 2.
:::

::: answer chk:subm-minimization
1. The bound is $-5$. The smallest value is $-3$, so the bound is 2 away from it.
2. For a monotone $f$ all points of $B(f)$ have entries of at least 0, by @eq:subm-box. So $x^-(E) = 0$ for each of them. The maximum is $0 = f(\emptyset)$, and each point attains it.
3. Apply it to $f - 4$, and add 4 to both sides.
4. Then the greedy algorithm of @thm:subm-greedy would not apply, because it needs the value 0 at $\emptyset$. The inequality for $\emptyset$ says nothing about $x$, so the change does no harm.
:::

::: answer chk:subm-minimum-norm
1. The point $(2, 2, 2)$. Its product with each corner is $2 \cdot 6 = 12$, and this is its squared length. All entries are positive, so $\emptyset$ is the only smallest set.
2. The rising order is 2, 3, 1, with the greedy vector $s = (-8, 1, 5)$. So $\varepsilon = xx - xs = 30 + 16 = 46$. The sets of the order have the values $0, 1, 6, -2$, and $x^-(E) = -5$, so $\delta = 3$. The bound is $\sqrt{3 \cdot 46/2} = \sqrt{69} \approx 8.3$.
3. Then $S^- = S^0$, and there is exactly one smallest set.
4. For $t \ge \tfrac32$. For $t = \tfrac32$ the set $\{1, 2\}$ has the value $-3 + 3 = 0$, as good as $\emptyset$.
:::

::: answer chk:subm-two
1. The vector $(2, 1)$ is allowed, and its sum is 3. For $S = \{1\}$ we have $f_1(\{1\}) + f_2(\{2\}) = 2 + 1 = 3$, so no sum is larger.
2. The maximum of $x(E)$ over $P(f)$ is $f(E)$. The right side is the smallest $f(S) + f(E \setminus S)$, and by submodularity it is at least $f(E) + f(\emptyset) = f(E)$.
3. With $x_1 = x_2 = a$ we need $1 \le a \le 2$ and $3 \le 2a \le 4$. So all $a$ with $\tfrac32 \le a \le 2$ fit, and $(2, 2)$ is integer.
4. The intersection theorem needs that $f$ and $h$ are submodular. The function $h$ is submodular because $g$ is supermodular.
:::

::: answer chk:subm-maximization
1. The bound is $1 - (\tfrac23)^3 = \tfrac{19}{27}$. So the optimum is at most 27.
2. It takes the $k$ largest entries, so it is optimal.
3. The inequality $f(O) \le f(S_i \cup O)$, and also $f(S_{i+1}) \ge f(S_i)$.
4. As long as the rank is less than $r$, some element raises it by 1. So the greedy choice finds a base.
:::

::: answer chk:subm-computing
1. With integers there are no rounding errors, so the proof of optimality is exact.
2. Multiply $f$ by a common denominator of the values. The smallest sets stay the same.
3. In the round 1 the values are 1 and $-1$. So $s = z = (1, -2)$, $T = 1$ and $S = \{1, 2\}$. The test says $-1 + 2 < 1$, which is false. The new order is 2, 1. In the round 2 the values are $-1$ and $-1$, so $s = (0, -1)$, $z = (1, -4)$ and $T = 3$. Now $-3 + 4 < 3$, and the algorithm returns $\{1, 2\}$ with $x = (\tfrac13, -\tfrac43)$.
4. It reaches $41/50 = 0.82$, and the bound is $0.75$.
:::

## Exercises

::: solution exr:subm-three-elements
Use part 3 of @prop:subm-diminishing. For $f$ and $A = \emptyset$ the three inequalities are $3 + 2 \ge 4$, $3 + 2 \ge 4$ and $2 + 2 \ge 3$. For $A = \{1\}$, $\{2\}$, $\{3\}$ they are $4 + 4 \ge 4 + 3$, $4 + 3 \ge 4 + 2$ and $4 + 3 \ge 4 + 2$. So $f$ is submodular. The function $g$ is not: for $A = \{3\}$ we have $3 + 3 < 5 + 2$.
:::

::: solution exr:subm-concave-size
For $\lvert A \rvert = i$ part 3 of @prop:subm-diminishing says $2g(i + 1) \ge g(i + 2) + g(i)$, which means $g(i + 2) - g(i + 1) \le g(i + 1) - g(i)$. Each $i$ from 0 to $n - 2$ is the size of some $A$ with two elements outside. So all these inequalities together say that the differences never grow.
:::

::: solution exr:subm-two-corners
The order 1, 2 gives $(a, c - a)$, and the order 2, 1 gives $(c - b, b)$. The polytope is the segment between them on the line $x_1 + x_2 = c$. For the given numbers it goes from $(2, -2)$ to $(-1, 1)$. The two corners are equal exactly if $a + b = c$, and then $f$ is modular.
:::

::: solution exr:subm-extension-size
The function $\lvert S \rvert$ is modular with all entries 1, so its extension is $w_1 + \dots + w_n$. For $\min(1, \lvert S \rvert)$ the first element of the order has the extra value 1 and all others have 0. The first one has the largest weight. So the extension is $\max_e w_e$.
:::

::: solution exr:subm-minimizers
Let $m$ be the smallest value. Then $2m = f(S) + f(T) \ge f(S \cup T) + f(S \cap T) \ge 2m$. So there is equality, and both values on the right are $m$.
:::

::: solution exr:subm-entropy
For $S = \emptyset$ there is one joint value with the probability 1, so $H(\emptyset) = 0$. We prove part 3 of @prop:subm-diminishing. Let $z$ stand for the joint value of the variables in $A$, $x$ for the value of $X_a$ and $y$ for the value of $X_b$. Write $p(x, y, z)$, $p(x, z)$, $p(y, z)$ and $p(z)$ for the probabilities. Then
$$ H(A + a + b) + H(A) - H(A + a) - H(A + b) = \sum_{p(x,y,z) > 0} p(x, y, z) \log \frac{p(x, z) \, p(y, z)}{p(x, y, z) \, p(z)} . $$
With $\log t \le t - 1$ this is at most
$$ \sum_{p(z) > 0} \sum_{x, y} \frac{p(x, z) \, p(y, z)}{p(z)} - 1 = \sum_{p(z) > 0} \frac{p(z) \, p(z)}{p(z)} - 1 = 0 . $$
:::

::: solution exr:subm-largest-entries
Let $f(S) = \min(k, \lvert S \rvert)$. It is submodular by @exr:subm-concave-size, since the differences are 1 up to $k$ and then 0. In a falling order of $w$ the first $k$ elements have the extra value 1 and the others 0. So $\hat f(w) = s_k(w)$, also for negative entries. By @thm:subm-convex it is convex. The corners of $B(f)$ are the vectors $\chi^K$ with $\lvert K \rvert = k$, so @eq:subm-support says $s_k(w) = \max \{w(K) : \lvert K \rvert = k\}$.
:::

::: solution exr:subm-uniform
We claim that $B(f) = \{x : 0 \le x_e \le 1 \text{ for all } e, \ x(E) = r\}$. For $x$ in the right set, $x(S) \le \lvert S \rvert$ and $x(S) \le x(E) = r$, so $x \in B(f)$. Conversely @eq:subm-box gives $x_e \le 1$ and $x_e \ge r - \min(r, n - 1) \ge 0$. By the greedy algorithm the corners are the vectors $\chi^K$ with $\lvert K \rvert = r$. The point $x^* = (\tfrac{r}{n}, \dots, \tfrac{r}{n})$ is in $B(f)$, and $x^* z = r^2/n = \lVert x^* \rVert^2$ for each $z \in B(f)$. So it is the minimum norm point.
:::

::: solution exr:subm-matroid-base
Let $B$ be a base. Then $\chi^B(S) = \lvert B \cap S \rvert \le r(S)$ and $\chi^B(E) = r(E)$, so $\chi^B \in B(r)$. Now take a corner of $B(r)$. It is the greedy vector of an order. Its entries are 0 or 1, because the rank grows by at most 1. So it is $\chi^B$ for a set $B$ with $\lvert B \rvert = r(E)$, and $\lvert B \rvert = \chi^B(B) \le r(B)$. So $B$ is independent and has the size of a base. A polytope is the convex hull of its corners, and the claim follows.
:::

::: solution exr:subm-symmetric
We have $2f(S) = f(S) + f(E \setminus S) \ge f(E) + f(\emptyset) = 2f(\emptyset)$. So $\emptyset$ and $E$ are always smallest sets. The interesting question is the smallest value of the other sets, as for a smallest cut of a graph (@exr:subm-queyranne).
:::

::: solution exr:subm-pair-order
The single vertices have the values $6, 5, 8, 5$. For $W_1 = \{1\}$ the numbers are $f(\{1, v\}) - f(\{v\}) = 0, 2, 4$ for $v = 2, 3, 4$. So $v_2 = 2$, and $f(\{1, 2\}) = 5$. The numbers for $v = 3$ and $v = 4$ are $-3$ and $3$. The order is 1, 2, 3, 4. The sets with 4 and without 3 are $\{4\}$, $\{1, 4\}$, $\{2, 4\}$ and $\{1, 2, 4\}$ with the values $5, 9, 10, 8$, and $\{4\}$ is the smallest one.

For a cut function $f(W + v) - f(\{v\}) = f(W) - 2u(W, v)$, where $u(W, v)$ is the capacity of the edges between $W$ and $v$. So the smallest number belongs to the vertex with the strongest connection to $W$. This is the order in the algorithm of Stoer and Wagner, and the check is a case of @lem:fcut-last-two.
:::

::: solution exr:subm-costs
Let $O$ be an optimal set. If no element of $O$ is dropped, then $O \subseteq S$ at the end, and $S$ is optimal. Otherwise look at the first moment when some $o \in O$ is dropped. Let $a_1, \dots, a_l$ be the elements that were added before, let $a_{l+1} = o$, and let $S_i = \{a_1, \dots, a_i\}$. Put $d_i = \operatorname{opt} - f(S_i)$. When $a_i$ is chosen, all elements of $O \setminus S_{i-1}$ are still there, and none of them has a larger quotient. So
$$ d_{i-1} \le \sum_{e \in O \setminus S_{i-1}} \bigl( f(S_{i-1} + e) - f(S_{i-1}) \bigr) \le \sum_{e \in O} c_e \cdot \frac{f(S_i) - f(S_{i-1})}{c_{a_i}} \le \frac{b}{c_{a_i}} (d_{i-1} - d_i) . $$
Hence $d_i \le (1 - c_{a_i}/b) \, d_{i-1} \le e^{-c_{a_i}/b} d_{i-1}$. The element $o$ did not fit, so the costs of $a_1, \dots, a_{l+1}$ have a sum larger than $b$. This gives $d_{l+1} \le e^{-1} \operatorname{opt}$, so $f(S_l + o) \ge (1 - \tfrac1e) \operatorname{opt}$. But $f(S_l + o) \le f(S_l) + f(\{o\})$. One of the two numbers is at least half of the sum, and the returned set is at least as good as both.

The single element is needed: let $f$ be modular with the values 2 and $b$ for two elements with the costs 1 and $b$, where $b > 2$. The first one has the larger quotient, and then the second one does not fit. The result without the last comparison is 2, and the optimum is $b$.
:::

::: hint exr:subm-lattice
Take the best partitions of $S$ and $T$ together. If two sets cross, replace them by their union and their intersection. What do the largest sets cover at the end?
:::

::: solution exr:subm-lattice
*Part 1.* Let $S$ and $T$ be unions of disjoint members $S_i$ and $T_j$. The nonempty sets $S_i \cap T_j$ are members, they are disjoint, and their union is $S \cap T$. For $S \cup T$ take all $S_i$ and $T_j$. As long as two of the sets have a common element, replace them by their union, which is a member. At the end we have disjoint members with the union $S \cup T$. So $\mathcal{L}$ is closed.

Now let the partitions be best ones for $g(S)$ and $g(T)$, and put all sets into one list. The sum of their values is $g(S) + g(T)$. Each element of $S \cap T$ is in two sets of the list, and each other element of $S \cup T$ is in one. If two sets $A$ and $B$ of the list have a common element and none contains the other, replace them by $A \cup B$ and $A \cap B$. This changes no count, and the sum of the values does not grow. The sum of all $\lvert A \rvert^2$ grows, and there are finitely many lists, so this stops. Then two sets of the list are disjoint, or one contains the other.

Take the sets of the list that are maximal, and only one copy if a set occurs twice. They are disjoint, and their union is $S \cup T$. The other sets of the list cover each element of $S \cap T$ once and nothing else. So they are a partition of $S \cap T$. Hence $g(S \cup T) + g(S \cap T) \le g(S) + g(T)$.

*Part 2.* Let $V(F)$ be the set of the ends of the edges in $F$, so $f(F) = \lvert V(F) \rvert - 1$. Two sets $F$ and $F'$ with a common edge satisfy $V(F \cap F') \subseteq V(F) \cap V(F')$, so the inequality holds for them. A part $F_i$ of a partition has a rank of at most $\lvert V(F_i) \rvert - 1$ in the matroid of the graph. So the sum of a partition of $F$ is at least the sum of the ranks, which is at least $r(F)$. The partition into the edge sets of the components has the sum $r(F)$. Hence $g$ is the rank function of the matroid of the graph.
:::

::: solution exr:subm-random-quarter
*Part 1.* Order the elements of $A$ as $a_1, \dots, a_m$, and let $A_i$ be the set of the first $i$. Build $A(p)$ in this order. If $a_i$ is in $A(p)$, it is added to a subset of $A_{i-1}$, so its extra value is at least $h(A_i) - h(A_{i-1})$. This happens with the probability $p$. The mean of $h(A(p)) - h(\emptyset)$ is therefore at least $\sum_i p \, (h(A_i) - h(A_{i-1})) = p \, (h(A) - h(\emptyset))$.

*Part 2.* Let $O$ be a set with the largest value. The sets $X = R \cap O$ and $Y = R \setminus O$ are independent. For a fixed $Y$ use part 1 for $h(X) = f(X \cup Y)$ on the subsets of $O$. The mean is at least $\tfrac12 f(Y) + \tfrac12 f(O \cup Y) \ge \tfrac12 f(O \cup Y)$, since $f \ge 0$. Now use part 1 for $h(Y) = f(O \cup Y)$ on the subsets of $E \setminus O$. The mean of $f(O \cup Y)$ is at least $\tfrac12 f(O) + \tfrac12 f(E) \ge \tfrac12 f(O)$. Together this gives $\tfrac14 f(O)$.

For one arc from $a$ to $b$ let $f(S) = 1$ if $a \in S$ and $b \notin S$, and $f(S) = 0$ otherwise. This is submodular, the maximum is 1, and the mean is $\tfrac14$.
:::

::: hint exr:subm-orientation
Let each edge send one unit to one of its ends, and use @prop:flw-circulation.
:::

::: solution exr:subm-orientation
If the edges are directed, then each arc enters one vertex, so $d(V) = \lvert E \rvert$. Each edge with both ends in $U$ enters a vertex of $U$, so $d(U) \ge \lvert E[U] \rvert$.

Conversely build a digraph with a node for each edge and for each vertex, and an arc with the capacity 1 from each edge to each of its ends. Give each edge the demand $-1$ and each vertex $v$ the demand $d(v)$. The sum of all demands is 0. By @prop:flw-circulation there is an integral circulation if for all $U \subseteq V$ and $F \subseteq E$ the number $d(U) - \lvert F \rvert$ is at most the number of arcs from $E \setminus F$ to $U$. Let $k(U)$ be the number of the edges with at least one end in $U$. Each of them is in $F$ or has an arc from $E \setminus F$ to $U$. So $\lvert F \rvert$ plus the number of these arcs is at least $k(U)$, and it is enough to know $d(U) \le k(U)$. But $k(U) = \lvert E \rvert - \lvert E[V \setminus U] \rvert$ and $d(U) = \lvert E \rvert - d(V \setminus U)$, so this is the condition for $V \setminus U$. The circulation sends one unit from each edge to one of its ends. Let the edge enter this end.

The function $k$ is a coverage function, so it is submodular. The conditions are $d(U) \le k(U)$ and $d(V) = k(V)$. So the vectors $d$ are the integer points of $B(k)$.
:::

::: hint exr:subm-queyranne
In part 2 there are two cases. If $v_{i-1} \in X$, use the induction for $W_{i-1} \setminus X$ and the vertex $v_i$, and then the choice of $v_i$.
:::

::: solution exr:subm-queyranne
*Part 1.* We have $h(S, T') - h(S, T) = \bigl( f(T') - f(T) \bigr) - \bigl( f(S \cup T') - f(S \cup T) \bigr)$. The same elements are added to $T$ and to the larger set $S \cup T$. So the difference is at least 0. The order takes a $v$ with the largest $h(W_{i-1}, \{v\})$.

*Part 2.* For $X = \emptyset$ both sides are equal. This is the case $i = 1$. Let $i \ge 2$, and suppose that the claim holds for $i - 1$.

*Case $v_{i-1} \notin X$.* Then $X \subseteq W_{i-2}$, and the claim for $i - 1$ says $f(W_{i-1}) + f(\{u\}) \le f(W_{i-1} \setminus X) + f(X + u)$. The extra value of $v_i$ for $W_{i-1} \setminus X$ is at least the one for $W_{i-1}$, so $f(W_i) - f(W_{i-1}) \le f(W_i \setminus X) - f(W_{i-1} \setminus X)$. Add the two inequalities.

*Case $v_{i-1} \in X$.* Then $X' = W_{i-1} \setminus X$ is a subset of $W_{i-2}$. The claim for $i - 1$, $X'$ and $v_i$ says
$$ f(W_{i-1}) + f(\{v_i\}) \le f(X) + f(W_i \setminus X) . $$
By the choice of $v_i$ we have $f(W_i) + f(\{u\}) \le f(W_{i-1} + u) + f(\{v_i\})$. The extra value of $u$ falls from $X$ to $W_{i-1}$, so $f(W_{i-1} + u) \le f(W_{i-1}) + f(X + u) - f(X)$. The three inequalities together give the claim.

*Part 3.* Take $i = n - 1$ and $u = v_n$. Then $W_{n-1}$ is the complement of $\{v_n\}$, and $W_{n-1} \setminus X$ is the complement of $X + v_n$. Since $f$ is symmetric, the claim is $2f(\{v_n\}) \le 2f(X + v_n)$ for all $X \subseteq W_{n-2}$. These $X + v_n$ are all sets with $v_n$ and without $v_{n-1}$.

The algorithm finds the order and notes $f(\{v_n\})$. This is the best value among the sets that separate $v_{n-1}$ and $v_n$, since a set and its complement have the same value. For the other sets we may merge the two elements into one. The new function is again symmetric and submodular. Repeat until one element is left, and return the smallest value that was noted. An order of $m$ elements needs $O(m^2)$ questions, and there are $n - 1$ orders, so $O(n^3)$ questions are enough.

*Part 4.* For the cut function of a graph this is the algorithm of @thm:fcut-stoer-wagner, by @exr:subm-pair-order. There the number $u(W, v)$ is kept up to date without questions, so each order needs fewer steps.
:::

::: solution exr:subm-random-cuts
`TestMinimizeTable` gives the following table for one graph of each size. The smallest set has the size in the fourth row.

| $n$ | 10 | 20 | 40 | 80 |
| --- | --- | --- | --- | --- |
| Edges | 16 | 45 | 83 | 158 |
| Smallest value | $-1$ | $-23$ | $-91$ | $-69$ |
| Size of the set | 1 | 19 | 33 | 50 |
| Rounds | 9 | 28 | 49 | 193 |
| Questions | 90 | 560 | 1960 | 15440 |

For the comparison build a network as in Section 9.1. A vertex $v$ with the entry $m_v < 0$ gets the arc $(s, v)$ with the capacity $-m_v$, and one with $m_v > 0$ gets the arc $(v, t)$ with the capacity $m_v$. Each edge gives two arcs. A cut with the vertices $S$ on the side of $s$ has the capacity $f(S)$ minus the sum of all negative entries. The values are equal in all cases. The number of rounds is far below the bound of @prop:subm-rounds.
:::

::: solution exr:subm-lean-forms
From left to right use the inequality for $A + e$ and $B$. From right to left add the elements of $S \setminus T$ one by one to $S \cap T$ and to $T$. The induction is over a set $D$ of elements outside $T$.

```lean
import Mathlib

/-- The inequality for two sets and the falling extra value say the same. -/
theorem submodular_iff_extra {α : Type*} [DecidableEq α] (f : Finset α → ℝ) :
    (∀ S T, f (S ∪ T) + f (S ∩ T) ≤ f S + f T) ↔
      ∀ A B, A ⊆ B → ∀ e ∉ B, f (insert e B) - f B ≤ f (insert e A) - f A := by
  constructor
  · intro h A B hAB e he
    have h₁ := h (insert e A) B
    rw [Finset.insert_union, Finset.union_eq_right.mpr hAB,
      Finset.insert_inter_of_notMem he, Finset.inter_eq_left.mpr hAB] at h₁
    linarith
  · intro h S T
    have step : ∀ D : Finset α, Disjoint D T →
        f (T ∪ D) - f T ≤ f (S ∩ T ∪ D) - f (S ∩ T) := by
      intro D
      induction D using Finset.induction_on with
      | empty => simp
      | insert e D he ih =>
        intro hD
        rw [Finset.disjoint_insert_left] at hD
        have h₁ := ih hD.2
        have h₂ := h (S ∩ T ∪ D) (T ∪ D)
          (Finset.union_subset_union_left Finset.inter_subset_right) e
          (by simp [hD.1, he])
        rw [Finset.union_insert, Finset.union_insert]
        linarith
    have h₃ := step (S \ T) Finset.sdiff_disjoint
    have hU : T ∪ S \ T = S ∪ T := by
      rw [Finset.union_sdiff_self_eq_union, Finset.union_comm]
    have hS : S ∩ T ∪ S \ T = S := by
      rw [Finset.union_comm, Finset.sdiff_union_inter]
    rw [hU, hS] at h₃
    linarith
```
:::
