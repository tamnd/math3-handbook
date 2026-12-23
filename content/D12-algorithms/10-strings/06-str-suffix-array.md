---
title: Suffix arrays
---

## Sorting the suffixes

The matchers so far read the whole text for each pattern. When one text is searched many times, as a genome or a library of books is, it pays to prepare the text once. Every occurrence of $p$ in $s$ is a prefix of a suffix of $s$. If the suffixes are sorted, the suffixes that start with $p$ stand next to each other, and a binary search finds them.

The order is the order of a dictionary. For words $u \ne v$, let $u < v$ if $u$ is a proper prefix of $v$, or if $u_j < v_j$ at the first position $j$ where they differ. This is the lexicographic order. It is a total order on words, and it is the order of the comparison `u < v` of strings in Go.

::: definition def:str-suffix-array (Suffix array)
Let $s$ be a word of length $n$. The **suffix array** of $s$ is the permutation $\mathrm{sa}$ of $\{0, \dots, n - 1\}$ such that
$$ s[\mathrm{sa}[0]:] < s[\mathrm{sa}[1]:] < \dots < s[\mathrm{sa}[n-1]:] . $$
Its inverse is the rank: $\mathrm{rank}[i] = r$ when $\mathrm{sa}[r] = i$.
:::

::: lean def:str-suffix-array
:::

The suffixes are distinct, since they have different lengths, so the order is strict and the array is unique. For $s = \text{banana}$ the sorted suffixes are a, ana, anana, banana, na, nana, and $\mathrm{sa} = (5, 3, 1, 0, 4, 2)$. @fig:str-suffix-array lists them with the lcp array of the next section. The array takes $n$ words of memory. It stores no letters, since each suffix is given by its start.

::: figure fig:str-suffix-array {fig=d12-str-suffix-array width=0.8}
The suffixes of banana in sorted order, with $\mathrm{sa}[i]$ and $\mathrm{lcp}[i]$. The shaded letters of each suffix are its common prefix with the suffix above it. The sum of the lcp values is 6, and banana has $21 - 6 = 15$ distinct nonempty substrings.
:::

A comparison sort sorts the suffixes with $O(n \log n)$ comparisons. But a comparison of two suffixes can read $n$ letters, as for $s = a^n$. So this direct method takes $O(n^2 \log n)$ steps in the worst case.

## Prefix doubling

The method of prefix doubling sorts the suffixes by their first $k$ letters, for $k = 1, 2, 4, \dots$, until all suffixes are told apart. Let $r_k(i)$ be the rank of the word $s[i:i+k]$ among the words $s[j:j+k]$, where the rank of the least is 1 and equal words get equal ranks. Here $s[i:i+k]$ means $s[i:]$ when $i + k > n$, a word shorter than $k$. Put $r_k(i) = 0$ for $i \ge n$, which ranks the empty word below all others.

::: theorem thm:str-prefix-doubling (Doubling the length) {lean="none: this library has suffix arrays, but not the ranks of the factors whose length is a power of two"}
For positions $i$ and $j$ of $s$ and for $k \ge 1$, $s[i:i+2k] < s[j:j+2k]$ exactly when the pair $(r_k(i), r_k(i+k))$ is smaller than $(r_k(j), r_k(j+k))$ in lexicographic order. The words are equal exactly when the pairs are equal.
:::

::: proof
Write $s[i:i+2k] = xy$ with $x = s[i:i+k]$ and $y = s[i+k:i+2k]$, and $s[j:j+2k] = x'y'$ in the same way. If $x$ and $x'$ differ at a position, the first difference of $xy$ and $x'y'$ is there, and $r_k(i)$ and $r_k(j)$ compare as $x$ and $x'$ do. If $x$ is a proper prefix of $x'$, then $|x| < k$, so $x$ reaches the end of $s$. Then $y$ is empty, and $xy = x$ is a proper prefix of $x'y'$; again $r_k(i) < r_k(j)$. The case where $x'$ is a proper prefix of $x$ is the same. If $x = x'$, then the order of $xy$ and $x'y'$ is the order of $y$ and $y'$, which is the order of $r_k(i+k)$ and $r_k(j+k)$. For the last claim, $xy = x'y'$ exactly when $x = x'$ and $y = y'$, since $y$ is empty when $|x| < k$.
:::

So one round turns $r_k$ into $r_{2k}$ by sorting the pairs. The pairs have entries in $\{0, \dots, n\}$, so radix sort with two passes of counting sort sorts them in $O(n)$ steps (@alg:srt-radix-sort, @prop:srt-radix-correct). It sorts by the second entry first, and then stably by the first. A scan of the sorted pairs then gives the new ranks.

::: algorithm alg:str-suffix-array (Suffix array by prefix doubling)
Input: a word $s$ of length $n \ge 1$.

1. for each $i$, let $r(i)$ be the rank of the letter $s_i$ among the letters of $s$, and set $k = 1$
2. repeat:
3. $\quad$ sort the positions by the pairs $(r(i), r(i+k))$, with $r(i+k) = 0$ for $i + k \ge n$, by radix sort; call the order $\mathrm{sa}$
4. $\quad$ give equal pairs equal new ranks, from 1 up, in the order $\mathrm{sa}$, and replace $r$ by the new ranks
5. $\quad$ if the ranks are $1, \dots, n$: return $\mathrm{sa}$; else set $k = 2k$
:::

