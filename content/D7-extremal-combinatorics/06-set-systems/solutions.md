---
title: Solutions
---

## Check yourself

::: answer chk:sset-opening
1. There are 32 subsets, and the levels have $1, 5, 10, 10, 5, 1$ members.
2. The number is $j! \, (5-j)!$, which is $120, 24, 12, 12, 24, 120$ for $j = 0, \dots, 5$. It is smallest for $j = 2$ and $j = 3$. So a family without inclusions has at most $120/12 = 10$ members.
3. Yes. A family of 3 pairs takes one pair from each of the three couples, so there are 8 families. Four of them are stars, one for each element, and four are triangles, one for each choice of three elements.
:::

::: answer chk:sset-sperner
1. None except $\emptyset$, because $\emptyset$ is a subset of every set. The term of $\emptyset$ in the LYM inequality is $1/\binom{n}{0} = 1$, so there is no room for another term.
2. The largest size is $\binom{7}{3} = 35$. There are two such families, the level of the 3-sets and the level of the 4-sets.
3. The five pairs give $\frac{5}{15} = \frac{1}{3}$. So $x$ triples need $\frac{x}{20} \le \frac{2}{3}$, and $x \le 13$.
:::

::: answer chk:sset-symmetric-chains
1. There are $\binom{6}{3} = 20$ chains. By @eq:sset-chain-lengths there are 1, 5, 9, 5 chains with 7, 5, 3, 1 members. The sum is $7 + 25 + 27 + 5 = 64$.
2. The set $A_{n-r} \cup \{x\}$ has $n - r + 1$ elements. A symmetric chain for $n + 1$ that ends at this size must start at size $r$. The first sequence starts there, and the second one starts at size $r + 1$.
3. For at most $\binom{n}{\lfloor n/2 \rfloor}$ choices. If $S$ is the set of the indices with a plus sign, the sum is $2 v_S - v_{[n]}$. It lies in an open interval of length 2 exactly if $v_S$ lies in a certain open interval of length 1. Now use @thm:sset-littlewood-offord for $d = 1$.
:::

::: answer chk:sset-intersecting
1. Five, the stars. This is the case of equality in @thm:sset-ekr for $n = 5 > 4 = 2k$, where the bound is $\binom{4}{1} = 4$.
2. It is an arc in $3! \cdot 5! = 720$ of the $7! = 5040$ cyclic orders. So $\lvert \mathcal{F} \rvert \le 3 \cdot 5040 / 720 = 21$.
3. The set $\{2\}$ becomes $\{1\}$. The set $\{1, 3\}$ stays because it does not contain 2. The set $\{2, 3\}$ stays because $\{1, 3\}$ is already in the family.
:::

::: answer chk:sset-hilton-milner
1. The bound is $(n - 1) - (n - 3) + 1 = 3$ for all $n > 4$. This is the triangle.
2. In Case 2. There we want to add all $k$-sets that contain $x$ and $y$. If one of them were missing, the family would not have the largest size.
3. $\lvert \mathcal{F}_0 \rvert = \binom{7}{2} = 21$, and $\lvert \mathcal{F}_1 \rvert = 1 + 4 \cdot 5 = 21$. Here $n = (t+1)(k-t+1) = 9$, which is the smallest $n$ for which $\mathcal{F}_0$ is best.
:::

::: answer chk:sset-shadows
1. The largest element in which they differ is 5, and it lies in $\{2, 5, 7\}$. So $\{3, 4, 7\}$ comes first.
2. $23 = \binom{6}{3} + \binom{3}{2} = 20 + 3$, so $\partial_3(23) = \binom{6}{2} + \binom{3}{1} = 18$.
3. There are 23 triples before it, so $b_3 = 7$, $b_2 = 4$ and $b_1 = 1$. The triple is $\{1, 4, 7\}$.
:::

::: answer chk:sset-kruskal-katona
1. $12 = \binom{5}{3} + \binom{2}{2} + \binom{1}{1}$, so the graph has at least $10 + 2 + 1 = 13$ edges.
2. The first 6 triples are $123, 124, 134, 234, 125, 135$. Take $124, 134, 234, 125, 135, 235$. Both families have all pairs in $[5]$ except $45$ in the shadow. In the first family the element 1 lies in 5 triples. In the second one no element lies in more than 4.
3. In Case 2. The induction on $m$ needs that $\mathcal{F}_0$ has fewer than $m$ members.
:::

