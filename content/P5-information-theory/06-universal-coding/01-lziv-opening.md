---
title: A code that learns
---

A file has $n = 1000$ bits, and 100 of them are 1. The bits are flips of a coin, but nobody tells us its chance for a 1. How many bits do we need to store the file?

If we knew that the chance is 0.1, the arithmetic code of @thm:srcd-arithmetic would do. Each word with 100 ones has the probability $0.1^{100} \cdot 0.9^{900} = 2^{-1000 \, h(0.1)}$, and $1000 \, h(0.1) = 469.0$ bits. This is our mark. We do not know the chance, so we need another way. Here are two.

## Count first

We read the whole file once and count the ones. Then we send the count, and after it we say which of the words with this count is our file.

- The count $k$ is one of the 1001 numbers $0, 1, \ldots, 1000$. This takes $\lceil \log 1001 \rceil = 10$ bits.
- There are $\binom{1000}{100}$ words with 100 ones. We put them into a list and send the place in the list. This takes $\big\lceil \log \binom{1000}{100} \big\rceil = \lceil 464.42 \rceil = 465$ bits.

The sum is 475 bits. The reader knows $n$. He reads 10 bits, finds $k = 100$, and then he knows how long the second part is.

## Learn on the way

The first method needs the whole file before it can start. A coder at the end of a telephone line cannot wait. He can guess the chance of the next bit from the bits that he has already seen. Let there be $a$ zeros and $b$ ones so far. A first idea is the part $\frac{b}{a + b}$ of the ones. But this says nothing at the start, and after the bits 000 it gives a 1 the chance 0. If a 1 then comes, no code word belongs to the text. So we add a half to each count: the next bit is 1 with the chance
$$ \frac{b + \frac12}{a + b + 1} , $$ {#eq:lziv-first-rule}
and 0 with the chance $\frac{a + \frac12}{a + b + 1}$. The first bit gets the chances $\frac12, \frac12$. After the bits 000 a 1 has the chance $\frac{1/2}{4} = \frac18$. @fig:lziv-opening shows this guess along a text.

The reader does not need the counts from us. When he reads the next bit, he already has all bits before it. So he computes the same two chances and can follow the arithmetic coder.

::: example ex:lziv-four-bits (Four bits)
The text 0010 gets the chances $\frac12$, $\frac{3/2}{2} = \frac34$, $\frac{1/2}{3} = \frac16$ and $\frac{5/2}{4} = \frac58$. The product is $\frac12 \cdot \frac34 \cdot \frac16 \cdot \frac58 = \frac5{128}$. The text 1000 gets $\frac12 \cdot \frac14 \cdot \frac12 \cdot \frac58 = \frac5{128}$ too. The chances on the way are different, and the product is the same.
:::

So the order of the bits does not matter, and @sec:lziv-kt proves this. For our file the product of the 1000 chances is $2^{-474.31}$, whatever the order of the bits is. The arithmetic code turns it into a code word of $\lceil 474.31 \rceil + 1 = 476$ bits.

## The price

Before rounding, both methods pay between 5 and 6 bits more than the mark of 469.0, and rounding adds less than 2 bits. The table repeats this for other lengths, always with a tenth of ones. The numbers are logarithms before rounding: $\log (n + 1) + \log \binom nk$ for the first method, and the logarithm of 1 over the product for the second.

| $n$ | Known chance | Count first | Learn on the way | Extra bits | $\frac12 \log n$ |
| --- | --- | --- | --- | --- | --- |
| 100 | 46.90 | 50.64 | 50.56 | 3.66 | 3.32 |
| 1000 | 469.00 | 474.39 | 474.31 | 5.31 | 4.98 |
| 10,000 | 4689.96 | 4697.01 | 4696.93 | 6.97 | 6.64 |
| 100,000 | 46,899.56 | 46,908.28 | 46,908.19 | 8.63 | 8.30 |

If the text gets ten times longer, the extra cost grows by 1.66 bits, and this is $\frac12 \log 10$. The price for not knowing the chance is about $\frac12 \log n$ bits. For each letter it is $\frac{\log n}{2n}$, which tends to 0. @sec:lziv-kt shows that the second method never pays much more than that, and @sec:lziv-price shows that no method pays much less.

One unknown number was easy. A real text has letters that depend on the letters before them, and we do not know how far back this goes. From @sec:lziv-parsing on we study codes that do not ask for it.

::: check chk:lziv-opening
1. Compute the product for the text 0100, and compare it with @ex:lziv-four-bits.
2. A file has 1000 zeros. How many bits does the first method need?
3. Why must the coder use only the bits before the present one for his guess?
:::