```go file=examples/D12/strings/suffix.go region=suffix-array
for k := 1; ; k *= 2 {
    maxr := max(n, 256) + 1
    second := func(i int) int { // the rank of the second half, 0 if it is empty
        if i+k < n {
            return rank[i+k]
        }
        return 0
    }
    // radix sort as in Chapter 2: by the second key, then stably by the first
    sa = countingSort(sa, second, maxr)
    sa = countingSort(sa, func(i int) int { return rank[i] }, maxr)
    tmp[sa[0]] = 1
    for j := 1; j < n; j++ { // new ranks: equal pairs get equal ranks
        a, b := sa[j-1], sa[j]
        tmp[b] = tmp[a]
        if rank[a] != rank[b] || second(a) != second(b) {
            tmp[b]++
        }
    }
    copy(rank, tmp)
    if rank[sa[n-1]] == n { // all ranks distinct: done
        break
    }
}
```

The Go function ranks the letters by their byte values plus 1, which gives the same order as dense ranks. Its counting sort then has $\max(n, 256) + 1$ keys. @fig:str-doubling shows the rounds for banana.

::: figure fig:str-doubling {fig=d12-str-doubling width=0.85}
The rounds of prefix doubling for banana. Each row is a suffix, given by its start $i$. Each group of columns shows the first 1, 2 or 4 letters of the suffix and the rank of that word. After the round for 4 letters the six ranks differ, and they give $\mathrm{sa} = (5, 3, 1, 0, 4, 2)$.
:::

After the round with $2k$ letters the ranks order the suffixes by their first $2k$ letters, by @thm:str-prefix-doubling and induction on the rounds. Once $2k \ge n$, the first $2k$ letters of a suffix are the whole suffix, so all ranks differ. Thus at most $\lceil \log_2 n \rceil$ rounds take place, each of $O(n)$ steps, and the method takes $O(n \log n)$ steps. The loop often stops sooner: it stops when the longest repeated factor is shorter than $2k$.

## Searching the array

Let $p$ have length $m$. The suffixes that start with $p$ form a block of consecutive entries of $\mathrm{sa}$. Indeed, if $u < v < w$ and both $u$ and $w$ start with $p$, then so does $v$. Two binary searches find the ends of the block. The first finds the least $i$ with $s[\mathrm{sa}[i]:] \ge p$ when the suffixes are cut to $m$ letters. The second finds the least $i$ whose suffix does not start with $p$.

::: algorithm alg:str-sa-search (Search in a suffix array)
Input: a word $s$, its suffix array $\mathrm{sa}$, and a pattern $p$ of length $m$.

1. by binary search, find the least $\ell$ such that the first $m$ letters of $s[\mathrm{sa}[\ell]:]$ are not smaller than $p$
2. by binary search from $\ell$, find the least $h \ge \ell$ such that $s[\mathrm{sa}[h]:]$ does not start with $p$, or $h = n$
3. return the block $[\ell, h)$: the occurrences of $p$ are $\mathrm{sa}[\ell], \dots, \mathrm{sa}[h - 1]$
:::

```go file=examples/D12/strings/suffix.go region=sa-search
less := func(i int) bool { // is the suffix at sa[i], cut to len(p), smaller than p?
    suf := s[sa[i]:]
    if len(suf) > len(p) {
        suf = suf[:len(p)]
    }
    return suf < p
}
lo, hi := 0, len(sa)
for lo < hi { // the first suffix that is not smaller than p
    mid := (lo + hi) / 2
    if less(mid) {
        lo = mid + 1
    } else {
        hi = mid
    }
}
first := lo
hi = len(sa)
for lo < hi { // the first suffix that does not start with p
    mid := (lo + hi) / 2
    suf := s[sa[mid]:]
    if len(suf) >= len(p) && suf[:len(p)] == p {
        lo = mid + 1
    } else {
        hi = mid
    }
}
```

::: proposition prop:str-sa-search (The cost of a search) {lean="none: the statement counts the comparisons of a binary search in a suffix array, and this library has not stated this search yet"}
@alg:str-sa-search finds the $k$ occurrences of $p$ in $s$ with $O(m \log n)$ letter comparisons, and lists them in $O(m \log n + k)$ steps.
:::

::: proof
The suffixes that start with $p$ form a block, and the cut suffixes before the block are smaller than $p$. So the test of line 1 is false and then true along the array, and binary search finds the change. The test of line 2, "starts with $p$", is true and then false from $\ell$ on. Each binary search makes $O(\log n)$ probes, and each probe compares at most $m$ letters.
:::

Manber and Myers keep the lcp of the ends of each search interval with $p$, and they cut the time of a search to $O(m + \log n)$ [@manber1993]. Prefix doubling is not the fastest method of construction. The suffix array can be built in $O(n)$ steps for a word over the integers $\{1, \dots, n\}$ [@karkkainen2006]. That method sorts the suffixes at positions $i \not\equiv 0 \pmod 3$ by recursion on a word of two thirds the length, and then merges in the others. The Go standard library provides an index of the same kind, in the package `index/suffixarray`.

::: check chk:str-suffix-array
1. Give the suffix array of abaab.
2. Run the rounds of @alg:str-suffix-array on aaaa. How many rounds does it need?
3. Search for an in banana with @alg:str-sa-search. What block do the two searches return?
:::
