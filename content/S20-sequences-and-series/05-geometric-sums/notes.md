---
title: Notes
---

## History

Problem 79 of the Rhind Mathematical Papyrus, the sum of @sec:gsm-formula, was copied by the scribe Ahmose about 1650 BC [@chace1927, pp. 1 and 112]. Chace reads it as 7 houses with 7 cats in each house, each cat eating 7 mice, and so on. He compares it with the rhyme "As I was going to St Ives". He also reports that Rodet found a problem of the same kind, with the ratio 7, in the Liber Abaci of Leonardo of Pisa [@chace1927, p. 112].

Euclid gives a general method to add a geometric series in Proposition 35 of Book IX of the Elements. In words, it compares two ratios. The last term minus the first term is to the sum of all the terms before the last as the second term minus the first term is to the first term. With $a_1 = a$ and the ratio $r$ this is @thm:gsm-sum. Heath calls it "perhaps the most interesting" of the propositions on numbers in the Elements, "since it gives a method ... of summing any series of terms in geometrical progression" [@heath1908, vol. 2, pp. 420 and 421]. The next proposition, IX.36, uses the sum $1 + 2 + 4 + \dots + 2^{n-1}$ to make perfect numbers, as in @exr:gsm-perfect [@heath1908, vol. 2, p. 421].

An annuity can also be paid for as long as a person lives. In 1693 Edmond Halley used tables of the births and funerals in the city of Breslau to estimate the mortality at each age. From this he tried to find the price of such annuities [@halley1693]. A price of this kind adds the present values of the future payments, as in @def:gsm-present-value, and each payment counts only if the person is still alive.

For more problems, the free OpenStax text [@abramson2021, section 11.4] has geometric series and annuities with many worked examples, and Rusczyk and Crawford [@rusczyk2008] give problems from competitions.

## Where it goes

Chapter 6 writes the sums of this chapter in the short form $\sum_{k=0}^{n-1} ar^k$, and Chapter 8 proves @thm:gsm-sum again by induction. In Chapter 11 the number of terms grows without end: when $-1 < r < 1$, the sum $a + ar + ar^2 + \dots$ gets as close as we like to $\frac{a}{1 - r}$. With this, a payment $P$ each period for ever has the present value $\frac{P}{i}$. S21 Counting and Probability uses geometric series to find the chance that a game ends in a given round. T1 Number Theory in words returns to the numbers $2^n - 1$ and to perfect numbers.
