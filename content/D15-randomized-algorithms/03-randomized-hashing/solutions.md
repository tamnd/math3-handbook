---
title: Solutions
---

## Check yourself

::: answer chk:hash-opening

1. The sum is $13 + 1 + 25 = 39 = 3 \cdot 13$, so $h(\mathtt{may}) = 0$. The word $\mathtt{yam}$ has the same letters and the same sum, so $h(\mathtt{yam}) = 0$ as well.
2. It needs $u\log_2 m = 2^{16} \cdot 8 = 524\,288$ bits.
3. If every cell received at most $n - 1$ keys of $U$, then $U$ would have at most $(n - 1)m < u$ keys. This is the pigeonhole principle.
:::

::: answer chk:hash-families

1. We need $a + b = 2$ and $3a + b = 6$ in $\mathbb{F}_7$. Subtracting gives $2a = 4$, so $a = 2$ and $b = 0$.
2. It has $q^k = 11^4 = 14\,641$ functions.
3. By the computation of @sec:hash-families, $\mathbb{P}(h(x) = c) = n_c/p$, and the numbers $n_c$ are not all equal, since the prime $p$ is not a multiple of $m$. So the values are not uniform on the $m$ cells, and the probabilities $\mathbb{P}(h(x) = c, h(y) = d)$ cannot all be $1/m^2$.
:::

::: answer chk:hash-fks

1. The first level gives $h(18) = 5$. The second level of the cell $5$ is $(3x \bmod 31) \bmod 4$, and $54 \equiv 23 \pmod{31}$, so the lookup reads slot $3$ of $T_5$.
2. Then $\sum_i b_i^2 = n^2$. Step 2 rejects it when $n^2 \ge 4n$, that is, for $n \ge 4$. For $n = 2$ and $n = 3$ it is accepted, since $4 < 8$ and $9 < 12$.
3. @thm:dst-universal needs $m < p$. The proof applies it with $m = n$ at the first level and with $m = b_i^2 \le n^2$ at the second level, and $p > n^2$ makes both possible.
:::

::: answer chk:hash-cuckoo-graph

1. Without $F$ the component of $D$ has the $5$ edges $A, \dots, E$ and the $5$ vertices $(1, 0)$, $(1, 1)$, $(2, 1)$, $(2, 2)$ and $(2, 3)$. With $F$ it has $6$ edges on the same $5$ vertices.
2. Let the cycle be $v_1 v_2 v_3 v_4 v_1$, and let the extra edge join $v_1$ to a new vertex $w$. Point the cycle edges to $v_2$, $v_3$, $v_4$ and $v_1$ in turn, and point the extra edge to $w$. Each vertex then receives exactly one edge.
3. The bounds are sums over all sizes $s$ of terms like $s^4 q^s$. Such a series converges only for $q < 1$. For $q \ge 1$ its terms do not even tend to $0$.
:::

::: answer chk:hash-cuckoo

1. The table $T_1$ holds $E$ in cell $0$ and $C$ in cell $1$. The table $T_2$ holds $A$ in cell $1$, $B$ in cell $2$ and $D$ in cell $3$.
2. Here $\log_{1.1} 11\,000 = \ln 11\,000/\ln 1.1 = 97.64$, so $\lceil 2 \cdot 97.64 \rceil = 196$ and $L = 3 \cdot 196 + 3 = 591$.
3. With the old order, the work after a rehash is the same as a new build of the same fixed sequence of keys with new functions. So the builds are independent and have the same law, and parts 2 and 3 apply to each of them.
:::

::: answer chk:hash-bloom

1. No. Each key of $S$ set its $k$ bits to $1$, and no bit returns to $0$.
2. Here $\mathbb{E}X = m(1 - \frac{1}{m})^{kn} = 16 \cdot (15/16)^9 = 8.95$.
3. For $k = 1$ part 1 gives $\rho = \mathbb{E}[1 - X/m] = 1 - \mathbb{E}X/m = 1 - p_0$, by linearity of expectation. The function $\varphi$ is affine, so Jensen's inequality is an equality.
:::

::: answer chk:hash-bloom-best

