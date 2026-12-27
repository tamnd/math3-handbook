---
title: Three repetitions are a waste
---

A radio link flips each bit with the chance 0.1, and each flip is independent of the others. You want to send a page of 5000 bits. Without protection about 500 bits arrive wrong. What can you do?

The first idea is to say everything several times. Send each bit three times, and let the majority of the three received bits decide.

::: example ex:ccth-repetition (Saying it again)
A bit that is sent $n$ times, with $n$ odd, arrives wrong if more than half of its copies are flipped. For $n = 3$ this has the chance $3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028$. The same sum of a binomial law gives the other rows. A page is wrong if at least one of its 5000 bits is wrong.

| copies $n$ | rate $\frac1n$ | wrong bit | wrong page | uses for a page |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0.1 | 1.000 | 5000 |
| 3 | 0.333 | 0.028 | 1.000 | 15,000 |
| 5 | 0.2 | 0.00856 | 1.000 | 25,000 |
| 11 | 0.0909 | 0.000296 | 0.772 | 55,000 |
| 19 | 0.0526 | 0.00000393 | 0.0195 | 95,000 |

Nineteen copies are needed before the page is right with the chance 0.98. The link then works 19 times as long as without protection.
:::

The table shows a trade. The error goes to 0 as the number of copies grows, by @thm:hoeffding. But the rate $\frac1n$ goes to 0 too. For a fixed $n$ the error of a bit is at least $0.1^n > 0$, the chance that all copies are flipped. So with repetitions a tiny error costs a tiny rate, and nothing in the table suggests that a better trade exists.

Shannon's theorem says that a better trade does exist. The capacity of this channel is $1 - h(0.1) = 0.531$ bits for each use. The theorem promises that each rate below 0.531 is enough for each error, however small. Take the rate 0.5. Then 10,000 uses carry the whole page. @sec:ccth-one-shot shows that some code of this size loses the page with a chance of at most 0.00066. The nineteen copies need 95,000 uses, and their chance of a wrong page is about 30 times as large.

@fig:ccth-repetition compares the two worlds. Repetition moves along the points toward the corner. The theorem opens the whole strip on the left of the capacity, down to the error 0.

## Where the gain comes from

A repetition code protects each bit for itself. A better code protects many bits together. Look at words of $n$ bits. The law of large numbers says that the noise flips about $0.1 n$ of them, so about $2^{n h(0.1)}$ patterns of flips have a real chance. Around each codeword there is a cloud of about $2^{n h(0.1)}$ output words, and there are $2^n$ output words in all. So at most about $2^{n (1 - h(0.1))}$ clouds fit without an overlap.

This count is the idea of the converse in Chapter 8. It says that more than $2^{nC}$ messages cannot work. It does not say that $2^{nR}$ messages with $R < C$ do work, because we must place the clouds. Shannon's answer is short: put them anywhere. Choose the codewords by coin tosses. Then the clouds overlap so little that the mean error of all these codes is small. So at least one code is good.

There is a price. The proof does not name a good code, and a decoder that compares the output with all codewords has far too much work. @sec:ccth-one-shot and @sec:ccth-exponent measure how long the words must be. @sec:ccth-linear and @sec:ccth-polar make the codes simpler, and in the end we build codes for the erasure channel that a computer can run.

::: check chk:ccth-opening
1. A bit goes three times through the binary symmetric channel with the noise 0.2. What is the error of the majority?
2. A bit goes $n$ times through the erasure channel with the chance $\alpha$ of a loss. When is the receiver unable to tell the bit? Compare the error for $\alpha = 0.1$ and $n = 3$ with the number in the table.
3. A bit is sent twice through the channel of the page, and for two different outputs the receiver tosses a fair coin. Show that the error is 0.1 again.
:::
