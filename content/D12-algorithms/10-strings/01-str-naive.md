---
title: Strings and the naive matcher
---

## Words, prefixes and suffixes

An alphabet $\Sigma$ is a finite set of letters, and a word over $\Sigma$ is a finite sequence of letters (@def:word). In programs a word is a string, and the two names mean the same thing here. We write $|w|$ for the length of $w$ and number the letters from 0, so that $w = w_0 w_1 \cdots w_{n-1}$ with $n = |w|$. This is the order of the Go package, where `w[i]` is the letter $w_i$. For $0 \le i \le j \le n$ we write $w[i:j]$ for the factor $w_i \cdots w_{j-1}$, of length $j - i$, as in Go. The empty word $\varepsilon$ has length 0.

A word $u$ is a prefix of $w$ if $w = uv$ for some word $v$, and a suffix of $w$ if $w = vu$. It is a factor, or substring, of $w$ if $w = vuv'$. So the prefixes of $w$ are the words $w[0:q]$ for $0 \le q \le n$, and the suffixes are the words $w[i:n]$. We also write $w[i:]$ for the suffix $w[i:n]$. A prefix or suffix of $w$ is proper if it is not $w$ itself. The relations are partial orders on words, and $\varepsilon$ is a prefix and a suffix of every word.

## The matching problem

Let a text $t$ of length $n$ and a pattern $p$ of length $m \le n$ be words over $\Sigma$. A shift $s$ with $0 \le s \le n - m$ is an occurrence of $p$ in $t$ if $t[s:s+m] = p$. The problem of **string matching** is to find all occurrences of $p$ in $t$. Programs for it are matchers. A text editor runs a matcher at each search, and a search in a genome runs one over billions of letters.

We count the comparisons of a letter of $p$ with a letter of $t$. Each matcher of this chapter does $O(1)$ other work per comparison, so on the word RAM (@def:amz-word-ram) the count bounds the time up to a constant factor.

## The naive matcher

The direct method tries each shift. At a shift $s$ it compares $p_0$ with $t_s$, then $p_1$ with $t_{s+1}$, and so on, until a pair differs or all $m$ letters match.

::: algorithm alg:str-naive (Naive string matching)
Input: a text $t$ of length $n$ and a pattern $p$ of length $m \le n$.

1. for $s = 0, 1, \dots, n - m$:
2. $\quad$ set $j = 0$; while $j < m$ and $t_{s+j} = p_j$: set $j = j + 1$
3. $\quad$ if $j = m$: report the occurrence $s$
:::

```go file=examples/D12/strings/naive.go region=naive
for s := 0; s+m <= n; s++ { // try each shift
    j := 0
    for j < m {
        cmp++
        if t[s+j] != p[j] {
            break // the first mismatch ends this shift
        }
        j++
    }
    if j == m {
        occ = append(occ, s)
    }
}
```

Each shift makes at most $m$ comparisons, and there are $n - m + 1$ shifts. So the naive matcher makes at most $(n - m + 1)m$ comparisons, and the bound is reached. For $t = a^{n-1}b$ and $p = a^{m-1}b$, each shift $s < n - m$ matches $m - 1$ letters a and fails at the last letter, and the last shift is an occurrence. All shifts make $m$ comparisons. For $m = n/2$ this is about $n^2/4$, and @fig:str-opening shows the parabola for $n = 64$.

The waste is plain in this example. After the shift 0 fails at its last letter, the program knows that $t_0 \cdots t_{m-2}$ are all a. The shift 1 then reads $t_1, \dots, t_{m-2}$ again. The matchers of the next sections avoid this in two ways: one compares a short number for the whole window, and the other never moves back in the text.

## Random texts

On most texts the naive matcher is fast. A mismatch tends to come at the first or second letter, and then a shift costs one or two comparisons.

::: proposition prop:str-naive-expected (The naive matcher on a random text) {lean="none: the statement uses a random text with independent uniform letters, which this library has not stated yet"}
Let $|\Sigma| = \sigma \ge 2$, let $p$ be any pattern of length $m$, and let the $n$ letters of $t$ be independent and uniform on $\Sigma$. Then the expected number of comparisons of @alg:str-naive is at most $\frac{\sigma}{\sigma - 1}(n - m + 1) \le 2(n - m + 1)$.
:::

::: proof
Fix a shift $s$. The shift makes its comparison number $j + 1$ only if the first $j$ comparisons matched, that is, if $t_{s+i} = p_i$ for $i < j$. These are $j$ independent events of probability $1/\sigma$ each, so the comparison number $j + 1$ takes place with probability at most $\sigma^{-j}$. The number of comparisons at $s$ is the sum of the indicators of these events. By linearity of expectation (@thm:linearity-expectation), its mean is at most $\sum_{j \ge 0} \sigma^{-j} = \sigma/(\sigma - 1)$. Add over the $n - m + 1$ shifts, again by linearity.
:::

The proof does not need independence between shifts. The counts at two shifts that overlap are dependent, but linearity of expectation holds for any random variables. The proposition does not help with texts that are far from random. Texts in natural languages, programs and DNA have long repeats, and there the worst case matters. The rest of the chapter gives matchers whose cost does not depend on luck.

::: check chk:str-naive
1. List all prefixes, suffixes and factors of $w = \text{abab}$. How many distinct factors does it have?
2. Count the comparisons of @alg:str-naive for $p = \text{aab}$ in $t = \text{aaaaab}$.
3. For $\sigma = 4$, as for DNA, what bound does @prop:str-naive-expected give for $n = 10^6$ and $m = 20$?
:::
