---
title: Solutions
---

## Check yourself

::: answer chk:sunf-opening
1. The edges $12$, $15$, $13$ share the point 1 and have no other common point. The edges $13$, $23$, $34$ with the common point 3 are another answer.
2. The sets $\{1, 2\}$, $\{1, 3\}$ and $\{1\}$ have the pairwise intersections $\{1\}$. The set $\{1\}$ is the kernel itself, with an empty petal. The empty set is disjoint from every set, so one empty petal is allowed.
3. If three of the new sets had equal pairwise intersections $K$, then the old members would have the pairwise intersections $K \cup \{x\}$. The new sets are distinct and have $w - 1$ points, so there are at most $f_3(w - 1)$ of them.
:::

::: answer chk:sunf-lower
1. The best way to write 5 is $2 + 3$, with $6 \cdot 20 = 120$ members. The other ways give at most $2 \cdot 2 \cdot 20 = 80$.
2. If two members of one copy are disjoint, the kernel can be empty, and the other members of the sunflower may lie in other copies. Let $r = 3$ and $\mathcal{F} = \{12, 34\}$. It has only two members, so it has no sunflower with three petals. Two copies are four pairwise disjoint pairs, and three of them are a sunflower.
3. Yes, since already the parts in the first triangle meet. The product has $9$ members, and two copies of it have 18. This is less than the 36 of @ex:sunf-thirty-six.
:::

::: answer chk:sunf-spread
1. A point lies in 9 of the 45 pairs, a share of $\frac 15$. A pair lies in one member, a share of $\frac{1}{45} \le \frac{1}{25}$. Larger sets lie in no member. So the family is $\tau$-spread exactly for $\tau \ge \frac 15$.
2. For $\kappa = 1$ the set $S$ must lie in all 9 members. No point does, so $S = \emptyset$. The link is the family itself, and it is 1-spread like every family.
3. In Step 2, $\emptyset \notin \mathcal{U}$ is needed for @eq:sunf-fknp. In Step 4 the members in disjoint parts are distinct because they are not empty.
:::

::: answer chk:sunf-history
1. $b_3(2047) = 96 \cdot 11 = 1056$ and $b_3(2048) = 96 \cdot 12 = 1152$. The bound changes from $1056^{2047}$ to $1152^{2048}$, by the factor $1152 \cdot (\frac{12}{11})^{2047}$, which is about $10^{80}$.
2. $(w!)^{1/w}$ is the geometric mean of $1, \dots, w$. The next number $w + 1$ is larger than this mean, so the new mean is larger.
3. For $w = 100$ we have $b_3 = 672 > 2^9$, so the new bound is more than $2^{900}$, and it says nothing. But $a_3(100) = 75.99 < 2^7$, so the bound of Erdős and Rado is less than $2^{700}$, and it gives a sunflower.
:::

::: answer chk:sunf-delta-systems
1. $S = 3! \cdot 3^3 = 162$, so $n_0(3, 2) = 2 + 1 + 1 \cdot 162 = 165$.
2. For example, the pairs $\{1, 2\}$, $\{1, 3\}$, $\{1, 4\}$ are a sunflower with $k + 1 = 3$ petals and the kernel $\{1\}$. We replace them by $\{1\}$. From now on the base contains $\{1\}$, a set with $t = 1$ point, so the proof ends with Step 2. (Later sunflowers may contain $\{1\}$ as a member with an empty petal, and then $\{1\}$ is put back as the kernel.)
3. In Step 1, @lem:sunf-kernel needs $\lvert C \rvert < k + 1$. In Step 3 the sum over $j$ stops at $k$.
:::

::: answer chk:sunf-cube
1. The family $\emptyset$, $\{1\}$, $\{1, 2\}$ has the pairwise intersections $\emptyset$, $\emptyset$ and $\{1\}$. All four subsets contain $\emptyset$, $\{1\}$, $\{2\}$, which form a sunflower with the kernel $\emptyset$.
2. $c = \frac{1}{60}$, so the bound is $4 \cdot 2^{59n/60}$. It is smaller than $2^n$ if $\frac{n}{60} > 2$, that is, for $n > 120$.
3. Step 1. For a set $S$ with $a - w$ points the sets $A \setminus S$ have $w$ points only because all $A \in \mathcal{F}_a$ have $a$ points.
:::