1. Here $c\ln 2 = 8.318$. The rate $(1 - e^{-k/12})^k$ is $0.0031424$ for $k = 8$ and $0.0031695$ for $k = 9$, so the best integer is $k = 8$.
2. About one half. The share of zeros is near $e^{-kn/m}$, and with $k = c\ln 2$ this is $e^{-\ln 2} = \frac{1}{2}$.
3. The proof uses only that the string $w$ fixes a set $Q(w)$ of accepted keys. Any rule of answering queries defines such a set, so the count applies to every rule.
:::

::: answer chk:hash-known

1. The order is $n^{-s-1} = (10^6)^{-4} = 10^{-24}$, up to a constant factor that the theorem does not give.
2. The cost of chaining depends only on pairs of keys: a lookup reads the keys that collide with it, one pair at a time. The cost of linear probing depends on runs, which many keys form together. Pairwise independence controls the first and not the second.
:::

## Exercises

::: solution exr:hash-zero-slope
By the proof of @prop:hash-affine, the pair $(g(x), g(y))$ is uniform on $\mathbb{F}_p^2$, where $g(t) = (at + b) \bmod p$. So
$$ \mathbb{P}(h(x) = h(y)) = \sum_{c=0}^{m-1} \mathbb{P}\bigl(g(x) \bmod m = c,\ g(y) \bmod m = c\bigr) = \sum_{c=0}^{m-1} \frac{n_c^2}{p^2} . $$
Each $n_c$ is at most $\lceil p/m \rceil$, and $\sum_c n_c = p$. Hence $\sum_c n_c^2 \le \lceil p/m \rceil \sum_c n_c = p\lceil p/m \rceil$, and the probability is at most $\lceil p/m \rceil/p < \frac{1}{m} + \frac{1}{p}$. For $p = 5$ and $m = 2$ the even residues $0, 2, 4$ give $n_0 = 3$, and $1, 3$ give $n_1 = 2$. The probability is $(9 + 4)/25 = \frac{13}{25} = 0.52$, larger than $\frac{1}{2}$ and below the bound $\frac{3}{5}$.
:::

::: solution exr:hash-months-affine

1. Since $13$ is prime and $a \not\equiv 0$, the map $t \mapsto (at + b) \bmod 13$ is a bijection of $\{0, \dots, 12\}$. Two residues are equal after the map exactly when they were equal before, so the $7$ pairs stay. The sums were reduced modulo $13$ before the random map, and this step is not injective on the keys. This is @pit:hash-key-map: the guarantees need distinct numbers in $\mathbb{F}_p$.
2. For $(2, 5)$ the cells are $0, 12, 0, 10, 5, 1, 8, 11, 0, 2, 8, 8$ from January to December. January, March and September share cell $0$, and July, November and December share cell $8$, which gives $6$ pairs. For $(17, 3)$ the cells are $9, 4, 1, 8, 11, 0, 11, 5, 3, 6, 12, 4$, with the $2$ pairs February and December, May and July. For $(50, 91)$ the cells are $6, 11, 10, 2, 8, 10, 2, 8, 1, 6, 5, 7$, with $4$ pairs.
3. The twelve sums are distinct numbers below $107$, and $2 \le 13 < 107$. By @thm:dst-universal each pair collides with probability at most $\frac{1}{13}$, so the expected number of pairs is at most $66/13 = 5.08$. A short program averages over all $106 \cdot 107$ pairs $(a, b)$ and finds the exact mean $4.516$.
:::

::: solution exr:hash-pairs
For each pair $\{x, y\}$ of keys of $S$, let $I_{xy}$ be the indicator of $h(x) = h(y)$. Strong universality gives
$$ \mathbb{P}(h(x) = h(y)) = \sum_{c=0}^{m-1} \mathbb{P}(h(x) = c,\ h(y) = c) = m \cdot \frac{1}{m^2} = \frac{1}{m} . $$
By linearity of expectation the number of colliding pairs has the mean $\binom{n}{2}/m$. For the family of @thm:dst-universal each pair collides with probability at most $\frac{1}{m}$, and the same sum gives at most $\binom{n}{2}/m$.
:::

::: solution exr:hash-bloom-small
Here $kn = 12$ and $p_0 = (15/16)^{12} = 0.46094$, so $(1 - p_0)^3 = 0.53906^3 = 0.1566$. Next, $e^{-12/16} = 0.47237$, so $(1 - e^{-0.75})^3 = 0.52763^3 = 0.1469$. Both are below the exact rate $0.1650$, and the approximation is the lower one. This is part 2 of @prop:hash-bloom-rate: $(1 - e^{-kn/m})^k \le (1 - p_0)^k < \rho$ for $k \ge 2$. The test `TestSolutions` checks the three numbers.
:::