::: answer chk:sset-traces
1. It shatters $\emptyset$, $\{1\}$, $\{2\}$ and $\{3\}$. A set with two elements $x < y$ is not shattered, because no member contains $y$ and not $x$. So there are 4 shattered sets, as many as members.
2. $1 + 10 + 45 + 1 = 57$.
3. The bound is $3 \log_2 6 \approx 7.75$, so there are at most 7 edges. Remove two neighbors from the 3-cube. This removes $3 + 3 - 1 = 5$ of the 12 edges, and 7 are left.
:::

::: answer chk:sset-computing
1. The block is $1, 2$. We remove it, add 3, and add the smallest positive integer. The result is $\{1, 3, 5, 6\}$.
2. The next set depends only on the set itself. But a word with 64 bits holds only finitely many elements (the package allows them up to 63), so the list must stop before an element is too large.
3. There are 7 choices for the common element of all members except one, and $\binom{6}{3} = 20$ choices for $K$ among the other elements. The family determines both.
:::

## Exercises

::: solution exr:sset-two-sizes
The sizes 0 and 4 are impossible, since $\emptyset$ and $[4]$ are comparable with all sets.

Sizes 1 and 2: with $i \ge 1$ singletons the pairs must lie in the other $4 - i$ elements. For $i = 1$ and $i = 2$ we get at most $1 + 3$ and $2 + 1$ members, and for $i \ge 3$ no pair is possible. So 4 is the maximum, for example $\{1\}, 23, 24, 34$. Sizes 2 and 3: take complements in $[4]$. This keeps the property and exchanges the sizes 1 and 3. So 4 is the maximum again, for example $234, 12, 13, 14$. Sizes 1 and 3: each singleton $\{x\}$ allows only the triple without $x$. So there is one singleton and one triple, and 2 is the maximum.

So 4 is reached for the sizes 1, 2 and for the sizes 2, 3.
:::

::: solution exr:sset-chains-by-hand
1. There are 6. The three singletons and the three pairs form a cycle $1, 12, 2, 23, 3, 13$ of inclusions. A decomposition matches each singleton with a pair, and one of the three matched pairs is extended by $\emptyset$ and $[3]$. The cycle has two matchings: $1 \subset 12, \; 2 \subset 23, \; 3 \subset 13$ and $1 \subset 13, \; 2 \subset 12, \; 3 \subset 23$. For each of them there are 3 choices of the long chain. So we get $2 \cdot 3 = 6$.
2. By @eq:sset-chain-lengths there is 1 chain with 6 members, $5 - 1 = 4$ chains with 4 members and $10 - 5 = 5$ chains with 2 members. The sum is $6 + 16 + 10 = 32$.
3. The set $\{5\}$ is $\emptyset \cup \{5\}$. So we need the second sequence for the chain $\emptyset \subset 1 \subset 12 \subset 123 \subset 1234$. It is $5 \subset 15 \subset 125 \subset 1235$.
:::

::: solution exr:sset-ten-triples
1. The list is $123, 124, 134, 234, 125, 135, 235, 145, 245, 345$. The numbers are 7, 11, 13, 14, 19, 21, 22, 25, 26, 28.
2. By @eq:sset-place there are $\binom{6}{3} + \binom{3}{2} + \binom{1}{1} = 20 + 3 + 1 = 24$ triples before it. So it has the place 25.
3. There are 49 triples before it, and $49 = \binom{7}{3} + \binom{5}{2} + \binom{4}{1} = 35 + 10 + 4$. So the triple is $\{5, 6, 8\}$.
:::

::: solution exr:sset-cascade-hundred
$\binom{8}{4} = 70$ and $\binom{9}{4} = 126$, so $a_4 = 8$, and 30 is left. $\binom{6}{3} = 20$ and $\binom{7}{3} = 35$, so $a_3 = 6$, and 10 is left. $\binom{5}{2} = 10$, so $a_2 = 5$, and nothing is left. So
$$ 100 = \binom{8}{4} + \binom{6}{3} + \binom{5}{2} , \qquad \partial_4(100) = \binom{8}{3} + \binom{6}{2} + \binom{5}{1} = 56 + 15 + 5 = 76 . $$
The smallest shadow has 76 triples. The set in place 101 has $b_4 = 9$, $b_3 = 7$, $b_2 = 6$ and $b_1 = 1$, so it is $\{1, 6, 7, 9\}$.
:::

