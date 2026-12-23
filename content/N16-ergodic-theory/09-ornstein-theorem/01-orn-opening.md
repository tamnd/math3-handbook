---
title: Two sources with the same entropy
---

Let $p = (\frac14, \frac14, \frac14, \frac14)$ and $q = (\frac12, \frac18, \frac18, \frac18, \frac18)$. In bits, the entropies are $4 \cdot \frac14 \cdot 2 = 2$ and $\frac12 \cdot 1 + 4 \cdot \frac18 \cdot 3 = 2$. So the entropy does not separate the shifts of $p$ and $q$. No other invariant of this volume does. Both are ergodic and mixing, even of each order, and both have the same Koopman operator up to a unitary map.

## Three attempts

*A dictionary for symbols.* Replace each symbol of the first text by a symbol of the second. Then each new symbol has a probability that is a multiple of $\frac14$, and never $\frac18$.

*A dictionary for words.* Cut the first text into words of length $n$, and replace each word by a word of length $n$ of the second kind. To go back, different words must have different images. But each word of the first text has the probability $4^{-n}$. In the second text the word that repeats the frequent symbol has the probability $2^{-n}$. So no bijection of words turns the first law into the second. The entropy speaks only of *typical* words: most words of the second text have a probability near $4^{-n}$ in the sense of @cor:kse-typical.

*A dictionary with a window.* The new symbol at the place $i$ may depend on the symbols at the places $i - n, \dots, i + n$. If the way back also has a window, this fails too, since it would match the $4$ constant texts on one side with the $5$ on the other (@sec:orn-codes).

## What is left

The dictionary must look arbitrarily far, but only rarely. It may also fail on a null set of texts, such as the constant ones. So @sec:orn-isomorphism says first what it means that two systems are the same up to null sets. The code of @sec:orn-meshalkin then reads brackets, and a bracket finds its partner after a finite but unbounded time.

Other pairs of laws with the same entropy give no hint like brackets. The law $(\frac12, \frac12)$ has the entropy of $1$ bit. So has $(s, \frac{1-s}{2}, \frac{1-s}{2})$ for $s = 0.77290780\ldots$, the solution of $H(s, 1 - s) = s \log 2$. By @thm:orn-ornstein there is a dictionary for these two sources.

::: check chk:orn-opening
1. Which word of length $3$ in the two shifts has the largest probability, and what is it?
2. Find a law with three symbols whose entropy is $\frac32$ bits.
3. Why is the shift of $(\frac12, \frac12)$ not isomorphic to the shift of $(\frac14, \frac14, \frac14, \frac14)$?
:::
