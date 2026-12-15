---
title: Sorting
---

To sort a list is to put its elements in increasing order. Sorting is one of the most common tasks of a computer, and a sorted list makes other tasks fast, as binary search showed. In this section the input is a list $a_0, a_1, \dots, a_{n-1}$ of numbers, and the algorithms learn about the numbers only by comparisons $a_i \le a_j$. We count these comparisons. The other steps of the two algorithms below are at most a constant times the comparisons, plus a constant times $n$.

The output must be a sorted list with the same elements as the input, each as often as in the input. In other words, the output is $a_{\pi(0)} \le a_{\pi(1)} \le \dots \le a_{\pi(n-1)}$ for a permutation $\pi$ of $\{0, \dots, n-1\}$.

## Insertion sort

Insertion sort works the way many people sort a hand of cards. It takes the elements one by one, and it inserts each one into its place among the elements before it.

::: algorithm alg:insertion-sort (Insertion sort)
1. for $i = 1, \dots, n - 1$:
2. $\quad$ set $x = a_i$ and $j = i$
3. $\quad$ while $j > 0$ and $a_{j-1} > x$:
4. $\quad\quad$ set $a_j = a_{j-1}$ and $j = j - 1$
5. $\quad$ set $a_j = x$
:::

Line 4 shifts a larger element one place to the right, and line 5 puts $x$ into the gap. @fig:insertion-sort-trace shows a run on the list $5, 2, 4, 6, 1, 3$. The function `InsertionSort` of `examples/D1/sorting` counts the comparisons of line 3 between $a_{j-1}$ and $x$:

```go file=examples/D1/sorting/sorting.go region=insertion
for i := 1; i < len(a); i++ {
    x := a[i] // a[0:i] is sorted; insert x into it
    j := i
    for j > 0 {
        comps++
        if a[j-1] <= x {
            break
        }
        a[j] = a[j-1] // shift a larger element one place to the right
        j--
    }
    a[j] = x
}
```

::: figure fig:insertion-sort-trace {fig=d1-insertion-sort-trace width=0.9}
Insertion sort on $5, 2, 4, 6, 1, 3$. Each row shows the list before the pass for $i = 1, \dots, 5$, and the last row shows the result. The shaded part $a_0, \dots, a_{i-1}$ is sorted. The ring marks $x = a_i$, and the arrow takes it to its place; the elements that it passes move one place to the right. The columns on the right count the comparisons and the shifts of each pass, 12 and 9 in total.
:::

::: proposition prop:asy-insertion-correct (Insertion sort is correct)
Insertion sort turns the list into a sorted list with the same elements.
:::

::: proof
The loop of lines 1 to 5 has this invariant. Before the pass for $i$, the elements $a_0, \dots, a_{i-1}$ are the first $i$ elements of the input in increasing order, and $a_i, \dots, a_{n-1}$ are still the input elements in their places. It holds for $i = 1$, since a list of one element is sorted. In the pass for $i$, the inner loop of lines 3 and 4 moves the elements of $a_0, \dots, a_{i-1}$ that are larger than $x$ one place to the right. It stops at the first position $j$ with $j = 0$ or $a_{j-1} \le x$. @exr:asy-insertion-invariant proves this with an invariant of the inner loop. Then line 5 puts $x$ at position $j$. All elements before $j$ are at most $x$, all elements after $j$ up to position $i$ are larger than $x$, and both parts are still sorted. So $a_0, \dots, a_i$ is sorted, and it consists of the first $i + 1$ input elements. When the loop ends, $i = n$, and the whole list is sorted.
:::

## Counting with inversions

How many comparisons does insertion sort make? It depends on how far the input is from being sorted. An [inversion]{.idx} of a list is a pair of positions $i < j$ with $a_i > a_j$. A sorted list has no inversions, and the list $n - 1, n - 2, \dots, 0$ has all $\binom{n}{2}$ pairs as inversions. The list of @fig:insertion-sort-trace has 9 inversions: the 5 is before 2, 4, 1 and 3, and so on.

::: proposition prop:asy-insertion-cost (The cost of insertion sort)
Let the input have $I$ inversions. Then insertion sort makes exactly $I$ shifts in line 4, and between $I$ and $I + n - 1$ comparisons. In the worst case it makes $\binom{n}{2} = n(n-1)/2$ comparisons.
:::

