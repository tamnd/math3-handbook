---
title: Reed-Solomon codes at work
---

A scratch does not hit letters at random. It spoils many neighbours at once. The codes of this chapter handle this if we send the letters in a good order.

## Interleaving

::: definition def:rsb-interleaved (Interleaved code)
Let $C$ be an $[n, k]_q$ code and let $I \ge 1$. Write $I$ codewords $c^{(0)}, \dots, c^{(I-1)}$ of $C$ as the rows of an $I \times n$ matrix, and read the matrix column by column. The words of length $In$ that we get form the **interleaved code** of $C$ with the depth of interleaving $I$.
:::

::: lean def:rsb-interleaved
:::

So the letter $j$ of the codeword number $i$ goes to the position $jI + i$, for $0 \le i < I$ and $0 \le j < n$.

::: proposition prop:rsb-interleave (Bursts and interleaving) {lean="none: needs the interleaving map on words with its dimension, distance and action on cyclic bursts; the proof is long"}
Let $C$ be an $[n, k, d]_q$ code with $k \ge 1$, and let $I \ge 1$. The interleaved code of depth $I$ is an $[In, Ik, d]_q$ code. Let $1 \le b \le n$. Then a cyclic burst of length at most $Ib$ (@def:cycc-burst) changes at most $b$ letters in each of the $I$ codewords.
:::

::: proof
The $I$ codewords are free and the reordering is linear and one to one, so the dimension is $Ik$. A nonzero word has a nonzero row, of weight at least $d$. If one row has weight $d$ and the others are 0, the weight is $d$.

The letters of the row $i$ are at the positions $p \equiv i \pmod I$. A cyclic burst of length at most $Ib \le In$ lies in $Ib$ consecutive positions on the circle of $In$ positions. Among them each class modulo $I$ occurs exactly $b$ times, since $I$ divides $In$.
:::

If a decoder for $C$ corrects $b$ errors, then the $I$ decoders together correct every cyclic burst of length at most $Ib$. The minimum distance has not changed. Interleaving helps against bursts (@fig:rsb-interleave), not against random errors.

::: figure fig:rsb-interleave {fig=d5-rsb-interleave width=1}
Interleaving to depth 8 for codewords of length 15. The letters go out column by column. A burst of 8 letters (filled) hits each of the 8 codewords once.
:::

::: algorithm alg:rsb-interleave (Interleaving)
1. input: codewords $c^{(0)}, \dots, c^{(I-1)}$ of length $n$
2. for $j = 0, \dots, n - 1$ and $i = 0, \dots, I - 1$: $w_{jI + i} \leftarrow c^{(i)}_j$
3. output: $w$
:::

::: lean alg:rsb-interleave
:::

## Discs, printed squares and spacecraft

The first example is the compact disc. The standard ECMA-130 describes the coding of the CD-ROM [@ecma130, Annex C]. A frame of 24 bytes becomes a codeword of a $[28, 24]$ Reed-Solomon code over $\mathbb{F}_{256}$. The 28 bytes are then delayed by $0, 4, 8, \dots, 108$ frames, so they go to 28 different frames. Each new frame of 28 bytes becomes a codeword of a $[32, 28]$ code. Both codes are shortened Reed-Solomon codes (@exr:rsb-shorten) with $d = 5$.

The delays are an interleaving. Suppose that the decoder of the second code gives up on 16 consecutive frames and marks their bytes as erased. The bytes of a word of the first code are 4 frames apart, so at most 4 of them are in these frames. The first code corrects 4 erasures (@prop:chan-erasures).

The second example is printed. The data of a QR code is protected by Reed-Solomon codes over $\mathbb{F}_{256}$, with the field polynomial $x^8 + x^4 + x^3 + x^2 + 1$ of @ex:ffc-aes-qr. The compact disc uses the same polynomial. There are four levels. The page of the inventor, DENSO WAVE, gives an example: 100 letters of data with 100 check letters allow 50 wrong letters [@denso2026]. This is the rule $\lfloor (n - k)/2 \rfloor$.

The third example comes from space. A standard for telemetry from spacecraft has the codes $[255, 223]$ and $[255, 239]$ over $\mathbb{F}_{256}$, interleaved to a depth of 1, 2, 3, 4, 5 or 8 [@ccsds2023]. They can be the outer codes of a concatenation. The inner code there is a convolutional code, which works on a stream of bits and has a memory of a few bits. Its decoder makes its errors in bursts, and the interleaving spreads them over several codewords. Convolutional codes are not in this volume.

## What is left

We can encode, and we know how many errors can be corrected. We do not have a fast decoder yet. A search through all $q^k$ codewords is impossible for $256^{223}$ of them. Chapter 8 solves linear equations instead, and Chapter 13 goes beyond half the minimum distance.

## Longer codes from curves {#sec:rsb-link-t4 link=T4}

The length of a Reed-Solomon code is at most $q$, since a line over $\mathbb{F}_q$ has only $q$ points. A curve can have more points. If we evaluate functions on a curve, we get the algebraic geometry codes. Their distance comes from a bound on the zeros of such a function, as in @thm:rsb-rs-mds. T4 counts the points of curves over finite fields.

::: check chk:rsb-practice
1. A code of length 15 corrects 3 errors. Which burst length can the interleaved code of depth 10 correct, and what is its length?
2. In @prop:rsb-interleave, which bound do we get for a burst of length $\ell$ that is not a multiple of $I$?
3. How many wrong bytes and how many erased bytes does the $[32, 28]$ code of the compact disc correct?
:::
