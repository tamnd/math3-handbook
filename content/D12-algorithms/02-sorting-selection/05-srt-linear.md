---
title: Sorting in linear time
---

The lower bounds of @sec:srt-lower-bound hold for methods that learn about the keys only by comparisons. Many keys are small integers, such as ages, marks or the digits of a longer key. An algorithm can then use a key as an index into an array, and one such step can have $k$ outcomes, not two. This section sorts integers in linear time in this way, and it sorts random real numbers in linear expected time.

## Counting sort

Suppose that the keys are integers in $\{0, 1, \dots, k - 1\}$. Count how many records have each key. Then the records with key $v$ go to the positions after all records with smaller keys.

::: algorithm alg:srt-counting-sort (Counting sort)
1. given records $a_0, \dots, a_{n-1}$ with keys in $\{0, \dots, k - 1\}$, let $c_0 = c_1 = \dots = c_k = 0$
2. for $i = 0$ to $n - 1$, add 1 to $c_{v+1}$, where $v$ is the key of $a_i$
3. for $v = 1$ to $k$, add $c_{v-1}$ to $c_v$
4. for $i = 0$ to $n - 1$, in this order
5. | let $v$ be the key of $a_i$; put $a_i$ into $b_{c_v}$, and add 1 to $c_v$
6. return $b_0, \dots, b_{n-1}$
:::

After line 3, $c_v$ is the number of records with a key less than $v$, which is the first position for the key $v$ in the output. Line 5 fills the positions for each key from the left, in the order of the input. So **counting sort** returns the records sorted by key, and it is stable. It makes no comparisons of keys at all. Lines 1 and 3 take $O(k)$ steps, and lines 2, 4 and 5 take $O(n)$ steps, so the method runs in $O(n + k)$ steps. It needs the second array $b$ and the $k + 1$ counters, so it is not in place. It is fast when $k = O(n)$.

```go file=examples/D12/sorting/sorting.go region=counting-sort
func CountingSort(a []Item, k int) []Item {
    count := make([]int, k+1)
    for _, x := range a {
        count[x.Key+1]++
    }
    for v := 1; v <= k; v++ {
        count[v] += count[v-1] // count[v] = number of keys < v
    }
    out := make([]Item, len(a))
    for _, x := range a {
        out[count[x.Key]] = x
        count[x.Key]++
    }
    return out
}
```

Stability is the point of the method, not a side effect. If line 4 ran from $i = n - 1$ down to 0 and line 5 filled the positions from the right, the method would still be stable. If line 4 ran down while line 5 filled from the left, it would reverse the records with equal keys. Radix sort below fails without a stable sort.

## Radix sort

A key of $d$ digits in base $b$ has the form $x = x_{d-1} b^{d-1} + \dots + x_1 b + x_0$ with digits $0 \le x_t < b$. It lies in $\{0, \dots, b^d - 1\}$, which is too large a range for counting sort when $d$ is large. Instead, **radix sort** sorts by one digit at a time, and it starts with the last digit, the least important one. This order looks backwards, but each pass keeps the work of the earlier passes because it is stable.

::: algorithm alg:srt-radix-sort (Radix sort)
1. given records with keys of $d$ digits in base $b$
2. for $t = 0$ to $d - 1$
3. | sort the records by the digit $x_t$ with counting sort (@alg:srt-counting-sort), with $k = b$
:::

::: proposition prop:srt-radix-correct (Radix sort is correct) {lean="none: the proof needs radix sort as a sequence of stable sorts on the digits, which this library has not stated yet"}
After the pass $t$ of @alg:srt-radix-sort, the records are sorted by their last $t + 1$ digits, that is, by $x \bmod b^{t+1}$. So after $d$ passes they are sorted. The method runs in $O(d(n + b))$ steps.
:::

::: proof
We use induction on $t$. After the pass $t = 0$ the records are sorted by $x_0 = x \bmod b$. Let $t \ge 1$, and let $x$ and $y$ be two keys with $x \bmod b^{t+1} < y \bmod b^{t+1}$. If $x_t < y_t$, the pass $t$ puts $x$ before $y$. If $x_t = y_t$, then $x \bmod b^t < y \bmod b^t$, so $x$ was before $y$ after the pass $t - 1$, by induction. The pass $t$ is stable and the two digits $x_t$ and $y_t$ are equal, so $x$ stays before $y$. In both cases $x$ comes before $y$. Each pass costs $O(n + b)$ steps by the analysis of counting sort, and there are $d$ passes.
:::

@fig:srt-radix shows the three passes on ten numbers of three digits. After the first pass the three numbers that end in 1 are in their input order. The second pass sorts by the middle digit and keeps that order among the numbers with equal middle digits.

::: figure fig:srt-radix {fig=d12-srt-radix width=0.75}
Radix sort in base 10 on ten numbers of three digits. Each column is the list after one stable pass, on the digit in bold: the last digit, then the middle digit, then the first digit. After the pass on the middle digit the list is sorted by the last two digits, and after the third pass it is sorted.
:::

