---
title: Faster than capacity
---

A company sells a code for a radio link. The link is a binary symmetric channel: each bit arrives wrong with the chance 0.1, independently of the others. The code packs 600 message bits into 1000 sent bits, so its rate is 0.6. The leaflet promises "almost no errors". Can this be true?

The capacity of the link is $1 - h(0.1) = 0.531$ bits for each use (@prop:cpty-examples). So 1000 uses carry at most 531 bits about the message (@thm:cpty-n-letters). The message has 600 fair bits. After the word has arrived, at least 69 bits of uncertainty are left.

Do 69 missing bits mean many errors? Not at once. Uncertainty is a mean, and it can be spread in different ways:

- The decoder may know the message for sure in 88.5 percent of the blocks, and know nothing in the other 11.5 percent. The mean is again $0.115 \cdot 600 = 69$ bits.
- Every block may have a few wrong bits.
- Every block may be lost completely.

Three theorems of this chapter answer the leaflet.

1. *Blocks.* At least 11 percent of the blocks of this code are wrong (@thm:cnvs-weak-converse). Longer blocks do not help. For the rate 0.6 the bound rises with the length to 11.5 percent.
2. *Bits.* On average at least 1.5 percent of the message bits are wrong, for each block length (@prop:cnvs-bit-error).
3. *Long blocks.* The first case of the list is not possible for long blocks. For the block length 1000 at most 24.3 percent of the blocks are right, for 10000 at most 2 percent, and for 100000 at most 0.2 percent (@thm:cnvs-strong-converse).

The buyer could hope for a new idea that nobody has tried. These theorems exclude it, because they hold for each encoder and each decoder. They count information or sets of output words, and they never look inside the code.

What about feedback? Suppose the receiver has a strong transmitter and can send every received bit back without errors. Then the sender knows at each moment what has gone wrong. Even this does not save the leaflet, and the bound of 11 percent stays the same (@thm:cnvs-feedback).

Below 0.531 the theorems are silent, and they should be. Chapter 9 proves that codes with small errors exist for each rate below capacity. So the number 0.531 is the exact border.

::: check chk:cnvs-opening
1. The link is replaced by a binary erasure channel that loses each bit with the chance 0.4. A code sends 700 fair bits in 1000 uses. How many bits of uncertainty are left at least?
2. The salesman sends the message $00 \ldots 0$ a million times and shows that the decoder is right each time. Why does this prove nothing?
3. The same company offers a code with the rate 0.5. What do the three theorems say about it?
:::
