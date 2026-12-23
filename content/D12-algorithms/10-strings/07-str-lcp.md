---
title: The lcp array
---

## Longest common prefixes

Neighbours in the suffix array share long prefixes. For two words $u$ and $v$ let $\operatorname{lcp}(u, v)$ be the length of their longest common prefix.

::: definition def:str-lcp (The lcp array)
Let $\mathrm{sa}$ be the suffix array of a word $s$ of length $n$. The **lcp array** of $s$ is given by $\mathrm{lcp}[0] = 0$ and
$$ \mathrm{lcp}[i] = \operatorname{lcp}\bigl(s[\mathrm{sa}[i-1]:], \, s[\mathrm{sa}[i]:]\bigr) \quad \text{for } 1 \le i < n . $$
:::

::: lean def:str-lcp
:::

For banana the array is $(0, 1, 3, 0, 0, 2)$, as in @fig:str-suffix-array. The largest entry, 3, belongs to ana and anana, and ana is the longest factor of banana that occurs twice. This holds in general. A factor that occurs at two positions $i$ and $j$ is a common prefix of $s[i:]$ and $s[j:]$. Every suffix between these two in the sorted order shares that prefix, so two neighbours share it too. So the longest repeated factor of $s$ has length $\max_i \mathrm{lcp}[i]$, and it starts at $\mathrm{sa}[i]$ for an $i$ where the maximum is reached.

Comparing the neighbours letter by letter takes $O(n^2)$ steps in the worst case, as for $s = a^n$. The next method takes $O(n)$ steps. It visits the suffixes in the order of the text, $s[0:], s[1:], \dots$, and not in the order of the array.

## The method of Kasai and others

For each position $i$ with $\mathrm{rank}[i] > 0$, let $h(i) = \mathrm{lcp}[\mathrm{rank}[i]]$. This is the lcp of the suffix $s[i:]$ with the suffix directly before it in the sorted order. Put $h(i) = 0$ when $\mathrm{rank}[i] = 0$.

::: theorem thm:str-kasai (The lcp drops by at most one) {lean="none: this library has the lcp array, but not the bound that the lcp drops by at most one along the text"}
For $0 \le i < n - 1$, $h(i + 1) \ge h(i) - 1$. So @alg:str-kasai below computes the lcp array with at most $3n$ comparisons of letters, in $O(n)$ steps.
:::

::: proof
If $h(i) \le 1$ there is nothing to prove. Let $h(i) = h \ge 2$, and let $s[j:]$ be the suffix directly before $s[i:]$ in the sorted order. The two suffixes share the first $h$ letters, and $s[j:] < s[i:]$. Remove the first letter of each. Then $s[j+1:] < s[i+1:]$, and these two suffixes share the first $h - 1$ letters. Every suffix $v$ with $s[j+1:] \le v < s[i+1:]$ also starts with these $h - 1$ letters. This holds in particular for the suffix directly before $s[i+1:]$, so $h(i + 1) \ge h - 1$.

For the cost, look at @alg:str-kasai. When line 4 starts for $i$, the value of $h$ is at most $h(i)$, by the first part. So the first $h$ letters of the two suffixes match, and line 4 ends with $h = h(i)$. Line 5 lowers $h$ by at most 1 for each $i$. The reset of line 3 lowers nothing: there $h(i) = 0$, so $h(i - 1) \le 1$ and $h$ is already 0. So $h$ falls at most $n$ times in total, and it never exceeds $n$. Each comparison that matches raises $h$ by 1, so there are at most $2n$ of them, and each $i$ makes at most one comparison that fails.
:::

::: algorithm alg:str-kasai (The lcp array in linear time)
Input: a word $s$ of length $n$ and its suffix array $\mathrm{sa}$.

