---
title: Solutions
---

## Check yourself

::: answer chk:str-naive
1. The prefixes are $\varepsilon$, a, ab, aba, abab, and the suffixes are $\varepsilon$, b, ab, bab, abab. The nonempty factors are a, b, ab, ba, aba, bab and abab, so there are 7 distinct nonempty factors.
2. The shifts 0, 1 and 2 each make 3 comparisons and fail at the third letter. The shift 3 makes 3 comparisons and finds aab. The total is 12.
3. The bound is $\frac{4}{3}(10^6 - 20 + 1) \approx 1{,}333{,}308$ comparisons, about 1.33 per letter of the text.
:::

::: answer chk:str-rabin-karp
1. By Horner's rule modulo 7: $3$, then $31 \bmod 7 = 3$, then $34 \bmod 7 = 6$, then $61 \bmod 7 = 5$. So $h_{10}(\text{3141}) = 5$, and indeed $3141 = 7 \cdot 448 + 5$.
2. Here $c = 10^2 \bmod 11 = 1$. The rule gives $(10(6 - 1 \cdot 1) + 8) \bmod 11 = 58 \bmod 11 = 3$, and $828 = 11 \cdot 75 + 3$.
3. The theorem takes the probability over the random base. For a fixed base the adversary can choose a text where many windows have the fingerprint of $p$ but differ from it. Each of them is a false match, and the matcher can make about $nm$ comparisons.
:::

::: answer chk:str-prefix-function
1. The borders of aabaaab are aab and $\varepsilon$. The borders of abcabcab are abcab, ab and $\varepsilon$.
2. $\pi = (0, 1, 0, 1, 2, 3, 4, 5, 2)$. At $q = 9$ the value $k = 5$ falls to $\pi(5) = 2$, since $p_5 = \text{b} \ne \text{a}$, and then $p_2 = \text{b}$ fails again; it falls to $\pi(2) = 1$, and $p_1 = \text{a}$ matches.
3. $\pi(q) = q - 1$, since $a^{q-1}$ is the longest border of $a^q$. The test $p_k \ne p_{q-1}$ is always false, so the loop of line 3 never runs.
:::

::: answer chk:str-kmp
1. Here $\pi = (0, 0, 1)$. After the letters a, b, a the state is 1, 2, 3. The matcher reports 0 and sets $q = \pi(3) = 1$. After b and a the state is 2 and then 3, and it reports 2. The occurrences are 0 and 2, and they overlap.
2. It skips the shift 1. An occurrence at shift 1 would need $t[1:5] = p[0:4]$, that is, a border of length 4 of ababa. But $\pi(5) = 3$, and indeed $t[1:5] = \text{baba} \ne \text{abab}$.
3. $\delta(5, a) = 1$, since a is the longest suffix of ababaa that is a prefix of $p$. $\delta(5, b) = 4$, from the suffix abab of ababab. $\delta(5, c) = 6$, a step forward.
:::

::: answer chk:str-periods
1. For aabaab, $\pi(6) = 3$ and $\pi(3) = 0$, so the periods are 3 and 6. For abaababaab, $\pi = (0, 0, 1, 1, 2, 3, 2, 3, 4, 5)$, so $\pi(10) = 5$, $\pi(5) = 2$ and $\pi(2) = 0$. The periods are 5, 8 and 10.
2. The borders of abaaba are aba and a, of lengths 3 and 1, so 3 and 5 are periods. The theorem needs $n \ge 3 + 5 - 1 = 7$, and $n = 6$ misses this by 1. The word does not have the period 1.
3. Here $10 \ge 4 + 6 - 2 = 8$, so the word has the period $\gcd(4, 6) = 2$.
:::

::: answer chk:str-suffix-array
1. The sorted suffixes are aab, ab, abaab, b, baab, so $\mathrm{sa} = (2, 3, 0, 4, 1)$.
2. At the start all four ranks are equal. The round with $k = 1$ gives the pairs $(1, 1)$ for the positions 0, 1, 2 and $(1, 0)$ for 3, so position 3 gets the rank 1 and the others the rank 2. The round with $k = 2$ gives the pairs $(2, 2)$, $(2, 1)$, $(2, 0)$, $(1, 0)$ for the positions 0 to 3, and the ranks become 4, 3, 2, 1. They differ, so two rounds suffice, with $\mathrm{sa} = (3, 2, 1, 0)$.
3. The sorted suffixes are a, ana, anana, banana, na, nana. The first search stops at $\ell = 1$, since a is smaller than an and ana is not. The second stops at $h = 3$, at banana. The block is $[1, 3)$, and the occurrences are $\mathrm{sa}[1] = 3$ and $\mathrm{sa}[2] = 1$.
:::

