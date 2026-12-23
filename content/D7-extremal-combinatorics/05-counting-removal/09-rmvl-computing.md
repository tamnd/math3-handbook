---
title: Computing
---

The number $r_3(n)$ has no known formula. For small $n$ a search finds it. The simplest search looks at all $2^n$ subsets of $\{1, \dots, n\}$, and it is useful up to about $n = 30$. The values for smaller $n$ help us to stop earlier.

We compute $r_3(1), r_3(2), \dots$ in this order. Since $r_3(m)$ is $r_3(m - 1)$ or $r_3(m - 1) + 1$, there is only one question for each $m$: is there a set with $r_3(m - 1) + 1$ members? Such a set must contain $m$.

::: algorithm alg:rmvl-progression-free (Largest sets without progressions)
Input: an integer $N \ge 1$. Output: $r_3(0), \dots, r_3(N)$ and a largest set for each.

1. let $r_3(0) = 0$
2. for $m = 1, \dots, N$: let $w = r_3(m - 1) + 1$ and call $\text{search}(\{m\}, m - 1)$. If it returns a set, then $r_3(m) = w$, and if not, $r_3(m) = w - 1$

The function $\text{search}(S, j)$ looks for a set with $w$ members that consists of $S$ and some numbers up to $j$:

1. if $\lvert S \rvert = w$, return $S$
2. if $\lvert S \rvert + r_3(j) < w$, return nothing
3. if there is no $d > 0$ with $j + d \in S$ and $j + 2d \in S$, and $\text{search}(S \cup \{j\}, j - 1)$ returns a set, return this set
4. return the result of $\text{search}(S, j - 1)$
:::

The algorithm is correct. Numbers are added in decreasing order, so a new number $j$ can only be the smallest term of a progression, and step 3 tests this. The members up to $j$ that are still to be added have no progression among themselves, so there are at most $r_3(j)$ of them. So step 2 stops only a search that cannot succeed. The search ends: for $j = 0$ step 1 or step 2 applies, as $r_3(0) = 0$.

```go file=examples/D7/removal/removal.go region=progression
best := []uint64{0}
for m := 1; m <= n; m++ {
    want := bits.OnesCount64(best[m-1]) + 1
    var search func(set uint64, size, j int) uint64
    search = func(set uint64, size, j int) uint64 {
        if size == want {
            return set
        } else if size+bits.OnesCount64(best[j]) < want {
            return 0 // the numbers 1, ..., j cannot add enough
        }
        if !startsProgression(set, j) {
            if s := search(set|1<<(j-1), size+1, j-1); s != 0 {
                return s
            }
        }
        return search(set, size, j-1)
    }
    if s := search(1<<(m-1), 1, m-1); s != 0 {
        best = append(best, s)
    } else {
        best = append(best, best[m-1])
    }
}
```

A set is a word of 64 bits, where the bit $i - 1$ stands for the number $i$. The test in step 3 is a short loop.

```go file=examples/D7/removal/removal.go region=starts
for d := 1; j+2*d <= 64; d++ {
    if set>>(j+d-1)&1 == 1 && set>>(j+2*d-1)&1 == 1 {
        return true
    }
}
return false
```

The program finds these values. The tests compare the first 20 of them with a search through all subsets.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $r_3(n)$ | 1 | 2 | 2 | 3 | 4 | 4 | 4 | 4 | 5 | 5 | 6 | 6 |

| $n$ | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $r_3(n)$ | 7 | 8 | 8 | 8 | 8 | 8 | 8 | 9 | 9 | 9 | 9 | 10 |

::: example ex:rmvl-ternary (The sets behind the values)
For $n = 5$ the set $\{1, 2, 4, 5\}$ has 4 members, and for $n = 14$ the program finds $\{1, 2, 4, 5, 10, 11, 13, 14\}$ with 8 members. These are the numbers $1 + x$, where $x$ has only the digits 0 and 1 in base 3. In such a set $x + y = 2z$ forces $x = y$: the number $2z$ has only the digits 0 and 2, and $x + y$ is added without a carry. So the numbers up to $\frac{3^k + 1}{2}$ contain $2^k$ members of such a set. For $n = 9$ the optimal set $\{1, 2, 6, 8, 9\}$ is not of this form, and for large $n$ Behrend's sets are much larger.
:::

