---
title: "Bounds: Singleton, Hamming, Plotkin and Gilbert-Varshamov"
---

How many binary words of length 8 can we choose so that any two differ in at least 3 places? The answer is 20, and for length 9 it is 40 (@fig:cbd-opening). For longer words the exact number is mostly unknown. This chapter proves bounds from both sides. A counting argument shows that a code cannot be too large, and a greedy or a random choice shows that large codes exist.

::: figure fig:cbd-opening {fig=d5-cbd-opening width=1}
The largest number of binary words of length $n$ with all distances at least $d$. The bounds of this chapter and short searches prove all values except the three framed ones. For these we take $A_2(8, 3) \le 20$ from the literature.
:::

For long codes the bounds become curves in the plane of the relative distance $\delta$ and the rate $R$. The curves leave a gap, and for binary codes nobody has closed it.

## Goals

After this chapter you can:

- prove the bounds of Singleton, Hamming and Plotkin, and say which of them is best for given $n$ and $d$;
- recognize an MDS code from the columns of its generator matrix or check matrix;
- prove the Gilbert-Varshamov bound with a greedy choice, with the columns of a check matrix, and with a random linear code;
- turn each bound into a curve for long codes, with the exact range of $\delta$;
- decide whether a family of codes is asymptotically good.

## Prerequisites

From Chapter 1 you need the minimum distance (@def:chan-min-distance), the rate (@def:chan-rate), balls and their volume (@thm:chan-ball-volume), and @thm:chan-correct-detect. For long codes you also need the entropy function $h_q$ (@prop:chan-entropy-increasing) and the estimate of a ball by entropy (@thm:chan-ball-entropy). From Chapter 2 you need generator and check matrices, information sets (@def:lcod-information-set), the rule for the minimum distance in terms of columns (@thm:lcod-columns), the dual code (@def:lcod-dual) and random codes (@prop:lcod-random-contains).

Some examples use the Hamming codes, their duals the simplex codes, and the Golay code of Chapter 3. You can skip these examples. From D1 you need Markov's inequality (@prop:dp-markov) and [[double-counting|double counting]].