::: answer chk:str-lcp
1. With $\mathrm{sa} = (2, 3, 0, 4, 1)$ the neighbours are aab and ab, ab and abaab, abaab and b, b and baab. So $\mathrm{lcp} = (0, 1, 2, 0, 1)$, and the longest repeated factor is ab.
2. The factors of $a^n$ are $a, a^2, \dots, a^n$, so there are $n$ of them. The suffix array is $(n - 1, n - 2, \dots, 0)$, with $\mathrm{lcp} = (0, 1, \dots, n - 1)$. The formula gives $n(n + 1)/2 - n(n - 1)/2 = n$.
3. For $h(i) = 1$ the claim $h(i + 1) \ge 0$ holds, so there is nothing to prove. The argument would also fail there: if $s[j:]$ is a single letter, then $s[j+1:]$ is empty and is not one of the suffixes in the array. For $h(i) \ge 2$ the suffix $s[j+1:]$ has a letter, so it lies in the array before $s[i+1:]$, and $\mathrm{rank}[i + 1] > 0$.
:::

## Exercises

::: solution exr:str-pi-hand
$\pi = (0, 0, 0, 1, 2, 0, 1, 2, 3, 4, 5, 3)$. The value $\pi(12) = 3$ comes from the border abc of the whole pattern. On the text abcabdabcabdabcabc of 18 letters the matcher finds the pattern once, at the shift 6. It makes 19 comparisons of letters, within the bound $2n = 36$. The mismatch at the letter 11, a d, sends $q$ from 11 to $\pi(11) = 5$. Then the d matches $p_5$, and the last 6 letters complete the match.
:::

::: solution exr:str-sa-hand
The sorted suffixes are a, abra, abracadabra, acadabra, adabra, bra, bracadabra, cadabra, dabra, ra, racadabra. So
$$ \mathrm{sa} = (10, 7, 0, 3, 5, 8, 1, 4, 6, 9, 2), \qquad \mathrm{lcp} = (0, 1, 4, 1, 1, 0, 3, 0, 0, 0, 2) . $$
The largest entry, 4, belongs to abra and abracadabra, so abra is the longest repeated factor. The lcp values add up to 12, so there are $66 - 12 = 54$ distinct nonempty factors.
:::

::: solution exr:str-rk-hand
The pattern has $h(35) = 35 \bmod 7 = 0$. The windows from the shift 0 on are 14, 41, 14, 42, 21, 13, 35, 56, 62, 23, 37, 73, 30. Their fingerprints are 0, 6, 0, 0, 0, 6, 0, 0, 6, 2, 2, 3, 2. The fingerprint 0 occurs at the shifts 0, 2, 3, 4, 6 and 7. The shift 6 is the occurrence, and the shifts 0, 2, 3, 4 and 7 are false matches. All of them are multiples of 7, and so is 35. The modulus 7 is too small for the two-digit windows, and a larger prime removes these false matches.
:::

::: solution exr:str-shortest-border
Let $v$ be a nonempty border of $u$. Then $v$ is a prefix of $u$ and so of $w$, and a suffix of $u$ and so of $w$. Thus $v$ is a nonempty border of $w$ shorter than $u$, which contradicts the choice of $u$.

Suppose $2|u| > n$. Then the copies of $u$ at the start and the end of $w$ overlap, and $u$ has the period $n - |u| < |u|$. By @prop:str-period-border, $u$ has a border of length $|u| - (n - |u|) = 2|u| - n > 0$, which the first part excludes. So $2|u| \le n$. For $w = \text{abab}$ the shortest nonempty border is ab, and $2 \cdot 2 = 4 = n$.
:::

::: solution exr:str-pi-changes
Let $k = \pi(q + 1) > 0$. Remove the last letter of the border of length $k$ of $p[0:q+1]$. The result is a border of $p[0:q]$ of length $k - 1$, so $k - 1 \le \pi(q)$.

