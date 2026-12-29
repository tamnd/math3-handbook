---
title: Exercises
---

::: exercise exr:hash-zero-slope {level=1}
Let $p$ be a prime, let $2 \le m < p$, and let $n_c$ be as in @sec:hash-families. Let $h(x) = ((ax + b) \bmod p) \bmod m$ with $(a, b)$ uniform on $\mathbb{F}_p^2$, so that the slope $a = 0$ is allowed. Show that $\mathbb{P}(h(x) = h(y)) = \sum_c n_c^2/p^2$ for $x \ne y$, and that this is at most $\lceil p/m \rceil/p$. Find the value for $p = 5$ and $m = 2$.
:::

::: exercise exr:hash-months-affine {level=1}
Take the twelve letter sums of @ex:hash-months.

1. Show that the map $t \mapsto (at + b) \bmod 13$ with $a \not\equiv 0 \pmod{13}$ leaves the number $7$ of colliding pairs unchanged. Why does a random affine map modulo $13$ not help here?
2. Now use the prime $p = 107$, which is larger than every sum, and $h(x) = ((ax + b) \bmod 107) \bmod 13$. Count the colliding pairs for $(a, b) = (2, 5)$, $(17, 3)$ and $(50, 91)$.
3. What bound does @thm:dst-universal give for the expected number of colliding pairs?
:::

::: exercise exr:hash-pairs {level=1}
Let $\mathcal{H}$ be a strongly universal family of functions $U \to \{0, \dots, m - 1\}$, and let $S \subseteq U$ have $n$ keys. Show that the expected number of pairs of keys of $S$ in the same cell is exactly $\binom{n}{2}/m$. For the family of @thm:dst-universal, show that it is at most $\binom{n}{2}/m$.
:::

::: exercise exr:hash-bloom-small {level=1}
A Bloom filter has $m = 16$ bits and $k = 3$ functions, and holds $n = 4$ keys. Compute the classical rate $(1 - p_0)^k$ and its approximation $(1 - e^{-kn/m})^k$. The exact rate of @eq:hash-bloom-exact is $0.1650$. Which way do the two formulas err, and does this agree with @prop:hash-bloom-rate?
:::

::: exercise exr:hash-bloom-delete {level=1}
A user deletes the key $x$ from a Bloom filter by setting its $k$ bits to $0$. Give an example in which a later query for a key of $S$ gets "no". A counting filter keeps a counter in each cell. It adds $1$ at the values of an inserted key, subtracts $1$ at those of a deleted key, and answers "yes" when all $k$ counters are positive. Show that it never answers "no" for a key of the current set, if only inserted keys are deleted and no counter overflows.
:::

::: exercise exr:hash-strong-weak {level=2}

1. Prove that every strongly universal family is universal.
2. Let $p$ be a prime. Show that the family $x \mapsto (ax + b) \bmod p$ with $1 \le a \le p - 1$ and $0 \le b \le p - 1$, from $\mathbb{F}_p$ to $\mathbb{F}_p$, is universal but not strongly universal.
3. Is the family of @prop:hash-affine still strongly universal if $b = 0$ is fixed?
:::

::: exercise exr:hash-not-three {level=2}

1. Let $p \ge 3$ be a prime, and let $x, y, z \in \mathbb{F}_p$ be distinct. Show that $g(z)$ is a function of $g(x)$ and $g(y)$ for each $g$ of @prop:hash-affine. Give values $c, d, e$ with $\mathbb{P}(g(x) = c, g(y) = d, g(z) = e) = 0$.
2. Show that every $k$-wise independent family of functions $U \to R$, with $|U| \ge k$ and $|R| = m$, has at least $m^k$ members. So the family of @prop:hash-polynomial is as small as possible.
:::

::: exercise exr:hash-fks-double {level=2}
Change @alg:hash-fks so that the cell $i$ gets a second table of $2b_i^2$ slots, and assume $p > 2n^2$. Show that each try of steps 4 and 5 succeeds with probability greater than $\frac{3}{4}$, so that the expected number of tries per cell is less than $\frac{4}{3}$. Show also that the second level has fewer than $8n$ slots. When is this trade worth it?
:::

