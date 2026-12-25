---
title: Descents and the major index
---

A descent is a place where the permutation goes down. The number of descents has a new distribution, the subject of the next section. The sum of the descent places, the major index, has the distribution of the inversions. MacMahon found this in 1913, and Foata gave a bijection that explains it in 1968.

## Descents

::: definition def:pst-descent (Descent)
A **descent** of $w \in S_n$ is a place $i \in [n - 1]$ with $w_i > w_{i+1}$. The [descent set]{.idx} $\operatorname{Des}(w)$ is the set of the descents, and $\operatorname{des}(w) = |\operatorname{Des}(w)|$. A place $i \in [n - 1]$ with $w_i < w_{i+1}$ is an [ascent]{.idx}.
:::

::: lean def:pst-descent
:::

::: definition def:pst-major-index (Major index)
The **major index** of $w$ is the sum of its descents,
$$ \operatorname{maj}(w) = \sum_{i \in \operatorname{Des}(w)} i . $$
:::

::: lean def:pst-major-index
:::

Draw $w$ as a path through the points $(i, w_i)$, as in @fig:pst-major-index. The descents are the falling steps, and the major index adds their places. For $w = 25317846$ the descent set is $\{2, 3, 6\}$, so $\operatorname{des}(w) = 3$ and $\operatorname{maj}(w) = 11$. Here $\operatorname{inv}(w) = 9$, so the two statistics differ on $w$.

::: figure fig:pst-major-index {fig=d2-pst-major-index width=0.9}
The mountain range of $w = 25317846$, coloured: rising steps solid, falling steps dashed. The descents are the places 2, 3 and 6, and $\operatorname{maj}(w) = 2 + 3 + 6 = 11$.
:::

A descent is an inversion of two neighbours, so $\operatorname{des}(w) \le \operatorname{inv}(w)$. The largest major index is $1 + 2 + \dots + (n - 1) = \binom{n}{2}$, at $n (n - 1) \cdots 1$, the same as the largest number of inversions. A permutation is determined by much more than its descent set. The permutations with $\operatorname{Des}(w) \subseteq \{k\}$, for instance, are those that increase up to place $k$ and from place $k + 1$ on. They are fixed by the set of their first $k$ values, so there are $\binom{n}{k}$ of them.

## MacMahon's theorem

