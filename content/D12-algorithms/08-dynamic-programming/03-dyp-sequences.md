---
title: Subsequences and alignments
---

## Increasing subsequences

Chapter 4 of D1 dealt cards into piles to find a longest increasing subsequence of $a_1, \dots, a_n$ in $O(n \log n)$ steps (@alg:patience-sorting, @prop:patience-sorting). Here is the plain dynamic program, and then the piles again as a better table for the same problem.

Let $\ell(j)$ be the length of a longest increasing subsequence that ends at $a_j$. Such a subsequence is the one term $a_j$, or a longest one that ends at some $a_i$ with $i < j$ and $a_i < a_j$, followed by $a_j$. So
$$
\ell(j) = 1 + \max\{\ell(i) : i < j,\ a_i < a_j\},
$$
with the maximum of the empty set taken as 0, and the answer is $\max_j \ell(j)$. The subproblem $j$ has $j - 1$ arcs, so the cost is $O(n^2)$ by @prop:dyp-memo-cost. For $3, 1, 4, 1, 5, 9, 2, 6, 5, 3$ the values are $1, 1, 2, 1, 3, 4, 2, 4, 3, 3$, and the answer is 4, for example $1, 4, 5, 6$.

```go file=examples/D12/dynprog/sequences.go region=lis
l := make([]int, len(a)) // l[j] is the longest increasing subsequence that ends at a[j]
for j := range a {
    l[j] = 1
    for i := 0; i < j; i++ {
        if a[i] < a[j] {
            l[j] = max(l[j], l[i]+1)
        }
    }
    best = max(best, l[j])
}
```

::: algorithm alg:dyp-lis (Longest increasing subsequence by a table of ends)
Input: a sequence $a_1, \dots, a_n$ of numbers.

1. set $L = 0$
2. for $j = 1, \dots, n$:
3. $\quad$ find the least $k$ with $1 \le k \le L$ and $T[k] \ge a_j$, by binary search, or set $k = L + 1$ if there is none
4. $\quad$ set $T[k] = a_j$, and if $k = L + 1$ set $L = L + 1$
5. return $L$
:::

The array $T$ holds the tops of the piles of @alg:patience-sorting. The proposition below reads them as a table of a dynamic program.

::: proposition prop:dyp-lis-patience (The tops are the least ends) {lean="none: this library has not stated patience sorting yet"}
After step $j$ of @alg:dyp-lis, for each $k \le L$, the entry $T[k]$ is the least last term of an increasing subsequence of length $k$ in $a_1, \dots, a_j$, and no increasing subsequence of length $L + 1$ exists. So $T[1] < T[2] < \dots < T[L]$, and the output $L$ is the length of a longest increasing subsequence.
:::

::: proof
Write $E_j(k)$ for the least last term of an increasing subsequence of length $k$ in $a_1, \dots, a_j$, with $E_j(k) = \infty$ if there is none. The values $E_j(k)$ increase strictly in $k$: if a subsequence of length $k + 1$ ends at $e$, its first $k$ terms end below $e$.

Use induction on $j$, with nothing to prove for $j = 0$. An increasing subsequence of $a_1, \dots, a_j$ either avoids $a_j$, or it ends at $a_j$ and its other terms form a subsequence of $a_1, \dots, a_{j-1}$ that ends below $a_j$. So $E_j(k) = a_j$ if $E_{j-1}(k-1) < a_j < E_{j-1}(k)$ or $k = 1$ and $a_j < E_{j-1}(1)$, and $E_j(k) = E_{j-1}(k)$ in all other cases. Since the $E_{j-1}$ increase, the only $k$ that can change is the least $k$ with $E_{j-1}(k) \ge a_j$. This is the $k$ of step 3, and step 4 sets $T[k] = a_j$. If $k = L + 1$, then $a_j$ ends a subsequence of length $L + 1$, so $L$ grows by one.
:::

The table $\ell$ has one entry for each position. The table $T$ has one entry for each length and keeps only the best end for that length. This is a smaller set of subproblems with the same information, and the order of $T$ allows binary search. Thus the cost drops from $O(n^2)$ to $O(n \log n)$.

## Longest common subsequences

A sequence $z$ is a *subsequence* of $x$ if $z$ comes from $x$ by deleting some terms, with the order kept. For the words ALGEBRA and LIBRARY, LBRA is a subsequence of both.

::: definition def:dyp-lcs (Longest common subsequence)
Let $x = x_1 \cdots x_m$ and $y = y_1 \cdots y_n$ be words over an alphabet. A **longest common subsequence** of $x$ and $y$ is a word of largest length that is a subsequence of both $x$ and $y$. Write $\operatorname{lcs}(x, y)$ for its length.
:::

::: lean def:dyp-lcs
:::

The subproblems are the pairs of prefixes. Let $x_{\le i} = x_1 \cdots x_i$ and $c(i, j) = \operatorname{lcs}(x_{\le i}, y_{\le j})$.