::: solution exr:hash-bloom-delete
Take $m = 4$, $k = 2$ and the keys $x$ and $z$ with the values $\{1, 2\}$ and $\{2, 3\}$. Deleting $x$ sets the bits $1$ and $2$ to $0$. A query for $z$ then sees the bit $2$ equal to $0$, and it answers "no" although $z$ is still in the set.

For the counting filter, let the current set be a list of keys, with each inserted key added once and each deleted key removed once. We claim that the counter of each cell $c$ equals the number of pairs $(y, i)$ with $y$ in the current list and $h_i(y) = c$. This holds for the empty filter. An insertion of $y$ adds $1$ at each of its $k$ values, and so adds exactly its pairs. A deletion of a key in the list subtracts exactly its pairs. So the claim holds after every step, as long as no counter overflows. For a key $y$ of the current set, each of its values $h_i(y)$ has the pair $(y, i)$, so its counter is at least $1$, and the query answers "yes".
:::

::: solution exr:hash-strong-weak

1. For $x \ne y$, $\mathbb{P}(h(x) = h(y)) = \sum_c \mathbb{P}(h(x) = c, h(y) = c) = m \cdot \frac{1}{m^2} = \frac{1}{m}$.
2. For $x \ne y$, $ax + b = ay + b$ in $\mathbb{F}_p$ means $a(x - y) = 0$, so $a = 0$, which is excluded. So two keys never collide, and the family is universal. It is not strongly universal, since $\mathbb{P}(g(x) = c, g(y) = c) = 0 \ne 1/p^2$.
3. No. Every function then has $g(0) = 0$, so $\mathbb{P}(g(0) = 1, g(y) = d) = 0$ for all $y$ and $d$.
:::

::: solution exr:hash-not-three

1. From $g(x) = c$ and $g(y) = d$ we get $a = (c - d)(x - y)^{-1}$ and $b = c - ax$, as in the proof of @prop:hash-affine. So $g(z) = c + (c - d)(z - x)(x - y)^{-1}$ is determined. For $c = d = 0$ this forces $g(z) = 0$, so $\mathbb{P}(g(x) = 0, g(y) = 0, g(z) = 1) = 0$, while $3$-wise independence needs $p^{-3}$.
2. Fix distinct keys $x_1, \dots, x_k$. Each of the $m^k$ vectors $(c_1, \dots, c_k)$ has the probability $m^{-k} > 0$, so some member $h$ has $h(x_i) = c_i$ for all $i$. Different vectors need different members, so the family has at least $m^k$ members. The family of @prop:hash-polynomial has $q^k$ members with $m = q$, which is this least number.
:::

::: solution exr:hash-fks-double
The first level does not change, so $\sum_i b_i^2 < 4n$. For $b_i \ge 2$ we have $2 \le 2b_i^2 \le 2n^2 < p$, so @thm:dst-universal applies with $m = 2b_i^2$. The expected number of colliding pairs in the cell is
$$ \mathbb{E}D \le \binom{b_i}{2}\frac{1}{2b_i^2} = \frac{b_i - 1}{4b_i} < \frac{1}{4} , $$
so by Markov's inequality a try succeeds with probability greater than $\frac{3}{4}$. The number of tries is geometric with mean less than $\frac{4}{3}$. The second level has $\sum_i 2b_i^2 < 8n$ slots. The trade halves the expected number of extra tries, at the price of twice the space. It is rarely worth it: in `TestFKSBuilds` the quadratic tables already needed only $1.155$ tries per cell on average.
:::

::: solution exr:hash-cuckoo-compute
The test `TestCuckooRuns` makes these runs, with $L = 591$. For $r = 11\,000$ no run needed a rehash, all key sets were placeable, and a run made $15\,700.2$ placements on average, about $1.57$ per key. For $r = 9000$, $97$ of the $100$ runs needed a rehash, and in all $97$ of them the keys could not be placed at all. These runs made $18\,179.9$ placements on average before they stopped.