So each rise $\pi(q + 1) - \pi(q) > 0$ is equal to 1, and the rises add up to at most $m - 1$. Also $\pi(m) - \pi(1) = R - F$, where $R$ is the sum of the rises and $F$ the sum of the falls. Since $\pi(1) = 0$ and $\pi(m) \ge 0$, $F \le R \le m - 1 < m$. Then the sum of $|\pi(q + 1) - \pi(q)|$ is $R + F \le 2(m - 1) < 2m$.
:::

::: solution exr:str-all-periods
(a) The prefix function of abaabaab is $(0, 0, 1, 1, 2, 3, 4, 5)$. The chain $\pi(8) = 5$, $\pi(5) = 2$, $\pi(2) = 0$ gives the periods 3, 6 and 8.

(b) If $r < n$ and $r$ divides $n$, let $u = w[0:r]$. The period $r$ gives $w = u^{n/r}$ with $n/r \ge 2$. Conversely let $w = u^k$ with $k \ge 2$, and let $d = |u|$. Then $d$ is a period and $n \ge 2d \ge r + d$. By @thm:str-fine-wilf, $\gcd(r, d)$ is a period, so $\gcd(r, d) = r$ because $r$ is the least period. So $r$ divides $d$, which divides $n$, and $r \le d < n$.

(c) Let $d = s' - s$. For $0 \le i < |p| - d$, both $s + i + d$ and $s' + i$ lie in the occurrence at $s'$, so $p_{i+d} = t_{s+i+d} = t_{s'+i} = p_i$. So $d$ is a period of $p$.

(d) By (c), $d = s' - s$ is a period of $p$. Since $|p| \ge d + r \ge d + r - \gcd(d, r)$, @thm:str-fine-wilf gives the period $\gcd(d, r)$. It is at most $r$, so it equals $r$, and $r$ divides $d$.
:::

::: solution exr:str-wildcard
(a) Let $m_1 = |p'|$. Find the set $A$ of the occurrences of $p'$ and the set $B$ of the occurrences of $p''$ with @alg:str-kmp, and mark them in two arrays of truth values. A shift $s \le n - m$ is an occurrence of $p$ exactly when $s \in A$ and $s + m_1 + 1 \in B$. An empty $p'$ or $p''$ occurs at every shift. This takes $O(n + m)$ steps.

(b) Let $W$ be the set of positions of ? in $p$, and let $H(s) = \sum_{j \notin W} t_{s+j} \, b^{m-1-j} \bmod q$. Then $H(s) = F(s) - \sum_{j \in W} t_{s+j} \, b^{m-1-j} \bmod q$, where $F(s)$ is the fingerprint of the whole window. The rolling rule of @alg:str-rabin-karp updates $F$ in $O(1)$ steps. The powers $b^{m-1-j}$ for $j \in W$ are computed once, and the sum over $W$ takes $|W|$ steps for each window. For a fixed number of ? this is $O(1)$. The proof of @thm:str-rabin-karp applies to the positions outside $W$, so the bound $(m - 1)/q$ still holds.
:::

::: solution exr:str-distinct-abab
The sorted suffixes are ab, abab, b, bab, so $\mathrm{sa} = (2, 0, 3, 1)$ and $\mathrm{lcp} = (0, 2, 0, 1)$. The formula gives $10 - 3 = 7$. The factors are a, ab, aba, abab, b, ba, bab, as in @chk:str-naive.
:::

::: solution exr:str-fine-wilf-sharp
(a) Let $q < p$ and $n \ge p + q$, and let $0 \le i < n - (p - q)$. If $i + p < n$, then $w_i = w_{i+p} = w_{i+p-q}$, by the period $p$ and then the period $q$. Otherwise $i \ge n - p \ge q$, so $w_i = w_{i-q} = w_{i-q+p}$, by the period $q$ and then the period $p$, since $i - q + p < n$. So $p - q$ is a period. The word now has the periods $q$ and $p - q$, and $n \ge p + q > q + (p - q)$. Repeat the step as in the subtractive form of Euclid's algorithm. The pair of periods reaches $(\gcd(p, q), \gcd(p, q))$, so $\gcd(p, q)$ is a period.

