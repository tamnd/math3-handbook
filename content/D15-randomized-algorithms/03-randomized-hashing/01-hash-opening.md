---
title: A dictionary with no bad input
---

A [[dictionary-structure|dictionary]] keeps a set $S$ of keys from a universe $U$, each with a value, under insertion, deletion and lookup. A [[hash-table|hash table]] does this with an array of $m$ cells and a [[hash-function|hash function]] $h \colon U \to \{0, \dots, m - 1\}$. The key $x$ and its value go into the cell $h(x)$. With chaining, each cell holds a list of the pairs whose keys $h$ sends there (D12 Chapter 4). A lookup of $x$ computes $h(x)$ and reads that list, so its cost is about the length of the list.

So a good hash function spreads the keys of $S$ over the cells. We write $u = |U|$ and $n = |S|$, and the [[load-factor|load factor]] is $\alpha = n/m$. No fixed function spreads every set well, as we show now.

::: example ex:hash-months (Twelve months in thirteen cells)
Give each letter its place in the alphabet, from $\mathtt{a} = 1$ to $\mathtt{z} = 26$. The rule $h$ sends the English name of a month to the sum of its letters modulo $13$. For example, $\mathtt{january}$ gives $10 + 1 + 14 + 21 + 1 + 18 + 25 = 90$, and $90 = 6 \cdot 13 + 12$, so $h(\mathtt{january}) = 12$. The twelve sums, from January to December, are
$$ 90,\ 96,\ 43,\ 56,\ 39,\ 50,\ 68,\ 89,\ 103,\ 78,\ 94,\ 55 , $$
and their residues modulo $13$ are $12, 5, 4, 4, 0, 11, 3, 11, 12, 0, 3, 3$. @fig:hash-months shows the table. Only $6$ of the $13$ cells are used. Cell $3$ holds July, November and December, and four other cells hold two names each. The number of pairs of names in the same cell is $3 + 1 + 1 + 1 + 1 = 7$.

Compare this with a function chosen uniformly from all functions from the twelve names to the $13$ cells. Two fixed names then fall into the same cell with probability $\frac{1}{13}$. By linearity of expectation (@thm:linearity-expectation), the expected number of such pairs is $\binom{12}{2}/13 = 66/13 \approx 5.08$.
:::

The rule of @ex:hash-months is a little worse than a random function on the months. The real danger is that an adversary who knows the rule can choose the keys. Anagrams have the same letter sum, so $\mathtt{may}$ and $\mathtt{yam}$ share a cell. This works against any fixed rule $h \colon U \to \{0, \dots, m - 1\}$ if $u > (n - 1)m$. If each cell received at most $n - 1$ keys of $U$, then $U$ would have at most $(n - 1)m$ keys. So some cell receives at least $n$ keys, and the adversary stores these $n$ keys. Then one list holds all of $S$, and a lookup costs about $n$ steps instead of $1 + \alpha$.

The remedy is to choose $h$ at random from a family $\mathcal{H}$ of functions, after the set $S$ is fixed, and to keep the choice hidden from whoever chooses $S$. Then the cost of each operation is a random variable, and we bound its expectation, or the probability that it is large, for every fixed set $S$. In this sense a random hash function has no bad input.

How much randomness does this take? A uniformly random function $U \to \{0, \dots, m - 1\}$ needs $u\log_2 m$ random bits, and the table must store them to compute $h(x)$ again at each lookup. For $u = 2^{32}$ and $m = 2^{20}$ this is $20 \cdot 2^{32}$ bits. The chapter answers the question in four ways.

1. Two random numbers modulo a prime $p$ give a family that behaves like random functions on pairs of keys, which is all that chaining needs (@sec:hash-families).
2. Two levels of such functions give a table of $O(n)$ cells with a lookup time of $O(1)$ in the worst case, built in expected time $O(n)$ (@sec:hash-fks).
3. Two fully random functions give cuckoo hashing, where each key lives in one of two cells, and keys move between them on insertion (@sec:hash-cuckoo-graph and @sec:hash-cuckoo).
4. If a lookup may answer "yes" by mistake, a Bloom filter stores no keys at all, only a short array of bits (@sec:hash-bloom and @sec:hash-bloom-best).

In the third and fourth parts we assume fully random functions: the values $h(x)$, for all keys $x$ and all functions $h$ in use, are independent and uniform on the cells. This model is not free, as the count above shows. @sec:hash-known says what is known with less randomness.

::: pitfall pit:hash-hidden (The choice comes after the keys)
The bounds of this chapter hold for each set $S$ that is fixed before $h$ is drawn. An adversary who sees $h$, or who learns about it from the time that the lookups take, can again choose keys that collide.
:::

::: check chk:hash-opening

1. What are $h(\mathtt{may})$ and $h(\mathtt{yam})$ for the rule of @ex:hash-months?
2. How many bits does a uniformly random function from $U$ to $\{0, \dots, m - 1\}$ need for $u = 2^{16}$ and $m = 2^{8}$?
3. Why does every fixed $h \colon U \to \{0, \dots, m - 1\}$ have a cell with at least $n$ keys when $u > (n - 1)m$?
:::
