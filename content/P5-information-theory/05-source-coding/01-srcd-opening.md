---
title: Five letters, two codes
---

The letters $a, b, c, d, e$ have the chances 0.4, 0.2, 0.2, 0.1 and 0.1. A code gives each letter a word of bits, and the text becomes the list of these words, written without spaces.

| Letter | Chance | Fixed length | Code A | Code B | Code C |
| --- | --- | --- | --- | --- | --- |
| $a$ | 0.4 | 000 | 00 | 0 | 0 |
| $b$ | 0.2 | 001 | 01 | 10 | 1 |
| $c$ | 0.2 | 010 | 10 | 110 | 00 |
| $d$ | 0.1 | 011 | 110 | 1110 | 01 |
| $e$ | 0.1 | 100 | 111 | 1111 | 10 |
| mean length | | 3 | 2.2 | 2.2 | 1.4 |

The mean length is the mean number of bits for one letter. For code A it is $0.4 \cdot 2 + 0.2 \cdot 2 + 0.2 \cdot 2 + 0.1 \cdot 3 + 0.1 \cdot 3 = 2.2$. For code B it is $0.4 \cdot 1 + 0.2 \cdot 2 + 0.2 \cdot 3 + 0.1 \cdot 4 + 0.1 \cdot 4$, which is 2.2 again. By the law of large numbers a text of 1000 letters needs about 2200 bits with each of these two codes. With the fixed length it needs 3000.

Code C looks best, with 1.4 bits for each letter. But it cannot be read. The bits 00 can mean $aa$ or $c$, and nothing in the text tells you which. A code word also has to say where it ends, and this costs digits.

Codes A and B have no such problem. Read 0110110 with code B from the left. The first bit 0 is the code word of $a$, and no other code word starts with 0. So the first letter is $a$. Then 1 and 11 are no code words, and 110 is $c$. The rest is $c$ again. In the tree of @fig:srcd-trees we go down from the root, write a letter at each leaf, and jump back to the root.

## What the entropy says

The entropy of the five letters is
$$ H = 0.4 \log \tfrac1{0.4} + 2 \cdot 0.2 \log \tfrac1{0.2} + 2 \cdot 0.1 \log \tfrac1{0.1} = 2.122 . $$
In Chapter 1 the entropy was a lower bound for the mean number of yes-no questions (@ex:entr-no-fewer). A bit of a code word is the answer to a question, so we expect the bound 2.122 for each code that can be read. Code C, with the mean 1.4, shows that the bound needs this condition.

Between 2.122 and 2.2 there is a gap, and it leads to three questions.

1. Is there a code that can be read back in some other way than codes A and B, and that is shorter? @sec:srcd-codes and @sec:srcd-kraft show that no other way gives new lengths.
2. Is there a code of the same kind with a mean below 2.2? @sec:srcd-huffman shows that there is none. Codes A and B are both best.
3. Can we come closer to 2.122 if we do not code letter by letter? Yes. Codes for pairs, triples and long blocks come as close as we like (@cor:srcd-blocks), and @sec:srcd-arithmetic does this without a list of all blocks.

Chapter 4 has answered a question of the same kind with another rule. There $n$ letters got a fixed number of bits, and a small part of all texts was lost. About $nH$ bits were enough. Here no text is lost. The price is that the length of the stored text is random.

::: check chk:srcd-opening
1. Write the text $abacad$ with codes A and B. How many bits do you need?
2. Read 11101001111 with code B.
3. A friend adds a comma after each word of code C, so that the text can be read. How many different signs does he use now, and how many signs does a letter need in the mean?
:::
