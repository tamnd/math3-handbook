---
title: Summary
---

- A finite code is uniquely decodable exactly if no rest is a code word (@thm:srcd-sardinas-patterson).
- The lengths of a prefix-free code satisfy $\sum_x D^{-\ell_x} \le 1$, and each such list belongs to a prefix-free code (@thm:srcd-kraft). All uniquely decodable codes satisfy the same inequality (@thm:srcd-mcmillan).
- The mean length is at least $H_D(X)$, and a code with less than $H_D(X) + 1$ exists if two letters have a positive chance (@thm:srcd-entropy-bound). A wrong law costs its divergence, up to one bit (@prop:srcd-wrong-law).
- Codes for blocks of a stationary source reach the entropy rate (@cor:srcd-blocks).
- No code is shorter than $\log(1/p(x)) - c$ with a probability above $2^{-c}$ (@thm:srcd-competitive).
- Huffman's code joins the $D$ least likely letters again and again, and it has the least mean length (@thm:srcd-huffman). For $D > 2$ letters of the chance 0 fill the alphabet first.
- A piece of length $p$ in $[0, 1)$ contains the interval of a word with $\lceil \log(1/p) \rceil + 1$ bits. This gives the Shannon-Fano-Elias code (@thm:srcd-elias) and the arithmetic code of a whole text (@thm:srcd-arithmetic).
- Integers of $w$ bits lose at most $\log \frac1{1 - T_0 \, 2^{1-w}}$ bits for each letter, if the sum of the counts stays at most $T_0$ (@thm:srcd-finite-precision). The left end is exact, with a carry that goes through a run of ones.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c(x)$, $\ell_x$ | the code word of the letter $x$ and its length | @sec:srcd-codes |
| $D$ | the number of digits | @sec:srcd-codes |
| $J(u)$ | the interval of the numbers in $[0, 1)$ whose digits start with the word $u$ | @sec:srcd-kraft |
| $H_D(X)$ | the entropy to the base $D$, equal to $H(X)/\log D$ | @sec:srcd-bounds |
| $L$, $L_n$ | the mean length of a code, and the least one for blocks of $n$ letters | @sec:srcd-bounds |
| $F(x)$, $I(x)$ | the sum of the chances before $x$, and the piece of $x$ in $[0, 1)$ | @sec:srcd-elias |
| $w$, $A$ | the number of bits of the register, and the width in it | @sec:srcd-precision |
| $c_a$, $C_a$, $T$ | the count of the letter $a$, the sum of the counts before $a$, and the sum of all | @sec:srcd-precision |