::: answer chk:sunf-entropy
1. $H(X) = \log_2 6 = 2.585$ and $H(Y) = 1$. Given $Y$, three values have the same probability, so $H(X \mid Y) = \log_2 3 = 1.585$. The chain rule for $(X, Y)$ holds, since $X$ determines $Y$ and $H(X, Y) = H(X)$.
2. All entropies $H(X \mid Y = y)$ must be 0. By rule 1 this means that $X$ is constant given $Y = y$, for each $y$ with positive probability. So $X$ is a function of $Y$, up to probability 0.
3. By @prop:sunf-entropy-count, $h(p_1) + \dots + h(p_n) \ge \frac n2$. So $h(p_i) \ge \frac 12$ for some $i$. Since $h$ is increasing on $[0, \frac 12]$ and $h(0.11) < 0.5$, we have $p_i > 0.11$.
:::

::: answer chk:sunf-union-closed
1. Yes. The only union of two distinct members is $\{1, 2, 3, 4\}$. Each point lies in two of the three members, so all frequencies are $\frac 23$.
2. Only at the end, for $H(U) \le \log_2 \lvert \mathcal{F} \rvert$. All values of $U = A \cup B$ must be members of $\mathcal{F}$.
3. If there is a nonempty member, then $p \ge \psi$, and so all points have a frequency of at least $\psi$. For $\mathcal{F} = \{\emptyset\}$ there are no points in the members, and $p = 0$.
:::

::: answer chk:sunf-computing
1. Step 2 takes $12$. The other pairs $13$, $14$ and $25$ meet it. So $U = \{1, 2\}$. The point 1 lies in three members and the point 2 in two, so $x = 1$. The link $\{2\}$, $\{3\}$, $\{4\}$ has three disjoint members, and the result is $12$, $13$, $14$.
2. It also counts all largest families. If the numbers are equal, the branch may contain another family of the same size.
3. There are $2^8 - 1 = 255$ choices of one or more of the 8 sets. For $p = 0.5$ a point is missing from the union of $j$ of the sets with probability $2^{-j}$. So most unions of many sets are equal to $[12]$ or miss only one or two points, and many of the 255 unions are equal.
:::

## Exercises

::: solution exr:sunf-eight-triples
The point 2 lies in the members $124$, $236$, $257$, $237$. Their other points are $14$, $36$, $57$, $37$, and the first three are disjoint. So $124$, $236$, $257$ is a sunflower with the kernel $\{2\}$.

The point 3 lies in $135$, $236$, $346$, $237$ with the other points $15$, $26$, $46$, $27$. Here $15$, $46$, $27$ are disjoint, so $135$, $346$, $237$ is a sunflower with the kernel $\{3\}$. The problem says that there are only two, so these are all of them.
:::

::: solution exr:sunf-two-petals
1. The upper bound is $w! \cdot 1^w = w!$, and the block family has $1^w = 1$ member. The true value is $f_2(w) = 1$, so here the lower bound is exact.
2. One. Two distinct sets of any size have only one pairwise intersection, so they form a sunflower with two petals.
3. Choose the kernel in $\binom nk$ ways, then the two disjoint petals with $w - k$ points each, without order. The number is $\frac 12 \binom nk \binom{n-k}{w-k} \binom{n-w}{w-k}$. The condition $n \ge 2w - k$ says that there is room for both petals.
:::

::: solution exr:sunf-four-values
All four values have the same probability, so $H(A) = \log_2 4 = 2$.

We have $\mathbb{P}(A_1 = 1) = \frac 34$, so $H(A_1) = h(\frac 34) = 0.811$. If $A_1 = 0$, then $A_2 = 0$. If $A_1 = 1$, then $A_2 = 1$ with probability $\frac 23$. So $H(A_2 \mid A_1) = \frac 34 h(\frac 23) = 0.689$. If $A_2 = 1$, which has probability $\frac 12$, then $A_3$ is a fair coin. If $A_2 = 0$, then $A_3 = 0$. So $H(A_3 \mid A_1, A_2) = \frac 12$. The sum is $0.811 + 0.689 + 0.5 = 2.000$.

$H(A_2) = h(\frac 12) = 1$ is larger than $H(A_2 \mid A_1)$, as rule 3 says.
:::

