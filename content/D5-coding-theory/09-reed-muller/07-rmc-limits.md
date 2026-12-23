---
title: What Reed-Muller codes can do
---

## The distance is small

The relative distance of $\operatorname{RM}(r, m)$ is $2^{-r}$. If it stays above a positive number, then $r$ is bounded. Then the dimension is a polynomial in $m$, and the rate tends to 0. So no sequence of Reed-Muller codes with $m \to \infty$ is asymptotically good (@def:cbd-asymptotically-good). The codes with rate $1/2$ are $\operatorname{RM}(r, 2r + 1)$. Their length is $n = 2^{2r+1}$ and their distance is $2^{r+1} = \sqrt{2n}$.

The minimum distance is about the worst pattern. On a channel with random errors, a code with a small distance can still be good.

## Random erasures

Take the binary erasure channel of @def:chan-bsc, which erases each letter with probability $p$. The code is linear, so the receiver solves linear equations for the erased letters (@exr:chan-bec-linear). The only failure is that the equations have more than one solution. By @exr:chan-shannon-bec there are codes of every rate below $1 - p$ whose failure probability tends to 0. Reed-Muller codes do it too.

::: proposition prop:rmc-capacity (Reed-Muller codes on the erasure channel) {lean="none: the theorem of Kudekar and others uses sharp thresholds of monotone sets, which Mathlib does not have"}
Let $0 \le p < 1$. For each $m \ge 1$ choose an order $r_m$ with $0 \le r_m \le m$, such that the rates of the codes $\operatorname{RM}(r_m, m)$ tend to a number $R < 1 - p$. Send a word of $\operatorname{RM}(r_m, m)$ through the binary erasure channel with erasure probability $p$. Then the probability that the letters that arrived do not determine the word tends to 0 for $m \to \infty$.
:::

S. Kudekar and five other authors proved this [@kudekar2017, Theorem 27]. So the codes achieve the capacity of the channel. We do not prove it. The proof uses that every invertible affine map $x \mapsto Mx + b$ of the points keeps the code, so that any two positions look like any other two (@exr:rmc-cyclic). With so much symmetry, the probability that a given letter is lost jumps from near 0 to near 1 in a short interval of $p$, and this interval lies at $1 - R$.

The words of all $2^m$ monomials are the rows of a square matrix, and $\operatorname{RM}(r, m)$ uses the rows of degree at most $r$. The polar codes of E. Arıkan use other rows of the same matrix, chosen for the channel. They achieve the capacity of every binary symmetric channel, and encoding and decoding take $O(n \log n)$ steps for length $n$ [@arikan2009]. They are not in this volume.

## Beyond half the distance

In the Hadamard code half the distance is a quarter of the length. If a larger fraction of letters is wrong, there can be several near words, but not many: by @eq:rmc-parseval at most $1/\varepsilon^2$ of the numbers $\widehat{F}(a)$ have size $\varepsilon 2^m$ or more. An algorithm of Goldreich and Levin finds all these $a$ and reads only a small part of $y$. D16 (Pseudorandomness) uses such lists. Chapter 13 studies list decoding for Reed-Solomon codes.

D25 (Probabilistically Checkable Proofs) writes a proof as a word of a code, so that a verifier who reads a few symbols catches an error with good probability. It uses the Hadamard and Reed-Muller codes for this. Local reading as in @prop:rmc-local is the reason.

## What we did not cover

We counted the weights only for order 1. Decoders that use the recursion $(u, u + v)$ are missing, and so are errors on the binary symmetric channel beyond half the distance.

## Functions of logic {#sec:rmc-link-f2 link=F2}

F2 writes [[boolean-function|Boolean functions]] with the connectives of logic. @prop:rmc-polynomials says that the constant 1, the sum modulo 2 and the conjunction are enough to write all of them. The coefficients $a_S$ give a normal form, and @alg:rmc-encode finds it from a truth table.

::: check chk:rmc-limits
1. Find the rate and the relative distance of $\operatorname{RM}(4, 9)$.
2. The erasure probability is $p = 0.4$. For which limits $R$ of the rates does @prop:rmc-capacity say that the failure probability tends to 0?
3. At most how many $a$ have $|\widehat{F}(a)| \ge 2^m/4$, if $F$ has only the values 1 and $-1$?
:::
