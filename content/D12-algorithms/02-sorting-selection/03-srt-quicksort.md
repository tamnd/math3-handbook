---
title: Quicksort
---

Merge sort splits the array in the middle without looking at the keys, sorts the halves, and does its work in the merge. Quicksort does the work first. It picks a key $x$, the [pivot]{.idx}, and moves the keys at most $x$ to the left part of the array and the larger keys to the right part. Then it sorts the two parts, and no merge is needed. Hoare published the method in 1961 and analysed it in a longer paper of 1962 [@hoare1962].

## Partition

::: algorithm alg:srt-partition (Partition around the last key)
1. given $lo \le hi$, let $x = a_{hi}$ and $i = lo - 1$
2. for $j = lo$ to $hi - 1$
3. | if $a_j \le x$
4. | | let $i = i + 1$, and exchange $a_i$ and $a_j$
5. exchange $a_{i+1}$ and $a_{hi}$, and return $q = i + 1$
:::

::: lemma lem:srt-partition (Partition) {lean="none: this library has not stated the partition step as a program on an array with a count of its comparisons"}
@alg:srt-partition permutes $a_{lo}, \dots, a_{hi}$ with exactly $hi - lo$ comparisons, and it returns a position $q$ with
$$
a_k \le a_q \text{ for } lo \le k < q, \qquad a_q = x, \qquad a_k > a_q \text{ for } q < k \le hi .
$$
:::

::: proof
The algorithm changes the array only by exchanges, so it permutes it. Line 3 runs once for each $j$, so there are $hi - lo$ comparisons. The invariant at the start of the pass with $j$ is: the keys $a_{lo}, \dots, a_i$ are at most $x$, the keys $a_{i+1}, \dots, a_{j-1}$ are larger than $x$, and $a_{hi} = x$. It holds at the start, when both ranges are empty. If $a_j > x$, the second range grows by $a_j$. If $a_j \le x$, line 4 exchanges $a_j$ with $a_{i+1}$, the first key of the second range, or with itself if that range is empty. So the first range grows by one key at most $x$, and the second range moves one place to the right. At the end $j = hi$, and line 5 puts $x$ between the two ranges. The large key at $i + 1$, if any, moves to the end.
:::

@fig:srt-partition shows the four regions during a run. The keys $a_j, \dots, a_{hi-1}$ are not yet looked at.

::: figure fig:srt-partition {fig=d12-srt-partition width=0.75}
Partition of $3, 9, 6, 1, 8, 2, 7, 5$ around $x = 5$. Above, the array before the pass $j = 5$: the keys up to $i$ are at most $x$, the keys from $i + 1$ to $j - 1$ are larger, and the rest is unknown. Below, the result: the pivot is in its final place $q = 3$.
:::

```go file=examples/D12/sorting/sorting.go region=partition
func Partition(a []int, lo, hi int) (int, int) {
    x, i := a[hi], lo-1
    for j := lo; j < hi; j++ {
        // a[lo..i] <= x < a[i+1..j-1]
        if a[j] <= x {
            i++
            a[i], a[j] = a[j], a[i]
        }
    }
    a[i+1], a[hi] = a[hi], a[i+1]
    return i + 1, hi - lo
}
```

## Quicksort and its worst case

::: algorithm alg:srt-quicksort (Randomized quicksort)
1. to sort $a_{lo}, \dots, a_{hi}$: if $lo \ge hi$, return
2. pick $k$ uniformly at random from $lo, \dots, hi$, and exchange $a_k$ and $a_{hi}$
3. let $q$ be the result of @alg:srt-partition on $a_{lo}, \dots, a_{hi}$
4. sort $a_{lo}, \dots, a_{q-1}$ and $a_{q+1}, \dots, a_{hi}$ by the same method
:::

```go file=examples/D12/sorting/sorting.go region=quicksort
func Quicksort(a []int, rnd *rand.Rand) int {
    return quicksort(a, 0, len(a)-1, rnd)
}

func quicksort(a []int, lo, hi int, rnd *rand.Rand) int {
    if lo >= hi {
        return 0
    }
    k := lo + rnd.Intn(hi-lo+1)
    a[k], a[hi] = a[hi], a[k]
    q, c := Partition(a, lo, hi)
    return c + quicksort(a, lo, q-1, rnd) + quicksort(a, q+1, hi, rnd)
}
```

The method is correct by strong induction on the length. A part of length 0 or 1 is sorted. Otherwise, by @lem:srt-partition, every key left of $q$ is at most $a_q$ and every key right of $q$ is larger. The two parts are shorter, so by induction line 4 sorts them, and then the whole range is sorted. The algorithm uses no second array, only a stack for the recursive calls. If it sorts the shorter part first by recursion and the longer part by a loop, the stack holds at most $\log_2 n$ calls. So **quicksort** is in place.

Every comparison is between the pivot and another key of the same call, and after the call the pivot is in no later call. So each pair of keys is compared at most once, and quicksort makes at most $\binom{n}{2} = n(n-1)/2$ comparisons. This bound is reached when each pivot is the largest or the smallest key of its call: then one part is empty and the other has all the other keys. Without line 2, the pivot is the last key. Then a sorted input reaches the worst case, and so does an input sorted in reverse.