::: solution exr:sunf-one-or-two
If $A$ contains 1 or 2, then so does $A \cup B$. So the family is union-closed. A subset of $[n]$ is not a member exactly if it contains neither 1 nor 2. So there are $2^n - 2^{n-2} = 3 \cdot 2^{n-2}$ members. The point 1 lies in $2^{n-1}$ subsets, and all of them are members. Its frequency is $\frac{2^{n-1}}{3 \cdot 2^{n-2}} = \frac 23$, and the same holds for 2. A point $i \ge 3$ lies in half of the subsets of each kind, so in $3 \cdot 2^{n-3}$ members, and its frequency is $\frac 12$.
:::

::: solution exr:sunf-pairs-four
A family of pairs without a sunflower with four petals is a graph in which no four edges share a vertex and no four edges are pairwise disjoint.

1. Take a cycle with the vertices $1, \dots, 7$ in this order and the three further edges $15$, $26$, $37$. The degrees are 3, except for the vertex 4 with degree 2. So there are $\frac{6 \cdot 3 + 2}{2} = 10$ edges. Four disjoint edges would need 8 vertices. For the second family take a complete graph on four vertices and put a new vertex in the middle of one edge. This graph has 5 vertices, 7 edges and the maximum degree 3. Add a disjoint triangle. There are at most $2 + 1 = 3$ disjoint edges, and there are 10 edges.
2. Let $\nu \le 3$ be the largest number of pairwise disjoint edges, and let $S$ be a set for which the minimum in @thm:gmat-tutte-berge is attained. Let $G - S$ have the components $C_1, \dots, C_q$, and put $s_i = \lfloor \frac{\lvert C_i \rvert}{2} \rfloor$. The number of vertices is $\lvert S \rvert + \sum \lvert C_i \rvert$, and $\lvert C_i \rvert = 2s_i$ or $2s_i + 1$, with $2 s_i + 1$ exactly for the odd components. So the formula says
$$ \nu = \lvert S \rvert + s_1 + \dots + s_q . $$
At most $3 \lvert S \rvert$ edges meet $S$. A component with $s_i = 0$ has no edge. With $s_i = 1$ it has at most 3 vertices and 3 edges. With $s_i = 2$ it has at most 5 vertices, so at most $\lfloor \frac{15}{2} \rfloor = 7$ edges. With $s_i = 3$ it has at most 7 vertices and at most $\lfloor \frac{21}{2} \rfloor = 10$ edges. If some $s_i = 3$, then $S$ is empty and all other $s_j$ are 0, and there are at most 10 edges. If some $s_i = 2$, then the rest of the sum is at most 1 and gives at most 3 edges, so there are at most $7 + 3 = 10$. Otherwise there are at most $3 \nu \le 9$ edges.
:::

::: solution exr:sunf-disjoint-spread
1. A nonempty set $T$ lies in at most one member, and it lies in one exactly if it is a subset of a member. So the condition is $\frac 1m \le \tau^j$ for $j = 1, \dots, w$. If $\tau \le 1$, the strongest condition is the one for $j = w$. So the smallest $\tau$ is $m^{-1/w}$.
2. Choose pairwise disjoint members of $\mathcal{H}$, one after the other, as long as possible, and suppose that this ends with $s \le r - 1$ members. Their union $U$ has at most $(r-1)w$ points, and each member of $\mathcal{H}$ meets $U$. But each point lies in at most the share $\frac 1\kappa$ of the members. So at most the share $\frac{(r-1)w}{\kappa} < 1$ of the members meet $U$, a contradiction.
3. Suppose that a $w$-uniform family has more than $((r-1)w)^w$ members. We may take it finite. Since the inequality is strict, it also has more than $\kappa^w$ members for some $\kappa > (r-1)w$. By @lem:sunf-spread-link it has a $\frac 1\kappa$-spread link $\mathcal{F}_S$ with sets of size $w' = w - \lvert S \rvert \ge 1$. Since $\kappa > (r-1)w \ge (r-1)w'$, part 2 gives $r$ disjoint members of the link. With $S$ they are a sunflower. The bound $(r-1)^w w^w$ is larger than $(r-1)^w w!$ by a factor of less than $e^w$. The reason is that the links of one point have smaller sets, and the proof of Erdős and Rado uses this.
:::