::: solution exr:sset-lym-equality
By @thm:sset-lym every maximal chain contains a member. In particular $\mathcal{F}$ is not empty. Let $k$ be the largest size of a member.

Suppose that some $k$-set is not in $\mathcal{F}$. As in the proof of @thm:sset-sperner there are $k$-sets $A \in \mathcal{F}$ and $B \notin \mathcal{F}$ that differ by one exchange. Then $D = A \cap B$ has $k - 1$ elements. Take a maximal chain through $D$ and $B$. It contains a member $F$. The size of $F$ is at most $k$, and $F \ne B$. So $F \subseteq D \subset A$. This is an inclusion between two members, a contradiction.

So all $k$-sets are in $\mathcal{F}$. A set with fewer than $k$ elements is a subset of a $k$-set, so it is not in $\mathcal{F}$.
:::

::: solution exr:sset-divisors
1. Map a divisor of $N$ to the set of its prime factors. This is a bijection from the divisors to the subsets of a set with $n$ elements, and $c$ divides $d$ exactly if the set of $c$ is a subset of the set of $d$. By @thm:sset-sperner the largest size is $\binom{n}{\lfloor n/2 \rfloor}$.
2. Six chains are
$$ \begin{aligned} & 1, 2, 4, 8, 24, 72, 360; & & 5, 10, 20, 40, 120; & & 3, 6, 12, 36, 180; \\ & 15, 30, 60; & & 9, 18, 90; & & 45 . \end{aligned} $$
They have $7 + 5 + 5 + 3 + 3 + 1 = 24$ members, so they contain each divisor once. A free set has at most one member in each chain, so at most 6 members. The divisors with exactly three prime factors, counted with multiplicity, are $8, 12, 18, 20, 30, 45$. If one of two different numbers divides the other one, it has fewer prime factors. So these 6 numbers form a free set, and the largest size is 6.
:::

::: solution exr:sset-half
Two $k$-sets in $[2k]$ are disjoint exactly if they are complements of each other. So the $\binom{2k}{k}$ sets form $\frac{1}{2} \binom{2k}{k} = \binom{2k-1}{k-1}$ couples of complements, and a family of $k$-sets is intersecting exactly if it contains at most one set of each couple. A family of the largest size contains exactly one set of each couple. There are two independent choices for each couple, so there are $2^{\binom{2k-1}{k-1}}$ families.

The stars of the $2k$ elements are different, so $2k$ of the families are stars. For $k = 2$ we get $2^3 = 8$ families with 4 stars, and for $k = 3$ we get $2^{10} = 1024$ families with 6 stars, as in the table.
:::

::: solution exr:sset-any-size
1. The $2^n$ subsets form $2^{n-1}$ couples of complements. Complements are disjoint, so $\mathcal{F}$ contains at most one set of each couple.
2. Suppose that neither $A$ nor $B = [n] \setminus A$ is in $\mathcal{F}$. First let both be nonempty. Since $A$ cannot be added, there is a member $C$ with $C \cap A = \emptyset$, so $C \subseteq B$. In the same way there is a member $D \subseteq A$. Then $C \cap D = \emptyset$, a contradiction. Now let $A = \emptyset$ and $B = [n]$. The set $[n]$ meets every nonempty set, so it could be added, a contradiction. So $\mathcal{F}$ contains one set of each couple.
3. The triangle $12, 13, 23$ has 3 members. A pair $\{x, y\}$ that is not in the triangle has at most one element in $\{1, 2, 3\}$. So it is disjoint from one of the three pairs of the triangle, and it cannot be added. But the star has 4 members. The proof of Part 2 fails because the complement of a 2-set in $[5]$ is not a 2-set.
:::

::: solution exr:sset-two-families
1. If $A \in \mathcal{A}$, then $[n] \setminus A \notin \mathcal{B}$, since these sets are disjoint. So the $\lvert \mathcal{A} \rvert$ complements of the members of $\mathcal{A}$ are not in $\mathcal{B}$. This gives $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert \le 2^n$. The product of two nonnegative numbers is at most the square of half of their sum, so it is at most $(2^{n-1})^2 = 4^{n-1}$.
2. Suppose that $\lvert \mathcal{A} \rvert \ge \binom{n-1}{k-1}$. We show that $\lvert \mathcal{B} \rvert \le \binom{n-1}{k-1}$, and this is enough. The complements of the members of $\mathcal{A}$ are at least $\binom{n-1}{n-k}$ sets of size $n - k$. We take the shadow $n - 2k$ times. By @cor:sset-lovasz-form with $x = n - 1$ there are at least $\binom{n-1}{k}$ sets of size $k$ that lie in the complement of a member of $\mathcal{A}$. None of them is in $\mathcal{B}$. So $\lvert \mathcal{B} \rvert \le \binom{n}{k} - \binom{n-1}{k} = \binom{n-1}{k-1}$.
:::

