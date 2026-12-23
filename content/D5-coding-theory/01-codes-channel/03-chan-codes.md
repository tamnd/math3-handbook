---
title: Codes and what they correct
---

::: definition def:chan-block-code (Block code)
Let $A$ be an alphabet with $q \ge 2$ letters and let $n \ge 1$. A **block code** of length $n$ over $A$ is a nonempty subset $C \subseteq A^n$. Its elements are the **codewords**. We call $C$ binary when $q = 2$ and a $q$-ary code in general.
:::

::: lean def:chan-block-code
:::

The sender maps $M$ messages one to one onto the $M$ codewords. The channel delivers a word $y \in A^n$, and the receiver must guess the codeword.

::: definition def:chan-min-distance (Minimum distance)
The **minimum distance** of a code $C$ with at least two codewords is
$$ d(C) = \min \{ d(c, c') : c, c' \in C, \ c \ne c' \} . $$
A code of length $n$ with $M$ codewords and minimum distance $d$ over $q$ letters is an $(n, M, d)_q$ code, or an $(n, M, d)$ code when $q = 2$.
:::

::: lean def:chan-min-distance
:::

The repetition code $\{000, 111\}$ is a $(3, 2, 3)$ code, and the code found by the search at length 6 is a $(6, 8, 3)$ code. The Hamming code of A1 is a $(7, 16, 3)$ code: the test of the package checks all 120 pairs of its words. The parity code of A1 (@ex:parity-code), the words of length 3 with an even number of 1s, is a $(3, 4, 2)$ code.

::: definition def:chan-rate (Rate and relative distance)
The **rate of a code** $C$ of length $n$ with $M$ codewords over $q$ letters is $R = (\log_q M)/n$. Its **relative distance** is $\delta = d(C)/n$.
:::

::: lean def:chan-rate
:::

A code with $M = q^k$ codewords carries $k$ letters of message in $n$ letters, so $R = k/n$. The Hamming code has rate $4/7$ and relative distance $3/7$. We want both $R$ and $\delta$ near 1, and Chapter 4 shows that they cannot both be.

## Nearest codeword decoding

::: definition def:chan-nearest (Nearest codeword decoding)
Let $C \subseteq A^n$ be a code. **Nearest codeword decoding** maps a received word $y \in A^n$ to a codeword $c \in C$ with $d(y, c)$ as small as possible. When codewords tie, the decoder may report a failure or pick one by a fixed rule.
:::

::: lean def:chan-nearest
:::

The rule assumes that few errors are more likely than many, and @sec:chan-channel shows when this is right.

::: algorithm alg:chan-nearest (Nearest codeword decoding by search)
1. let $b \leftarrow$ none and $\mathit{best} \leftarrow \infty$
2. for each codeword $c_i$ of $C$, in order
3. | compute $e = d(c_i, y)$
4. | if $e < \mathit{best}$, let $b \leftarrow i$, $\mathit{best} \leftarrow e$ and mark $b$ unique
5. | else if $e = \mathit{best}$, mark $b$ not unique
6. return $b$ and its mark
:::

::: lean alg:chan-nearest
:::

```go file=examples/D5/channel/channel.go region=nearest
bestDist := math.MaxInt
for i, c := range code {
    d := Dist(c, y)
    if d < bestDist {
        best, bestDist, unique = i, d, true
    } else if d == bestDist {
        unique = false
    }
}
return best, unique
```

## Detecting and correcting errors

A code $C$ detects $s$ errors if a codeword changed in at least 1 and at most $s$ positions is never a codeword. Nearest codeword decoding corrects $t$ errors if, whenever $d(y, c) \le t$ for some $c \in C$, the codeword $c$ is the only nearest codeword to $y$.

::: theorem thm:chan-correct-detect (Detection and correction)
Let $C$ be a code with minimum distance $d$.

1. If $d \ge s + 1$, then $C$ detects $s$ errors.
2. If $d \ge 2t + 1$, then nearest codeword decoding corrects $t$ errors.
:::

::: proof
For part 1, let $y$ differ from $c \in C$ in $i$ positions, $1 \le i \le s$. Then $y \ne c$ and $d(y, c) \le s < d$, so $y \notin C$.

For part 2, let $d(y, c) \le t$ and let $c' \ne c$ be another codeword. The triangle inequality gives
$$ 2t + 1 \le d(c, c') \le d(c, y) + d(y, c') \le t + d(y, c') , $$
so $d(y, c') \ge t + 1 > d(y, c)$.
:::

::: lean thm:chan-correct-detect
:::

So the balls $B(c, t)$ for $c \in C$ do not meet, and the decoder maps each ball to its center, as in @fig:chan-balls. Both bounds are sharp: $d$ errors can turn one codeword into another, and $t$ errors with $2t \ge d$ can stop halfway (@exr:chan-correct-sharp).

::: figure fig:chan-balls {fig=d5-chan-balls width=1}
Codewords (dots) at distance at least $2t + 1$ have disjoint balls of radius $t$. A word $y$ with at most $t$ errors stays in the ball of the codeword sent. Words in the gray region are more than $t$ from every codeword.
:::

::: example ex:chan-no-six (No code of length 6 carries 4 bits through one error)
A binary code of length 6 with 16 codewords that corrects one error has $d \ge 3$, as @sec:chan-opening showed. Its 16 balls of radius 1 do not meet, and each holds $V_2(6, 1) = 7$ words. That needs 112 words, but there are only $2^6 = 64$. For length 7, $16 \cdot 8 = 2^7$, so the balls of the Hamming code fill all words of length 7. Chapter 3 calls such codes perfect.
:::

::: example ex:chan-detect-correct (What each code does)
The parity code has $d = 2$, so it detects one error and corrects none, as A1 found. The Hamming code has $d = 3$, so it detects two errors or corrects one, but not both at once. Two errors turn $0000000$ into $1100000$, which is not a codeword, so they are detected. But the decoder maps $1100000$ to the codeword $1110000$, which is wrong.
:::

## Erasures

Some channels lose a letter, and the receiver sees a mark $?$ in its place, an erasure. The receiver knows where the erasures are, which makes them half as costly as errors.

::: proposition prop:chan-erasures (Errors and erasures)
Let $C$ have minimum distance $d$. Suppose a codeword $c$ is sent, $e$ of its positions are erased, and at most $t$ of the other positions are wrong, where $2t + e \le d - 1$. Then $c$ is the only codeword nearest to $y$ on the positions that are not erased. In particular $C$ corrects $e$ erasures when $d \ge e + 1$.
:::

::: proof
Let $d_S(u, v)$ count the positions where $u$ and $v$ differ among the $n - e$ positions $S$ that are not erased. For codewords $c \ne c'$, at most $e$ of the positions where they differ lie outside $S$, so $d_S(c, c') \ge d - e \ge 2t + 1$. The distance $d_S$ has the triangle inequality, so the proof of @thm:chan-correct-detect part 2 applies to $d_S$.
:::

::: lean prop:chan-erasures
:::

The Hamming code corrects two erasures, or one error, but not always one of each. Send $0000000$, erase bit 1 and flip bit 2. The received word $?100000$ differs in one place from $0000000$ and in one place from $1110000$ on the positions that are not erased. The function `NearestErasures` of the package decodes this way.

::: check chk:chan-codes
1. Find the rate, the minimum distance and the relative distance of the $(6, 8, 3)$ code of @sec:chan-opening.
2. A code has minimum distance 7. List the pairs $(t, e)$ with $t \ge 1$ that @prop:chan-erasures allows.
3. Why can no code with two codewords at distance 4 correct two errors?
:::
