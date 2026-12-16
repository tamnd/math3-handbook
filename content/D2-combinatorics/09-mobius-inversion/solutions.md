---
title: Solutions
---

## Check yourself

::: answer chk:mob-posets
1. $360 = 2^3 \cdot 3^2 \cdot 5$, so $D_{360} \cong C_3 \times C_2 \times C_1$ and a maximal chain has length $3 + 2 + 1 = 6$. Each one multiplies by the primes $2, 2, 2, 3, 3, 5$ in some order, so there are $6!/(3! \, 2! \, 1!) = 60$.
2. $\{2, 3, 5\}$ is an antichain. The chains $1 \mid 2 \mid 6 \mid 30$, $3 \mid 15$ and $5 \mid 10$ cover $D_{30}$, and an antichain meets each chain at most once, so it has at most 3 elements.
3. $[2, 24] = \{2, 4, 6, 8, 12, 24\}$. The map $d \mapsto d/2$ sends it onto $D_{12}$. So its Hasse diagram has the lines $2$ to $4$, $2$ to $6$, $4$ to $8$, $4$ to $12$, $6$ to $12$, $8$ to $24$ and $12$ to $24$.
:::

::: answer chk:mob-lattices
1. $12 \vee 18 = 36$ and $12 \wedge 18 = 6$. The interval $[2, 36]$ is $\{2, 4, 6, 12, 18, 36\}$.
2. The blocks of the meet are the nonempty intersections, $\{1\}, \{2\}, \{3\}, \{4\}$, so the meet is $\hat{0}$. In the join, 1 is joined to 2, 3 to 4 and 1 to 3, so the join is $\hat{1}$.
3. $\sigma$ has 3 blocks, so $[\sigma, \hat{1}] \cong \Pi_3$ by @prop:mob-partition-intervals, and there are 5 such $\tau$.
:::

::: answer chk:mob-incidence
1. $\zeta^2(1, 12) = 6$, the number of divisors of 12. $(\zeta - \delta)^2(1, 12) = 4$, for the chains $1 < d < 12$ with $d = 2, 3, 4, 6$.
2. A multichain is $0 \le u_1 \le \dots \le u_{k-1} \le n$, a multiset of size $k - 1$ from $n + 1$ values. So $\zeta^k(0, n) = \binom{n + k - 1}{k - 1}$.
3. $(\zeta f)(i, j) = \sum_{i \le u \le j} f(u, j)$. For $j > i$ only $u = j$ and $u = j - 1$ give terms that are not 0, and they are $1 - 1 = 0$. For $j = i$ the sum is 1.
:::

::: answer chk:mob-mobius
1. The atoms get $-1$, and $\mu(\hat{0}, \hat{1}) = -(1 - 3) = 2$.
2. By the product theorem, $\mu = (-1)^3 = -1$. This is $(-1)^{\lvert T \setminus S \rvert}$ for $S = \varnothing$ and $T = \{1, 2, 3\}$.
3. $f(\{1, 2, 3\}) = \sum_{K} (-1)^{3 - \lvert K \rvert} 2^{\lvert K \rvert} = (2 - 1)^3 = 1$. Indeed $g(J) = 2^{\lvert J \rvert}$ is the sum of $f \equiv 1$ over the subsets of $J$.
:::

::: answer chk:mob-computing
1. $360/4 = 90 = 2 \cdot 3^2 \cdot 5$, so $\mu(4, 360) = 0$. $105/3 = 35 = 5 \cdot 7$, so $\mu(3, 105) = 1$.
2. $k = 3$, so $\mu(U, W) = (-1)^3 3^3 = -27$.
3. $\sigma$ has 3 blocks, so $\mu(\sigma, \hat{1}) = (-1)^2 2! = 2$. The blocks of sizes $2, 1, 3$ give $\mu(\hat{0}, \sigma) = (-1)(1)(2) = -2$.
:::

