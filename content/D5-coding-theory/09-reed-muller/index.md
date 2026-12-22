---
title: Reed-Muller codes
---

A spacecraft near Mars has a weak transmitter, and many of its bits arrive wrong. In 1969 and 1971 three spacecraft sent 6 bits at a time in words of 32 bits. This code corrects every pattern of 7 wrong bits. How can 64 words be so far apart, and how does one find the nearest word fast?

::: figure fig:rmc-opening {fig=d5-rmc-opening width=0.62}
The 64 words of length 32 of the code of the spacecraft Mariner 6, 7 and 9, one word in each row. A dark cell is a 1. The first 32 rows are the sums of the five words marked at the left, and the other rows are their complements.
:::

The answer is again a list of values (@fig:rmc-opening). In Chapter 7 the polynomials had one variable, and the field had to be as large as the length. Now the polynomials have many variables, and the field $\mathbb{F}_2$ is enough.

## Goals

After this chapter you can:

- write every function on $\mathbb{F}_2^m$ as a polynomial, and find its coefficients fast;
- find the dimension, the minimum distance and the dual of a Reed-Muller code;
- build a long code from two short ones with the words $(u, u + v)$;
- bound the number of zeros of a polynomial in several variables;
- decode by majority votes, and decode a code of order 1 with a fast transform;
- read one bit of a message from two letters of a damaged word.

## Prerequisites

From A4 you need polynomials in several variables. From Chapter 2 you need the dual code, and from Chapter 3 the Hamming, simplex and extended codes. From Chapter 4 you need the Plotkin bound (@thm:cbd-plotkin). Section 9.4 uses the Reed-Solomon codes of Chapter 7.