::: solution exr:sunf-threshold-two
1. For $r = 2$ the roots are $a_2(w) = (w!)^{1/w} > \frac we$ and $b_2(w) = 64 (\lfloor \log_2 w \rfloor + 1)$. For $1024 \le w \le 2047$ we have $b_2(w) = 704$, and $\frac we > 704$ for $w \ge 1914$, since $704 e = 1913.6\ldots$ For $2048 \le w \le 4095$ we have $b_2(w) = 768$, and $768 e = 2087.6\ldots$ So the new bound is smaller for $w \ge 2088$ in this range. For $2^j \le w < 2^{j+1}$ with $j \ge 12$,
$$ \frac{a_2(w)}{b_2(w)} > \frac{2^j}{64 \, e \, (j + 1)} \ge \frac{4096}{64 \cdot 13 \, e} > 1.8 , $$
since $\frac{2^j}{j+1}$ increases with $j$.
2. The function `Crossings(2, 4096)` gives 1909, 2048 and 2083. So the new bound is smaller for $1909 \le w \le 2047$ and for $w \ge 2083$.
3. $f_2(w) = 1$ for all $w$. Both bounds are far from the truth. If one upper bound is better than another one, this says nothing about how close it is to the true value.
:::

::: solution exr:sunf-lower-twelve
1. The blocks give $2^{12} = 4096$ sets. Six factors with 6 pairs give $6^6 = 46656$, and four factors with 20 triples give $20^4 = 160000$. The upper bound is $12! \cdot 2^{12} = 1.96 \cdot 10^{12}$.
2. Write $w = 3q + s$ with $s \in \{0, 1, 2\}$. By @eq:sunf-product, $f_3(w) \ge 20^q f_3(s) = 20^{w/3} \cdot \frac{f_3(s)}{20^{s/3}}$. The last factor is 1 for $s = 0$, $\frac{2}{2.7144\ldots} = 0.736\ldots$ for $s = 1$, and $\frac{6}{7.368\ldots} = 0.814\ldots$ for $s = 2$.
3. For even $w$ we get $f_4(w) \ge 10^{w/2} = (\sqrt{10})^w$, and $\sqrt{10} = 3.162\ldots > 3$.
:::

::: solution exr:sunf-small-member
1. The map $A \mapsto A \cup \{a\}$ takes the members without $a$ to members with $a$, and it is injective on them. So at least half of the members contain $a$.
2. Let $N_0$, $N_a$, $N_b$, $N_{ab}$ be the numbers of members $A$ for which $A \cap \{a, b\}$ is $\emptyset$, $\{a\}$, $\{b\}$, $\{a, b\}$. The map $A \mapsto A \cup \{a, b\}$ takes the members of the first kind injectively to members of the last kind, so $N_0 \le N_{ab}$. The number of members with $a$ plus the number of members with $b$ is
$$ (N_a + N_{ab}) + (N_b + N_{ab}) \ge N_a + N_b + N_{ab} + N_0 = \lvert \mathcal{F} \rvert . $$
So one of the two numbers is at least $\frac 12 \lvert \mathcal{F} \rvert$.
:::

::: solution exr:sunf-union-entropy
The variables $A_1, \dots, A_n$ are independent. By the chain rule and the equality in rule 3, $H(A) = n \, h(p)$. A point is missing from $A \cup B$ with probability $(1-p)^2$, independently for different points. So $H(A \cup B) = n \, h((1-p)^2)$.

The function $h$ is symmetric about $\frac 12$ and increasing on $[0, \frac 12]$. So $h(u) > h(p)$ holds exactly if $u$ lies strictly between $p$ and $1 - p$. Let $u = (1-p)^2$. Then $u < 1 - p$. If $p \ge \frac 12$, then $u < 1 - p \le p$, and the condition fails. If $p < \frac 12$, the condition is $(1-p)^2 > p$, that is, $p^2 - 3p + 1 > 0$. The smaller zero of this polynomial is $\frac{3 - \sqrt 5}{2} = \psi$, and the larger one is more than 1. So for $0 < p < 1$ the condition is $p < \psi$. Since $\psi < \frac 12$, the result holds in both cases.
:::

::: solution exr:sunf-small-n
The star of a $(k-1)$-set $D$ has $n - k + 1$ members. The family of all $k$-subsets of a fixed set with $k + 1$ points has $k + 1$ members, and two of them share $k - 1$ points. So both numbers occur.

