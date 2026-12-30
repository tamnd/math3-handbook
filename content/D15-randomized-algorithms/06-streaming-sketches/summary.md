---
title: Summary
---

- A streaming algorithm reads a stream once and keeps a state of $s$ bits. The frequency moments $F_k = \sum_i f_i^k$ measure the stream: $F_0$ counts distinct items, $F_1$ is the length, and $F_2$ measures skew (@sec:skch-model).
- A deterministic algorithm needs $n$ bits for $F_0$ exactly, and $0.188\lfloor n/2 \rfloor$ bits for $F_0$ within a factor $1.1$ (@prop:skch-deterministic-lower). So the sketches of the chapter use random bits and allow an error.
- The AMS sketch $Z = \sum_i s_i f_i$ with 4-wise independent signs has $\mathbb{E}Z^2 = F_2$ and $\mathrm{Var}(Z^2) \le 2F_2^2$; 4-wise independence enters only through the terms with four distinct indices (@lem:skch-ams-moments).
- A mean of $\lceil 16/\varepsilon^2 \rceil$ copies is within $\varepsilon F_2$ with probability at least $7/8$, and the median of $8\ln(1/\delta)$ means fails with probability at most $\delta$ (@thm:skch-ams).
- Count-Min with width $\lceil e/\varepsilon \rceil$ and depth $\lceil \ln(1/\delta) \rceil$ never underestimates, and it overestimates $f_i$ by more than $\varepsilon F_1$ with probability at most $\delta$ (@thm:skch-count-min).
- Count Sketch adds pairwise independent signs and takes a median. Its error is at most $\varepsilon\|f\|_2$ for a fixed item with probability at least $1 - \delta$, and it allows deletions (@prop:skch-count-sketch).
- Misra-Gries with $k$ counters is deterministic and gives $f_x - N/(k+1) \le \hat f_x \le f_x$ for every item (@prop:skch-misra-gries). It lists every item with $f_x > N/(k+1)$, but possibly others too.
- With fully random hashing, the $k$-th smallest hash value has the law $\operatorname{Beta}(k, F_0 - k + 1)$, and $(k-1)/V_{(k)}$ is an unbiased estimate of $F_0$ (@prop:skch-kmv-mean). With $k = \lceil 4/\varepsilon^2 \rceil + 2$ and a median, it is within $\varepsilon F_0$ with probability at least $1 - \delta$ (@thm:skch-kmv). Pairwise independence suffices for the estimate $k/V_{(k)}$ with $k \ge 8/\varepsilon^2$.
- The Morris counter keeps $X \approx \log_2 n$ and reports $2^X - 1$, with the mean $n$ and the variance $n(n-1)/2$. It uses $\log_2\log_2 n + O(1)$ bits with probability at least $1 - 1/n$ (@prop:skch-morris).
- High moments $F_k$, $k > 5$, need $\Omega(n^{1-5/k})$ bits even with randomness, and $F_0$ has an algorithm with $O(\varepsilon^{-2} + \log n)$ bits (@sec:skch-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $n$ | the number of possible items, $[n] = \{1, \dots, n\}$ | @sec:skch-model |
| $N$ | the length of a stream | @sec:skch-model |
| $a_j$, $c_j$ | the item and the change of the update $j$ | @sec:skch-model |
| $f$ | the frequency vector | @sec:skch-model |
| $f_i$ | the count of the item $i$ | @sec:skch-model |
| $F_k$ | the frequency moment $\sum_i f_i^k$; $F_0$ counts the items with $f_i \ne 0$ | @sec:skch-model |
| $F_\infty$ | the largest count $\max_i \lvert f_i \rvert$ | @sec:skch-model |
| $\lVert f \rVert_2$ | the norm $\sqrt{F_2}$ | @sec:skch-model |
| $s$ | the number of bits of the state | @sec:skch-model |
| $H(\alpha)$ | the binary entropy $-\alpha\log_2\alpha - (1-\alpha)\log_2(1-\alpha)$ | @sec:skch-model |
| $\varepsilon$, $\delta$ | the relative or additive error and the failure probability | @sec:skch-ams |
| $s_i$ | the random sign of the item $i$ | @sec:skch-ams |
| $Z$ | the AMS counter $\sum_i s_i f_i$ | @sec:skch-ams |
| $\ell$, $g$ | the copies in one mean and the number of means | @sec:skch-ams |
| $u$ | the number of bits of an element of the field $F$, $q = 2^u$ | @sec:skch-ams |
| $w$, $d$ | the width and the depth of a Count-Min or Count Sketch table | @sec:skch-count-min |
| $h_r$ | the hash function of the row $r$ | @sec:skch-count-min |
| $\hat f_i$ | the estimate of $f_i$ | @sec:skch-count-min |
| $k$ | the number of counters of Misra-Gries, or of values kept by the $k$ minimum values sketch | @sec:skch-misra-gries |
| $V_{(k)}$ | the $k$-th smallest hash value of the distinct items | @sec:skch-distinct |
| $X_n$ | the state of the Morris counter after $n$ items | @sec:skch-morris |
