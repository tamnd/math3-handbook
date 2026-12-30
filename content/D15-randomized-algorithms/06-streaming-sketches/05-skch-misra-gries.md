---
title: Frequent items without randomness
---

Let $0 < \varphi < 1$. A **heavy hitter** of a stream of $N$ items is an item $x$ with $f_x > \varphi N$. At most $\lfloor 1/\varphi \rfloor$ items can be heavy, since their counts add up to more than their number times $\varphi N$. For $\varphi = 1/2$ a heavy hitter is a majority item. The **Misra-Gries summary** of this section finds a short list that contains every heavy hitter, and it uses no random bits at all.

::: algorithm alg:skch-misra-gries (The Misra-Gries summary)
Input: an integer $k \ge 1$ and a stream $a_1, \dots, a_N$ of items. The state is a set $T$ of at most $k$ pairs $(x, \hat f_x)$ with $\hat f_x \ge 1$.

1. Start with $T$ empty.
2. For each item $x = a_j$:
3. $\quad$ if $x$ has a pair in $T$, add $1$ to $\hat f_x$;
4. $\quad$ else if $T$ has fewer than $k$ pairs, put $(x, 1)$ into $T$;
5. $\quad$ else lower every $\hat f_y$ in $T$ by $1$, and remove the pairs that reach $0$.
6. At the end, report $\hat f_x$ for the items $x$ in $T$, and $\hat f_x = 0$ for all other items.
:::

Step 5 is a decrement step. In it the arriving item is dropped as well, so the step removes $k + 1$ units from the stream: one from each of the $k$ counters and the new item. Here is the code, from the Go package of the chapter.

```go file=examples/D15/sketch/sketch.go region=misragries
// MisraGries runs the summary with k counters on the stream and returns the counters; an item without a
// counter has the estimate 0. It also returns the number of steps that lower all counters.
func MisraGries(stream []int, k int) (map[int]int64, int) {
    T := map[int]int64{}
    dec := 0
    for _, x := range stream {
        switch {
        case T[x] > 0:
            T[x]++
        case len(T) < k:
            T[x] = 1
        default:
            dec++
            for y := range T {
                T[y]--
                if T[y] == 0 {
                    delete(T, y)
                }
            }
        }
    }
    return T, dec
}
```

::: example ex:skch-misra-gries (Two counters on the stream)
Run the summary with $k = 2$ on the stream of @sec:skch-opening. After the items $1, \dots, 6$, that is $\mathtt{abacad}$, the state is $\{(\mathtt{a}, 1)\}$, then $\{(\mathtt{a}, 1), (\mathtt{b}, 1)\}$, $\{(\mathtt{a}, 2), (\mathtt{b}, 1)\}$, $\{(\mathtt{a}, 1)\}$, $\{(\mathtt{a}, 2)\}$ and $\{(\mathtt{a}, 2), (\mathtt{d}, 1)\}$. The items $4$, $7$, $11$, $14$ and $18$ cause decrement steps. The final state is $\{(\mathtt{a}, 4), (\mathtt{e}, 1)\}$. Its counters add up to $5 = 20 - 3 \cdot 5$, since each of the $5$ decrement steps removed $3$ units. @fig:skch-misra-gries shows the counters over time. The estimate of $f_{\mathtt{a}} = 9$ is $4$, and $\mathtt{b}$, with $f_{\mathtt{b}} = 4$, gets the estimate $0$.
:::

::: figure fig:skch-misra-gries {fig=d15-skch-misra-gries width=0.85}
The run of @ex:skch-misra-gries with $k = 2$. The horizontal axis shows the position $j = 1, \dots, 20$ in the stream, and the vertical axis the counters after item $j$. The solid line is the counter of $\mathtt{a}$, and the dots show the counter of the second pair, labeled by its item. The gray bars mark the $5$ decrement steps, at the items $4$, $7$, $11$, $14$ and $18$. At the end $\mathtt{a}$ has $4$ and $\mathtt{e}$ has $1$.
:::

::: proposition prop:skch-misra-gries (The Misra-Gries bound) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $k \ge 1$. For every stream of $N$ items and every item $x$, the summary of @alg:skch-misra-gries gives
$$
f_x - \frac{N}{k+1} \le \hat f_x \le f_x .
$$
In particular every item with $f_x > N/(k+1)$ has a pair in $T$ at the end.
:::

::: proof
A counter grows only in steps 3 and 4, when its item arrives, so $\hat f_x \le f_x$.

Let $D$ be the number of decrement steps. The counters start at $0$ and are never negative. Each item adds $1$ to their sum in step 3 or 4, or removes $k$ from it in step 5. So at the end the sum is $(N - D) - kD = N - (k+1)D \ge 0$, and $D \le N/(k+1)$.

Fix $x$. Each of the $f_x$ arrivals of $x$ adds $1$ to $\hat f_x$, except when it causes a decrement step. Apart from these arrivals, $\hat f_x$ goes down only in decrement steps, by $1$ in each. In a decrement step caused by $x$, the item $x$ has no counter, so it loses nothing more. Hence each decrement step costs $\hat f_x$ at most $1$, and $\hat f_x \ge f_x - D \ge f_x - N/(k+1)$.

If $f_x > N/(k+1)$, then $\hat f_x > 0$, so $x$ has a pair in $T$.
:::

The bound holds for every stream, with no failure probability. With $k = \lceil 1/\varepsilon \rceil - 1$ counters the error is at most $\varepsilon N$, and with $k = \lceil 1/\varepsilon \rceil$ it is below $\varepsilon N$. A state of $k$ pairs takes $k(\lceil \log_2 n \rceil + \lceil \log_2(N+1) \rceil)$ bits. For $\varepsilon = 0.1$ this is $9$ pairs, against the $140$ counters of Count-Min in @sec:skch-count-min. Misra and Gries found the summary in 1982 [@misragries1982].

The summary answers a weaker question than "which items have $f_x > N/(k+1)$?" It returns at most $k$ items, among them all such items, but the list can also hold items with smaller counts. In @ex:skch-misra-gries the threshold is $20/3$, so the list $\{\mathtt{a}, \mathtt{e}\}$ must contain $\mathtt{a}$, and it also holds $\mathtt{e}$ with $f_{\mathtt{e}} = 2$. The counters do not tell the two cases apart: an item with $\hat f_x = 1$ may have any count from $1$ to $1 + N/(k+1)$. A second pass over the stream counts the at most $k$ candidates exactly. The summary also says nothing about $F_0$ or $F_2$. It has no step for a deletion, so it needs a stream in which items only arrive.

For $k = 1$ the state is one candidate with a counter. This is the majority vote of Boyer and Moore: if some item has more than $N/2$ arrivals, it is the candidate at the end. On the stream of @sec:skch-opening, in the form of @alg:skch-misra-gries, the last decrement step deletes the pair of $\mathtt{a}$, so $T$ is empty at the end. By @prop:skch-misra-gries, no item has more than $10$ arrivals, which agrees with $f_{\mathtt{a}} = 9$.

::: check chk:skch-misra-gries

1. Run @alg:skch-misra-gries with $k = 1$ on $\mathtt{aabca}$.
2. How many counters does @prop:skch-misra-gries need for an error of at most $N/100$?
3. Why does a decrement step remove $k + 1$ units, and not $k$?
:::