::: theorem thm:pst-macmahon (MacMahon's theorem) {lean="none: needs Foata or a second insertion argument"}
The statistics $\operatorname{maj}$ and $\operatorname{inv}$ are equidistributed on $S_n$:
$$ \sum_{w \in S_n} q^{\operatorname{maj}(w)} = \sum_{w \in S_n} q^{\operatorname{inv}(w)} = \prod_{k=1}^{n} \bigl(1 + q + \dots + q^{k-1}\bigr) . $$ {#eq:pst-macmahon}
:::

::: proof
We insert the letter $n$ into a permutation $v \in S_{n-1}$. There are $n$ gaps: before $v_1$, between $v_i$ and $v_{i+1}$ for $1 \le i \le n - 2$, and after $v_{n-1}$. Each $w \in S_n$ arises once, from the $v$ that remains when we erase $n$. We show that the $n$ insertions raise the major index by $0, 1, \dots, n - 1$, each once. Then the generating polynomial of $\operatorname{maj}$ on $S_n$ is $1 + q + \dots + q^{n-1}$ times that on $S_{n-1}$, and induction from $S_1$ gives @eq:pst-macmahon.

Let $d = \operatorname{des}(v)$, and let $w$ be $v$ with $n$ in a gap. Each descent of $v$ before the gap stays a descent of $w$ at the same place. Each descent after the gap moves one place to the right. There are four kinds of gaps.

1. The gap after $v_{n-1}$: $v_{n-1} < n$ is an ascent, and nothing moves. The major index rises by 0.
2. The gap before $v_1$: $n > v_1$ is a new descent at place 1, and all $d$ descents move. The major index rises by $d + 1$.
3. The gap after a descent $i$ of $v$: the descent at $i$ becomes the ascent $v_i < n$, and $n > v_{i+1}$ is a new descent at $i + 1$. With $m$ descents of $v$ after $i$, the rise is $(i + 1) - i + m = 1 + m$. Taken from right to left, the $d$ descents have $m = 0, 1, \dots, d - 1$, so they give the rises $1, 2, \dots, d$.
4. The gap after an ascent $i$ of $v$ with $i \le n - 2$: the new descent is at $i + 1$, and the rise is $i + 1 + m$, with $m$ as before. If $a$ ascents of $v$ come before $i$, then $i - 1 = a + (d - m)$, so the rise is $d + 2 + a$. Taken from left to right, the $n - 2 - d$ ascents give $d + 2, d + 3, \dots, n - 1$.

Together the rises are $0$, then $1, \dots, d$, then $d + 1$, then $d + 2, \dots, n - 1$: each of $0, 1, \dots, n - 1$ once.
:::

For $n = 3$ and $v = 21$, with $d = 1$, the gaps give $213$ (rise 0), $321$ (rise 2), $231$ (rise 1). Indeed $\operatorname{maj}(21) = 1$, and the three results have major index 1, 3 and 2.

::: definition def:pst-mahonian (Mahonian statistic)
A permutation statistic is **Mahonian** if it is equidistributed with $\operatorname{inv}$ on $S_n$ for every $n$.
:::

::: lean def:pst-mahonian
:::

::: corollary cor:pst-mahonian (Mahonian numbers) {lean="none: rests on MacMahon"}
The statistic $\operatorname{maj}$ is Mahonian. Let $I(n, k)$ be the number of $w \in S_n$ with $\operatorname{inv}(w) = k$. Then $I(n, k)$ is also the number of $w \in S_n$ with $\operatorname{maj}(w) = k$, and
$$ I(n, k) = I\bigl(n, \tbinom{n}{2} - k\bigr), \qquad I(n, k) = \sum_{j=0}^{\min(k, n-1)} I(n - 1, k - j) . $$ {#eq:pst-mahonian-rec}
:::

::: proof
The first claim is @thm:pst-macmahon. The symmetry was shown after @thm:pst-inversion-gf. The recurrence compares the coefficients of $q^k$ in $\sum_k I(n, k) q^k = (1 + q + \dots + q^{n-1}) \sum_k I(n - 1, k) q^k$.
:::

The numbers $I(n, k)$ are the [Mahonian numbers]{.idx}. By @exr:pst-inverse-inversions, $\operatorname{inv}(w^{-1}) = \operatorname{inv}(w)$, so $w \mapsto \operatorname{maj}(w^{-1})$ is also Mahonian.

## Foata's bijection

The proof by insertion compares two products. Foata found a bijection $F$ of $S_n$ with $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$ [@foata1968]. It reads $w$ from left to right and builds a word $u$ with $\operatorname{inv}(u) = \operatorname{maj}(w_1 \cdots w_i)$ after each step.

::: algorithm alg:pst-foata (Foata's bijection)
1. input: a permutation $w = w_1 \cdots w_n$
2. $u \leftarrow w_1$
3. for $i = 2, 3, \dots, n$:
4. | $x \leftarrow w_i$
5. | if the last letter of $u$ is larger than $x$: cut $u$ after each letter larger than $x$
6. | else: cut $u$ after each letter smaller than $x$
7. | in each block, move the last letter to the front
8. | append $x$ to $u$
9. return $u$
:::

```go file=examples/D2/permstat/foata.go region=foata
for _, x := range w {
    if len(u) > 0 {
        big := u[len(u)-1] > x // the side of x of the last letter of u
        var out []int
        start := 0
        for i, y := range u {
            if (y > x) == big { // y ends a block: move it to the front
                out = append(out, y)
                out = append(out, u[start:i]...)
                start = i + 1
            }
        }
        u = out
    }
    u = append(u, x)
}
```

@fig:pst-foata runs the algorithm on $w = 315426$, with $\operatorname{maj}(w) = 1 + 3 + 4 = 8$.

::: figure fig:pst-foata {fig=d2-pst-foata width=1.0}
Foata's bijection on $w = 315426$. Each row cuts the word $u$ into blocks for the next letter $x$, moves the last letter of each block to its front, coloured, and appends $x$. The result $534126$ has 8 inversions, and $\operatorname{maj}(w) = 8$.
:::

::: theorem thm:pst-foata (Foata's theorem) {lean="none: a long bijection"}
The map $F$ of @alg:pst-foata is a bijection from $S_n$ to $S_n$ with $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$ and with the same last letter as $w$.
:::

::: proof
The word $u$ always holds the letters $w_1, \dots, w_{i-1}$, so $F(w) \in S_n$ ends in $w_n$. We show that one step raises $\operatorname{inv}(u)$ by the rise of the major index from $w_1 \cdots w_{i-1}$ to $w_1 \cdots w_i$. That rise is $i - 1$ if $w_{i-1} > x$ and 0 if $w_{i-1} < x$, and $w_{i-1}$ is the last letter of $u$.

Let the last letter of $u$ be larger than $x$. Each block is a run of letters smaller than $x$ followed by one letter larger than $x$. Moving the large letter to the front puts it before the small letters of its block, which adds one inversion for each small letter. Pairs in different blocks keep their order. Then $x$ comes after the large letters, one per block, which adds one inversion for each large letter. So $\operatorname{inv}$ rises by the number of letters of $u$, which is $i - 1$.

Let the last letter of $u$ be smaller than $x$. Each block is a run of letters larger than $x$ followed by one letter smaller than $x$. Moving the small letter to the front removes one inversion for each large letter of its block. Then $x$ comes after the large letters, which adds one inversion for each. So $\operatorname{inv}$ does not change.

So $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$. To invert $F$, note that $x = w_n$ is the last letter of $F(w)$. Remove it. The first letter of the rest is larger than $x$ in the first case and smaller in the second, since it is the moved letter of the first block. So we know the case, and the blocks: each starts with a letter on the same side of $x$ as the first letter, followed by letters on the other side. Moving each first letter back to the end of its block gives the word of the step before. Repeat until one letter is left. So $F$ has an inverse.
:::

The test `TestFoata` checks the theorem and the inverse for $n \le 8$. Since $F$ keeps the last letter, $\operatorname{inv}$ and $\operatorname{maj}$ are equidistributed also on the permutations that end in a given letter (@exr:pst-last-letter).

::: check chk:pst-major-index
1. Find $\operatorname{Des}(w)$, $\operatorname{des}(w)$, $\operatorname{maj}(w)$ and $\operatorname{inv}(w)$ for $w = 41532$.
2. Run @alg:pst-foata on $w = 2431$ and check that $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$.
:::