::: solution exr:sset-seven-pairs
1. A graph on 4 vertices has at most 6 edges, so 7 edges need 5 vertices, and 5 are enough. The cascade is $7 = \binom{4}{2} + \binom{1}{1}$, so $\partial_2(7) = 4 + 1 = 5$.
2. These are the graphs with 7 edges on 5 vertices. No vertex can be isolated, since 7 edges do not fit on 4 vertices. The complement in $K_5$ has 3 edges. A graph with 3 edges on 5 vertices is a triangle, a star with 3 edges, a path with 3 edges, or a path with 2 edges and a separate edge. So there are 4 graphs.
3. The triangles form a family of triples, and the shadow of this family is a set of edges. Since $\partial_3(5) = 8 > 7$, there are at most 4 triangles. The graph $K_4$ with one more edge has 4 triangles and 7 edges.
:::

::: solution exr:sset-cube-equality
Take a direction $x \in [n]$. Let $a \ge b$ be the numbers of members of $\mathcal{A}$ on the two sides, without $x$ and with $x$ or the other way around. The proof of @thm:sset-edge-isoperimetry works for each direction, so equality gives $g(b) = 0$. The function $g$ is strictly concave between 0 and $a$, so it is positive between these two points. So $b = 0$ or $b = a$.

If $b = a$, equality also says that there are $b$ edges in the direction $x$. So for each vertex of $\mathcal{A}$ the neighbor in the direction $x$ is also in $\mathcal{A}$.

Let $Z$ be the set of the directions with $b = a$. For $x \notin Z$ all members contain $x$, or no member contains $x$. For $x \in Z$ we can add or remove $x$ in each member and stay in $\mathcal{A}$. Let $B$ be the set of the elements $x \notin Z$ that lie in all members, and let $C = B \cup Z$. Each member $A$ satisfies $B \subseteq A \subseteq C$. From one member we reach all sets between $B$ and $C$ by changes at elements of $Z$.
:::

::: solution exr:sset-shatters-nothing
1. A family shatters $\{x\}$ exactly if some member contains $x$ and some member does not. If two members are different, they differ in some $x$, and $\{x\}$ is shattered. So the families are the empty family and the families with one member. This agrees with @eq:sset-sauer for $d = 1$.
2. A nonempty subset that an interval cuts out consists of points in a row. It is given by its first and its last point, so there are $n + \binom{n}{2}$ of them. With the empty set the number is $1 + n + \binom{n}{2}$. For three points an interval that contains the two outer points contains the middle one, so no set of 3 points is shattered. The number is equal to the sum in @eq:sset-sauer for $d = 3$. So the family of the intervals has the largest possible size.
:::

::: solution exr:sset-no-long-chain
1. The members on one maximal chain are ordered by inclusion, so there are at most $k$ of them. We count the pairs of a maximal chain and a member on it: $\sum_{F} \lvert F \rvert! \, (n - \lvert F \rvert)! \le k \cdot n!$. We divide by $n!$.
2. Let $M_1 \ge M_2 \ge \dots \ge M_{n+1}$ be the binomial coefficients $\binom{n}{i}$ in decreasing order, and let $x_i$ be the number of members in the level of size $M_i$. So $0 \le x_i \le M_i$ and $\sum_i x_i / M_i \le k$. Then
$$ \sum_{i} x_i - \sum_{i \le k} M_i = \sum_{i > k} x_i - \sum_{i \le k} (M_i - x_i) \le M_k \left( \sum_{i > k} \frac{x_i}{M_i} - \sum_{i \le k} \frac{M_i - x_i}{M_i} \right) = M_k \left( \sum_i \frac{x_i}{M_i} - k \right) \le 0 . $$
Here we used $M_i \le M_k$ for $i > k$ and $M_i \ge M_k$ for $i \le k$. The union of the $k$ largest levels has this size, and a chain of different sets has at most one member in each level.
3. Let $\mathcal{F}$ be the family of the sets $S$ whose sum lies in $[a, a + k)$. If $F_0 \subset F_1 \subset \dots \subset F_k$ are different members, each step adds at least 1 to the sum. So the sums of $F_0$ and $F_k$ differ by at least $k$, and they are not both in the interval. Now use Part 2.
:::

