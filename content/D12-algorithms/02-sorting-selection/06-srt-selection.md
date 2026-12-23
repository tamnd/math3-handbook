---
title: Selection
---

To find the median of $n$ keys, we can sort them and take the middle one, in $O(n \log n)$ steps. Selection asks for less than a sorted list, and it costs less. It takes $O(n)$ steps on average with a random pivot, and $O(n)$ steps in the worst case with a pivot that is chosen with care.

::: definition def:srt-order-statistic (Order statistic)
Let $a_1, \dots, a_n$ be keys and let $b_1 \le b_2 \le \dots \le b_n$ be the same keys in sorted order. For $1 \le k \le n$, the key $b_k$ is the **order statistic** of rank $k$, or the $k$-th smallest key. The minimum has rank 1, the maximum has rank $n$, and the lower median has rank $\lceil n/2 \rceil$. The selection problem asks for $b_k$, given the keys and $k$.
:::

::: lean def:srt-order-statistic
:::

## Minimum and maximum

A scan that keeps the smallest key so far finds the minimum with $n - 1$ comparisons. No comparison method can do better. Each key except the minimum must lose a comparison, since otherwise the method cannot tell it from the minimum, and each comparison has only one loser. To find both the minimum and the maximum, two scans make $2n - 3$ comparisons. Taking the keys in pairs does better: compare the two keys of a pair, then the smaller one with the minimum so far and the larger one with the maximum so far.

```go file=examples/D12/sorting/sorting.go region=min-max
func MinMax(a []int) (lo, hi, c int) {
    n, i := len(a), 0
    if n%2 == 1 {
        lo, hi, i = a[0], a[0], 1
    } else {
        c++
        lo, hi, i = min(a[0], a[1]), max(a[0], a[1]), 2
    }
    for ; i+1 < n; i += 2 {
        x, y := a[i], a[i+1]
        c += 3
        if x > y {
            x, y = y, x
        }
        lo, hi = min(lo, x), max(hi, y)
    }
    return lo, hi, c
}
```

::: proposition prop:srt-min-max (Minimum and maximum) {lean="none: the lower bound is an adversary argument on the comparisons of an algorithm, and this library has no model of such algorithms yet"}
The minimum and the maximum of $n \ge 2$ keys can be found together with $\lceil 3n/2 \rceil - 2$ comparisons, and no comparison method does it with fewer in the worst case.
:::

::: proof
The pair method above makes this number of comparisons, which is @exr:srt-min-max. For the lower bound, give each key a state. It is N if the key has not been compared yet, W if it has won all its comparisons, L if it has lost all of them, and WL if it has won and lost. At the end, every key except the maximum has lost and every key except the minimum has won. So all keys but two are in state WL.

Count 2 units for a key in state N, 1 unit for W or L and 0 units for WL. The count starts at $2n$ and ends at most at 2, so the comparisons must remove at least $2n - 2$ units. An adversary answers so that each comparison removes at most one unit unless both keys are in state N. A key that has never lost can get a larger value than all other keys, and earlier answers stay true. In the same way a key that has never won can get a smaller value. So when one key has never lost and the other has never won, the adversary says that the first one wins. Then a key in state N goes to W or L, a key in W stays in W and a key in L stays in L. In the other cases, both keys are in state W, or both are in L, or one of them is in WL. Then the adversary first moves the value of a key in state N, W or L, if there is one, above or below all other values as allowed, and answers by the values. Such a comparison removes at most one unit. Each comparison of two keys in state N removes 2 units, and there are at most $\lfloor n/2 \rfloor$ of them, since each one uses up two keys in state N. So the number of comparisons is at least
$$
\lfloor n/2 \rfloor + (2n - 2 - 2 \lfloor n/2 \rfloor) = 2n - 2 - \lfloor n/2 \rfloor = \lceil 3n/2 \rceil - 2 .
$$
:::

The proof is due to Pohl [@pohl1972]. It is an adversary argument like @prop:srt-merge-lower-bound, and it counts units of information that each answer can give.

## Randomized selection

Quicksort partitions around a pivot and sorts both parts. To select, it is enough to go into the part that holds the rank $k$. This method is Hoare's algorithm Find [@hoare1961], and it is also called quickselect.

