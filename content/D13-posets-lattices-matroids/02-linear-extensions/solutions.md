---
title: Solutions
---

## Check yourself

::: answer chk:lnx-opening

1. The six orders are $a b c d$, $a c b d$, $a c d b$, $c a b d$, $c a d b$ and $c d a b$. The question "Did $a$ finish before $c$?" gets the answer yes for the first three and no for the last three.
2. Two orders are possible, $a b c$ and $b a c$. The question "Did $a$ finish before $b$?" separates them.
3. A question splits the five orders into two parts with whole numbers of orders and the sum $5$. So one part has at least $3$ orders, and the best split is $2$ to $3$.
:::

::: answer chk:lnx-extensions

1. The element $d$ comes after $a$, in any place. So the linear extensions are $a b c d$, $a b d c$ and $a d b c$.
2. In an antichain, $u \le x$ means $u = x$, and $y \le v$ means $v = y$. So $u \le_Q v$ holds exactly when $u = v$, or when $u = x$ and $v = y$.
3. All three pairs change their order, so at least three swaps are needed, by @prop:lnx-swaps. Three swaps do it: $x y z \to y x z \to y z x \to z y x$.
:::

::: answer chk:lnx-counting

1. The down-sets are $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{b, d\}$, $\{a, b, d\}$, $\{a, b, c\}$ and $P$. The table gives $1, 1, 1, 2, 1$ for the first five. Then $\{a, b, d\}$ gets $e(\{b, d\}) + e(\{a, b\}) = 3$, and $\{a, b, c\}$ gets $e(\{a, b\}) = 2$. So $e(P) = 3 + 2 = 5$.
2. By @prop:lnx-sums, $e((2 + 1) \oplus (2 + 1)) = 3 \cdot 3 = 9$, and $e((2 + 1) + (2 + 1)) = \binom{6}{3} \cdot 3 \cdot 3 = 180$.
3. No. Let $a < b$, and take the list $b, a$. Its first element gives the set $\{b\}$, which is not a down-set.
:::

::: answer chk:lnx-forests

1. Each of $x, y, z$ has the one upper cover $t$, so $P$ is a forest. The down-sets have the sizes $4, 1, 1, 1$, and $4!/4 = 6$. Directly, $t$ comes last, and $x, y, z$ come before it in any of $3! = 6$ orders.
2. For a chain, the down-sets have the sizes $1, 2, \dots, n$, so $e(P) = n!/n! = 1$. For an antichain, each size is $1$, so $e(P) = n!$.
3. No, since $b$ has the two upper covers $c$ and $d$. The sizes of the down-sets are $1, 1, 3, 2$ for $a, b, c, d$. So $F(P) = 24/6 = 4$, which is less than $e(P) = 5$, as @prop:lnx-lower-bound says.
:::

::: answer chk:lnx-order-polynomial

1. A map on $2 + 2$ is a pair of maps, one on each chain $2$. Each has $\binom{m + 1}{2}$ choices, so $\Omega(2 + 2, m) = \binom{m + 1}{2}^2 = m^2 (m + 1)^2 / 4$. The leading coefficient is $1/4$, so $e(2 + 2) = 4!/4 = 6$.
2. The only map to $[1]$ is the constant map, and it is order-preserving.
3. Put $m = 1$ in @eq:lnx-omega-sum. Then $\binom{1}{k} = 0$ for $k \ge 2$, so $1 = \Omega(P, 1) = c_1$.
:::

::: answer chk:lnx-balance

1. The incomparable pairs are $a, b$ and $a, d$ and $c, d$. The pair $a, b$ is in this order in $2$ of the $5$ extensions, so $p(a, b) = 2/5$. Also $p(a, d) = 4/5$ and $p(c, d) = 2/5$. So $\delta(P) = \max(2/5, 1/5, 2/5) = 2/5$.
2. The positions of $a$ are $1, 1, 2, 2, 3$, so $\overline{r}(a) = 9/5$. In the same way $\overline{r}(b) = 7/5$, $\overline{r}(c) = 18/5$ and $\overline{r}(d) = 16/5$. The pairs $a, b$ and $c, d$ are $2/5$ apart, and $a, d$ are $7/5$ apart.
3. Here $P$ is an antichain with four elements, and $e(P) = 24$. Since $\log_2 24 \approx 4.58$, each method needs at least $5$ comparisons in the worst case.
:::