::: theorem thm:dyp-lcs (The recurrence for common subsequences)
For all $i, j \ge 0$, $c(i, 0) = c(0, j) = 0$. For $i, j \ge 1$,
$$
c(i, j) = \begin{cases} c(i - 1, j - 1) + 1 & \text{if } x_i = y_j, \\ \max\bigl(c(i - 1, j),\ c(i, j - 1)\bigr) & \text{if } x_i \ne y_j. \end{cases}
$$
:::

::: proof
An empty word has only the empty subsequence, so the first line holds. Let $i, j \ge 1$, and let $z = z_1 \cdots z_k$ be a longest common subsequence of $x_{\le i}$ and $y_{\le j}$.

Let $x_i = y_j$. If $z_k \ne x_i$, or $z$ is empty, then $z x_i$ is a longer common subsequence, which is false. So $z_k = x_i = y_j$. We may take the term $z_k$ from position $i$ of $x$ and from position $j$ of $y$, since both are the last letters. Then $z_1 \cdots z_{k-1}$ is a common subsequence of $x_{\le i-1}$ and $y_{\le j-1}$, so $k - 1 \le c(i-1, j-1)$. Conversely, a common subsequence of the shorter prefixes, followed by $x_i$, is one of $x_{\le i}$ and $y_{\le j}$. So $c(i, j) = c(i-1, j-1) + 1$.

Let $x_i \ne y_j$. The last term of $z$ cannot use both $x_i$ and $y_j$. If it does not use $x_i$, then $z$ is a common subsequence of $x_{\le i-1}$ and $y_{\le j}$. If it does not use $y_j$, then $z$ is one of $x_{\le i}$ and $y_{\le j-1}$. So $k$ is at most the maximum, and the maximum is at most $k$, since a common subsequence of shorter prefixes is one of $x_{\le i}$ and $y_{\le j}$.
:::

::: lean thm:dyp-lcs
:::

::: algorithm alg:dyp-lcs (Longest common subsequence)
Input: words $x_1 \cdots x_m$ and $y_1 \cdots y_n$.

1. set $c(i, 0) = 0$ and $c(0, j) = 0$ for all $i$ and $j$
2. for $i = 1, \dots, m$, for $j = 1, \dots, n$: compute $c(i, j)$ by @thm:dyp-lcs
3. set $i = m$, $j = n$ and $z$ empty; while $i > 0$ and $j > 0$:
4. $\quad$ if $x_i = y_j$: put $x_i$ in front of $z$, and set $i = i - 1$, $j = j - 1$
5. $\quad$ else if $c(i - 1, j) \ge c(i, j - 1)$: set $i = i - 1$, else set $j = j - 1$
6. return $z$
:::

The table has $(m+1)(n+1)$ entries and each uses at most three others, so the time and the space are $O(mn)$. The walk back takes at most $m + n$ steps. @fig:dyp-lcs-table shows the table for ALGEBRA and LIBRARY.

::: figure fig:dyp-lcs-table {fig=d12-dyp-lcs-table width=0.62}
The table $c(i, j)$ for the prefixes of ALGEBRA (rows) and LIBRARY (columns). The shaded cells are the walk back from the corner, and the matches L, B, R, A on it, in the accent colour, spell a longest common subsequence of length 4.
:::

```go file=examples/D12/dynprog/sequences.go region=lcs
c := make([][]int, m+1) // c[i][j] is the length for the prefixes x[:i] and y[:j]
for i := range c {
    c[i] = make([]int, n+1)
}
for i := 1; i <= m; i++ {
    for j := 1; j <= n; j++ {
        if x[i-1] == y[j-1] {
            c[i][j] = c[i-1][j-1] + 1
        } else {
            c[i][j] = max(c[i-1][j], c[i][j-1])
        }
    }
}
```

Each row of the table uses only the row above it. So two rows give $\operatorname{lcs}(x, y)$ in $O(n)$ space, but the walk back then has no table to walk on. Hirschberg found a way around this [@hirschberg1975]. He computes the middle row from the top and from the bottom, finds where an optimal path crosses it, and recurses on the two halves. The time stays $O(mn)$ and the space drops to $O(m + n)$, with the subsequence itself as the output (@exr:dyp-hirschberg).

## Edit distance

A spelling checker looks for a word in a dictionary that is near a word that the user typed. One measure of near counts the changes of one letter each. An *insertion* puts one letter into the word, a *deletion* removes one letter, and a *substitution* replaces one letter by another.

The changes are easier to count in a picture. Write $x$ above $y$, letter by letter, with a gap symbol $-$ in some places, so that both rows have the same length and no column holds two gaps. This is a **sequence alignment** of $x$ and $y$. A column $(a, b)$ with $a \ne b$ is a substitution, a column $(a, -)$ is a deletion, and a column $(-, b)$ is an insertion. The cost of the alignment is the number of columns whose two entries differ.