## Randomized quicksort

Line 2 picks the pivot at random. This changes the question that we ask about the cost. For a fixed input, the number of comparisons is now a random variable, and we bound its expectation for the worst input. A **randomized algorithm** is an algorithm that makes random choices, as if it tossed coins, and its expected cost on an input is the mean over these choices (@sec:amz-expected). No input is bad for randomized quicksort, but each input has a small chance of a bad run.

::: theorem thm:srt-quicksort-expected (The expected cost of quicksort)
On each input of $n$ distinct keys, randomized quicksort makes on average
$$
2(n + 1) H_n - 4n \le 2 n \ln n
$$
comparisons, where $H_n = 1 + \frac12 + \cdots + \frac1n$.
:::

::: proof
Let $z_1 < z_2 < \dots < z_n$ be the keys in sorted order. For $i < j$ let $X_{ij}$ be the indicator variable of the event that $z_i$ and $z_j$ are compared. Each pair is compared at most once, so the number of comparisons is $X = \sum_{i < j} X_{ij}$.

Fix $i < j$ and let $Z_{ij} = \{z_i, z_{i+1}, \dots, z_j\}$. Until a key of $Z_{ij}$ is a pivot, the keys of $Z_{ij}$ stay in the same call. Each pivot outside $Z_{ij}$ is larger than all of $Z_{ij}$ or smaller than all of it. Consider the first call whose pivot lies in $Z_{ij}$. That call contains all $j - i + 1$ keys of $Z_{ij}$ and picks each of its keys with the same probability. So given that the pivot lies in $Z_{ij}$, each key of $Z_{ij}$ is that pivot with probability $1/(j - i + 1)$. If it is $z_i$ or $z_j$, the two keys are compared in this call. If it is a key between them, they go to different parts and are never compared. So
$$
\mathbb{P}(X_{ij} = 1) = \frac{2}{j - i + 1} .
$$
By the linearity of expectation (@thm:linearity-expectation-finite), with $k = j - i + 1$,
$$
\mathbb{E}[X] = \sum_{i < j} \frac{2}{j - i + 1} = \sum_{k=2}^{n} (n - k + 1) \frac{2}{k} = 2(n + 1) \sum_{k=2}^{n} \frac1k - 2(n - 1) = 2(n + 1) H_n - 4n ,
$$
since for each $k$ there are $n - k + 1$ pairs with $j - i + 1 = k$. By @prop:harmonic-log, $H_n \le 1 + \ln n$, so $\mathbb{E}[X] \le 2n \ln n + 2 \ln n + 2 - 2n \le 2n \ln n$ for $n \ge 1$.
:::

::: lean thm:srt-quicksort-expected
:::

The proof never used the order of the input, only the random pivots, so the bound holds for each input. @fig:srt-quicksort-pairs shows the probabilities for $n = 10$. Neighbours in the sorted order are always compared, while $z_1$ and $z_{10}$ are compared only if one of them is the first pivot among all ten keys.

::: figure fig:srt-quicksort-pairs {fig=d12-srt-quicksort-pairs width=0.6}
The probability $2/(j - i + 1)$ that randomized quicksort compares the $i$-th and the $j$-th smallest of ten keys, as the shade of the cell in row $i$ and column $j$. The cells next to the diagonal hold 1, and the probability is constant along each diagonal. The 45 probabilities add up to $2 \cdot 11 \cdot H_{10} - 40 \approx 24.44$.
:::

Since $\ln n = \ln 2 \cdot \log_2 n$, the mean is about $2 \ln 2 \cdot n \log_2 n \approx 1.39 \, n \log_2 n$. This is 39 percent above the lower bound of the next section for large $n$. The term $-4n$ makes the gap smaller for the sizes of @fig:srt-opening. Variants of quicksort are still used in practice, for example in the sort of the Go library. The inner loop of partition is short, and it reads the array in order, which suits the cache of the machine.

The same number is the average-case cost (@def:amz-average-case) of quicksort with the last key as the pivot, over a uniformly random permutation of the input. The pivot is then a uniformly random key. The two parts are again in uniformly random order, since partition treats the keys by their order relative to $x$ only. A random input and a random pivot give the same mean. But only the random pivot gives the bound for each input, as @pit:srt-random-input warns.

::: pitfall pit:srt-equal-keys (Many equal keys)
@thm:srt-quicksort-expected assumes distinct keys. If all $n$ keys are equal, @alg:srt-partition puts every key in the left part, at every pivot, and quicksort makes $n(n-1)/2$ comparisons whatever pivots it picks. The remedy is a partition into three parts: keys less than $x$, equal to $x$ and larger than $x$, as in the Dutch national flag of @alg:amz-dutch-flag. Then the equal keys are done after one partition.
:::

::: check chk:srt-quicksort
1. Partition $4, 8, 1, 6, 3, 7, 2, 5$ around its last key. What is $q$?
2. Compute $2(n + 1) H_n - 4n$ for $n = 2$ and $n = 3$, and check these values with all orders of the pivots.
3. What is the probability that randomized quicksort compares the smallest and the largest of $n$ keys?
:::