::: proof
A shift in line 4 happens when $a_{j-1} > x$, and in effect it exchanges two neighbours that form an inversion. Such an exchange removes this one inversion and changes no other pair. The algorithm stops with a sorted list, which has no inversions. So there are exactly $I$ shifts. Each comparison of line 3 is followed by a shift, except the last comparison of a pass, when the loop stops with $a_{j-1} \le x$. There are $n - 1$ passes, so the number of comparisons is between $I$ and $I + n - 1$. The list in decreasing order has $I = \binom{n}{2}$, and in each pass every comparison leads to a shift, so it takes $\binom{n}{2}$ comparisons. No input takes more, since each pass $i$ makes at most $i$ comparisons and $1 + 2 + \dots + (n-1) = \binom{n}{2}$.
:::

So the running time of insertion sort is $\Theta(n^2)$. On a sorted list it makes only $n - 1$ comparisons, and on a list with few inversions it is fast. What happens on a typical input? Chapter 15 answers this.

::: example ex:asy-insertion-average (The average number of inversions)
Let the input be a uniformly random ordering of $n$ distinct numbers, so that each of the $n!$ orders has the probability $1/n!$. For positions $i < j$, let $X_{ij}$ be the indicator variable (@def:indicator-variable) of the event that $(i, j)$ is an inversion. Exchanging the two elements at positions $i$ and $j$ is a bijection between the orders in which $(i, j)$ is an inversion and those in which it is not. So $\mathbb{E}[X_{ij}] = 1/2$. By linearity (@thm:linearity-expectation-finite), the number of inversions $I = \sum_{i<j} X_{ij}$ has the expectation
$$ \mathbb{E}[I] = \binom{n}{2} \cdot \frac{1}{2} = \frac{n(n-1)}{4} . $$
So on average insertion sort makes about $n^2/4$ comparisons, half of the worst case and still $\Theta(n^2)$.
:::

## Merge sort

Merge sort splits the list into two halves, sorts each half by the same method, and merges the two sorted halves. Merging is easy: the smallest element of the result is the smaller of the two first elements.

::: algorithm alg:merge-sort (Merge sort)
To sort a list $a$ of length $n$:

1. if $n \le 1$: return $a$
2. sort the first $\lfloor n/2 \rfloor$ elements by merge sort, and call the result $x$
3. sort the other $\lceil n/2 \rceil$ elements by merge sort, and call the result $y$
4. return the merge of $x$ and $y$

To merge sorted lists $x_0 \le \dots \le x_{p-1}$ and $y_0 \le \dots \le y_{q-1}$: start with $i = j = 0$ and an empty output. While $i < p$ and $j < q$, compare $x_i$ with $y_j$, append the smaller one to the output (take $x_i$ if they are equal) and move past it. At the end, append the rest of the list that is not used up.
:::

In Go, with a counter of comparisons:

```go file=examples/D1/sorting/sorting.go region=mergesort
if len(a) <= 1 {
    return append([]int(nil), a...), 0
}
m := len(a) / 2
left, c1 := MergeSort(a[:m])
right, c2 := MergeSort(a[m:])
out, c3 := Merge(left, right)
return out, c1 + c2 + c3
```

and the merge:

```go file=examples/D1/sorting/sorting.go region=merge
for i < len(x) && j < len(y) {
    comps++
    if x[i] <= y[j] {
        out = append(out, x[i])
        i++
    } else {
        out = append(out, y[j])
        j++
    }
}
out = append(out, x[i:]...) // one of the two rests is empty
out = append(out, y[j:]...)
```

::: lemma lem:asy-merge (Merging)
The merge of sorted lists $x$ and $y$ of lengths $p$ and $q$ is a sorted list that contains the elements of $x$ and $y$. It takes at most $p + q - 1$ comparisons, if $p + q \ge 1$.
:::

::: proof
The invariant of the loop is: the output consists of $x_0, \dots, x_{i-1}$ and $y_0, \dots, y_{j-1}$, it is sorted, and its last element is at most $x_i$ (if $i < p$) and at most $y_j$ (if $j < q$). It holds at the start, with an empty output. Suppose that $x_i \le y_j$, so the algorithm appends $x_i$. The output stays sorted, since its last element was at most $x_i$. The new last element $x_i$ is at most $x_{i+1}$, since $x$ is sorted, and at most $y_j$. The case $x_i > y_j$ is the same with the roles exchanged. When the loop stops, one list is used up, and the rest of the other list is sorted and starts with an element at least the last output. So the final output is sorted and contains all $p + q$ elements.

Each comparison appends one element, and the last element is always appended without a comparison. So there are at most $p + q - 1$ comparisons.
:::

