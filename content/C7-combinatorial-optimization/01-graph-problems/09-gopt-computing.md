---
title: Computing
---

## Complete search

Complete search is slow, and it is still useful. It needs no theory, so it is a judge for every fast algorithm: run both on thousands of small instances and compare. The package `examples/C7/bruteforce` does this for the whole chapter.

::: algorithm alg:gopt-brute-force (Complete search)
Input: a procedure that lists the feasible sets of an instance, each one at least once, and the costs $c$.

1. set $B$ to "nothing yet"
2. for each feasible set $F$ of the list: compute $c(F)$; if $B$ is "nothing yet" or $c(F) < c(B)$, set $B = F$
3. return $B$
:::

The list is finite, so the search stops. After each round $B$ is a cheapest set among the sets that the list gave so far. So at the end $B$ is an optimal solution, or "nothing yet" if the family is empty. With $N$ sets in the list and at most $k$ elements in each of them, the search makes at most $kN$ additions and $N$ comparisons of costs, plus the time for the list. In Go a list of sets is an iterator, and the loop has five lines.

```go file=examples/C7/bruteforce/search.go region=brute-force
for F := range family {
    if cost := Cost(c, F); !ok || cost < value {
        best, value, ok = append([]int(nil), F...), cost, true
    }
}
```

The five questions differ only in the iterator. Routes and networks run through all $2^{12} = 4096$ subsets of the roads and test each one. The pairings, the tours and the splits are listed directly. The table has the results for the eight towns.

| Question | Feasible sets | Optimal value | Optimal sets |
| --- | --- | --- | --- |
| route from A to G | 18 | 15 | 1 |
| network | 814 | 31 | 12 |
| pairs | 105 | 18 | 2 |
| tour | 2520 | 38 | 3 |
| split | 128 | 48 | 1 |

The last column is a warning about the words "the best solution": the program finds one of 12 networks, and another program can find another one. A test should compare the values, and it should check that the set is feasible.

## The value routine on top

The program for @alg:gopt-self-reduction gets a routine for the value and never sees the family. We give it the complete search as a routine and forget the set that it finds. For the pairs this makes 29 runs through 105 pairings, and the result is $\{AH, BE, CF, DG\}$. The tests run it on 2000 random families of subsets of a small set, with negative costs, with ties, and with sets that contain each other. In each run the result is a feasible set of the optimal value. A test proves nothing about other families, but it finds the usual errors.

## How the time grows

The next table counts for $n$ towns, from the program, how many tours and splits there are. It also counts the additions of the tour search, $n$ for each tour. The last column has the additions of the algorithm of Held and Karp from D12 (@alg:dyp-held-karp). It finds the shortest tour with a table over the subsets of the towns.

| $n$ | Tours | Additions, all tours | Splits | Additions, Held and Karp |
| --- | --- | --- | --- | --- |
| 6 | 60 | 360 | 32 | 165 |
| 7 | 360 | 2520 | 64 | 486 |
| 8 | 2520 | 20160 | 128 | 1351 |
| 9 | 20160 | 181440 | 256 | 3592 |
| 10 | 181440 | 1814400 | 512 | 9225 |
| 11 | 1814400 | 19958400 | 1024 | 23050 |

From 10 to 11 towns the tour search grows by the factor 11, and the next town multiplies it by 12. The factor for Held and Karp is 2.5 and tends to 2. The number of the splits doubles with each town. So 40 towns are out of reach for the first method, and hard for the second one, since the table needs memory for $2^{39}$ subsets. We print counts and no seconds, because seconds differ on each computer. The factors do not: with a computer that is 1000 times faster, complete search over the tours gains two or three towns in the same time, and Held and Karp gains about nine.

Chapter 12 solves larger instances of the tour question. It does not list the tours. It uses relaxations as in @sec:gopt-ratio, and cuts off large parts of the family at once, since their lower bound is already too high.

::: check chk:gopt-computing
1. Complete search over the 4096 subsets of the roads finds the cheapest network. How many subsets are there for 30 roads?
2. Two programs return different pairings for the same costs. Is one of them wrong?
3. In the table, compute the factor between the rows 8 and 9 for the tours and for Held and Karp.
:::