## The systems of triples

A set $A$ of residues modulo an odd number $m$ without a progression modulo $m$ gives $m \lvert A \rvert$ triples on $3m$ points (@prop:rmvl-construction). The program makes the list of triples.

```go file=examples/D7/removal/removal.go region=triples
var t []Triple
for x := 0; x < m; x++ {
    for _, a := range set {
        t = append(t, Triple{x, m + (x+a)%m, 2*m + (x+2*a)%m})
    }
}
return t
```

The next function looks at all choices of three triples and counts the points that they cover. For the 36 triples of @ex:rmvl-mod-nine these are $\binom{36}{3} = 7140$ choices.

```go file=examples/D7/removal/removal.go region=six
mask := make([]uint64, len(t))
for i, p := range t {
    mask[i] = 1<<p[0] | 1<<p[1] | 1<<p[2]
}
for i := range mask {
    for j := range mask[:i] {
        for k := range mask[:j] {
            if bits.OnesCount64(mask[i]|mask[j]|mask[k]) <= 6 {
                return false
            }
        }
    }
}
return true
```

The table shows the largest sets modulo $m$ and the systems that they give. All of these systems pass the test.

| $m$ | Points $3m$ | A largest set modulo $m$ | Triples | Triples divided by $(3m)^2$ |
| --- | --- | --- | --- | --- |
| 3 | 9 | $\{0, 1\}$ | 6 | 0.074 |
| 5 | 15 | $\{0, 1\}$ | 10 | 0.044 |
| 7 | 21 | $\{0, 1, 3\}$ | 21 | 0.048 |
| 9 | 27 | $\{0, 1, 3, 4\}$ | 36 | 0.049 |
| 11 | 33 | $\{0, 1, 3, 4\}$ | 44 | 0.040 |
| 13 | 39 | $\{0, 1, 3, 4\}$ | 52 | 0.034 |
| 15 | 45 | $\{0, 1, 3, 4\}$ | 60 | 0.030 |
| 17 | 51 | $\{0, 1, 3, 7, 8\}$ | 85 | 0.033 |
| 19 | 57 | $\{0, 1, 3, 12, 14, 15\}$ | 114 | 0.035 |

By @thm:rmvl-ruzsa-szemeredi the last column tends to 0, but nobody can see this from the table. The number falls slowly, and not at each step. A direct search gives $f(n; 6, 3)$ for small $n$: the values for $n = 3, \dots, 9$ are $1, 2, 2, 2, 3, 4, 6$. For $n = 9$ the construction with $m = 3$ is optimal.

## The test

The test of @alg:rmvl-tester is a few lines. The graph is given by a function `Adj` that answers if two vertices are adjacent, so the program never stores the graph.

```go file=examples/D7/removal/removal.go region=accept
v := make([]int, q)
for i := range v {
    v[i] = rnd.Intn(g.N)
}
for i := range v {
    for j := range v[:i] {
        for k := range v[:j] {
            if g.Adj(v[i], v[j]) && g.Adj(v[j], v[k]) && g.Adj(v[i], v[k]) {
                return false
            }
        }
    }
}
return true
```

For the graph of @ex:rmvl-test with $n = 10^6$ the test needs at most 55 different pairs if $q = 11$, while the graph has about $2.9 \cdot 10^{11}$ edges.

::: check chk:rmvl-computing
1. Run @alg:rmvl-progression-free by hand for $m = 5$: which sets does the search look at until it finds one?
2. Why must a set of size $r_3(m - 1) + 1$ in $\{1, \dots, m\}$ contain $m$?
3. The table has the value 5 for $m = 17$. Which lower bound for $f(51; 6, 3)$ does this give?
:::