::: exercise exr:hash-cuckoo-compute {level=2}
Use `CuckooRun` of the chapter code. Insert the keys $0, \dots, 9999$ with $r = 11\,000$ and with $r = 9000$. For each $r$ make $100$ runs with $L = 591$, the value of `MaxLoop(11000, 0.1)`, all drawing from one generator `rand.NewPCG(2026, r)`. Report the number of runs that needed a rehash, the number of runs whose keys could not be placed at all, and the mean number of placements. Explain the results with @thm:hash-cuckoo and @prop:hash-cuckoo-placeable.
:::

::: exercise exr:hash-cuckoo-tight {level=2}
Let $h_1$ and $h_2$ be fully random, let $n \ge 3$ and let $n \le r \le 2n$. Let $A$ be the event that some three keys of $S$ share both of their cells, so that the keys cannot be placed. Use the inequality $\mathbb{P}(\bigcup_T A_T) \ge \sum_T \mathbb{P}(A_T) - \sum_{T \ne T'} \mathbb{P}(A_T \cap A_{T'})$ over triples $T$ to show that $\mathbb{P}(A) \ge c/n$ for a constant $c > 0$ and all large $n$. So part 2 of @thm:hash-cuckoo has the right order.
:::

::: exercise exr:hash-bloom-exact {level=2}
Compute the exact rate $\rho$ of a Bloom filter with one key and $k = 2$, for $m = 2$ and for $m = 3$, from the law of the number of ones. Compare with the classical rate $(1 - p_0)^k$, and check that the result agrees with part 2 of @prop:hash-bloom-rate.
:::

::: exercise exr:hash-stash {level=3}
A stash of $s$ cells keeps up to $s$ keys in a list that every lookup reads. The excess of a cuckoo graph $G$ is $\operatorname{ex}(G) = \sum_K \max(0, e_K - v_K)$, the sum over the components $K$ of $G$, with $e_K$ edges and $v_K$ vertices.

1. Prove that the keys can be placed in the two tables and a stash of $s$ cells exactly when $\operatorname{ex}(G) \le s$. This is a lemma of Kirsch, Mitzenmacher and Wieder [@kirschmitzenmacherwieder2010]; see [@aumullerdietzfelbingerwoelfel2012, Lemma 1 and Appendix A].
2. Find the excess of the graph of @fig:hash-cuckoo-graph with $F$, and of a graph with four parallel edges.
3. A stash of $s$ cells fails with probability $O(n^{-s-1})$ in the model of @sec:hash-known. Which $s$ gives an order below $10^{-20}$ for $n = 10^6$?
:::

::: exercise exr:hash-space-random {level=3}
Let the structure of @prop:hash-space-lower write a random string $\sigma(S, R)$ of $B$ bits, where $R$ is a random seed with finitely many values. Assume $S \subseteq Q(\sigma(S, R))$ always, and $\mathbb{P}(y \in Q(\sigma(S, R))) \le \varepsilon$ for every $S$ and every $y \notin S$. Let $\eta > 0$.

1. Show that for each $S$, the set $Q(\sigma(S, R)) \setminus S$ has at most $(1 + \eta)\varepsilon(u - n)$ keys with probability at least $\eta/(1 + \eta)$.
2. Deduce that one value $r_0$ of $R$ makes this true for at least the share $\eta/(1 + \eta)$ of all sets $S$.
3. Show that $B \ge n\log_2 \frac{u}{n + (1 + \eta)\varepsilon(u - n)} - \log_2\frac{1 + \eta}{\eta}$.
4. With $\eta = 1/n$, show that $B \ge n\log_2\frac{u}{n + \varepsilon(u - n)} - \log_2(n + 1) - 1.45$.
:::

::: exercise exr:hash-fingerprints {level=3}
Assume that for every set $S$ of $n$ keys there is a function $g \colon U \to \{0, \dots, n - 1\}$ that is injective on $S$ and can be stored in $an$ bits, for a constant $a$. Let $\varphi \colon U \to \{0, \dots, 2^f - 1\}$ be fully random. Store $\varphi(x)$ in the cell $g(x)$ of an array of $n$ cells, for $x \in S$, and answer "yes" to $y$ when the cell $g(y)$ holds $\varphi(y)$.