Let $\mathcal{F}$ be a $(k-1)$-intersecting family that is not contained in a star. Then it has two distinct members $A$ and $B$. Let $D = A \cap B$, a set with $k - 1$ points, and let $A = D \cup \{a\}$, $B = D \cup \{b\}$. Let $C$ be a member that does not contain $D$. It misses a point $z \in D$. Since $\lvert C \cap A \rvert \ge k - 1$, the set $C$ contains all other points of $A$, and also all other points of $B$. So $C = (D \setminus \{z\}) \cup \{a, b\}$, and this is a subset of the $(k+1)$-set $A \cup B$.

There is at least one such member $C$. Now let $E$ be a member that contains $D$, $E = D \cup \{e\}$. Then $E \cap C$ has at least $k - 1$ points. The set $D \cap C$ has only $k - 2$ points, so $e \in C$, and $e \in \{a, b\}$. So $E$ is $A$ or $B$. Hence all members lie in $A \cup B$, and there are at most $k + 1$.

The star is not largest exactly if $n - k + 1 < k + 1$, that is, for $n < 2k$. This agrees with the number $(t+1)(k-t+1) = 2k$ for $t = k - 1$.
:::

::: solution exr:sunf-intersections
Let $\mathcal{F} = \{[n] \setminus A : A \in \mathcal{G}\}$ be the family of the complements. The complement of $A \cap B$ is the union of the complements. So $\mathcal{F}$ is union-closed exactly if $\mathcal{G}$ is closed under intersections. The families have the same size, and $\mathcal{F}$ has a nonempty member exactly if $\mathcal{G}$ has a member different from $[n]$. A point with the frequency $p$ in $\mathcal{F}$ has the frequency $1 - p$ in $\mathcal{G}$.

1. By @thm:sunf-gilmer some point has a frequency of at least $\psi$ in $\mathcal{F}$. Its frequency in $\mathcal{G}$ is at most $1 - \psi = 0.61803\ldots < 0.6181$.
2. The conjecture: in each family of subsets of $[n]$ that is closed under intersections and has a member different from $[n]$, some point of $[n]$ lies in at most half of the members. By the first paragraph this is the conjecture of Frankl for families of subsets of $[n]$. Each finite union-closed family of finite sets becomes such a family if we name the points of its union $1, \dots, n$.
:::

::: solution exr:sunf-equality
If $x = 0$ or $y = 0$, both sides are 0, so there is equality. Let $x, y > 0$, $x = e^{-s}$, $y = e^{-t}$ and $u = \frac{s+t}{2}$. The proof of the lemma has two steps, $f(2u) \ge \varphi f(u)$ and $f(u) \ge \frac 12 (f(s) + f(t))$. Equality in the lemma holds exactly if both are equalities.

The first one is an equality exactly if $e^{-u}$ is $\lambda$ or 1, by @lem:sunf-entropy-inequality. In the second one, $f$ is strictly concave, because the term $-\frac 12 e^{-t}$ in the series is strictly concave and all others are concave. So equality holds exactly for $s = t$, that is, for $x = y$. Then $x = y = e^{-u}$. So the pairs are all $(x, y)$ with $xy = 0$, and the two pairs $(\lambda, \lambda)$ and $(1, 1)$.
:::

::: solution exr:sunf-log-frequency
Let $N$ be the number of nonempty members, so $N \ge m - 1 \ge 1$. The union of all members is a finite set that meets each nonempty member. So there is a smallest set $T$ with this property. Let $t \in T$. Since $T \setminus \{t\}$ does not meet every nonempty member, there is a member $A_t$ with $A_t \cap T = \{t\}$. For each nonempty $R \subseteq T$ the union of the sets $A_t$ with $t \in R$ is a member of $\mathcal{F}$, and it meets $T$ exactly in $R$. So there are at least $2^{\lvert T \rvert} - 1$ nonempty members, and $\lvert T \rvert \le \log_2(N + 1)$.

Each nonempty member contains a point of $T$. So some point of $T$ lies in at least $\frac{N}{\lvert T \rvert} \ge \frac{N}{\log_2(N+1)}$ members. The function $\frac{z}{\log_2(z+1)}$ is increasing for $z > 0$, since $\log_2(z + 1)$ is concave and 0 at $z = 0$. With $N \ge m - 1$ we get the bound $\frac{m-1}{\log_2 m}$.
:::