::: solution exr:sset-lovasz-steps
1. We use induction on $j$. For $j = 1$ this is @cor:sset-lovasz-form. Let $j \ge 2$ and $r = k - j + 1 \ge 1$. By induction $\lvert \partial^{j-1} \mathcal{F} \rvert \ge \binom{x}{r}$, and this family has $\binom{y}{r}$ members for some $y \ge x \ge r$. Its shadow is $\partial^j \mathcal{F}$, and it has at least $\binom{y}{r-1} \ge \binom{x}{r-1} = \binom{x}{k-j}$ members.
2. For $r = 2$ there is nothing to show. Let $r \ge 3$, and suppose that there are more than $\binom{x}{r}$ complete subgraphs with $r$ vertices. Since $x \ge r$, their number is $\binom{y}{r}$ with $y > x$. By Part 1 with $j = r - 2$, at least $\binom{y}{2} > \binom{x}{2}$ pairs lie in one of them. All these pairs are edges, a contradiction.
3. $\binom{x}{2} = 100$ gives $x = \frac{1}{2}(1 + \sqrt{801}) \approx 14.651$, and $\binom{x}{3} \approx 421.7$. So there are at most 421 triangles. For the exact bound, 100 edges are $\binom{14}{2} + \binom{9}{1}$. The number $m = \binom{14}{3} + \binom{9}{2} = 364 + 36 = 400$ has $\partial_3(m) = 91 + 9 = 100$. The next number is $401 = \binom{14}{3} + \binom{9}{2} + \binom{1}{1}$, and $\partial_3(401) = 101$. So a graph with 100 edges has at most 400 triangles.
:::

::: solution exr:sset-ekr-ratio
1. Let $c_j = \binom{n-k-j}{k-j}$. By the rule of Pascal $c_j = \binom{n-k-j-1}{k-j} + c_{j+1} \ge c_{j+1}$ for $j < k$. The negative eigenvalues are $-c_j$ with odd $j$, so the smallest one is $-c_1 = -\binom{n-k-1}{k-1}$.
2. An intersecting family is an [[independent-set|independent set]] of the Kneser graph. The graph has $N = \binom{n}{k}$ vertices, and each has $c_0 = \binom{n-k}{k} = \frac{n-k}{k} c_1$ neighbors. The ratio bound gives
$$ \lvert \mathcal{F} \rvert \le N \cdot \frac{c_1}{c_0 + c_1} = \binom{n}{k} \cdot \frac{1}{\frac{n-k}{k} + 1} = \frac{k}{n} \binom{n}{k} = \binom{n-1}{k-1} . $$
3. The sum of $f$ over the neighbors of $S$ is the sum of $f(T)$ over the $k$-sets $T$ in the complement of $S$. Each $x \notin S$ lies in $\binom{n-k-1}{k-1}$ of them. So the sum is
$$ \binom{n-k-1}{k-1} \sum_{x \notin S} a_x = - \binom{n-k-1}{k-1} f(S) , $$
since all $a_x$ together have the sum 0. It remains to show that $f \ne 0$. If $f = 0$, then an exchange of $x \in S$ and $y \notin S$ shows $a_x = a_y$ for all $x \neq y$. Then all $a_x$ are equal, and the sum 0 makes them 0.
:::

::: solution exr:sset-complexes
1. Let $\mathcal{K}$ be such a complex, and let $\mathcal{K}_i$ be the family of its members with $i$ elements. Since $\mathcal{K}$ is a down-set, $\partial \mathcal{K}_{i+1} \subseteq \mathcal{K}_i$. So $\partial_{i+1}(f_{i+1}) \le f_i$ by @thm:sset-kruskal-katona. Now let the inequalities hold. Let $\mathcal{K}$ consist of $\emptyset$ and, for each $i \le r$, the first $f_i$ sets of size $i$ in colex order. By @prop:sset-first-sets the shadow of the first $f_{i+1}$ sets consists of the first $\partial_{i+1}(f_{i+1})$ sets of size $i$. These are in $\mathcal{K}$. So $\mathcal{K}$ is a down-set, and it lies in $\mathcal{P}([n])$ for a large $n$.
2. The first one exists. We have $\partial_4(2) = \binom{4}{3} + \binom{3}{2} = 7$, $\partial_3(7) = 9$ by @ex:sset-seven-triples, and $9 = \binom{4}{2} + \binom{3}{1}$ gives $\partial_2(9) = 4 + 1 = 5$. The second one does not exist: $8 = \binom{4}{3} + \binom{3}{2} + \binom{1}{1}$ gives $\partial_3(8) = 6 + 3 + 1 = 10 > 9$.
:::