::: answer chk:mob-hall
1. $c_1 = 1$ and $c_2 = 3$, one for each partition with one pair. So $-1 + 3 = 2 = (-1)^2 2!$.
2. $00001$, $00011$, $00101$, $00111$, $01011$, $01111$. There are 6, and @eq:mob-lyndon gives $(32 - 2)/5 = 6$.
3. $I_4 = (81 - 9)/4 = 18$.
:::

## Exercises

::: solution exr:mob-hasse-small
1. Both are cubes. The map that sends a subset $S$ of $\{1, 2, 3\}$ to the product of the primes $2, 3, 5$ with the indices in $S$ is an isomorphism $B_3 \to D_{30}$.
2. The intervals $[1, 6] = \{1, 2, 3, 6\}$ and $[2, 12] = \{2, 4, 6, 12\}$. Both are squares, not chains.
3. $\{2, 3\}$, $\{3, 4\}$ and $\{4, 6\}$.
:::

::: solution exr:mob-mu-small
1. $\mu(\hat{0}, a) = \mu(\hat{0}, b) = -1$, $\mu(\hat{0}, c) = \mu(\hat{0}, d) = -(1 - 2) = 1$, and $\mu(\hat{0}, \hat{1}) = -(1 - 2 + 2) = -1$.
2. $\mu(\hat{0}, a) = -1$, $\mu(\hat{0}, b) = -(1 - 1) = 0$, $\mu(\hat{0}, c) = -1$ and $\mu(\hat{0}, \hat{1}) = -(1 - 1 + 0 - 1) = 1$.
3. In part 1, $c_1 = 1$, $c_2 = 4$ and $c_3 = 4$, so $-1 + 4 - 4 = -1$. In part 2, $c_1 = 1$, $c_2 = 3$ and $c_3 = 1$, so $-1 + 3 - 1 = 1$.
:::

::: solution exr:mob-d36
1. $D_{36} \cong C_2 \times C_2$ has $1, 2, 3, 2, 1$ elements of ranks $0$ to $4$.
2. The values at $1, 2, 3, 4, 6, 9, 12, 18, 36$ are $1, -1, -1, 0, 1, 0, 0, 0, 0$. Their sum is 0.
3. $d \mapsto d/2$ maps $[2, 36]$ onto $D_{18}$. So $\mu(2, 36) = \mu(18) = 0$.
:::

::: solution exr:mob-pi4
1. Rank $k$ holds the partitions into $4 - k$ blocks, and $S(4, 4), S(4, 3), S(4, 2), S(4, 1)$ are $1, 6, 7, 1$.
2. A pair gives $-1$, a block of three $2$, two pairs $(-1)^2 = 1$, and $\hat{1}$ gives $-3! = -6$. The rank sums are $1$, $-6$, $4 \cdot 2 + 3 \cdot 1 = 11$ and $-6$. They are $c(4, 4)$, $-c(4, 3)$, $c(4, 2)$ and $-c(4, 1)$.
3. The program gives $24$ for $n = 5$ and $-120$ for $n = 6$, which are $(-1)^4 4!$ and $(-1)^5 5!$.
:::

::: solution exr:mob-mirsky
1. A longest chain ending at $s$, followed by $t$, is a chain ending at $t$ with one more element.
2. By part 1, two elements with the same value of $h$ are not comparable, so each set is an antichain. The values of $h$ lie in $1, \dots, k$, so the $k$ sets cover $P$. A chain with $k$ elements meets each antichain at most once, so it needs $k$ different antichains.
3. If no chain has $m + 1$ elements, then $k \le m$, and $P$ is covered by at most $m$ antichains. One of them has at least $(mn + 1)/m > n$ elements.
:::