::: theorem thm:merge-sort-correct (Merge sort is correct)
For each list $a$ of length $n$, merge sort returns a sorted list with the same elements as $a$.
:::

::: proof
By strong induction on $n$ (@thm:strong-induction). For $n \le 1$ the list is sorted, and the algorithm returns it. Let $n \ge 2$, and suppose the statement holds for all shorter lists. The two halves have the lengths $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$, both less than $n$ and at least 1. By the induction hypothesis, $x$ and $y$ are sorted, and together they have the elements of $a$. By @lem:asy-merge, their merge is sorted and has these elements.
:::

@fig:merge-sort-tree shows the calls of merge sort on 8 elements as a tree. Each level of the tree does merges of total length $n$, so it makes fewer than $n$ comparisons, and there are $\log_2 n$ levels with merges. This gives the bound below. For powers of 2, Chapter 6 solved the recurrence $M(n) = 2 M(n/2) + n$ with $M(1) = 0$, and found $M(n) = n \log_2 n$ (@ex:rec-merge). Here we prove a bound for all $n$.

::: figure fig:merge-sort-tree {fig=d1-merge-sort-tree width=1.0}
Merge sort on 8 elements. The top half splits the list down to single elements; the bottom half merges the sorted pieces back. Each of the three merge levels merges lists of total length 8, with at most 7 comparisons; the numbers on the right are the comparisons that this input needs at each level.
:::

::: proposition prop:asy-merge-cost (The cost of merge sort)
Let $C(n)$ be the largest number of comparisons that merge sort makes on a list of length $n$. Then $C(1) = 0$ and $C(n) \le n \lceil \log_2 n \rceil$ for all $n \ge 1$. So the running time of merge sort is $O(n \log n)$.
:::

::: proof
By strong induction on $n$. For $n = 1$ there is no comparison. Let $n \ge 2$ and $k = \lceil \log_2 n \rceil$, so that $2^{k-1} < n \le 2^k$. The halves have the lengths $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$, both at most $2^{k-1}$. So $\lceil \log_2 m \rceil \le k - 1$ for each of the two lengths $m$. By the induction hypothesis and @lem:asy-merge,
$$ C(n) \le \lfloor n/2 \rfloor (k - 1) + \lceil n/2 \rceil (k - 1) + (n - 1) = n(k - 1) + n - 1 < n k . $$
:::

The exact worst case is $C(n) = n \lceil \log_2 n \rceil - 2^{\lceil \log_2 n \rceil} + 1$, which is $0, 1, 3, 5, 8, 11, 14, 17$ for $n = 1, \dots, 8$. The tests of `examples/D1/sorting` check this formula against all permutations of up to 7 elements.

## Measured times

Counts of comparisons predict the growth of the time. @fig:timing-plot puts the prediction to a test. We ran both Go functions on lists of random numbers on our server, from 1000 to 128 000 elements, and took the smallest time of five runs. On a scale that is logarithmic in both directions, a time $C n^e$ becomes a line of slope $e$, since $\log t = \log C + e \log n$.

::: figure fig:timing-plot {fig=d1-timing-plot width=0.9}
Measured times of insertion sort (squares) and merge sort (dots) on random lists of length $n$, on a scale that is logarithmic in both directions. The grey lines are $c n^2$ and $c' n \log_2 n$, fitted to the largest measurement. The fitted slopes are 2.09 and 0.98.
:::

The slope for insertion sort is close to 2, as the count $\Theta(n^2)$ predicts. Merge sort gives a slope close to 1. The factor $\log_2 n$ grows from 10 to 17 over this range, too slowly to see in a slope, and other programs on the server disturb the short runs. At $n = 128\,000$, insertion sort took 3.9 seconds and merge sort took 0.06 seconds. For a million elements, merge sort took 0.42 seconds and insertion sort took 6 minutes and 54 seconds.

Many other sorting algorithms exist. Quicksort, a widely used one, chooses an element at random and splits the list into the smaller and the larger elements. It makes $\binom{n}{2}$ comparisons in the worst case, but about $2 n \ln n$ on average, as @exr:dp-quicksort shows with indicators.

::: check chk:asy-sorting
1. How many inversions does the list $3, 1, 2, 5, 4$ have? How many comparisons does insertion sort make on it?
2. On which lists does insertion sort make no shift at all? How many comparisons does it make on them?
3. Merge the lists $1, 4, 9$ and $2, 3, 10, 12$. How many comparisons do you need?
:::
