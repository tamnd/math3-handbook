---
title: Computing
---

## Fingerprints for a graph

The algorithm of Kleitman and Winston is short. The program stores a set of vertices as the bits of one word. The word `g[v]` holds the neighbors of `v`, `in` is the independent set, and `a` is the set of open vertices.

```go file=examples/D7/containers/containers.go region=split
a = 1<<len(g) - 1 // all vertices are open
for bits.OnesCount32(a) > r {
    best, most := -1, -1
    for v := range g { // the first open vertex with the most open neighbors
        if d := bits.OnesCount32(g[v] & a); a>>v&1 == 1 && d > most {
            best, most = v, d
        }
    }
    a &^= 1 << best
    if in>>best&1 == 1 {
        s |= 1 << best
        a &^= g[best]
    }
}
```

The test `d > most` is strict, so the first vertex of largest degree is taken. The tests of the package check the first two parts of @lem:hcon-graph-container for all $32\,768$ graphs on six vertices, for the limits $R = 0, \dots, 5$ and for all independent sets. Two sets with the same fingerprint always had the same rest.

How does the limit $R$ change the list? The cycle $C_{20}$ has $15\,127$ independent sets. The table counts the fingerprints for some limits.

| $R$ | fingerprints | largest fingerprint | largest container |
| --- | --- | --- | --- |
| 14 | 13 | 2 | 16 |
| 10 | 60 | 4 | 13 |
| 6 | 308 | 5 | 10 |
| 4 | 978 | 6 | 10 |

With a smaller limit there are more fingerprints, and the containers are smaller. In each row different fingerprints have different containers. For $R = 10$, 60 containers with at most 13 vertices hold all $15\,127$ sets. From $R = 6$ to $R = 4$ the number of containers becomes three times as large, and the largest container stays the same. So a smaller limit is not always useful.

## Counting

The numbers of triangle-free and of bipartite graphs in @sec:hcon-opening come from a loop over all graphs. For $n = 7$ there are $2^{21}$ of them. For sum-free sets a search is better. It decides on the numbers $1, 2, \dots, n$ in this order and keeps the set of all sums of two members.

```go file=examples/D7/containers/containers.go region=sumfree
count := 0
var try func(z int, set, sums uint64)
try = func(z int, set, sums uint64) { // bit x of set: x is a member; bit x of sums: x is a sum of two members
    if z > n {
        count++
        return
    }
    try(z+1, set, sums) // the sets without z
    if sums>>z&1 == 0 {
        with := set | 1<<z
        try(z+1, with, sums|with<<z) // the sets with z
    }
}
try(1, 0, 0)
```

The shift `with<<z` moves each member $x$ to $x + z$, and $z$ itself to $2z$. When we reach $z$, all sums that can be equal to $z$ have been made, because their terms are smaller than $z$. So each sum-free set is counted exactly once. The program gives $6$ for $n = 3$, $151$ for $n = 10$ and $9583$ for $n = 20$ (@exr:hcon-count-sum-free).

## Later forms and other proofs

The lemma of this chapter has many forms. The papers of Balogh, Morris and Samotij [@baloghmorris2015] and of Saxton and Thomason [@saxtonthomason2015] have different algorithms and different conditions. The condition @eq:hcon-condition comes from the survey [@baloghmorris2018], and a complete proof in this form is in the work of Morris, Samotij and Saxton [@morrissamotij2024]. They prove a more general lemma for two kinds of vertices and use it for graphs without an *induced* 4-cycle. A. Bernshteyn, M. Delcourt, H. Towsner and A. Tserunyan found a short proof that does not use an algorithm [@bernshteyn2019].

The constant $\delta = 2^{-k(k+1)}$ matters if $k$ grows with $n$. M. Campos and W. Samotij proved two container lemmas with short proofs in which the number of containers depends on $k$ in a better way [@campossamotij2026]. On December 4, 2026, M. Campos and X. Cheng posted the manuscript "Containers meets Park--Pham", with a container lemma whose dependence on the parameters is logarithmic [@camposcheng2026]. This is a claim, and it was not refereed when this chapter was written. The title names the authors of the theorem on thresholds of J. Park and H. T. Pham (@thm:kkc-park-pham).

::: check chk:hcon-computing
1. In the listing for sum-free sets, how do we see that $\{1, 2\}$ is not counted?
2. The table says that for $C_{20}$ and $R = 10$ the largest fingerprint has 4 vertices. Show that an answer "yes" removes at least 3 vertices as long as the largest degree in the open part is 2.
3. What is the smallest $R$ for which the only fingerprint of $C_{20}$ is $\emptyset$?
:::
