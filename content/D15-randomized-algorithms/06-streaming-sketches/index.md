---
title: Streaming and sketching
---

A router sees billions of packets, and a search engine sees billions of queries. Each item passes once, and there is no room to keep them all. Still we want numbers about the whole stream: how many items are distinct, which items are frequent, how uneven the counts are. This chapter shows that a few random numbers, chosen before the stream starts, answer such questions in a memory that grows only like the logarithm of the number of possible items. It also shows that without coins the same questions can need memory linear in the number of possible items.

@fig:skch-space compares the memory of exact counting with the memory of the methods of this chapter. The exact table grows like $n$, the number of possible items. The sketches grow like $\log n$.

::: figure fig:skch-space {fig=d15-skch-space width=0.8}
Bits of memory against the number $n$ of possible items, for streams of length $N = 2^{32}$, on logarithmic axes. The exact table keeps $33$ bits for each item. The dashed line is the lower bound of @prop:skch-deterministic-lower for deterministic estimates of $F_0$. The AMS sketch, Count-Min and Misra-Gries use the parameters $\varepsilon = 0.1$ and $\delta = 0.01$ of @sec:skch-ams, @sec:skch-count-min and @sec:skch-misra-gries.
:::

## Goals

After this chapter you can:

- define a stream, its frequency vector and its moments $F_0$, $F_1$ and $F_2$;
- prove that a deterministic algorithm needs $\Omega(n)$ bits to compute $F_0$ exactly or within a factor $1.1$;
- prove that random signs from a 4-wise independent family estimate $F_2$, and count the bits of the AMS sketch;
- build the Count-Min sketch and Count Sketch, and state exactly what each one guarantees;
- run the summary of Misra and Gries, and prove its bound without coins;
- estimate $F_0$ from the $k$ smallest hash values, by the law of an order statistic;
- prove that the report of the Morris counter has the mean $n$ after $n$ items, and bound its bits.

## Prerequisites

From Chapter 2 you need the median trick (@prop:bins-median-trick) and the Chernoff bound (@thm:bins-chernoff). From Chapter 3 you need $k$-wise independent families of polynomials (@prop:hash-polynomial). From D12 Chapter 4 you need [[universal-hashing|universal families]] (@thm:dst-universal). From D4 Chapter 11 you need $k$-wise independence (@def:drnd-k-wise) and pairwise independent bits (@prop:drnd-pairwise-bits). From probability you need linearity of expectation (@thm:linearity-expectation), the variance of a sum (@thm:variance-of-sum), Markov's inequality (@thm:markov-inequality), Chebyshev's inequality (@thm:chebyshev-inequality) and the beta law (@def:beta-law, @prop:cl-beta-function). You need the definition of a field and the word RAM of D12 Chapter 1.