::: answer chk:lnx-width-two

1. No element of $2 + 1$ is comparable to all others. First $a_1 = a$ and $b_1 = c$, with $p(a, c) = 2/3 > 1/2$. So the proof exchanges the names: $A = \{c\}$ and $B = \{a < b\}$. Now $p(c, a) = 1/3$, so the pair $c, a$ is balanced.
2. Only the middle element is comparable to all others. The reduction leads to the two parts $2 + 1$, and each of them gives a balanced pair.
3. The walk needs two incomparable first elements $a_1$ and $b_1$. Let $z < x$ and $z < y$, with $x$ and $y$ incomparable. The partition into $z < x$ and $y$ has the comparable first elements $z$ and $y$. The reduction removes $z$.
:::

::: answer chk:lnx-known

1. $3/11 \approx 0.2727$ and $(5 - \sqrt{5})/10 \approx 0.2764$, so the second is larger.
2. These posets are not chains, and they have $\delta = 1/3$ by @exr:lnx-sums-of-two-one. So a constant larger than $1/3$ would fail for them.
3. With no part $3$ there is $1$ sequence, with one part $3$ there are $5$, and with two parts $3$ there are $3$. So there are $9$ sequences, and $8$ posets, since the chain is not of the form.
:::

## Exercises

::: solution exr:lnx-small
The linear extensions of $V$ are $a b c$ and $a c b$. Those of the second poset are $b c a$ and $c b a$. By @prop:lnx-sums, $e(2 + 1 + 1) = \binom{4}{2} \, e(2) \, e(1 + 1) = 6 \cdot 1 \cdot 2 = 12$. Also $e(B_2 + 1) = \binom{5}{4} \, e(B_2) \cdot 1 = 5 \cdot 2 = 10$.
:::

::: solution exr:lnx-dual
Let $L = x_1, \dots, x_n$ be a linear extension of $P$, and let $x_j < x_i$ in $P^*$. Then $x_i < x_j$ in $P$, so $i < j$, and $x_j$ comes before $x_i$ in the reversed list. So the reversed list is a linear extension of $P^*$. Reversal is its own inverse, and $P^{**} = P$, so it is a bijection. It turns "$x$ before $y$" into "$y$ before $x$". So $e(P^*) = e(P)$, and $p(x, y)$ in $P^*$ is $p(y, x)$ in $P$. The minimum of $p(x, y)$ and $p(y, x)$ is the same in both, so $\delta(P^*) = \delta(P)$.

If each element of $P$ covers at most one element, then each element of $P^*$ has at most one upper cover. So $P^*$ is a forest, and the down-set of $x$ in $P^*$ is $\{y : y \ge x\}$ in $P$. Now apply @thm:lnx-forest to $P^*$, and use $e(P^*) = e(P)$.
:::

::: solution exr:lnx-zigzag
The maximal elements are $b$ and $d$. Without $b$, the poset is the element $a$ and the three elements $c < d > e$. These three have the extensions $c e d$ and $e c d$, so @prop:lnx-sums gives $\binom{4}{1} \cdot 1 \cdot 2 = 8$. Without $d$, the poset is $a < b > c$ and the element $e$, and the same count gives $8$. By @eq:lnx-last, $e(P) = 8 + 8 = 16$.
:::

::: solution exr:lnx-omega-small
(a) A map onto $[k]$ is a sequence $f(x_1) \le \dots \le f(x_n)$ that takes each value from $1$ to $k$. It starts at $1$ and goes up by $1$ at exactly $k - 1$ of the $n - 1$ gaps between neighbours. So $c_k = \binom{n - 1}{k - 1} = \binom{n - 1}{n - k}$. By the identity of Vandermonde,
$$ \sum_{k=1}^{n} \binom{n - 1}{n - k} \binom{m}{k} = \binom{m + n - 1}{n} . $$