::: solution exr:mob-chains-product
1. By @thm:mob-product, the value is the product of the values on the two chains. It is 1 if $(i', j') = (i, j)$ or $(i + 1, j + 1)$, it is $-1$ if $(i', j')$ is $(i + 1, j)$ or $(i, j + 1)$, and 0 otherwise.
2. A maximal chain goes from $(0, 0)$ to $(a, b)$ by steps that each add 1 to one coordinate, so it is a lattice path. There are $\binom{a + b}{a}$.
3. In the same way, a maximal chain of $C_{a_1} \times \dots \times C_{a_r}$ is a word with $a_i$ letters $i$. There are $(a_1 + \dots + a_r)!/(a_1! \cdots a_r!)$.
:::

::: solution exr:mob-ie-exactly
1. The number is $\sum_{\lvert J \rvert = k} f(J) = \sum_{\lvert J \rvert = k} \sum_{K \supseteq J} (-1)^{\lvert K \rvert - k} \lvert A_K \rvert$. A set $K$ of size $j$ contains $\binom{j}{k}$ sets $J$ of size $k$, so the sum is $\sum_j (-1)^{j-k} \binom{j}{k} S_j$.
2. Let $A_i$ be the permutations that fix $i$. Then $S_j = \binom{5}{j} (5 - j)! = 120/j!$. The sum is $60 - 3 \cdot 20 + 6 \cdot 5 - 10 \cdot 1 = 20$, which is $\binom{5}{2} D_3 = 10 \cdot 2$.
:::

::: solution exr:mob-totient
1. $\varphi(360) = 360 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 96$.
2. $\mu(d)^2$ is 1 for the squarefree divisors and 0 for the others. The squarefree divisors are the products of the subsets of the $r$ primes, and there are $2^r$.
3. The divisors of $p^a$ with $\mu \ne 0$ are $1$ and $p$, so $g(p^a) = 1 - \varphi(p) = 2 - p$. If $\gcd(m, n) = 1$, each divisor of $mn$ is $d e$ with $d \mid m$, $e \mid n$, in one way, and $\mu(de) \varphi(de) = \mu(d) \varphi(d) \, \mu(e) \varphi(e)$. So the sum splits as a product.
:::

::: solution exr:mob-lyndon-six
1. $000001$, $000011$, $000101$, $000111$, $001011$, $001101$, $001111$, $010111$, $011111$.
2. $011 \cdot 01 \cdot 0011 \cdot 001011 \cdot 0$. The factors are Lyndon words, and they decrease in the dictionary order.
3. The counts for $n = 1, \dots, 8$ are $3, 3, 8, 18, 48, 116, 312, 810$, as @eq:mob-lyndon gives.
:::

::: solution exr:mob-zeta-chains
1. $2 \delta - \zeta = \delta - \eta$ has 1 on the diagonal, so it is invertible by @thm:mob-incidence-inverse. On $[s, t]$ the powers $\eta^i$ vanish for $i > \ell$, and $(\delta - \eta) \sum_{i=0}^{\ell} \eta^i = \delta - \eta^{\ell + 1}$. So the inverse is $\sum_i \eta^i$ on $[s, t]$, and its value at $(s, t)$ is $\sum_i c_i$, the number of all chains.
2. A chain of length $i$ from $\varnothing$ to $[n]$ adds the elements in $i$ nonempty groups, in order. This is an ordered set partition of $[n]$, and the total is the Fubini number $1, 1, 3, 13, 75, \dots$.
3. A chain from 0 to $n$ is a choice of its inner elements, a subset of $\{1, \dots, n - 1\}$, so there are $2^{n-1}$. By part 1 the number is $\sum_i \binom{n-1}{i-1} = 2^{n-1}$, since $\eta^i(0, n) = \binom{n-1}{i-1}$.
:::

::: hint exr:mob-partition-egf
In part 1 use @prop:mob-partition-intervals for $[\hat{0}, \sigma]$ and @thm:mob-product. In part 2, @eq:mob-recursion gives the sum of $\mu(\hat{0}, \sigma)$ over $\sigma \in \Pi_n$. It is 1 for $n = 1$ and 0 for $n \ge 2$. Take a product of weights $m_{\lvert B \rvert}$ over the blocks, and sum it over the set partitions of $[n]$. By the proof of the exponential formula with weights in place of counts, the result is $n!$ times the coefficient of $x^n$ in $\exp M(x)$.
:::

