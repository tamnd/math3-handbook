---
title: What is known
---

This section states sharper results without proof, each with its model and its hypotheses. Here $n$ is the number of keys, and "expected" refers to the random choice of the hash functions.

*Open addressing.* D12 Chapter 4 keeps the keys in one table and probes the cells of a key in a fixed order. Under uniform hashing, a search for a missing key makes at most $1/(1 - \alpha)$ probes in expectation at the load $\alpha$ (@thm:dst-open-addressing). With $1 - \alpha = \delta$, the last insertions cost about $1/\delta$ probes each, and Yao conjectured in 1985 that no greedy method does better. A greedy method puts each key into the first free cell of its probe sequence, and keys never move after insertion. Farach-Colton, Krapivin and Kuszmaul [@farachcoltonkrapivinkuszmaul2024] disproved the conjecture with a greedy method, funnel hashing, in which every insertion makes $O(\log^2 \delta^{-1})$ probes in expectation. They also proved that no greedy method does better, up to a constant factor.

*Linear probing with limited independence.* Linear probing probes the cells $h(x), h(x) + 1, h(x) + 2, \dots$ modulo the table size $r$, and its classical analysis assumes fully random functions. Pagh, Pagh and Ružić [@paghpaghruzic2009] proved two facts about weaker families. First, a $5$-wise independent family with near uniform values is enough. With it, $n$ insertions into an empty table at a fixed load $n/r < 1$ make $O(n)$ probes in expectation. Second, the family $((ax + b) \bmod p) \bmod r$ of @thm:dst-universal is not enough. For $r = \lceil p/2 \rceil$ there is a set of at most $r/2$ keys whose insertion costs $\Omega(r \log r)$ probes in expectation.

*Cuckoo hashing with a stash.* In @thm:hash-cuckoo, the $n$ insertions force a rehash with probability $O(1/n)$, and @exr:hash-cuckoo-tight shows that this order is right. Kirsch, Mitzenmacher and Wieder [@kirschmitzenmacherwieder2010] add a stash, a small extra list of keys that the lookup also reads. Their model has fully random functions and two tables of $(1 + \varepsilon)n$ cells each. A key that is not placed after $C \log n$ moves, for a large enough constant $C$, goes into the stash. For each constant $s \ge 1$, the stash ends with at least $s$ keys with probability $O(n^{-s})$. So a stash of $s$ cells fails with probability $O(n^{-s-1})$, and a lookup reads $2 + s$ cells. Aumüller, Dietzfelbinger and Woelfel [@aumullerdietzfelbingerwoelfel2012] proved the same bound $O(n^{-s-1})$ for an explicit family of functions. Its functions take time $O(s)$ to evaluate, and they are built from pairwise independent families.

*More choices.* Fotakis, Pagh, Sanders and Spirakis [@fotakisetal2005] give each key $d$ cells in one table of $(1 + \varepsilon)n$ cells, with fully random functions. A lookup reads at most $d$ cells. For $0 < \varepsilon < 1/5$ and $d \ge 5 + 3\ln(1/\varepsilon)$, they insert a key along a shortest path of moves, found by breadth-first search. This takes $(1/\varepsilon)^{O(\ln d)}$ expected time per key. So the table can be almost full, while two tables of @thm:hash-cuckoo stay less than half full. Their experiments indicate that $d = 4$ is enough for $\varepsilon \approx 0.03$.

So more cells per key, or a small stash, save space, but a lookup then reads more cells. Proofs for fully random functions come first, and proofs for families that a program can store come later.

*What comes next.* Chapter 4 uses hashing of a different kind. It maps a whole object, such as a long file or a polynomial, to a short number, so that two different objects get the same number only with small probability.

::: pitfall pit:hash-known-model (A stated bound holds only in its model)
Each bound above has its own model. The bound of Farach-Colton, Krapivin and Kuszmaul is a worst case over the insertions of an expectation over the probes, at a fill of $1 - \delta$. The bound of Kirsch, Mitzenmacher and Wieder needs fully random functions, while the result of Aumüller, Dietzfelbinger and Woelfel holds for one explicit family. Do not use a bound for a family or a load that its source does not cover.
:::

::: check chk:hash-known

1. A table with stash size $s = 3$ holds $n = 10^6$ keys under the model of Kirsch, Mitzenmacher and Wieder. What is the order of the failure probability?
2. Why does the result of Pagh, Pagh and Ružić not contradict @thm:dst-chaining, which makes chaining cheap with the family of @thm:dst-universal?
:::