::: solution exr:sunf-kernel-size
For a set $S \subseteq [n]$ let $d(S)$ be the number of members that contain $S$. Let $\lvert S \rvert = i \le l$ and $d(S) > 0$. The link $\mathcal{F}_S$ has no $r$ pairwise disjoint members: they would be distinct, since $k - i \ge 1$, and with $S$ they would be a sunflower with the kernel $S$, which has at most $l$ points. Choose pairwise disjoint members of the link as long as possible. There are at most $r - 1$, and their union $U$ has at most $(r-1)(k-i)$ points. Each member of the link meets $U$. So
$$ d(S) \le \sum_{x \in U} d(S \cup \{x\}) \le (r-1)(k-i) \, \max_{x \notin S} d(S \cup \{x\}) . $$
Start with $S = \emptyset$ and use this for $i = 0, 1, \dots, l$. Then
$$ \lvert \mathcal{F} \rvert = d(\emptyset) \le (r-1)^{l+1} \, k(k-1) \cdots (k-l) \, \max_{\lvert S \rvert = l+1} d(S) . $$
A set with $l + 1$ points lies in $\binom{n-l-1}{k-l-1}$ of the $k$-sets, and $k (k-1) \cdots (k-l) = \frac{k!}{(k-l-1)!}$.

For the example take all $k$-sets that contain a fixed set with $l + 1$ points. All pairwise intersections have at least $l + 1$ points, so no sunflower has a smaller kernel. The family has $\binom{n-l-1}{k-l-1}$ members, which has the order $n^{k-l-1}$ for fixed $k$ and $l$.
:::

::: solution exr:sunf-infinite
1. We use induction on $w$. If the family contains infinitely many pairwise disjoint members, they are an infinite sunflower with the empty kernel. For $w = 1$ this is always so. Otherwise choose pairwise disjoint members, one after the other. This stops after finitely many steps with a finite union $U$, and each member meets $U$. (If it never stopped, there would be infinitely many disjoint members.) Since $U$ is finite and the family is infinite, some $x \in U$ lies in infinitely many members. The link of $\{x\}$ is an infinite family of $(w-1)$-sets. By induction it contains an infinite sunflower, and we add $x$ to each of its members.
2. Take the sets $[k] = \{1, \dots, k\}$ for $k \ge 1$. For $i < j < l$ we have $[i] \cap [j] = [i]$ and $[j] \cap [l] = [j]$, and these are different. So no three members form a sunflower.
:::

::: solution exr:sunf-nearly-closed
We write $\rho = \frac mn$. For large $n$ we have $\psi + n^{-1/3} \le \rho \le \psi + 2n^{-1/3} < \frac 12$.