::: solution exr:sset-kk-equality
We write $\binom{A}{k}$ for the family of all $k$-sets in a set $A$. If $\mathcal{F}$ is extremal, then $S_{ij}(\mathcal{F})$ is extremal too, because its shadow is not larger. We often use *exchange paths*: any two $r$-sets in $A$ are joined by a sequence of $r$-sets in $A$ in which neighbors differ by one exchange.

*Parts 1 and 2.* Let $m = \binom{a}{k} - e$ with $e \in \{0, 1\}$, where $a \ge k$ for $e = 0$ and $a > k$ for $e = 1$. We show that each extremal family $\mathcal{F}$ is $\binom{A}{k}$ without $e$ of its members, for a set $A$ with $a$ elements. This proves both parts, since all such families are equal up to names. We have $\partial_k(m) = \binom{a}{k-1}$. For $e = 1$ this holds because the first $m$ sets are $\binom{[a]}{k}$ without the last set, and each $(k-1)$-set in $[a]$ lies in at least two $k$-sets in $[a]$. We use induction on $k$. For $k = 1$ and $e = 0$ the statement is clear, and we need only this case for the start.

*Stable families.* Let $\mathcal{F}$ be extremal and stable under all $S_{1j}$. For the first $m$ sets, $\lvert \mathcal{I}_1 \rvert = \binom{a-1}{k-1}$, because the set that is missing for $e = 1$ does not contain 1. By the proof of @thm:sset-kruskal-katona we are in Case 1, and all inequalities there are equalities. So $\lvert \mathcal{F}_1 \rvert = \binom{a-1}{k-1}$ and $\lvert \partial \mathcal{F}_1 \rvert = \binom{a-1}{k-2}$. By induction $\mathcal{F}_1 = \binom{B}{k-1}$ for a set $B$ with $a - 1$ elements. Since $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$, all members of $\mathcal{F}_0$ lie in $B$. Their number is $\binom{a-1}{k} - e$. So $\mathcal{F}$ is $\binom{B \cup \{1\}}{k}$ without $e$ members.

*One shift back.* Shifts $S_{1j}$ lead from each extremal family to a stable one. So it is enough to show: if $\mathcal{F}$ is extremal and $\mathcal{G} = S_{ij}(\mathcal{F})$ is $\binom{A}{k}$ without $e$ members, then $\mathcal{F}$ has this form too. We use @eq:sset-shift-rule.

If $A$ contains none of $i, j$, then $\mathcal{F} = \mathcal{G}$. Suppose that $j \in A$ and $i \notin A$. Some member of $\mathcal{G}$ contains $j$: for $e = 1$ there are $\binom{a-1}{k-1} \ge 2$ sets with $j$ in $\binom{A}{k}$. Then the set with $i$ in place of $j$ is also in $\mathcal{G}$, but it does not lie in $A$, a contradiction. If $i, j \in A$, then $\mathcal{F}$ and $\mathcal{G}$ have the same number of sets in each pair $\{X, X^*\}$. All sets $X$ and $X^*$ with $X \in \mathcal{G}$ lie in $A$. So $\mathcal{F} \subseteq \binom{A}{k}$, and $e$ sets are missing.

Now let $i \in A$, $j \notin A$ and $A' = A \setminus \{i\}$. No member of $\mathcal{G}$ contains $j$. So for each $R$ with $R \cup \{i\} \in \mathcal{G}$, exactly one of $R \cup \{i\}$ and $R \cup \{j\}$ is in $\mathcal{F}$. Let $\mathcal{P}_i$ and $\mathcal{P}_j$ be the families of the sets $R$ of the first and the second kind. Then $\mathcal{P}_i \cup \mathcal{P}_j$ is $\binom{A'}{k-1}$ without at most $e$ sets. We count $\partial \mathcal{F}$.