1. Show that the structure answers "yes" for every key of $S$, and for a fixed $y \notin S$ with probability $2^{-f}$.
2. Find the least $f$ for the rate $\varepsilon = 0.01$, and compare the bits per key with the Bloom filter and with @prop:hash-space-lower for $u = 2^{32}$ and $n = 10^6$.
:::

::: exercise exr:hash-linear-probing {level=4}
This exercise proves that linear probing with $5$-wise independence makes $O(1)$ probes in expectation at the load $\alpha \le \frac{1}{3}$, by the method of Pagh, Pagh and Ružić [@paghpaghruzic2009] with cruder constants. A table has $r$ cells, numbered modulo $r$, and holds $n = \alpha r$ keys of a set $S$, inserted by linear probing in any order. The function $h$ comes from a $5$-wise independent family with values uniform on the cells. Fix a key $x \notin S$, and let $T$ be the number of probes of a search for $x$.

1. Let $Y_1, \dots, Y_n$ be $4$-wise independent indicators with $\mathbb{P}(Y_i = 1) = \pi_i$, and let $X = \sum_i Y_i$ and $\mu = \mathbb{E}X$. Show that $\mathbb{E}(X - \mu)^4 \le \mu + 3\mu^2$, and so $\mathbb{P}(X \ge \mu + t) \le (\mu + 3\mu^2)/t^4$ for $t > 0$.
2. A run is a maximal interval of full cells. Show that all keys stored in a run hash into the run, so that at least $L$ keys hash into a run of length $L$. Let $R$ be the length of the run that contains $h(x)$, or $0$. Show that $\mathbb{E}T \le 1 + \mathbb{E}R$.
3. For $j \ge 0$, cut the cells into the blocks $B_i = h(x) + \{i2^j, \dots, (i + 1)2^j - 1\}$, for integers $i$. Let $I$ be an interval that contains $h(x)$, has length $L$ with $4 \cdot 2^j \le L < 8 \cdot 2^j$, and has at least $L$ keys hashing into it. Show that one of the $16$ blocks with $-8 \le i \le 7$ has at least $\frac{2}{3}2^j$ keys hashing into it.
4. Use steps 1 and 3, and the independence of the values of any four keys of $S$ given $h(x)$, to show $\mathbb{P}(4 \cdot 2^j \le R < 8 \cdot 2^j) \le 16 \cdot 54 \cdot 4^{-j}$. Deduce $\mathbb{E}T \le 13\,828$.
:::

::: exercise exr:hash-lean {level=2 lean=true}
Prove in Lean the step of @prop:hash-affine: for a prime $p$ and $x \ne y$ in $\mathbb{Z}/p\mathbb{Z}$, the map $(a, b) \mapsto (ax + b, ay + b)$ is a bijection of $(\mathbb{Z}/p\mathbb{Z})^2$. Give the inverse map explicitly.

```lean
import Mathlib.Tactic
import Mathlib.Data.ZMod.Basic

theorem affine_pair_bijective (p : ℕ) [Fact p.Prime] (x y : ZMod p) (hxy : x ≠ y) :
    Function.Bijective
      (fun ab : ZMod p × ZMod p => (ab.1 * x + ab.2, ab.1 * y + ab.2)) := by
  sorry
```
:::

## Talk about it

- A friend says that a hash function that looks random is good enough. Use @ex:hash-months and @pit:hash-hidden to explain what a fixed function cannot promise.
- @thm:hash-cuckoo needs tables less than half full, but @exr:hash-cuckoo-compute shows a sharp change near $r = n$. What do the proof and the runs each tell you?
- *Teach it.* Explain @alg:hash-fks at a blackboard in ten minutes. Why does one level need about $n^2$ cells, and why is $\sum_i b_i^2 < 4n$ with probability more than one half?
- Project: build a Bloom filter and the fingerprint table of @exr:hash-fingerprints for $n = 10^5$ keys and $\varepsilon = 0.01$, with seeds. Use @alg:hash-fks as $g$, and count its up to $4n$ cells and about $n + 1$ functions of about $62$ bits each. Measure the rates and all bits per key, and compare them with @prop:hash-space-lower.