::: hint exr:mob-subspace-recursion
In part 1, the intervals $[\{\mathbf{0}\}, W]$ with $\dim W = j$ are copies of $L_j(p)$, and there are $\binom{k}{j}_p$ of them. In part 2 the factor $1 + q^0 x$ vanishes at $x = -1$. For the planes of $\mathbb{F}_2^4$ the sum is $\binom{4}{2}_2 \cdot 2 = 35 \cdot 2 = 70$.
:::

::: hint exr:mob-hall-fubini
In part 1 the numbers are $c_1 = 1$, $c_2 = 13$ and $c_3 = 18$, and $-1 + 13 - 18 = -6$. In part 2 the series of the ordered set partitions with $u$ marking the blocks is $1/(1 - u (\exp x - 1))$, and $u = -1$ gives $\exp(-x)$. In part 3 the answer is $m - 1$.
:::

::: hint exr:mob-forests
A graph with no edge between the blocks of $\sigma$ is a forest exactly when its part on each block is a forest. The forests whose components are the blocks of $\hat{1}$ are the trees. For $n = 4$ the sum is $38 - (4 \cdot 7 + 3 \cdot 4) + 2 \cdot 6 \cdot 2 - 6 = 16 = 4^2$.
:::

::: hint exr:mob-weisner
In part 1, write $\delta(x \vee a, \hat{1}) = \sum_{y \ge x \vee a} \mu(y, \hat{1})$, multiply by $\mu(\hat{0}, x)$ and sum over all $x$. Change the order: $y \ge x \vee a$ means $y \ge a$ and $y \ge x$, and $\sum_{x \le y} \mu(\hat{0}, x) = \delta(\hat{0}, y)$ is 0 for $y \ge a > \hat{0}$. In part 3 the $x$ with $x \wedge a = \hat{0}$ are $\hat{0}$ and the $n - 1$ pairs $\{i, n\}$, and $[\{i, n\}, \hat{1}] \cong \Pi_{n-1}$.
:::

::: hint exr:mob-hall-generators
In part 1 the tuples in $W^s$ are sorted by their span. Part 2 is @thm:mob-inversion-below with @thm:mob-subspace and @thm:qan-subspace-count. In part 3, the $k \times s$ matrix with the columns $\mathbf{v}_i$ has rank $k$, so its rows are independent in $\mathbb{F}_p^s$; use @eq:qan-independent. Both formulas give $42$. In part 4 sort the $k \in [n]$ by $\gcd(k, n)$, and invert from above in $D_n$.
:::

::: hint exr:mob-rota-chromatic
Follow the proof of @thm:mob-partition-lattice inside $L_G$. The maps constant on the blocks of $\sigma$ number $x^{\lvert \sigma \rvert}$, and the maps with $\kappa(h) = \hat{0}$ are the proper colourings. For the path, $L_G$ is $\hat{0}$, the partitions $\{1, 2\} \{3\}$ and $\{1\} \{2, 3\}$, and $\hat{1}$, with the values $1, -1, -1, 1$. The sum is $x^3 - 2 x^2 + x$.
:::

::: hint exr:mob-crapo
In $B_3$ the only complement of $\{1\}$ is $\{2, 3\}$, and the formula gives $1 \cdot (-1) = -1$. In part 2 the sum is empty. In part 3, a complement $y$ of $p$ needs $\operatorname{lcm}(p, y) = n$, so $p^2 \mid y$, and then $\gcd(p, y) = p$. In part 4 the complements of $\{1, 2\} \{3\}$ are the other two partitions with one pair, and the formula gives $1 + 1 = 2$.
:::