- The sets without $i$ and $j$ are all of $\binom{A'}{k-1}$. A set $R \in \mathcal{P}_i \cup \mathcal{P}_j$ is in the shadow. If $R$ is the missing set, then $e = 1$, and all sets in $\binom{A'}{k}$ are members of $\mathcal{F}$. Since $a - 1 \ge k$, one of them contains $R$.
- The sets with $i$ come from $\partial \mathcal{P}_i$, and the sets with $j$ come from $\partial \mathcal{P}_j$.

So $\binom{a}{k-1} = \binom{a-1}{k-1} + \lvert \partial \mathcal{P}_i \rvert + \lvert \partial \mathcal{P}_j \rvert$, and $\lvert \partial \mathcal{P}_i \rvert + \lvert \partial \mathcal{P}_j \rvert = \binom{a-1}{k-2}$. But each $(k-2)$-set in $A'$ is in $\partial \mathcal{P}_i \cup \partial \mathcal{P}_j$. For $e = 1$ this holds because it lies in at least two $(k-1)$-sets in $A'$. So $\partial \mathcal{P}_i$ and $\partial \mathcal{P}_j$ are disjoint.

Suppose that $\mathcal{P}_i$ and $\mathcal{P}_j$ are both nonempty. Take an exchange path in $\binom{A'}{k-1}$ from a set in $\mathcal{P}_i$ to a set in $\mathcal{P}_j$, without repetition. We can avoid the missing set $R_0$: if $R_0$ stands between $(R_0 \setminus \{x\}) \cup \{y\}$ and $(R_0 \setminus \{x'\}) \cup \{y'\}$, we replace it by $(R_0 \setminus \{x\}) \cup \{y'\}$. This set is equal to one of the two or differs from each by one exchange. So there are neighbors $R \in \mathcal{P}_i$ and $R' \in \mathcal{P}_j$ on the path. The set $R \cap R'$ has $k - 2$ elements and lies in both shadows, a contradiction.