1. compute $\mathrm{rank}$ from $\mathrm{sa}$, and set $h = 0$
2. for $i = 0, 1, \dots, n - 1$:
3. $\quad$ if $\mathrm{rank}[i] = 0$: set $h = 0$ and go to the next $i$
4. $\quad$ let $j = \mathrm{sa}[\mathrm{rank}[i] - 1]$; while $s_{i+h} = s_{j+h}$, with both positions in $s$: set $h = h + 1$
5. $\quad$ set $\mathrm{lcp}[\mathrm{rank}[i]] = h$, and if $h > 0$ set $h = h - 1$
:::

```go file=examples/D12/strings/suffix.go region=kasai
h := 0
for i := 0; i < n; i++ { // the suffixes in the order of the text
    if rank[i] == 0 {
        h = 0
        continue
    }
    j := sa[rank[i]-1] // the suffix directly before s[i:] in the array
    for i+h < n && j+h < n && s[i+h] == s[j+h] {
        h++
    }
    lcp[rank[i]] = h
    if h > 0 {
        h-- // the lcp drops by at most one
    }
}
```

The Go test compares the result with a direct computation on random words.

## Distinct substrings

The lcp array counts the distinct factors of a word. The count by brute force puts all $n(n + 1)/2$ factors into a set.

::: proposition prop:str-distinct-substrings (Distinct substrings) {lean="none: the proof needs a bijection between the distinct substrings and the prefixes of the suffixes longer than the lcp, and it is long"}
A word $s$ of length $n$ has exactly $n(n + 1)/2 - \sum_{i} \mathrm{lcp}[i]$ distinct nonempty factors.
:::

::: proof
Each nonempty factor is a nonempty prefix of a suffix. Go through the suffixes in sorted order, and count the prefixes of each suffix that did not occur as prefixes of an earlier suffix. The prefixes of $s[\mathrm{sa}[i]:]$ of length at most $\mathrm{lcp}[i]$ occurred before, as prefixes of $s[\mathrm{sa}[i - 1]:]$. A longer prefix $x$ did not. If $x$ were a prefix of an earlier suffix $v$, then every suffix between $v$ and $s[\mathrm{sa}[i]:]$ would start with $x$, the one at $i - 1$ too. So the suffix at $i$ adds $(n - \mathrm{sa}[i]) - \mathrm{lcp}[i]$ new factors. The lengths $n - \mathrm{sa}[i]$ add up to $n(n + 1)/2$.
:::

For banana this gives $21 - 6 = 15$ distinct factors. The Go function `DistinctSubstrings` computes the count in $O(n \log n)$ steps, and the test compares it with a set of all factors.

## Suffix trees

Draw the sorted suffixes as paths from a root. Suffixes with a common prefix share the path of that prefix and split where they differ. Then replace each chain of nodes with one child by one edge that carries a word. If no suffix is a prefix of another, the result is the **suffix tree** of $s$. To ensure this, one adds at the end a new letter $\#$ that occurs nowhere in $s$. The tree has $n + 1$ leaves, one for each suffix of $s\#$, and each inner node has at least two children, so there are at most $n$ inner nodes. An edge stores its word as two positions in $s$, so the tree takes $O(n)$ space.

The two structures carry the same information. The leaves of the suffix tree, read from left to right with the children of each node in the order of their first letters, give the suffix array. The lcp of two neighbouring leaves is the length of the word on the path to their lowest common ancestor. Conversely, a scan of the suffix array with a stack builds the suffix tree from $\mathrm{sa}$ and $\mathrm{lcp}$ in $O(n)$ steps. Weiner built the tree in linear time in 1973 [@weiner1973]. The suffix array needs less memory, and with its lcp array it does most of the work of the tree.

::: check chk:str-lcp
1. Compute the lcp array of abaab from its suffix array, and its longest repeated factor.
2. How many distinct nonempty factors does $a^n$ have? Check the formula of @prop:str-distinct-substrings.
3. In the proof of @thm:str-kasai, why must $h(i)$ be at least 2 for the argument? What happens when $h(i) = 1$?
:::