For $r = 11\,000$ we have $\varepsilon = 0.1$, and @thm:hash-cuckoo applies, although its constants are far too large to predict these numbers. For $r = 9000$ we have $q = n/r = 1.11 > 1$, and the theorem says nothing. The cuckoo graph has $18\,000$ vertices and $10\,000$ edges, and its mean degree $2n/(2r) = 1.11$ exceeds $1$. Such random graphs tend to have a large component with more edges than vertices. By @prop:hash-cuckoo-placeable no algorithm can place such keys, so the rehashes were not the fault of the insertion rule.
:::

::: solution exr:hash-cuckoo-tight
On $A$, three keys have the same two cells. A valid placement would give them three different cells among two, which is impossible.

For a triple $T$ let $A_T$ be the event that its three keys share both cells. The three values of $h_1$ agree with probability $r^{-2}$, and so do the three values of $h_2$, independently, so $\mathbb{P}(A_T) = r^{-4}$. For $n \ge 6$ we have $(n - 1)(n - 2) \ge \frac{5}{6} \cdot \frac{4}{6} n^2 > \frac{1}{2}n^2$, so $\binom{n}{3} \ge n^3/12$. With $r \le 2n$,
$$ \sum_T \mathbb{P}(A_T) = \binom{n}{3} r^{-4} \ge \frac{n^3}{12 \cdot 16 n^4} = \frac{1}{192n} . $$
Now take $T \ne T'$. If they share two keys, $A_T \cap A_{T'}$ says that four keys share both cells, with probability $r^{-6}$; there are at most $n^4$ such ordered pairs. If they share one key, five keys share both cells, with probability $r^{-8}$, for at most $n^5$ pairs. If they are disjoint, the two events are independent, with probability $r^{-8}$, for at most $n^6$ pairs. With $r \ge n$ the second sum is at most $n^{-2} + n^{-3} + n^{-2} \le 3/n^2$. So $\mathbb{P}(A) \ge 1/(192n) - 3/n^2 \ge 1/(384n)$ for $n \ge 1152$. For $r = (1 + \varepsilon)n$ with $\varepsilon \le 1$, the first pair of functions fails with probability at least $1/(384n)$, which is of the order $1/n$ of part 2 of @thm:hash-cuckoo.
:::

::: solution exr:hash-bloom-exact
For $m = 2$, the two values of the key are independent and uniform on two bits. They are equal with probability $\frac{1}{2}$, and then one bit is $1$; otherwise both bits are $1$. A query hits two ones with probability $(j/m)^2$ when $j$ bits are $1$, so
$$ \rho = \frac{1}{2} \cdot \frac{1}{4} + \frac{1}{2} \cdot 1 = \frac{5}{8} . $$
The classical rate uses $p_0 = (\frac{1}{2})^2 = \frac{1}{4}$ and gives $(\frac{3}{4})^2 = \frac{9}{16} < \frac{5}{8}$. For $m = 3$, the two values are equal with probability $\frac{1}{3}$, so $\rho = \frac{1}{3} \cdot \frac{1}{9} + \frac{2}{3} \cdot \frac{4}{9} = \frac{1}{3}$. The classical rate is $(1 - \frac{4}{9})^2 = \frac{25}{81} < \frac{27}{81}$. Both inequalities are strict, as part 2 of @prop:hash-bloom-rate says for $k \ge 2$. The test `TestSolutions` checks these fractions exactly.
:::

::: solution exr:hash-stash

1. Suppose that $\operatorname{ex}(G) \le s$. A component $K$ with $e_K \le v_K$ can be placed by @prop:hash-cuckoo-placeable. In a component with $e_K > v_K$, take a spanning tree and one more edge of $K$. These $v_K$ edges form a connected graph with $v_K$ edges and $v_K$ vertices, which can be placed by the same proposition. Put the other $e_K - v_K$ keys of $K$ into the stash. Different components use different cells, and the stash gets $\operatorname{ex}(G) \le s$ keys. Conversely, let a set $T$ of at most $s$ keys lie in the stash and the other keys lie validly in the tables. The keys of a component $K$ that are not in $T$ lie in distinct cells of $K$, so $e_K - |T \cap K| \le v_K$. Hence $|T \cap K| \ge \max(0, e_K - v_K)$, and summing over $K$ gives $\operatorname{ex}(G) \le |T| \le s$.
2. With $F$, the component of $A, \dots, F$ has $6$ edges and $5$ vertices, and the hollow cells are components with no edge. So the excess is $1$, and a stash of one cell suffices. Four parallel edges form a component with $4$ edges and $2$ vertices, so the excess is $2$.
3. The order is $10^{-6(s+1)}$. For $s = 2$ it is $10^{-18}$, and for $s = 3$ it is $10^{-24}$. So $s = 3$, up to the constant of the theorem, which the order does not show.
:::

