---
title: Summary
---

- Products of factors $1/(1 - q^j)$ and $1 + q^j$ count the partitions with parts in a set and with distinct parts. The $q$-Pochhammer symbol $(a; q)_n$ writes them in short form, and $(-q; q)_\infty = 1/(q; q^2)_\infty$ says that odd parts and distinct parts are as many.
- The partitions with at most $k$ parts have the series $1/(q)_k$, by conjugation. Cutting a diagram at its Durfee square gives $\sum_d q^{d^2}/(q)_d^2 = 1/(q; q)_\infty$.
- Glaisher's map $G_k$ is a bijection from the partitions with no part divisible by $k$ to those in which no part occurs $k$ or more times. Sylvester's map from odd to distinct parts sends the number of different parts to the number of runs.
- The pentagonal number theorem: $(q; q)_\infty = \sum_k (-1)^k q^{k(3k-1)/2}$, a sum over the generalized pentagonal numbers.
- Franklin's involution on partitions into distinct parts moves the smallest part onto the slope or the slope onto a new smallest part. It changes the parity of the number of parts, and its fixed points have pentagonal sizes.
- Euler's recurrence: $p(n) = p(n - 1) + p(n - 2) - p(n - 5) - p(n - 7) + \dots$, with about $1.6 \sqrt{n}$ terms.
- The same product gives a recurrence for the sum of divisors $\sigma(n)$ with the same signs, where a term $\sigma(0)$ is read as $n$.
- The Jacobi triple product: $\prod (1 - q^{2n})(1 + x q^{2n-1})(1 + x^{-1} q^{2n-1}) = \sum_k x^k q^{k^2}$. Wright's bijection proves it by cutting a rectangle out of a diagram.
- The pentagonal number theorem and Gauss's two identities are special cases of the triple product.
- The first Rogers-Ramanujan identity: the partitions with parts that differ by at least 2 are as many as the partitions into parts congruent to $\pm 1$ modulo 5. The second adds the condition that the parts are at least 2, and uses the parts $\pm 2$ modulo 5.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(a;q)_n$ | the $q$-Pochhammer symbol $(a;q)_n$, the product of the $n$ factors $1 - a q^i$ for $0 \le i < n$ | @sec:ptid-generating-functions |
