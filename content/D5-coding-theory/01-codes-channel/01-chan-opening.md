---
title: Four bits through a noisy wire
---

A message that a computer sends is a [[word|word]] (@def:word) over an alphabet: a list of symbols, each taken from a finite set $A$. Most of the time $A$ is $\{0, 1\}$, and the words are strings of bits. A wire, a radio link or a disk can deliver a bit flipped, or so faint that the receiver cannot read it. Coding theory adds planned redundancy to the word before it is sent, so that the receiver can find and undo the damage.

We want to send 4 bits $d_1 d_2 d_3 d_4$ over a wire that flips at most one bit of whatever we send. Which words should we send so that the receiver always recovers the data, and how short can they be?

## Send each bit three times

The first plan sends each bit three times, so the 4 bits become 12. In each group of three the receiver takes a majority vote. One flip changes one vote in one group, and that group still has two correct votes. The words $000$ and $111$ form the repetition code of length 3. It sends 1 bit of data in 3 bits, so its rate is $1/3$.

The majority vote compares the received group, for instance $010$, with the allowed words $000$ and $111$. It differs from $000$ in one place and from $111$ in two, so the receiver chooses $000$, the nearest allowed word. All the decoders of this chapter work this way.

## The Hamming code of A1

A1 built a better plan in Section 4.7. It puts the 4 data bits at the places 3, 5, 6 and 7 of a word of 7 bits, and fills the places 1, 2 and 4 with check bits (@alg:hamming). The 16 words that it can send are the null space of the $3 \times 7$ matrix $H$ of @eq:hamming-matrix, whose column $j$ is the number $j$ in base two. When the wire flips bit $j$, the received word $r$ has $H r$ equal to column $j$, the number $j$, so the receiver knows which bit to flip back. In @ex:hamming-run the data 1011 become the word 0110011, the wire flips bit 5, and the receiver reads 5 from $H r$ and flips bit 5 back (@fig:chan-opening).

This code sends 4 bits of data in 7, so its rate is $4/7$, much better than $1/3$. Here are its 16 words, in the order of the data words 0000, 0001, ..., 1111:
$$ \begin{array}{cccccccc} 0000000 & 1101001 & 0101010 & 1000011 & 1001100 & 0100101 & 1100110 & 0001111 \\ 1110000 & 0011001 & 1011010 & 0110011 & 0111100 & 1010101 & 0010110 & 1111111 \end{array} $$
Besides $0000000$ and $1111111$, seven of them have three 1s and seven have four 1s. Any two of them differ in at least three places. A1 left this fact as an exercise, and @sec:chan-codes shows that it is exactly what correcting one error needs.

## Can 6 bits do it?

Suppose that 16 words of length 6 do the job. If two words $u$ and $v$ differ in one place, the receiver of $u$ cannot tell whether $u$ was sent, or $v$ was sent and one bit flipped. If they differ in two places, flip one of those places in $u$ and the other in $v$: both give the same word, and again the receiver cannot decide. So any two of the 16 words must differ in at least three places.

The function `MaxCode` of the package `examples/D5/channel` searches for the largest set of binary words of length $n$ in which any two words differ in at least $d$ places. It may assume that $00 \cdots 0$ is in the set, since flipping the same places in every word does not change where two words differ. It tries the other words in increasing order and drops a branch when the words left cannot beat the best set so far. For $n = 6$ and $d = 3$ it finds 8 words, for instance 000000, 010101, 100110, 110011, 111000, 101101, 011110 and 001011. These are the words of the Hamming code that end in 0, with the last bit removed. No set of 9 words exists, so no set of 16. The same search gives 2, 2, 4, 8 and 16 words for $n = 3, 4, 5, 6, 7$. So 7 bits is the least length that carries 4 bits through one flip, and the Hamming code reaches it.

The search time grows fast with $n$, and for $n = 30$ no computer could finish it. @sec:chan-codes replaces the search by a count: each of the 16 words needs its own set of 7 words within one flip, and $16 \cdot 7 = 112$ is more than the $2^6 = 64$ words of length 6. This is the first example of the plan of every chapter of this book. A program settles a small case by search, a theorem settles all cases, and we compare the two.

## Words over other alphabets

A code can also use the four letters $A, C, G, T$ of DNA, the 256 values of a byte, or the $q$ elements of a finite field $\mathbb{F}_q$. The words of length $n$ over an alphabet $A$ with $q$ letters form $A^n$, with $q^n$ elements. In Chapters 2 to 13 the alphabet is a finite field, so that we can add words and multiply them by scalars. In this chapter most results hold over any alphabet, and we say so when we need a field.

::: check chk:chan-opening
1. The receiver of the repetition code of length 3 gets the 12 bits $110\,000\,101\,111$. Which 4 data bits does it return?
2. Find two words of the Hamming code that differ in exactly three places, and two that differ in exactly four.
3. Why may the search of `MaxCode` assume that $000000$ is one of the words?
:::
