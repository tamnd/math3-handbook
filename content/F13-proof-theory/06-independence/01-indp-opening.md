---
title: A sequence that takes its time
---

A positive number can be written as a sum of powers in which no numbers occur except 1 and 2. We write it in base 2, then we write the exponents in base 2, then the exponents of the exponents, and so on. For 100 this gives
$$ 100 = 2^6 + 2^5 + 2^2 = 2^{2^2 + 2} + 2^{2^2 + 1} + 2^2 . $$
This is the *hereditary form* in base 2. In base 3 the coefficients 1 and 2 are allowed, and in base $b$ the coefficients $1, \dots, b - 1$. So $26 = 3^2 \cdot 2 + 3 \cdot 2 + 2$. @fig:indp-hereditary shows the form of 100 as a tree.

::: figure fig:indp-hereditary {fig=f13-indp-hereditary width=0.95}
The number 100 as a tree. Each node stands for a sum of powers, and its children are the exponents. With 2 as the base the tree is the number 100. With $\omega$ as the base the same tree is the ordinal $\omega^{\omega^\omega + \omega} + \omega^{\omega^\omega + 1} + \omega^\omega$.
:::

Recall from @eq:oar-bump the two things that F3 does with such a form. The *bump* $B_b(m)$ is the number that comes out if we write $m$ in hereditary base $b$ and put $b + 1$ in the place of each $b$. And $o_b(m)$ is the ordinal that comes out if we put $\omega$ in the place of each $b$. So $B_2(4) = 3^3 = 27$ and $o_2(4) = \omega^\omega$. The figure shows $o_2(100)$.

## The rule

The *Goodstein sequence* from $m$ begins with $m$ in base 2 (@def:oar-goodstein). In each step the base $b$ becomes $b + 1$, the number is bumped, and then 1 is subtracted. When the number is 0, the sequence has ended.

::: example ex:indp-from-three (The sequence from 3)
We have $3 = 2 + 1$ in base 2. The bump gives $3 + 1 = 4$, and minus 1 this is 3. In base 3 the number 3 is $3^1$. It is bumped to 4 and becomes 3 again. In base 4 the number 3 is a digit, and the bump does nothing to digits.

| Base | Number | Ordinal |
| --- | --- | --- |
| 2 | $3 = 2 + 1$ | $\omega + 1$ |
| 3 | $3 = 3$ | $\omega$ |
| 4 | $3$ | $3$ |
| 5 | $2$ | $2$ |
| 6 | $1$ | $1$ |
| 7 | $0$ | $0$ |

The sequence ends in base 7. It has made 5 steps, because each step adds 1 to the base and the first base is 2.
:::

For each sequence that ends we keep two numbers apart. The *last base* is the base of the first term that is 0. The *number of steps* is the last base minus 2. From 3 the last base is 7 and the number of steps is 5. In the same way you find the last bases 3 and 5 for the starts 1 and 2, with 1 and 3 steps. For the start 0 there is nothing to do: the last base is 2.

Now begin with 4.

| Base | Number | In this base | Ordinal |
| --- | --- | --- | --- |
| 2 | 4 | $2^2$ | $\omega^\omega$ |
| 3 | 26 | $3^2 \cdot 2 + 3 \cdot 2 + 2$ | $\omega^2 \cdot 2 + \omega \cdot 2 + 2$ |
| 4 | 41 | $4^2 \cdot 2 + 4 \cdot 2 + 1$ | $\omega^2 \cdot 2 + \omega \cdot 2 + 1$ |
| 5 | 60 | $5^2 \cdot 2 + 5 \cdot 2$ | $\omega^2 \cdot 2 + \omega \cdot 2$ |
| 6 | 83 | $6^2 \cdot 2 + 6 + 5$ | $\omega^2 \cdot 2 + \omega + 5$ |
| 7 | 109 | $7^2 \cdot 2 + 7 + 4$ | $\omega^2 \cdot 2 + \omega + 4$ |
| 8 | 139 | $8^2 \cdot 2 + 8 + 3$ | $\omega^2 \cdot 2 + \omega + 3$ |
| 9 | 173 | $9^2 \cdot 2 + 9 + 2$ | $\omega^2 \cdot 2 + \omega + 2$ |
| 10 | 211 | $10^2 \cdot 2 + 10 + 1$ | $\omega^2 \cdot 2 + \omega + 1$ |

The numbers rise in each of these steps, and they go on to rise. Look at the third column. The large part $b^2 \cdot 2$ grows with the base, and subtracting 1 takes only a little from the small end. The last column tells another story. There the base has no influence, because $\omega$ stands in its place, and the only thing that a step does is to subtract. The ordinals fall.

This is the whole proof that each sequence ends. By @lem:oar-hereditary the bump does not change the ordinal, and a smaller number has a smaller ordinal in the same base. So the ordinals of the terms go down strictly, and ordinals cannot go down for ever (@thm:oar-goodstein).

## How long is "for ever"?

When does the sequence from 4 end? The computer can tell us, if we ask for the ordinals and not for the numbers. The ordinal $\omega^2 \cdot 2 + \omega$ comes in base 11, and $\omega^2 \cdot 2$ in base 23. Then one of the two squares is broken up. The ordinal is $\omega^2$ for the first time in the base
$$ 402\,653\,183 = 3 \cdot 2^{27} - 1 , $$
and the last base is
$$ 3 \cdot 2^{402\,653\,211} - 1 . $$ {#eq:indp-last-base-four}
This number has $121\,210\,695$ digits. You have seen it before: it is the value $F_3(2)$ of the fast-growing hierarchy, in @eq:ptot-f3-of-2. The number 402 653 183 is $F_2(F_2(2))$. This cannot be an accident, and the next section explains it.

The proof with ordinals gives no hint of such numbers. It says that the sequence ends, and it says nothing about the time. A reader who trusts only finite objects may ask if the proof can be done with numbers only. That is a precise question, because we know a theory of finite objects: Peano arithmetic. Three questions are left.

- What is the last base, as a function of the start?
- Does $\mathsf{PA}$ prove that the sequence from 4 ends? From 100? From each $m$?
- Is this a curiosity about one strange sequence, or do other statements behave in the same way?

::: check chk:indp-opening

1. Compute the Goodstein sequence from 2 with all bases and ordinals.
2. What are the hereditary forms of 19 in base 2 and in base 3?
3. In base 10 the sequence from 4 is at 211. Compute the next two terms.
4. The sequence from $m$ ends after 1000 steps. What is its last base?
:::