```go file=examples/D12/sorting/sorting.go region=radix-sort
func RadixSort(a []int, base, d int) []int {
    out, p := append([]int(nil), a...), 1
    for pass := 0; pass < d; pass++ {
        count := make([]int, base+1)
        for _, x := range out {
            count[x/p%base+1]++
        }
        for v := 1; v <= base; v++ {
            count[v] += count[v-1]
        }
        next := make([]int, len(out))
        for _, x := range out {
            g := x / p % base
            next[count[g]] = x
            count[g]++
        }
        out, p = next, p*base
    }
    return out
}
```

The base is a free choice. With $b = n$, keys in $\{0, \dots, n^c - 1\}$ have $c$ digits, and radix sort runs in $O(cn)$ steps. So $n$ integers that are bounded by a fixed power of $n$ can be sorted in linear time. Such an integer has $c \log_2 n$ bits, and a word of the RAM has at least $\log_2 n$ bits (@def:amz-word-ram), so the integer fills at most $c$ words. Chapter 10 uses it in each pass of an algorithm that sorts the suffixes of a string.

## Bucket sort

Suppose now that the keys are real numbers in $[0, 1)$, drawn independently and uniformly. Make $n$ buckets, where bucket $i$ holds the keys in $[i/n, (i + 1)/n)$. Put each key $x$ into bucket $\lfloor nx \rfloor$, sort each bucket by insertion sort, and concatenate the buckets in order. This is **bucket sort**. It is correct for every input, because every key of a bucket is smaller than every key of a later bucket. Its cost depends on the sizes of the buckets.

```go file=examples/D12/sorting/sorting.go region=bucket-sort
func BucketSort(a []float64) ([]float64, []int) {
    n := len(a)
    b := make([][]float64, n)
    for _, x := range a {
        i := int(x * float64(n))
        b[i] = append(b[i], x)
    }
    out := make([]float64, 0, n)
    sizes := make([]int, n)
    for i, bucket := range b {
        for j := 1; j < len(bucket); j++ {
            for k := j; k > 0 && bucket[k-1] > bucket[k]; k-- {
                bucket[k-1], bucket[k] = bucket[k], bucket[k-1]
            }
        }
        sizes[i] = len(bucket)
        out = append(out, bucket...)
    }
    return out, sizes
}
```

::: proposition prop:srt-bucket-expected (The expected cost of bucket sort) {lean="none: this library has no bucket sort yet, and the proof needs the mean of the square of a binomial count"}
Let $n$ keys be independent and uniform on $[0, 1)$, and let $n_i$ be the number of keys in bucket $i$. Then $\mathbb{E}[n_i^2] = 2 - 1/n$ for each $i$. So bucket sort makes on average at most $(n - 1)/2$ comparisons, and it runs in $O(n)$ expected steps.
:::

::: proof
Let $X_j$ be the indicator variable of the event that key $j$ falls into bucket $i$. Its probability is the length $1/n$ of the interval of the bucket. Then $n_i = \sum_j X_j$, and
$$
n_i^2 = \sum_{j} X_j^2 + \sum_{j \ne l} X_j X_l = \sum_j X_j + \sum_{j \ne l} X_j X_l ,
$$
since $X_j^2 = X_j$. For $j \ne l$ the keys are independent, so $\mathbb{E}[X_j X_l] = \mathbb{P}(X_j = 1)\,\mathbb{P}(X_l = 1) = 1/n^2$. By the linearity of expectation,
$$
\mathbb{E}[n_i^2] = n \cdot \frac1n + n(n - 1) \cdot \frac{1}{n^2} = 2 - \frac1n .
$$
Insertion sort makes at most $m(m - 1)/2$ comparisons on $m$ keys, so the expected number of comparisons is at most
$$
\sum_{i=0}^{n-1} \frac{\mathbb{E}[n_i^2] - \mathbb{E}[n_i]}{2} = n \cdot \frac{(2 - 1/n) - 1}{2} = \frac{n - 1}{2} .
$$
The other steps, to put the keys into the buckets and to join the buckets, take $O(n)$ steps.
:::

The mean of $n_i$ is 1, and the mean of $n_i^2$ is less than 2. So the buckets are small on average, although a few of them hold several keys. The Go tests check $\mathbb{E}[n_0^2]$ for $n = 100$ over 2000 runs.

::: pitfall pit:srt-bucket-uniform (Bucket sort needs spread keys)
@prop:srt-bucket-expected is an average over random inputs, and it uses their uniform distribution. If all $n$ keys fall into $[0, 1/n)$, they all go into bucket 0, and insertion sort makes up to $n(n-1)/2$ comparisons. Bucket sort works well for keys of a known distribution that the buckets can follow, and it does not work for keys that an adversary chooses.
:::

::: check chk:srt-linear
1. Run counting sort with $k = 4$ on the keys $2, 0, 3, 2, 0, 1, 2$. Give the counters after line 3.
2. Sort $47, 12, 40, 17, 42$ by radix sort in base 10, and write the list after each pass.
3. Why does radix sort fail if each pass uses an unstable sort? Give an example with two keys.
:::