::: solution exr:hash-space-random

1. Let $Z = |Q(\sigma(S, R)) \setminus S|$. By linearity, $\mathbb{E}Z = \sum_{y \notin S} \mathbb{P}(y \in Q(\sigma(S, R))) \le \varepsilon(u - n)$. If $\varepsilon(u - n) = 0$, then $Z = 0$ surely. Otherwise Markov's inequality gives $\mathbb{P}(Z \ge (1 + \eta)\varepsilon(u - n)) \le 1/(1 + \eta)$, so $Z < (1 + \eta)\varepsilon(u - n)$ with probability at least $\eta/(1 + \eta)$.
2. Call $(S, r)$ good if $Z \le (1 + \eta)\varepsilon(u - n)$ for $R = r$. By step 1, $\sum_S \mathbb{P}((S, R) \text{ good}) \ge \frac{\eta}{1 + \eta}\binom{u}{n}$. The left side is the average over $R$ of the number of good sets for $R$. So some value $r_0$ has at least $\frac{\eta}{1 + \eta}\binom{u}{n}$ good sets.
3. Fix $R = r_0$. Let $M_\eta = n + (1 + \eta)\varepsilon(u - n)$. If $M_\eta > u$, the right side is negative and there is nothing to prove. Otherwise the proof of @prop:hash-space-lower, applied to the good sets, gives $2^B\binom{\lfloor M_\eta \rfloor}{n} \ge \frac{\eta}{1 + \eta}\binom{u}{n}$. The same product bound gives $2^B \ge \frac{\eta}{1 + \eta}(u/M_\eta)^n$, and taking $\log_2$ gives the claim.
4. With $\eta = 1/n$ we have $\log_2\frac{1 + \eta}{\eta} = \log_2(n + 1)$. Let $M = n + \varepsilon(u - n)$. Then $M_\eta \le (1 + \frac{1}{n})M$, and
$$ n\log_2\frac{M_\eta}{M} \le n\log_2\Bigl(1 + \frac{1}{n}\Bigr) \le \log_2 e < 1.45 , $$
since $\ln(1 + t) \le t$. So $B \ge n\log_2(u/M) - \log_2(n + 1) - 1.45$. For $u = 2^{32}$, $n = 10^6$ and $\varepsilon = 0.01$ the loss is $2.1 \cdot 10^{-5}$ bits per key, so the bound stays at $6.61$ bits per key.
:::

::: solution exr:hash-fingerprints