(b) Let $f(a) = t$. Then $f(b)$ and $f(c)$ are any values from $t$ to $m$, so there are $(m - t + 1)^2$ choices. The sum over $t = 1, \dots, m$ is $1^2 + \dots + m^2 = m (m + 1)(2m + 1)/6$. The leading coefficient is $2/6 = 1/3$, so $e(V) = 3! / 3 = 2$.
:::

::: solution exr:lnx-chain-point
A linear extension puts $c$ into one of the $n + 1$ places of the list $a_1, \dots, a_n$. It is before $a_i$ exactly when it is in one of the first $i$ places. So $p(c, a_i) = i/(n + 1)$. Two elements $a_i$ and $a_j$ are comparable. So
$$ \delta(P) = \max_{1 \le i \le n} \frac{\min(i, n + 1 - i)}{n + 1} = \frac{\lfloor (n + 1)/2 \rfloor}{n + 1} . $$
For odd $n$ this is $1/2$. For $n = 2s$ it is $s/(2s + 1)$, and $s/(2s + 1) \ge 1/3$ holds since $3s \ge 2s + 1$, with equality only for $s = 1$.
:::

::: solution exr:lnx-grid-three
Let $D$ be a down-set and let $R_i$ be the set of the $j$ with $(i, j) \in D$. If $(i, j) \in D$ and $j' \le j$, then $(i, j') \in D$, so $R_i = \{1, \dots, \lambda_i\}$. If $(i, j) \in D$ and $i' \le i$, then $(i', j) \in D$, so $\lambda_{i'} \ge \lambda_i$. Conversely, such numbers give a down-set. A sequence $3 \ge \lambda_1 \ge \lambda_2 \ge \lambda_3 \ge 0$ is a multiset of size $3$ from four values, so there are $\binom{6}{3} = 20$ of them.

The maximal elements of $D$ are the $(i, \lambda_i)$ with $\lambda_i > \lambda_{i+1}$, where $\lambda_4 = 0$. Removing one lowers $\lambda_i$ by $1$. Write $\lambda_1 \lambda_2 \lambda_3$ for the down-set. The table, by size, is:

- $000$: $1$; $100$: $1$; $200$ and $110$: $1$; $300$: $1$, $210$: $2$, $111$: $1$;
- $310 = 300 + 210 = 3$, $220 = 210 = 2$, $211 = 210 + 111 = 3$;
- $320 = 310 + 220 = 5$, $311 = 310 + 211 = 6$, $221 = 220 + 211 = 5$;
- $330 = 320 = 5$, $321 = 320 + 311 + 221 = 16$, $222 = 221 = 5$;
- $331 = 330 + 321 = 21$, $322 = 321 + 222 = 21$, $332 = 331 + 322 = 42$, and $333 = 332 = 42$.

So $e(P) = 42$.
:::

::: solution exr:lnx-disjoint-union
(a) Use induction on $k$. The case $k = 1$ is clear. For $k \ge 2$, write the poset as $(P_1 + \dots + P_{k-1}) + P_k$. By @prop:lnx-sums and the induction hypothesis, its count is
$$ \binom{n}{n_k} \frac{(n - n_k)!}{n_1! \cdots n_{k-1}!} \, e(P_1) \cdots e(P_k) = \frac{n!}{n_1! \cdots n_k!} \, e(P_1) \cdots e(P_k) . $$

(b) For $x \in P$, the down-set of $x$ in $P + Q$ is its down-set in $P$. The same holds in $Q$. So the product in $F(P + Q)$ is the product for $P$ times the product for $Q$, and
$$ F(P + Q) = \frac{(k + m)!}{k! \, m!} \cdot \frac{k!}{\prod_P} \cdot \frac{m!}{\prod_Q} = \binom{k + m}{k} F(P) \, F(Q) . $$
If $e(P) = F(P)$ and $e(Q) = F(Q)$, then @prop:lnx-sums gives $e(P + Q) = F(P + Q)$.

(c) By (a), $e(2 + 2 + 2) = 6!/(2! \, 2! \, 2!) = 90$.
:::

::: solution exr:lnx-binary-15
Each node except the root has one upper cover, its parent, so $T$ is a forest. The down-set of a node is the subtree below it. The root has $15$ nodes below or equal to it, its two children have $7$, the four nodes of the next level have $3$, and the eight leaves have $1$. By @thm:lnx-forest,
$$ e(T) = \frac{15!}{15 \cdot 7^2 \cdot 3^4} = \frac{1307674368000}{59535} = 21964800 . $$
:::

::: solution exr:lnx-strict-chains
(a) Let $g$ map $P$ onto $[k]$, and let $D_i = \{x : g(x) \le i\}$. Each $D_i$ is a down-set, since $x \le y$ gives $g(x) \le g(y)$. Also $D_0 = \varnothing$ and $D_k = P$. The chain is strict, since some $x$ has $g(x) = i$. Conversely, a strict chain gives $g(x)$, the least $i$ with $x \in D_i$. If $x \le y$ and $y \in D_i$, then $x \in D_i$, so $g$ is order-preserving. It is onto, since $D_i \setminus D_{i-1}$ is not empty. The two maps are inverse to each other.

(b) For $k = n$, there are $n$ strict steps from $0$ to $n$ elements, so each step adds one element $x_i$. Then $D_i = \{x_1, \dots, x_i\}$. If $x_j < x_i$, then $x_j \in D_i$, so $j < i$. So $x_1, \dots, x_n$ is a linear extension. Conversely, the prefixes of a linear extension are down-sets, by @prop:lnx-last. So $c_n = e(P)$.

(c) In an antichain, each subset is a down-set. A chain $\varnothing \subsetneq D_1 \subsetneq P$ is a choice of $D_1$ that is neither empty nor all of $P$, so $c_2 = 2^n - 2$. For $2 + 1$, the choices are $\{a\}$, $\{c\}$, $\{a, b\}$ and $\{a, c\}$, so $c_2 = 4$, as in @sec:lnx-order-polynomial.
:::

::: solution exr:lnx-omega-ordinal
A map $f$ is order-preserving exactly when $f(x) \le f(y)$ for each $x \in A_k$ and each $y \in A_l$. Let $t$ be the largest value of $f$ on $A_k$. There are $t^k - (t - 1)^k$ maps from $A_k$ to $[t]$ that take the value $t$. The values on $A_l$ are then any of the $m - t + 1$ values from $t$ to $m$. The sum over $t$ is the formula.

For $k = l = 1$, the sum is $\sum_t (m - t + 1) = \binom{m + 1}{2}$, the value for a chain with two elements. For $k = l = 2$ and $m = 2$, it is $1 \cdot 4 + 3 \cdot 1 = 7$. Directly, there are two cases. If the lower antichain has the value $1$ on both elements, then the upper one has any of $4$ maps. Otherwise the lower one takes the value $2$ in one of $3$ ways, and the upper one has the value $2$ on both elements. By @prop:lnx-sums, $e(A_k \oplus A_l) = k! \, l!$.
:::

::: solution exr:lnx-compute-delta
Each poset has a linear extension. So each poset with $n$ elements is isomorphic to one on $0, \dots, n - 1$ in which $i < j$ in $P$ implies $i < j$ as numbers. The program runs over the sets of pairs $i < j$ of numbers and keeps the transitive ones. For each, it computes $\delta(P)$ with the shares of @sec:lnx-balance, and it collects the values. For four and five elements the lists agree with @sec:lnx-balance.

One poset with $\delta(P) = 4/11$ has $a < b < c$, $a < d$ and $e < c$. It has $11$ linear extensions: $e$ goes into one of $3$ places in $a b c$, and then $d$ goes after $a$ in $3$, $4$ or $4$ ways. The incomparable pairs have the shares $p(a, e) = 8/11$, $p(b, e) = 4/11$, $p(b, d) = 7/11$, $p(e, d) = 8/11$ and $p(c, d) = 3/11$. The largest minimum is $4/11$.
:::

::: solution exr:lnx-swap-graph-antichain
All $n!$ lists are linear extensions, and all neighbours are incomparable. So each list has $n - 1$ swaps, and they give $n - 1$ different lists. By @prop:lnx-swaps, the distance of $L$ and $L'$ is the number $d$ of pairs in different order. This is at most $\binom{n}{2}$, with equality for a list and its reverse.

Fix a list $L_0$, and colour each $L$ by the parity of the number of pairs in which $L$ and $L_0$ differ. A swap changes the order of one pair only, so it changes this number by $1$. So each edge joins two colours, and the graph is bipartite. For $n = 3$, the graph is the cycle $x y z$, $y x z$, $y z x$, $z y x$, $z x y$, $x z y$ with six vertices.
:::

::: solution exr:lnx-sums-of-two-one
(a) By the proof of @prop:lnx-sums, a pair $(L_P, L_Q)$ gives the extension $L_P$ followed by $L_Q$, and each extension of $P \oplus Q$ comes from one pair. For $x, y \in P$, the list has $x$ before $y$ exactly when $L_P$ has. So the count with $x$ before $y$ is the count in $P$ times $e(Q)$. Divide by $e(P \oplus Q) = e(P) \, e(Q)$. The same holds for $Q$. A pair with one element in $P$ and one in $Q$ is comparable and adds $0$ to the maximum. So $\delta(P \oplus Q) = \max(\delta(P), \delta(Q))$.

(b) By (a) and induction on the number of parts, $\delta$ of the sum is the largest $\delta$ of a part. A single element has $\delta = 0$, and $\delta(2 + 1) = 1/3$ by @ex:lnx-shares. So the sum has $\delta = 1/3$.

(c) The five posets are the chain, $2 + 1$, the antichain $1 + 1 + 1$, $1 \oplus (1 + 1)$ and $(1 + 1) \oplus 1$. The chain has $\delta = 0$, and $2 + 1$ has $1/3$. The antichain has $1/2$ by @ex:lnx-shares. Since $\delta(1 + 1) = 1/2$, part (a) gives $1/2$ for the last two. So only $2 + 1$ has $\delta = 1/3$.
:::

::: solution exr:lnx-automorphism
(a) Let $L = x_1, \dots, x_n$ be a linear extension, and let $\sigma L = \sigma(x_1), \dots, \sigma(x_n)$. If $\sigma(x_j) < \sigma(x_i)$, then $x_j < x_i$, so $j < i$. So $\sigma L$ is a linear extension, and $\sigma^{-1}$ gives the inverse map. The list $L$ has $u$ before $v$ exactly when $\sigma L$ has $\sigma(u)$ before $\sigma(v)$. So the two counts agree.

(b) If $x < y$, then $\sigma(x) < \sigma(y)$, which is $y < x$. This is false, and in the same way $y < x$ is false. By (a), $p(x, y) = p(y, x)$, and the two shares have the sum $1$. So $p(x, y) = 1/2$.

(c) Write $x_0 = x$, $x_1 = \sigma(x)$, $x_2 = \sigma^2(x)$, with the indices modulo $3$, so that $\sigma(x_i) = x_{i+1}$. If $x_0 < x_1$, apply $\sigma$ twice: $x_0 < x_1 < x_2 < x_0$, which is false. If $x_1 < x_0$, then in the same way $x_0 < x_2 < x_1 < x_0$. So $x_0$ and $x_1$ are incomparable. Apply $\sigma$: each pair $x_i, x_{i+1}$ is incomparable, and these are all three pairs.

Let $q = p(x_0, x_1)$. By (a), $p(x_1, x_2) = p(x_2, x_0) = q$. In a linear extension, the three events "$x_i$ before $x_{i+1}$" cannot all hold, since they would form a cycle. They cannot all fail, for the same reason. So between $1$ and $2$ of them hold. Average over all linear extensions: $1 \le 3q \le 2$. So $1/3 \le q \le 2/3$, and $x_0, x_1$ is a balanced pair.
:::

::: solution exr:lnx-sorting
(a) Let $P_0 = P$. While $P_k$ is not a chain, the conjecture gives a balanced pair $x, y$ of $P_k$, and we ask about it. By @sec:lnx-balance, the answer "$x$ before $y$" leaves the linear extensions of a poset $P_{k+1}$, and $e(P_{k+1}) = p(x, y) \, e(P_k) \le \frac{2}{3} e(P_k)$. The other answer gives the same bound with $x$ and $y$ exchanged. So $e(P_k) \le (2/3)^k e(P)$. Since $e(P_k) \ge 1$, we get $(3/2)^k \le e(P)$, so $k \le \log_{3/2} e(P)$. When $P_k$ is a chain, $e(P_k) = 1$, and the unknown order is this chain.

(b) The poset $P_{k+1}$ has all relations of $P_k$, and more. So each antichain of $P_{k+1}$ is an antichain of $P_k$, and the width does not grow. If $P$ has width at most $2$, then so does each $P_k$. So @thm:lnx-width-two gives the balanced pair in each step, without the conjecture.
:::

::: solution exr:lnx-centroid
1. The set $\Delta_L$ is the simplex $0 \le t_1 \le \dots \le t_n \le 1$ with the coordinates renamed, so all $n!$ such sets for the orders of the coordinates have the same volume. They cover the cube $[0, 1]^n$. Two of them meet only where two coordinates are equal, which has volume $0$. So each has the volume $1/n!$. If $u < v$, then $u$ comes before $v$ in $L$, so each $f \in \Delta_L$ has $f(u) \le f(v)$. So $\Delta_L \subseteq \mathcal{O}(P)$. Conversely, let $f \in \mathcal{O}(P)$, and fix a linear extension $L_0$. Sort $P$ by the values of $f$, with ties in the order of $L_0$. If $u < v$, then $f(u) \le f(v)$, and a tie is broken by $L_0$, which has $u$ before $v$. So the sorted list $L$ is a linear extension, and $f \in \Delta_L$. If $L \ne L'$, some pair $u, v$ is in different orders, and each $f \in \Delta_L \cap \Delta_{L'}$ has $f(u) = f(v)$. So the volume of $\mathcal{O}(P)$ is $e(P)/n!$.
2. The vector $(U_{(1)}, \dots, U_{(n)})$ is uniform on the simplex $0 \le t_1 \le \dots \le t_n \le 1$. So a uniform point $f$ of $\Delta_L$ has $f(x)$ distributed as $U_{(k)}$ with $k = r_L(x)$, and its mean is $r_L(x)/(n + 1)$. The value $\mathbb{E}\, U_{(k)}$ follows from the density $\frac{n!}{(k - 1)! \, (n - k)!} t^{k - 1} (1 - t)^{n - k}$ and the beta integral. Each $\Delta_L$ has the weight $1/e(P)$ in $\mathcal{O}(P)$, so $g(x) = \frac{1}{e(P)} \sum_L \frac{r_L(x)}{n + 1} = \frac{\overline{r}(x)}{n + 1}$.
3. If $f \in \Delta_L$ and $L$ has $x$ before $y$, then $f(x) \le f(y)$. If $f \in \mathcal{O}(P)$ and $f(x) < f(y)$, then each $L$ with $f \in \Delta_L$ has $x$ before $y$. The points with $f(x) = f(y)$ have volume $0$. So the part of $\mathcal{O}(P)$ in the half-space is the union of the $\Delta_L$ with $x$ before $y$, up to volume $0$. Its share of the volume is $p(x, y)$.
4. The set $\mathcal{O}(P)$ is an intersection of closed half-spaces, so it is convex and compact. It contains a set $\Delta_L$ of positive volume, so it is a convex body. The hyperplane passes through $g$. Its closed side $f(y) - f(x) \ge g(y) - g(x)$ lies in the half-space $f(x) \le f(y)$, since $g(y) - g(x) = (\overline{r}(y) - \overline{r}(x))/(n + 1) \ge 0$. By Grünbaum's inequality and part 3, $p(x, y) \ge (n/(n + 1))^n$. Finally, $\ln(1 + t) < t$ for $t > 0$, so $n \ln(1 + 1/n) < 1$, and $(1 + 1/n)^n < e$. So $(n/(n + 1))^n > 1/e$.
:::

::: solution exr:lnx-lean-extension
The first statement has finitely many cases, so `decide` checks them all. The second is the theorem `extend_partialOrder` of Mathlib [@mathlib2026], with the same statement. Its proof in Mathlib uses Zorn's lemma.

```lean
import Mathlib

example : ∀ x y : Fin 3, (x = y ∨ (x = 0 ∧ y = 1)) → x ≤ y := by
  decide

example {α : Type*} (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s :=
  extend_partialOrder r
```
:::
