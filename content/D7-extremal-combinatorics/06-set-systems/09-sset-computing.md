---
title: Computing with set systems
---

A subset of $[n]$ with $n \le 63$ fits into one machine word: the bit number $x - 1$ is 1 if $x$ is in the set. Then intersection, union and difference are single operations, and colex order is the order of the numbers. The code of this section is in the package `setsystems`.

## The next set

How do you list all $k$-sets in colex order without a test of all $2^n$ words? After a set comes the set that changes as little as possible at the large elements.

::: algorithm alg:sset-colex (The next set in colex order)
*Input:* a nonempty finite set $A$ of positive integers.

1. Let $x$ be the smallest element of $A$, and let $y \ge x$ be the largest number such that $x, x + 1, \dots, y$ are all in $A$.
2. Remove $x, \dots, y$ from $A$, and add $y + 1$.
3. Add the $y - x$ smallest positive integers.

*Output:* the set after $A$ among the sets with $\lvert A \rvert$ elements.
:::

*Why this is right.* Let $B$ be the output. It has the same size as $A$, and $A < B$, since they differ last at $y + 1 \in B$. Suppose that $A < C < B$ for a set $C$ of this size. Above $y + 1$ the sets $A$ and $B$ agree, so $C$ has the same elements there. If $y + 1 \notin C$, then $C$ must fill its other places from $[y]$. But $A$ already has there the $y - x + 1$ largest numbers of $[y]$, so $C \le A$. If $y + 1 \in C$, then $C$ has $y - x$ elements in $[y]$. The set $B$ has the smallest ones, so $B \le C$. Both are impossible.

On words the three steps are a few operations. Adding the lowest bit `low` to the word makes a carry run through the block $x, \dots, y$, and this is Step 2. The changed bits `s ^ up` are the $y - x + 2$ places from $x$ to $y + 1$. A shift by two places and a division by `low` leave $y - x$ ones at the bottom, and this is Step 3.

```go file=examples/D7/setsystems/setsystems.go region=next
low := s & -s               // the smallest member x
up := s + low               // the block x, ..., y goes away, and y+1 comes in
rest := (s ^ up) >> 2 / low // as many ones as the block has, less one, at the bottom
next := up | rest
```

::: example ex:sset-next (Three steps)
The set after $345$ has the block $3, 4, 5$, so $x = 3$ and $y = 5$. We remove the block, add 6 and add the two numbers $1, 2$. The result is $126$. The next block is $1, 2$: we get $3$ and one small number, so $136$. For $136$ the block is only $1$, and the next set is $236$.
:::

The place of a set is the sum in @eq:sset-place. The function counts places from 0, so the value is the number of sets that come before.

```go file=examples/D7/setsystems/setsystems.go region=place
place := 0
for i, b := range s.Elems() {
    place += Binom(b-1, i+1)
}
```

## Shadows, shifts and chains

The shadow removes each element of each member once. Then it sorts the list and drops repeated sets. For $m$ sets of size $k$ this needs $O(km)$ steps and one sort of $km$ words.

```go file=examples/D7/setsystems/setsystems.go region=shadow
var out []Set
for _, s := range family {
    for t := s; t != 0; t &= t - 1 {
        out = append(out, s&^(t&-t))
    }
}
slices.Sort(out)
out = slices.Compact(out)
```

The shift $S_{ij}$ needs a table `in` of the members. The rule for one member `s` is one line of @def:sset-shift.

```go file=examples/D7/setsystems/setsystems.go region=shift
if t := s&^Of(j) | Of(i); s&Of(j) != 0 && s&Of(i) == 0 && !in[t] {
    s = t
}
```

::: pitfall pit:sset-shift-code (Test against the old family)
The table `in` must hold the family before the shift, and it must not change during the loop. For @def:sset-shift this choice makes no difference to the result, because two members never move to the same set. But for a loop over several pairs $(i, j)$ the table must be made again after each shift. With an old table two members can become equal, and the family loses a set.
:::

The induction of @thm:sset-symmetric-chains is a loop over the elements. For $n = 12$ it makes the 924 chains of the 4096 subsets.

## All intersecting families

For small $n$ a computer can find every maximal intersecting family of $k$-sets. Here *maximal* means that no other $k$-set can be added. Join two $k$-sets if they meet. Then we need all maximal complete subgraphs of this graph. The function `MaximalIntersecting` uses the algorithm of Bron and Kerbosch for this task: it extends a list of chosen sets, and it keeps the sets that can still be added and the sets that were already tried. @tab:sset-search shows some results.

::: table tab:sset-search (Largest intersecting families of $k$-sets in $[n]$)
| $n$ | $k$ | largest size | number of families of this size | stars among them |
|---|---|---|---|---|
| 4 | 2 | 3 | 8 | 4 |
| 5 | 2 | 4 | 5 | 5 |
| 6 | 2 | 5 | 6 | 6 |
| 6 | 3 | 10 | 1024 | 6 |
| 7 | 3 | 15 | 7 | 7 |
:::

The rows with $n > 2k$ agree with the case of equality in @thm:sset-ekr. For $n = 7$ and $k = 3$ the program also lists the maximal families without a common element. The largest ones have 13 members, as @thm:sset-hilton-milner says, and there are 175 of them. Of these, 140 have the form $\mathcal{M}$, and 35 have the second form of @ex:sset-hm-numbers. The smallest maximal families have 7 members. There are 30 of them, and each one consists of the lines of a Fano plane.

::: check chk:sset-computing
1. Apply @alg:sset-colex to the set $\{1, 2, 5, 6\}$.
2. Why does the program need no bound $n$ to list the first $m$ sets, but a word with 64 bits gives a limit?
3. Why are there $7 \cdot \binom{6}{3} = 140$ families of the form $\mathcal{M}$ for $n = 7$ and $k = 3$?
:::