1. Let $Z$ be binomial with the parameters $n$ and $\rho$. The quotient $\frac{\mathbb{P}(Z = a+1)}{\mathbb{P}(Z = a)} = \frac{(n-a) \rho}{(a+1)(1-\rho)}$ is at least 1 exactly if $a + 1 \le (n+1) \rho = m + \rho$, that is, for $a \le m - 1$. So $m$ is the most likely of the $n + 1$ values, and
$$ \frac{1}{n+1} \le \mathbb{P}(Z = m) = \binom nm \rho^m (1-\rho)^{n-m} = \binom nm 2^{-h(\rho) n} . $$
2. The complements of the members of $\mathcal{F}_2$ have at most $\psi n$ points. By @ex:sunf-binomial-sum, $\lvert \mathcal{F}_2 \rvert \le 2^{h(\psi) n}$. Let $\gamma$ be a number with $\psi < \gamma < \frac 12$. The function $h$ is concave and increasing on $[\psi, \gamma]$, so $h(\rho) - h(\psi) \ge h'(\gamma) (\rho - \psi) \ge h'(\gamma) \, n^{-1/3}$ for all large $n$, with $h'(\gamma) > 0$. With part 1
$$ \frac{\lvert \mathcal{F}_2 \rvert}{\lvert \mathcal{F}_1 \rvert} \le (n+1) \, 2^{-h'(\gamma) \, n^{2/3}} \to 0 . $$
3. By part 2 the probability that $A$ and $B$ both lie in $\mathcal{F}_1$ tends to 1. So let $A$ and $B$ be independent uniform random $m$-sets. Then $\lvert A \cap B \rvert$ is the sum of $n$ indicators, one for each point, with the mean $\rho^2$ each. For two different points the product of the indicators has the mean $\big( \frac{m(m-1)}{n(n-1)} \big)^2 \le \rho^4$, so all covariances are at most 0. So the variance of $\lvert A \cap B \rvert$, and of $\lvert A \cup B \rvert = 2m - \lvert A \cap B \rvert$, is at most $n \rho^2 (1 - \rho^2) \le \frac n4$. The mean of $\lvert A \cup B \rvert$ is $n (2\rho - \rho^2) = n \big( 1 - (1-\rho)^2 \big)$. Let $\delta = \rho - \psi \ge n^{-1/3}$. By @eq:sunf-golden, $1 - \rho = \lambda - \delta$ and $1 - \lambda^2 = 1 - \psi$, so
$$ 1 - (1-\rho)^2 = 1 - \psi + 2 \lambda \delta - \delta^2 \ge 1 - \psi + \delta , $$
since $2\lambda - 1 > 0.2 \ge \delta$ for large $n$. So the mean is at least $(1 - \psi) n + n^{2/3}$. By Chebyshev's inequality the probability of $\lvert A \cup B \rvert < (1 - \psi) n$ is at most $\frac{n/4}{n^{4/3}} \to 0$. Otherwise $A \cup B \in \mathcal{F}_2$.
4. Every permutation of $[n]$ maps $\mathcal{F}$ to itself, so all frequencies are equal. In $\mathcal{F}_1$ the frequency of a point is $\frac mn = \rho \to \psi$. The members of $\mathcal{F} \setminus \mathcal{F}_1$ are at most the share $\frac{\lvert \mathcal{F}_2 \rvert}{\lvert \mathcal{F}_1 \rvert} \to 0$ of the family, so the frequency in $\mathcal{F}$ has the same limit.
:::

::: solution exr:sunf-six-points
1. Three members that contain the same pair are a sunflower with this pair as the kernel. So each of the 15 pairs lies in at most two members. Each member contains three pairs. So $3 \lvert \mathcal{F} \rvert \le 2 \cdot 15$.
2. The call `Largest(Subsets(6, 3), 3)` gives a family with 10 members and the number 12 of all such families. One of them is
$$ 123, \; 124, \; 135, \; 146, \; 156, \; 236, \; 245, \; 256, \; 345, \; 346 . $$
Two triples in $[6]$ are disjoint only if they are complements of each other. The complements of the ten members are $456$, $356$, $246$, $235$, $234$, $145$, $136$, $134$, $126$, $125$, and none of them is a member.
3. By part 2 every two members meet, so two copies on disjoint ground sets have no sunflower with three petals. They have 20 members.
:::

::: solution exr:sunf-lean
In part 2 the map that removes `a` is a bijection from the members with `a` to the members without `a`. Its inverse inserts `a`.

```lean
/-- The family of all subsets of a finite set is closed under unions. -/
theorem union_mem_powerset {α : Type*} [DecidableEq α] (X : Finset α) :
    ∀ s ∈ X.powerset, ∀ t ∈ X.powerset, s ∪ t ∈ X.powerset := by
  intro s hs t ht
  exact Finset.mem_powerset.mpr
    (Finset.union_subset (Finset.mem_powerset.mp hs) (Finset.mem_powerset.mp ht))

/-- Each point lies in exactly half of the subsets. -/
theorem two_mul_card_containing {α : Type*} [DecidableEq α] (X : Finset α) (a : α)
    (ha : a ∈ X) : 2 * (X.powerset.filter (a ∈ ·)).card = X.powerset.card := by
  have h : (X.powerset.filter (a ∈ ·)).card = (X.powerset.filter (a ∉ ·)).card := by
    refine Finset.card_bij' (fun s _ => s.erase a) (fun s _ => insert a s) ?_ ?_ ?_ ?_
    · intro s hs
      rw [Finset.mem_filter, Finset.mem_powerset] at hs ⊢
      exact ⟨(Finset.erase_subset a s).trans hs.1, Finset.notMem_erase a s⟩
    · intro s hs
      rw [Finset.mem_filter, Finset.mem_powerset] at hs ⊢
      exact ⟨Finset.insert_subset ha hs.1, Finset.mem_insert_self a s⟩
    · intro s hs
      exact Finset.insert_erase (Finset.mem_filter.mp hs).2
    · intro s hs
      exact Finset.erase_insert (Finset.mem_filter.mp hs).2
  have := Finset.card_filter_add_card_filter_not (s := X.powerset) (a ∈ ·)
  omega
```
:::