(b) Let $w = a^{q-1} b \, a^{q-1}$, of length $2q - 1 = p + q - \gcd(p, q) - 1$. The period $q$ compares $w_i$ with $w_{i+q}$ for $i \le q - 2$, and the period $p$ compares $w_i$ with $w_{i+q+1}$ for $i \le q - 3$. None of these pairs contains the position $q - 1$ of the b, so all of them are pairs of a. So $p$ and $q$ are periods. Since $q \ge 2$, the word contains both a and b, so 1 is not a period.
:::

::: solution exr:str-lcp-range
Let $u = s[\mathrm{sa}[i]:]$ and $v = s[\mathrm{sa}[j]:]$, and let $L$ be the minimum. If all neighbours from $i$ to $j$ share their first $L$ letters, then all suffixes from $i$ to $j$ start with the same $L$ letters, so $\operatorname{lcp}(u, v) \ge L$. Conversely let $x$ be the common prefix of $u$ and $v$. Every suffix between $u$ and $v$ in the sorted order starts with $x$, so each neighbouring pair shares $x$, and $L \ge |x|$.

A factor $x$ occurs at least $k$ times exactly when $k$ consecutive entries $\mathrm{sa}[i], \dots, \mathrm{sa}[i + k - 1]$ start with $x$. By the first part, this holds exactly when $\min\{\mathrm{lcp}[i + 1], \dots, \mathrm{lcp}[i + k - 1]\} \ge |x|$. So for $k \ge 2$ the answer is the maximum over $i$ of this minimum, and the factor starts at $\mathrm{sa}[i]$ for a best $i$. Each window takes $k - 1$ steps, so the whole scan takes $O(nk)$ steps.
:::

::: solution exr:str-rk-false
(a) With $a = 0$ and $b = 1$, $h_b(\text{baa}) = b^2 \bmod 11$ and $h_b(\text{aab}) = 1$. The roots of $b^2 \equiv 1 \pmod{11}$ are $b = 1$ and $b = 10$. So the probability is $2/11 = (m - 1)/q$, and the bound is reached.

(b) With $q > nm^2$, the second term of the bound in @thm:str-rabin-karp is $(n - m + 1)(m - 1)m/q < nm^2/q < 1$. So the expected number of comparisons is less than $mk + 1$.

(c) The output is wrong exactly when there is at least one false match. The probability of this is at most the expected number of false matches, by Markov's inequality. So it is at most $(n - m + 1)(m - 1)/q$.
:::

::: solution exr:str-min-rotation
For $0 \le i < n$, the factor $(ww)[i:i+n]$ is $w[i:]$ followed by the first $i$ letters of the second copy, that is $w[i:] \, w[0:i]$. Build the suffix array of $ww$ in $O(n \log n)$ steps, and take the first entry $i$ with $i < n$. Its suffix has more than $n$ letters, and its first $n$ letters are a rotation. If $(ww)[i:] < (ww)[j:]$ for some $j < n$, then the first $n$ letters of the two suffixes compare as $\le$. So the rotation at $i$ is a least one.
:::

::: solution exr:str-common-substring
Let $s = x\#y$. A suffix that starts in $y$ has no $\#$. So the common prefix of a suffix that starts in $x$ and one that starts in $y$ has no $\#$. It is a factor of $y$, and a factor of $x$ before the $\#$. Conversely a common factor $z$ occurs in $x$ and in $y$, and the two suffixes at these positions start with $z$. So the longest common factor is the largest lcp of a pair of suffixes from the two parts.

Take such a pair at the entries $i < j$ of the suffix array. Somewhere between $i$ and $j$ two neighbours come from different parts. By @exr:str-lcp-range their lcp is at least the lcp of the pair. So it suffices to look at neighbours. Build $\mathrm{sa}$ in $O(N \log N)$ steps, with $N = |x| + |y| + 1$, then $\mathrm{lcp}$ with @alg:str-kasai, and scan the neighbours.
:::

::: solution exr:str-kmp-paper
With the plain prefix function a single letter can cause $m - 1$ links, as for $p = a^{m-1} b$ at a letter c. The paper refines the function: it skips a link to $k$ when $p_k = p_q$, since that comparison must fail again. With this change the number of links at one letter is logarithmic in $m$. The Fibonacci words reach the worst case. A direct count shows that on $f_k$, with $m = F_k$ letters, one letter can cause $k - 3$ links, which is about $\log_\varphi m$ with $\varphi = (1 + \sqrt 5)/2$. The total is still at most $2n$, as in @thm:str-kmp. The refinement bounds the delay at one letter, not the total.
:::

