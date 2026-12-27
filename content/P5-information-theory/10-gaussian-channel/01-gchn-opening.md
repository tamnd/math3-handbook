---
title: A telephone line
---

A telephone line passes the frequencies of a band that is 3100 Hz wide, and nothing else. Noise is added on the way. The power of the signal is 1000 times the power of the noise. How many bits can the line carry in a second?

We shall see in @sec:gchn-parallel that a band of 3100 Hz leaves the sender free to choose 6200 real numbers in each second. So the question splits. How many bits can one real number carry through the noise? And why 6200 numbers?

Here is a rough answer to the first question. Measure all numbers in units of the typical size of the noise. The noise has the power 1, so its mean square is 1. The signal has the power 1000, so its numbers have the typical size $\sqrt{1000} = 31.6$. The receiver cannot separate two values that are much closer than 1. So a number carries the choice between about 32 values, and this is about $\log 31.6 = 4.98$ bits.

It looks too rough to be true, but it is nearly exact. This chapter proves that the largest rate is
$$ C = \frac12 \log \Big( 1 + \frac PN \Big) $$
bits for each number, where $P$ is the power of the signal and $N$ the power of the noise. For $\frac PN = 1000$ it is 4.984 bits. The line carries $6200 \cdot \frac12 \log 1001 = 30{,}898$ bits in a second, and no code, however long, does better.

The noise of this line is weak. In @fig:gchn-channel it is much stronger: there the signal has only four times the power of the noise.

The plan has four parts.

1. *What is the entropy of a real number?* @sec:gchn-entropy replaces the sum by an integral. The result $h(X)$ does not count bits, but a difference of two such values does.
2. *Which law is the most uncertain?* For a given power it is the normal law (@sec:gchn-maximum). This gives the formula for $C$ (@sec:gchn-channel).
3. *Is $C$ a true border?* @sec:gchn-coding proves that each rate below $C$ is possible, and @sec:gchn-converse proves that no rate above $C$ is.
4. *What about signals in time?* @sec:gchn-parallel shares a power among several channels and turns the band into 6200 numbers in a second.

::: check chk:gchn-opening
1. The power of the signal is 15 times the power of the noise. How many bits does the formula give for each number?
2. Without noise one real number can carry any amount of data. How would you pack a million bits into one number of the interval $[0, 1]$?
3. Someone says: "With twice the power the line carries twice as many bits." Compute the true gain for the telephone line.
:::