::: definition def:dyp-edit-distance (Edit distance)
The *edit distance* $d(x, y)$ of two words $x$ and $y$ is the least cost of an alignment of $x$ and $y$.
:::

::: lean def:dyp-edit-distance
:::

Each alignment of cost $k$ gives a list of $k$ changes that turns $x$ into $y$. Wagner and Fischer showed the converse: the least number of changes that turns $x$ into $y$ is the least cost of an alignment [@wagner1974]. So $d(x, y)$ is the least number of insertions, deletions and substitutions that turns $x$ into $y$. This is the distance that Levenshtein used for codes that correct such errors [@levenshtein1966]. For example $d(\text{kitten}, \text{sitting}) = 3$: substitute k by s and e by i, and insert g.

::: theorem thm:dyp-edit-distance (The recurrence for edit distance)
Let $d(i, j) = d(x_{\le i}, y_{\le j})$. Then $d(i, 0) = i$, $d(0, j) = j$, and for $i, j \ge 1$,
$$
d(i, j) = \min\bigl(d(i - 1, j) + 1,\ d(i, j - 1) + 1,\ d(i - 1, j - 1) + [x_i \ne y_j]\bigr),
$$
where $[x_i \ne y_j]$ is 1 if the letters differ and 0 if they are equal.
:::

::: proof
An alignment of $x_{\le i}$ with the empty word has $i$ columns $(a, -)$, so $d(i, 0) = i$, and in the same way $d(0, j) = j$. Let $i, j \ge 1$. The last column of an alignment of $x_{\le i}$ and $y_{\le j}$ is $(x_i, -)$, $(-, y_j)$ or $(x_i, y_j)$. When it is removed, the rest is an alignment of $x_{\le i-1}$ and $y_{\le j}$, of $x_{\le i}$ and $y_{\le j-1}$, or of $x_{\le i-1}$ and $y_{\le j-1}$. The cost of the last column is 1, 1 or $[x_i \ne y_j]$. So the cost of an optimal alignment is at least the minimum. Conversely, each of the three cases, with an optimal alignment of the smaller prefixes, gives an alignment of $x_{\le i}$ and $y_{\le j}$ with that cost. So $d(i, j)$ is at most the minimum.
:::

::: lean thm:dyp-edit-distance
:::

::: algorithm alg:dyp-edit-distance (Edit distance)
Input: words $x_1 \cdots x_m$ and $y_1 \cdots y_n$.

1. set $d(i, 0) = i$ for $i = 0, \dots, m$ and $d(0, j) = j$ for $j = 0, \dots, n$
2. for $i = 1, \dots, m$, for $j = 1, \dots, n$: compute $d(i, j)$ by @thm:dyp-edit-distance
3. return $d(m, n)$, and walk back from $(m, n)$ through a term that gives the minimum to find an optimal alignment
:::

```go file=examples/D12/dynprog/sequences.go region=edit-distance
d := make([][]int, m+1) // d[i][j] is the distance of x[:i] and y[:j]
for i := range d {
    d[i] = make([]int, n+1)
    d[i][0] = i
}
for j := 0; j <= n; j++ {
    d[0][j] = j
}
for i := 1; i <= m; i++ {
    for j := 1; j <= n; j++ {
        sub := 1
        if x[i-1] == y[j-1] {
            sub = 0
        }
        d[i][j] = min(d[i-1][j]+1, d[i][j-1]+1, d[i-1][j-1]+sub)
    }
}
```

The cost is again $O(mn)$ time, and two rows give the distance in $O(n)$ space. An optimal alignment need not be unique. @fig:dyp-alignment shows two alignments of LOGARITHM and ALGORITHM, each of cost 3, and these two are all the optimal ones.

::: figure fig:dyp-alignment {fig=d12-dyp-alignment width=0.8}
Two optimal alignments of LOGARITHM and ALGORITHM. The columns that cost 1 are in the accent colour. The first uses three substitutions. The second uses an insertion, a substitution and a deletion. Both cost 3, so $d = 3$.
:::

The edit distance is a metric on words: it is 0 only for equal words, it is symmetric, and it satisfies the triangle inequality, since two lists of changes can be joined. In biology the letters are the bases of DNA or the amino acids of a protein. Needleman and Wunsch scored an alignment of two proteins with a score for each pair of letters and a penalty for each gap. They found the best score by a table of this form [@needleman1970].

::: check chk:dyp-sequences
1. Find $\ell(j)$ and the table $T$ after each step for $2, 7, 1, 8, 2, 8$.
2. Compute the table $c(i, j)$ for $x = \text{ABCB}$ and $y = \text{BACB}$, and a longest common subsequence.
3. Compute $d(\text{cat}, \text{act})$ and give an optimal alignment.
:::
