---
title: Numbers in the Elements
---

Books VII to IX of the Elements are about whole numbers. A number is a multitude of units, and one number "measures" another if it divides it. Book VII opens with anthyphairesis (@sec:eucl-anthyphairesis), and Book IX ends with two results that are still taught: there are more primes than any given list, and a rule that makes perfect numbers.

## More primes than any given multitude

Heath translates IX.20 as follows [@heath1908, vol. II, p. 412]:

> Prime numbers are more than any assigned multitude of prime numbers.

Euclid takes three primes $A$, $B$, $C$ as the assigned multitude. He takes the least number $DE$ that they measure and adds the unit $DF$. The number $EF$ is either prime, or some prime $G$ measures it. In the second case $G$ is none of $A$, $B$, $C$, since otherwise $G$ would measure $DE$ and $EF$, and so the unit. Either way there is a prime that is not in the list (pp. 412-413). In modern words, no finite list contains all primes. This is @thm:infinitely-many-primes in F1, with the same proof.

The restatement loses two things. Euclid never speaks of the set of all primes, or of an infinite set. He shows that any given list can be made longer, and he shows it for a list of three, as a model for any list. And Euclid uses the least number that the primes measure, where the modern proof uses their product. Both work, because the proof needs only a number that each given prime measures.

## Perfect numbers

A number is *perfect* if it equals the sum of its proper divisors, its "parts" in Euclid's word. For example $6 = 1 + 2 + 3$ and $28 = 1 + 2 + 4 + 7 + 14$. The last proposition of Book IX, IX.36, reads [@heath1908, vol. II, p. 421]:

> If as many numbers as we please beginning from an unit be set out continuously in double proportion, until the sum of all becomes prime, and if the sum multiplied into the last make some number, the product will be perfect.

The numbers in double proportion are $1, 2, 4, \ldots, 2^{n-1}$. Their sum is $2^n - 1$, and the last of them is $2^{n-1}$.

::: proposition prop:eucl-perfect (Elements IX.36) {lean="none: Mathlib has Nat.Perfect, and the chapter proves the fact in full"}
Let $n \ge 2$. If $p = 2^n - 1$ is prime, then $N = 2^{n-1} p$ is perfect.
:::

::: proof
First we find all divisors of $N$. Let $d$ divide $N$, and write $d = 2^i m$ with $m$ odd. Then $m$ divides $N = 2^{n-1} p$. Since $m$ is odd, it has no common prime factor with $2^{n-1}$, so by Euclid's lemma (@thm:euclid-lemma) $m$ divides $p$. So $m = 1$ or $m = p$. Also $2^i$ divides $2^{n-1} p$ with $p$ odd, so $i \le n - 1$. Hence the divisors of $N$ are the numbers $2^i$ and $2^i p$ with $0 \le i \le n - 1$. These $2n$ numbers are distinct, because the $2^i$ are even or 1, and the $2^i p$ are divisible by the odd prime $p$.

Their sum is
$$ \sum_{i=0}^{n-1} 2^i + p \sum_{i=0}^{n-1} 2^i = (1 + p)(2^n - 1) = 2^n p = 2N. $$
The proper divisors are all divisors except $N$ itself, so their sum is $2N - N = N$.
:::

With $n = 2, 3, 5, 7$ the numbers $2^n - 1$ are the primes $3, 7, 31, 127$, and the rule gives $6$, $28$, $496$ and $8128$. With $n = 11$ it fails, because $2^{11} - 1 = 2047 = 23 \cdot 89$ is not prime (@exr:eucl-perfect-numbers). Heath reports that Nicomachus knew these four perfect numbers and no more [@heath1921v1, p. 74]. Nicomachus said that there is one below 10, one between 10 and 100, one between 100 and 1000, and one between 1000 and $10^4$. He added that they end in 6 and 8 in turn. Heath remarks that all numbers of Euclid's form end in 6 or 8, but not in turn: the fifth and the sixth both end in 6. Iamblichus suggested that the pattern goes on, with one perfect number between $10^{4k}$ and $10^{4(k+1)}$ for each $k$. Heath's list on p. 75 shows that this is wrong. The fifth perfect number is $33\,550\,336$, and both the sixth and the seventh lie between $10^8$ and $10^{12}$.

The converse of IX.36 is also true: every even perfect number has the form $2^{n-1}(2^n - 1)$ with $2^n - 1$ prime. The converse is credited to Euler. Volume T1 proves it in its Chapter 5, on arithmetic functions. We did not open Euler's paper, so this book gives no date or place for it. Whether there is an odd perfect number is not known.

::: check chk:eucl-numbers

1. Find the proper divisors of 496 and check that their sum is 496.
2. In Euclid's proof of IX.20 with $A = 2$, $B = 3$, $C = 7$, find $EF$. Is it prime?
3. Why must $n \ge 2$ in @prop:eucl-perfect?
:::