1. The function $g$ is injective on $S$, so no key overwrites another, and the cell $g(x)$ holds $\varphi(x)$ for $x \in S$. Since $|S| = n$, the map $g$ is a bijection from $S$ onto the $n$ cells. For $y \notin S$, the cell $g(y)$ holds $\varphi(x')$ for the one key $x' \in S$ with $g(x') = g(y)$, and $x' \ne y$. The function $g$ does not depend on $\varphi$, and $\varphi(y)$ is uniform and independent of $\varphi(x')$. So the answer is "yes" with probability $2^{-f}$.
2. We need $2^{-f} \le 0.01$, so $f \ge \log_2 100 = 6.64$ and $f = 7$, with the rate $2^{-7} = 0.0078$. The table uses $7 + a$ bits per key, against $9.585$ for the Bloom filter and the lower bound $6.61$. It beats the Bloom filter when $a < 2.585$. Whether such a function $g$ exists with a small $a$, and how fast it can be found, is a question of its own, which the exercise assumes away.
:::

::: solution exr:hash-linear-probing

1. Let $Z_i = Y_i - \pi_i$, so $\mathbb{E}Z_i = 0$ and $|Z_i| \le 1$. Expand $\mathbb{E}(\sum_i Z_i)^4$ as a sum of $\mathbb{E}[Z_a Z_b Z_c Z_d]$. At most four indices occur, so the factors of distinct indices are independent. If some index occurs once, the term is $0$. What remains is $\sum_i \mathbb{E}Z_i^4$ and the terms with two indices, each twice. For a pair $\{i, j\}$ there are $\binom{4}{2} = 6$ such orders, so they add up to $3\sum_{i \ne j} \mathbb{E}Z_i^2\,\mathbb{E}Z_j^2$. Since $\mathbb{E}Z_i^4 \le \mathbb{E}Z_i^2 = \pi_i(1 - \pi_i) \le \pi_i$, the total is at most $\mu + 3\mu^2$. Markov's inequality for $(X - \mu)^4$ gives the tail bound.
2. A key stored in cell $c$ probed the cells from its hash value $h$ to $c$, and all of them except $c$ were full. Cells never become empty, so all cells from $h$ to $c$ are full at the end, and $h$ lies in the run of $c$. A run of length $L$ stores $L$ keys, and they all hash into it. Since $n \le r/3 < r$, some cell is empty. A search for $x$ reads $h(x)$ and the following full cells, and then one empty cell. The full cells read lie in the run that contains $h(x)$, so $T \le 1 + R$ always.
3. Write the cells of $I$ as $h(x) + t$ with $-(L - 1) \le t \le L - 1$. Since $L < 8 \cdot 2^j$, every block that meets $I$ has $-8 \le i \le 7$. The blocks that meet $I$ are consecutive, and there are at most $L/2^j + 2 \le \frac{3}{2}L/2^j$ of them, since $L \ge 4 \cdot 2^j$. Every key that hashes into $I$ hashes into one of them. If each had fewer than $\frac{2}{3}2^j$ keys, then fewer than $\frac{3}{2}(L/2^j) \cdot \frac{2}{3}2^j = L$ keys would hash into $I$.
4. Here $4 \cdot 2^j \le R \le n < r$, so $2^j < r/4$, and each block is a set of $2^j$ distinct cells. Fix $h(x) = c$ and a block $B_i$. The indicators of $h(y) \in B_i$, for $y \in S$, are then $4$-wise independent with $\pi = 2^j/r$, and $\mu = \alpha 2^j \le 2^j/3$. Step 1 with $t = \frac{2}{3}2^j - \mu \ge \frac{1}{3}2^j$ gives
$$ \mathbb{P}\Bigl(X \ge \tfrac{2}{3}2^j\Bigr) \le \frac{2^j/3 + 4^j/3}{(2^j/3)^4} = \frac{27(2^j + 4^j)}{16^j} \le \frac{54}{4^j} . $$
By step 3 and the union bound over $16$ blocks, $\mathbb{P}(4 \cdot 2^j \le R < 8 \cdot 2^j) \le 16 \cdot 54 \cdot 4^{-j} = 864 \cdot 4^{-j}$. Lengths $R \le 3$ add at most $3$ to $\mathbb{E}R$, so
$$ \mathbb{E}R \le 3 + \sum_{j \ge 0} 8 \cdot 2^j \cdot 864 \cdot 4^{-j} = 3 + 6912 \sum_{j \ge 0} 2^{-j} = 13\,827 , $$
and $\mathbb{E}T \le 13\,828$ by step 2. The constant is crude. Pagh, Pagh and Ružić [@paghpaghruzic2009] use intervals that start at $h(x)$ and get bounds for every load below $1$.
:::

::: solution exr:hash-lean
The inverse sends $(u, v)$ to $a = (u - v)/(x - y)$ and $b = u - ax$, as in the proof of @prop:hash-affine. `Function.bijective_iff_has_inverse` turns bijectivity into a two-sided inverse. The fact `x - y ≠ 0` comes from `sub_ne_zero`, and `field_simp` and `ring` check the two identities in the field `ZMod p`.

```lean
import Mathlib.Tactic
import Mathlib.Data.ZMod.Basic

theorem affine_pair_bijective (p : ℕ) [Fact p.Prime] (x y : ZMod p) (hxy : x ≠ y) :
    Function.Bijective
      (fun ab : ZMod p × ZMod p => (ab.1 * x + ab.2, ab.1 * y + ab.2)) := by
  have hne : x - y ≠ 0 := sub_ne_zero.mpr hxy
  refine Function.bijective_iff_has_inverse.mpr
    ⟨fun uv => ((uv.1 - uv.2) / (x - y), uv.1 - (uv.1 - uv.2) / (x - y) * x), ?_, ?_⟩
  · rintro ⟨a, b⟩
    simp only [Prod.mk.injEq]
    constructor
    · field_simp
      ring
    · field_simp
      ring
  · rintro ⟨u, v⟩
    simp only [Prod.mk.injEq]
    constructor
    · ring
    · field_simp
      ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