::: algorithm alg:srt-randomized-select (Randomized selection)
1. given $a_{lo}, \dots, a_{hi}$ and a rank $k$ with $1 \le k \le hi - lo + 1$
2. while $lo < hi$
3. | choose $r$ uniformly at random in $\{lo, \dots, hi\}$; swap $a_r$ and $a_{hi}$
4. | partition with @alg:srt-partition; let $q$ be the position of the pivot and $m = q - lo + 1$
5. | if $k = m$, return $a_q$
6. | if $k < m$, let $hi = q - 1$; else let $lo = q + 1$ and $k = k - m$
7. return $a_{lo}$
:::

The loop keeps the invariant that the wanted key is the key of rank $k$ in $a_{lo}, \dots, a_{hi}$. By @lem:srt-partition the $m - 1$ keys left of the pivot are at most the pivot, and the keys to its right are larger. So line 5 or line 6 keeps the invariant, and $hi - lo$ decreases, which is a variant (@def:amz-variant).

```go file=examples/D12/sorting/sorting.go region=randomized-select
func RandomizedSelect(a []int, k int, rnd *rand.Rand) (int, int) {
    lo, hi, c := 0, len(a)-1, 0
    for {
        if lo == hi {
            return a[lo], c
        }
        r := lo + rnd.Intn(hi-lo+1)
        a[r], a[hi] = a[hi], a[r]
        q, d := Partition(a, lo, hi)
        c += d
        switch rank := q - lo + 1; {
        case k == rank:
            return a[q], c
        case k < rank:
            hi = q - 1
        default:
            lo, k = q+1, k-rank
        }
    }
}
```

::: theorem thm:srt-randomized-select (Randomized selection is linear on average) {lean="none: the proof needs a bound on the expected cost of a recursion with a random pivot, and it is long"}
For every input of $n$ keys and every rank $k$, @alg:srt-randomized-select makes fewer than $8n$ comparisons in expectation.
:::

::: proof
Say that the algorithm is in phase $j$ when the current part has $m$ keys with $n (3/4)^{j+1} < m \le n (3/4)^j$. A partition of $m$ keys makes $m - 1 < n (3/4)^j$ comparisons in phase $j$. Call a pivot good if both parts have at most $3m/4$ keys. A pivot of rank $r$ is good when $m/4 \le r \le 3m/4 + 1$, and at least $m/2$ ranks are in this range. So each pivot is good with probability at least $1/2$, whatever happened before. After a good pivot the part has at most $3m/4$ keys, and the phase ends. So the number of partitions in phase $j$ is at most a geometric number of trials with success probability $1/2$, and it has expectation at most 2. By the linearity of expectation, the expected number of comparisons is less than
$$
\sum_{j \ge 0} 2 \cdot n \left(\tfrac34\right)^j = 8n .
$$
:::

A more careful count, in @exr:srt-quickselect-4n, gives at most $4n$ in expectation. The worst case is still $n(n-1)/2$, as for quicksort, if every pivot is the largest key of its part.

## Selection in linear worst-case time

Blum, Floyd, Pratt, Rivest and Tarjan found a pivot that is always good enough [@blum1973]. Their method takes the **median of medians** of groups of five.

::: algorithm alg:srt-select (Selection by the median of medians)
1. given $n$ keys and a rank $k$; if $n \le 5$, sort them by insertion sort and return the key of rank $k$
2. split the keys into $\lceil n/5 \rceil$ groups of five, the last group with fewer keys if 5 does not divide $n$
3. sort each group by insertion sort and take its median
4. find the median $x$ of these $\lceil n/5 \rceil$ medians with this algorithm, called on the medians
5. split the keys into the keys less than $x$, the keys equal to $x$ and the keys greater than $x$, with $\ell$, $e$ and $g$ keys
6. if $k \le \ell$, select the key of rank $k$ among the smaller keys with this algorithm
7. else if $k \le \ell + e$, return $x$
8. else select the key of rank $k - \ell - e$ among the greater keys with this algorithm
:::

Line 5 compares each key with $x$, and the split into three parts keeps the method correct when keys repeat. The Go code counts such a three-way test as one comparison.

