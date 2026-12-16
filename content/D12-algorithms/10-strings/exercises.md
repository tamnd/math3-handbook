---
title: Exercises
---

::: exercise exr:str-pi-hand {level=1}
Compute the prefix function of $p = \text{abcabdabcabc}$ by @alg:str-prefix-function. Then run @alg:str-kmp for this pattern on the text abcabdabcabdabcabc. Give the occurrences and the number of comparisons.
:::

::: exercise exr:str-sa-hand {level=1}
List the suffixes of abracadabra in sorted order. Give the suffix array, the lcp array and the longest repeated factor. How many distinct nonempty factors does the word have?
:::

::: exercise exr:str-rk-hand {level=1}
Run @alg:str-rabin-karp in base 10 modulo 7 on the digits 14142135623730 with the pattern 35. List the fingerprint of each window, and mark the occurrences and the false matches.
:::

::: exercise exr:str-shortest-border {level=2}
Let $w$ be a word of length $n$ with a nonempty border, and let $u$ be its shortest nonempty border. Show that $u$ has no nonempty border, and that $2|u| \le n$. Give a word where $2|u| = n$.
:::

::: exercise exr:str-pi-changes {level=2}
Let $\pi$ be the prefix function of a pattern of length $m$. Show that $\pi(q + 1) \le \pi(q) + 1$, and that the falls $\pi(q) - \pi(q + 1) > 0$ add up to less than $m$. Deduce that $\sum_{q=1}^{m-1} |\pi(q + 1) - \pi(q)| < 2m$.
:::

::: exercise exr:str-all-periods {level=2}
(a) Find all periods of abaabaab. (b) Let $r$ be the least period of a word $w$ of length $n$. Show that $w = u^k$ for a word $u$ and some $k \ge 2$ exactly when $r < n$ and $r$ divides $n$. (c) Two occurrences of $p$ in a text start at the shifts $s < s'$ with $s' - s < |p|$. Show that $p$ has the period $s' - s$. (d) Let $p$ have the least period $r$. Show with @thm:str-fine-wilf that two occurrences of $p$ with $s' - s \le |p| - r$ are at a distance that is a multiple of $r$.
:::

::: exercise exr:str-wildcard {level=2}
A pattern may contain the symbol ?, which matches any letter. (a) For a pattern $p = p' \, ? \, p''$ with one ?, find all occurrences in a text of length $n$ in $O(n + m)$ steps with @alg:str-kmp. (b) For any number of ?, adapt the fingerprints of @def:str-fingerprint: leave the positions of ? out of the sum. Show that the windows can still be updated in $O(1)$ steps each if the pattern has a fixed number of ?.
:::

::: exercise exr:str-distinct-abab {level=2}
Compute the suffix array and the lcp array of abab. Use @prop:str-distinct-substrings to count its distinct nonempty factors, and list them to check the count.
:::

::: exercise exr:str-fine-wilf-sharp {level=3}
(a) Show the weaker form of @thm:str-fine-wilf with $n \ge p + q$ in place of $n \ge p + q - \gcd(p, q)$, by showing that $w$ itself has the period $p - q$ when $q < p$. (b) Let $q \ge 2$ and $p = q + 1$. Show that $a^{q-1} b \, a^{q-1}$ has the periods $p$ and $q$ and length $p + q - \gcd(p, q) - 1$, but not the period 1. So the bound of the theorem is sharp for these pairs.
:::

::: exercise exr:str-lcp-range {level=3}
Let $\mathrm{lcp}$ be the lcp array of $s$, and let $i < j$. Show that
$$ \operatorname{lcp}\bigl(s[\mathrm{sa}[i]:], s[\mathrm{sa}[j]:]\bigr) = \min\{\mathrm{lcp}[i + 1], \dots, \mathrm{lcp}[j]\} . $$
Use this to find the longest factor that occurs at least $k$ times in $s$ in $O(nk)$ steps, given $\mathrm{sa}$ and $\mathrm{lcp}$.
:::

::: exercise exr:str-rk-false {level=3}
(a) Take the letters $a = 0$ and $b = 1$, the prime $q = 11$ and $m = 3$. Find all bases $b$ for which baa and aab have the same fingerprint. Conclude that the bound $(m - 1)/q$ of @thm:str-rabin-karp is reached. (b) Show that with $q > n m^2$, the expected number of comparisons of @alg:str-rabin-karp is less than $mk + 1$, where $k$ is the number of occurrences. (c) The Monte Carlo form reports each window whose fingerprint matches. Bound the probability that its output is wrong.
:::

::: exercise exr:str-min-rotation {level=3}
The rotations of a word $w$ of length $n$ are the words $w[i:] \, w[0:i]$. Show that they are the factors of length $n$ of $ww$. Find the least rotation in lexicographic order in $O(n \log n)$ steps with the suffix array of $ww$. Booth found a method in $O(n)$ steps based on the prefix function [@booth1980].
:::

::: exercise exr:str-common-substring {level=3}
Let $x$ and $y$ be words, and let $\#$ be a letter in neither. Show that the longest common factor of $x$ and $y$ has length $\max \mathrm{lcp}[i]$ over certain neighbours in the suffix array of $x\#y$. These are the neighbours where one suffix starts in $x$ and the other in $y$. Deduce an algorithm in $O((|x| + |y|) \log(|x| + |y|))$ steps.
:::

::: exercise exr:str-kmp-paper {level=4 source=knuthmorrispratt1977}
Knuth, Morris and Pratt [@knuthmorrispratt1977] study how many links the matcher can follow at a single letter of the text. Read their analysis, and check it on the Fibonacci words given by $f_1 = \text{b}$, $f_2 = \text{a}$ and $f_k = f_{k-1} f_{k-2}$. Compare the bound with the $2n$ comparisons of @thm:str-kmp.
:::

::: exercise exr:str-fine-wilf-paper {level=4 source=fine1965}
Fine and Wilf [@fine1965] state their theorem for two periodic sequences that agree on a run of consecutive terms. Show that their form and @thm:str-fine-wilf imply each other. Then read their version for functions of a real variable, and compare it with the version for sequences.
:::

::: exercise exr:str-manber-paper {level=4 source=manber1993}
Manber and Myers [@manber1993] search a suffix array in $O(m + \log n)$ steps. Read how they use the lcp of the pattern with the ends of the search interval. Explain why a comparison at the middle of the interval can skip the letters that both ends already share with the pattern.
:::

::: exercise exr:str-kasai-paper {level=4 source=kasai2001}
Kasai and others [@kasai2001] use the lcp array to simulate a walk of the suffix tree from the leaves up. Read their method, and use it to find, for each length $\ell$, the number of distinct factors of length $\ell$ that occur at least twice.
:::

::: exercise exr:str-karp-rabin-paper {level=4 source=karp1987}
Karp and Rabin [@karp1987] fix the base and choose the prime at random. Read their bound on the chance of a false match, which counts the prime divisors of a number. Compare it with @thm:str-rabin-karp, where the prime is fixed and the base is random.
:::

::: exercise exr:str-doubling-compute {level=2 compute=true}
Build the suffix array of a random text of $10^6$ letters over $\{a, b, c, d\}$ in three ways: with `SuffixArray`, with `sort.Slice` on the suffixes, and with `suffixarray.New` from the Go standard library. Time the three methods, and count the rounds of doubling. Repeat with the text $a^{10^6}$, and explain the change.
:::
