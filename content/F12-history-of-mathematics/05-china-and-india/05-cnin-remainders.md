---
title: The problem of Sunzi
---

A short arithmetic book under the name of Sunzi (Mikami's Sun-Tsŭ) has a problem that every book on number theory now repeats. Mikami gives it in this form [@mikami1913, p. 32]:

> There are certain things whose number is unknown. Repeatedly divided by 3, the remainder is 2; by 5 the remainder is 3; and by 7 the remainder is 2. What will be the number?

Mikami says that the date of Sunzi is "unfortunately not known" (p. 25). Dai Zhen (Mikami's Tai Chêng) argued from words in the problems, such as "Buddhist works", that the book is not older than the Han emperor Ming, who reigned from 58 to 75 CE (pp. 25-26).

## The rule and its numbers

The rule in the text uses three fixed numbers. Take 70 for each unit of remainder on division by 3, 21 for each unit on division by 5, and 15 for each unit on division by 7. Add, and take away 105 as often as you can (p. 32). Here
$$ 2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 140 + 63 + 30 = 233, \qquad 233 - 2 \cdot 105 = 23, $$
and 23 is the answer of the text. Mikami adds that "Sun-Tsŭ thus satisfied himself with a single solution" (p. 32). The text does not say where 70, 21 and 15 come from. Mikami notes that the rule "does not indicate in what way it was obtained" (p. 65).

The three numbers have a plain property. Each leaves remainder 1 on division by its own modulus and remainder 0 on division by the other two:
$$ 70 = 2 \cdot 35 \equiv 1 \pmod 3, \qquad 21 \equiv 1 \pmod 5, \qquad 15 \equiv 1 \pmod 7. $$

::: proposition prop:cnin-sunzi-rule (Sunzi's rule) {lean="none: a direct check of congruences, which the text gives in three lines after the Chinese remainder theorem of F1"}
Let $m_1, \dots, m_k$ be pairwise coprime, let $M = m_1 \cdots m_k$, and for each $i$ let $e_i$ be a multiple of $M/m_i$ with $e_i \equiv 1 \pmod{m_i}$. Then for all remainders $r_1, \dots, r_k$ the number
$$ x = r_1 e_1 + \dots + r_k e_k $$
satisfies $x \equiv r_i \pmod{m_i}$ for each $i$. Every solution is congruent to $x$ modulo $M$, and such numbers $e_i$ exist.
:::

::: proof
Fix $i$. For $j \ne i$, $m_i$ divides $M/m_j$, so $e_j \equiv 0 \pmod{m_i}$. Hence $x \equiv r_i e_i \equiv r_i \pmod{m_i}$. If $y$ is another solution, each $m_i$ divides $y - x$, and since the $m_i$ are pairwise coprime, so does $M$ (@cor:pc-crt-many). Last, $M/m_i$ is coprime to $m_i$, so by Bézout there is $t_i$ with $t_i (M/m_i) \equiv 1 \pmod{m_i}$ (@thm:bezout). Put $e_i = t_i M/m_i$.
:::

For Sunzi, $M = 105$ and $M/m_i = 35, 21, 15$. The factors are $t_1 = 2$, since $2 \cdot 35 = 70 \equiv 1 \pmod 3$, and $t_2 = t_3 = 1$, since $21 \equiv 1 \pmod 5$ and $15 \equiv 1 \pmod 7$. This is the general form of the [[chinese-remainder-theorem|Chinese remainder theorem]] of F1 (@thm:chinese-remainder), where @ex:pc-sunzi solves the same problem by another route.

## Qin Jiushao and finding one

The step that the rule hides is the factor $t_i$. In @prop:cnin-sunzi-rule it comes from Bézout, and in the numbers of Sunzi it is small enough to guess. Qin Jiushao (Mikami's Ch'in Chiu-shao) wrote the *Shushu jiuzhang* (his *Su-shu Chiu-chang*) in 1247 (p. 63). In his preface Qin says that his method for such problems was not in the Nine Chapters. It grew in the hands of calendar makers or astronomers (p. 65).

Mikami runs Qin's method on the problem of Sunzi (pp. 65-67). The moduli 3, 5 and 7 give the products 35, 21 and 15 of the other two. Modulo their own moduli these leave 2, 1 and 1. Where the remainder is 1, the product is used as it is. Where it is not, a multiplier is found by the *dayan qiuyi shu* (Mikami's *t'ai-yen chiu-i-shu*). Mikami renders the name as "the great extension method of finding unity" (p. 66). For 35 it finds $t = 2$ by divisions of 3 by 2 and of 2 by 1, and so gives 70. Mikami warns that "The above is not Ch'in's own description" (p. 67), so the steps are his account of the method. In modern terms, the search for $t$ with $tG \equiv 1 \pmod m$ is the extended algorithm of Euclid (@alg:extended-euclid) on $G$ and $m$. @sec:cnin-kuttaka meets the same algorithm in India.

Qin also allows moduli with a common factor. Mikami reports the rule that such a factor is removed from all but one of the moduli, so that every two become coprime (p. 66).

*What the restatement loses.* @prop:cnin-sunzi-rule gives all solutions, but Sunzi gives one number and stops. The proposition proves that the numbers 70, 21 and 15 work, but the text gives them as facts and leaves their origin to the reader. In the proposition, $k$ moduli are as easy as three, but the text has one problem with fixed numbers. Last, the context is lost. Qin ties the general method to the makers of calendars (p. 65), and a problem about "things" hides that use.

::: check chk:cnin-remainders

1. Check that $23$ leaves remainders 2, 3 and 2 on division by 3, 5 and 7, and find the next solution after 23.
2. Find the numbers $e_1$, $e_2$, $e_3$ of @prop:cnin-sunzi-rule for the moduli 4, 5 and 9.
3. Why must the moduli in @prop:cnin-sunzi-rule be pairwise coprime? Give two moduli for which a number with remainder 1 on one and 0 on the other does not exist.

:::
