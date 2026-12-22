---
title: Codes of variable length
---

@alg:imgp-jpeg puts rounded numbers into the file, and most of them are $0$. We connect the last step, their code in bits, with D12.

## The last step of JPEG {#sec:imgp-d12-link link=D12}

A [[prefix-code|prefix code]] gives each letter of an alphabet a word of bits, so that no word begins with another one (@def:grd-prefix-code). So a reader needs no marks between the words. The lengths $\ell_1, \dots, \ell_n$ must satisfy $\sum_i 2^{-\ell_i} \le 1$ (@prop:grd-kraft).

Huffman's algorithm (@alg:grd-huffman) finds the best lengths for given counts (@thm:grd-huffman). For example, suppose that $100$ rounded coefficients have the values and counts of this table.

| Value | $0$ | $1$ | $-1$ | $2$ | $-2$ |
| --- | --- | --- | --- | --- | --- |
| Count | $50$ | $20$ | $20$ | $5$ | $5$ |

The algorithm joins the two letters with the count $5$ first, then a letter with the count $20$, then the other one, and then the letter $0$. The lengths are $1, 2, 3, 4, 4$. The cost is $50 \cdot 1 + 20 \cdot 2 + 20 \cdot 3 + 5 \cdot 4 + 5 \cdot 4 = 190$ bits. A code with three bits for each value needs $300$ bits.

JPEG improves on this with the order of the numbers [@wallace1992]. It reads a block along the diagonals, from the slow cosines to the fast ones. So the zeros come in long runs, and a single letter describes a run of zeros together with the size of the next number. Another letter says that only zeros follow. The first coefficient of a block is close to the one of the block before, so the file holds the difference.

::: check chk:imgp-link-d12
1. Compute $\sum_i 2^{-\ell_i}$ for the code of the example.
2. All five values of an alphabet have the same count $20$. How many bits does Huffman's algorithm need for the $100$ numbers?
3. The scale in @alg:imgp-jpeg grows. Why do the files become smaller, although the code is the same?
:::