::: solution exr:str-fine-wilf-paper
Let $w$ have the periods $p$ and $q$ and the length $n \ge p + q - \gcd(p, q)$. Extend $w$ to a sequence $f$ of period $p$ and a sequence $g$ of period $q$. They agree on the $n$ terms of $w$, so the form of the paper gives $f = g$. Then $f$ has the periods $p$ and $q$, so it has the period $\gcd(p, q)$, and so does $w$.

Conversely let $f$ and $g$ have the periods $p$ and $q$ and agree on a run of $n = p + q - \gcd(p, q)$ terms. The word on the run has the periods $p$ and $q$, so it has the period $d = \gcd(p, q)$ by @thm:str-fine-wilf. The run contains $p$ consecutive terms of $f$, and $d$ divides $p$, so $f$ has the period $d$. In the same way $g$ has the period $d$. As $f$ and $g$ agree on $d$ consecutive terms, $f = g$. The comparison with functions of a real variable is for the reader, after the paper.
:::

::: solution exr:str-manber-paper
Let $L$ and $R$ be the lengths of the common prefixes of $p$ with the suffixes at the left and the right end of the interval. Every suffix between them starts with the first $\min(L, R)$ letters of the left end, by the argument of @exr:str-lcp-range. These letters are also the first letters of $p$. So the comparison of $p$ with the middle suffix can start at the position $\min(L, R)$. This by itself does not give $O(m + \log n)$ steps when $L$ and $R$ differ. The paper stores the lcp of the middle of each interval with its two ends, and it compares only when this lcp equals the larger of $L$ and $R$. Then each letter of $p$ matches at most once, and each probe adds $O(1)$ other steps.
:::

::: solution exr:str-kasai-paper
A factor of length $\ell$ that occurs at least twice is the common prefix of a maximal block of at least two consecutive suffixes, in which every neighbour lcp is at least $\ell$. So the count for $\ell$ is the number of maximal runs of consecutive indices $i \ge 1$ with $\mathrm{lcp}[i] \ge \ell$. A run starts at $i$ exactly when $\mathrm{lcp}[i - 1] < \ell \le \mathrm{lcp}[i]$. So each $i \ge 1$ adds 1 to the counts for $\ell = \mathrm{lcp}[i - 1] + 1, \dots, \mathrm{lcp}[i]$. A difference array collects these ranges in $O(n)$ steps. In the paper the runs are the inner nodes of the suffix tree, and a stack visits them from the leaves up.
:::

::: solution exr:str-karp-rabin-paper
Let the window and the pattern be the numbers $X \ne Y$ in base $b$, with $X, Y < 2^k$. A false match occurs when the prime divides $|X - Y|$. This number has at most $k$ distinct prime divisors. If the prime is uniform among the primes up to $M$, of which there are about $M/\ln M$, the probability of a false match is at most about $k \ln M / M$. In @thm:str-rabin-karp the prime is fixed and the base is random, and a polynomial of degree at most $m - 1$ has at most $m - 1$ roots. Both bounds are of the form "the number of bad choices over the number of choices". Theirs counts prime divisors, and ours counts roots.
:::

::: solution exr:str-doubling-compute
On one server, the random text took about 7 s with `SuffixArray`, 1.3 s with `sort.Slice` and 0.17 s with `suffixarray.New`. Its longest repeated factor had 21 letters, so the doubling stopped after the round with $2k = 32$, after 5 rounds. Two random suffixes differ after about $\log_4 n \approx 10$ letters, so `sort.Slice` reads few letters per comparison. The counting sorts of the doubling read the arrays in an order without locality, and this costs more.

For $a^{10^6}$ the longest repeat has $n - 1$ letters, so the doubling needs 20 rounds. It took 2.6 s, since its memory access is now in order. `suffixarray.New` took 0.03 s. `sort.Slice` makes about $2 \cdot 10^7$ comparisons of about $3 \cdot 10^5$ letters each, some $10^{12}$ letters in all. It is far too slow, as in @sec:str-suffix-array. The library method takes $O(n)$ steps on both texts.
:::