```go file=examples/D12/sorting/sorting.go region=select
func Select(a []int, k int) (int, int) {
    n := len(a)
    if n <= 5 {
        b := append([]int(nil), a...)
        c := insertion(b)
        return b[k-1], c
    }
    var meds []int
    c := 0
    for i := 0; i < n; i += 5 {
        g := append([]int(nil), a[i:min(i+5, n)]...)
        c += insertion(g)
        meds = append(meds, g[(len(g)-1)/2])
    }
    x, d := Select(meds, (len(meds)+1)/2)
    c += d
    var less, more []int
    eq := 0
    for _, y := range a {
        c++
        switch {
        case y < x:
            less = append(less, y)
        case y > x:
            more = append(more, y)
        default:
            eq++
        }
    }
    switch {
    case k <= len(less):
        v, d := Select(less, k)
        return v, c + d
    case k <= len(less)+eq:
        return x, c
    default:
        v, d := Select(more, k-len(less)-eq)
        return v, c + d
    }
}
```

In @fig:srt-median-of-medians the groups stand as columns, each column sorted with its smallest key at the bottom. The columns are put in the order of their medians. Every key below and left of $x$ is at most $x$, and every key above and right of $x$ is at least $x$. These two blocks are what makes the pivot good.

::: figure fig:srt-median-of-medians {fig=d12-srt-median-of-medians width=0.8}
Forty-five keys in nine groups of five. Each column is a sorted group, and the columns are in the order of their medians, which form the middle row. The median of medians $x$ is in the middle. The keys of the lower left block are at most $x$, and the keys of the upper right block are at least $x$.
:::

::: theorem thm:srt-linear-select (Selection in linear time) {lean="none: this library has not stated the median of medians algorithm as a program with a count of its comparisons"}
@alg:srt-select returns the key of rank $k$, and it makes $O(n)$ comparisons in the worst case.
:::

::: proof
The method is correct, since the keys of rank at most $\ell$ are less than $x$, the keys of rank $\ell + 1$ to $\ell + e$ equal $x$, and the others are greater.

Let $m = \lceil n/5 \rceil$. At least $\lceil m/2 \rceil$ of the medians are at most $x$. Leave out the group of $x$ and the last group if it is short. Each other group whose median is at most $x$ has three keys that are at most $x$: the median and the two keys below it. So at least $3(\lceil m/2 \rceil - 2) \ge 3n/10 - 6$ keys are at most $x$, and $g \le 7n/10 + 6$. In the same way $\ell \le 7n/10 + 6$.

Let $T(n)$ be the largest number of comparisons over all inputs of at most $n$ keys. Lines 3 and 5 make at most $an$ comparisons for a constant $a$, since a group of five needs at most 10 comparisons. So
$$
T(n) \le T(\lceil n/5 \rceil) + T(\lfloor 7n/10 \rfloor + 6) + an .
$$
We show $T(n) \le cn$ with $c = \max(20a, \max_{n < 140} T(n)/n)$ by induction on $n$. For $n < 140$ this holds by the choice of $c$. For $n \ge 140$ both $\lceil n/5 \rceil$ and $\lfloor 7n/10 \rfloor + 6$ are less than $n$, so by induction
$$
T(n) \le c\left(\frac n5 + 1\right) + c\left(\frac{7n}{10} + 6\right) + an = cn - \left(c\left(\frac{n}{10} - 7\right) - an\right).
$$
For $n \ge 140$ we have $n/10 - 7 \ge n/20$, so the last bracket is at least $(c/20 - a)n \ge 0$. So $T(n) \le cn$.
:::

The two parts of the recurrence have sizes $n/5$ and $7n/10$, and $1/5 + 7/10 < 1$. That is why the sum is linear. Chapter 3 solves such recurrences in general by the method of Akra and Bazzi. Groups of three fail this test and groups of seven pass it, which is @exr:srt-groups. The constant of the proof is large. With more care, Blum and his coauthors show that at most $5.4305n$ comparisons suffice [@blum1973]. In practice randomized selection is usually faster.

::: check chk:srt-selection
1. Find the minimum and the maximum of $3, 8, 1, 9, 4, 7$ by the pair method. How many comparisons does it make?
2. Run @alg:srt-randomized-select for $k = 2$ on $5, 1, 4, 2, 3$, with the pivots 3 and then 2.
3. With groups of five and $n = 25$, how many keys are surely at most the median of medians?
:::