So one of the families is empty, and $\mathcal{F}$ is $\binom{A}{k}$ or $\binom{A' \cup \{j\}}{k}$ without $e$ members.

*Part 3.* We have $\binom{a_2}{2} + a_1 + q = \binom{a_2}{2} + a_2 = \binom{a_2 + 1}{2}$. So the last two terms of the cascade of $m$ become one term $\binom{a_2+1}{2}$. This term gives $a_2 + 1$ sets of the shadow, and the two old terms gave $\binom{a_2}{1} + \binom{a_1}{0} = a_2 + 1$. If $a_2 + 1 = a_3$, we join $\binom{a_3}{3} + \binom{a_3}{2} = \binom{a_3 + 1}{3}$ in the same way, and the sum for the shadow does not change, by the rule of Pascal. We continue until we have a cascade. So $\partial_k(m + q) = \partial_k(m)$.

*Part 4.* Let $\mathcal{U}$ be the family of the first $m + q$ sets. Each family of $m$ members of $\mathcal{U}$ has a shadow of at most $\partial_k(m)$ sets, so it is extremal. Suppose that $m$ is rigid. For a family $\mathcal{W}$ let $d_{\mathcal{W}}(x)$ be the number of members that contain $x$. Take any $m + 1$ members of $\mathcal{U}$ as the family $\mathcal{W}$. For $F \in \mathcal{W}$ the families $\mathcal{W} \setminus \{F\}$ are equal up to names. So the sum of the squares of their degrees is the same for each $F$. This sum is
$$ \sum_x d_{\mathcal{W}}(x)^2 - 2 \sum_{x \in F} d_{\mathcal{W}}(x) + k . $$
So $\sum_{x \in F} d_{\mathcal{W}}(x)$ is the same for all $F \in \mathcal{W}$.

*The case $q \ge 2$.* Here $a_2 \ge a_1 + 2 \ge 3$, and then $a_i \ge i + 1$ for $2 \le i \le k$. Let $w = a_k + 1 \ge k + 2$. Then $\mathcal{U}$ contains all $k$-sets in $[k+1]$ and the set $F' = [k-1] \cup \{w\}$. Let $F = [k]$, $E_1 = [k+1] \setminus \{1\}$ and $E_2 = [k+1] \setminus \{k\}$. We choose $\mathcal{W}$ such that it contains $F$, $F'$ and $E_2$ but not $E_1$. This is possible, since $m + 1 \ge 3$ and $q - 1 \ge 1$ sets are left out. Let $\mathcal{W}'$ be the same family with $E_1$ in place of $E_2$. The difference
$$ \sum_{x \in F} d_{\mathcal{W}}(x) - \sum_{x \in F'} d_{\mathcal{W}}(x) = d_{\mathcal{W}}(k) - d_{\mathcal{W}}(w) $$
is 0, and it is 0 for $\mathcal{W}'$ too. But $E_1$ contains $k$ and not $w$, and $E_2$ contains none of them. So the two differences are not equal, a contradiction.

*The case $q = 1$.* Here $\mathcal{W} = \mathcal{U}$, and we write $d$ for its degrees. Let $x < y$, $y \in F \in \mathcal{U}$ and $x \notin F$. Then $(F \setminus \{y\}) \cup \{x\}$ comes earlier in colex order, so it is in $\mathcal{U}$, and the constant sum gives $d(x) = d(y)$. Let $v = a_k + 1$ be the largest element that occurs.

If $v = k + 1$, then $a_i = i$ for all $i$, and $m = k = \binom{k+1}{k} - 1$. This is the form of Part 2. So $v \ge k + 2$, and all $k$-sets in $[k+1]$ are in $\mathcal{U}$. The set $[k-1] \cup \{v\}$ is in $\mathcal{U}$, so $d(x) = d(v)$ for $k \le x < v$. For $x < k$ the set $[k+1] \setminus \{x\}$ gives $d(x) = d(k+1) = d(v)$. So all degrees on $[v]$ are equal.

The map $F \mapsto (F \setminus \{v\}) \cup \{1\}$ sends the members with $v$ and without 1 to members with 1 and without $v$, and it is injective. Since $d(1) = d(v)$, there are equally many of both kinds, so the map is a bijection. The set $\{1\} \cup \{v-k+1, \dots, v-1\}$ lies in $[v-1]$, so it is in $\mathcal{U}$. Its preimage is $\{v-k+1, \dots, v\}$, the last $k$-set in $[v]$. So $\mathcal{U} = \binom{[v]}{k}$ and $m = \binom{v}{k} - 1$. This is the form of Part 2, a contradiction.

So a number with $s = 1$ is rigid only if it has the form in Part 2. The numbers with $s \ge 2$ are not treated here, except those in Part 1. The paper of Mörs has a necessary and sufficient condition for all $m$. We have listed all extremal families of triples in $[6]$ with a computer, for $1 \le m \le 20$. In this range all families of the same size are equal up to names whenever $s \ge 2$.
:::

::: solution exr:sset-count-families
1. The function `MaximalIntersecting(6, 3, 10, visit)` visits 1024 families. This is $2^{10}$, as @exr:sset-half says.
2. There are 13 types. We take one family, apply all 720 permutations of $[6]$ to it, remove the results from the list, and repeat. The numbers of families of the types are
$$ 6, \; 6, \; 12, \; 20, \; 20, \; 60, \; 60, \; 90, \; 90, \; 120, \; 180, \; 180, \; 180 , $$
with the sum 1024. The two types with 6 families are the stars and the families of all triples in a set with 5 elements. In each of them one element has a special role, and all permutations of the other five elements keep the family.
3. There are 12 families in which each element lies in exactly 5 triples. Such a family is kept by $720/12 = 60$ permutations. One example is $123, 125, 134, 146, 156, 236, 245, 246, 345, 356$.
:::

::: solution exr:sset-lean-sperner
In Mathlib the theorem says that the size is at most $\binom{c}{\lfloor c/2 \rfloor}$, where $c$ is the size of the type. For the type `Fin 4` this is $\binom{4}{2} = 6$. For Part 2 we take all sets with two elements. If $A \subseteq B$ and both have two elements, then $A = B$.

```lean
import Mathlib.Combinatorics.SetFamily.LYM

open Finset

theorem four_le (F : Finset (Finset (Fin 4)))
    (hF : IsAntichain (· ⊆ ·) (F : Set (Finset (Fin 4)))) : #F ≤ 6 := by
  have h := hF.sperner
  simp only [Fintype.card_fin] at h
  exact h.trans (by decide)

theorem four_sharp : ∃ F : Finset (Finset (Fin 4)),
    IsAntichain (· ⊆ ·) (F : Set (Finset (Fin 4))) ∧ #F = 6 := by
  refine ⟨powersetCard 2 univ, ?_, by decide⟩
  intro A hA B hB hne hsub
  simp only [mem_coe, mem_powersetCard] at hA hB
  exact hne (eq_of_subset_of_card_le hsub (by rw [hA.2, hB.2]))
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
