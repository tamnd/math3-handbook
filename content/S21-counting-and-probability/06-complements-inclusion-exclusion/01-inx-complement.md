---
title: "All minus the ones you do not want"
---

A phone is locked with a code of 4 digits, from 0000 to 9999. How many codes contain at least one digit 7? A direct count splits into many cases: the codes with one 7, with two 7s, with three 7s and with four 7s, and each case has the 7s in different places. The other way round is short. A code with no 7 has 9 choices for each digit, so by the [[multiplication-principle]] there are $9^4 = 6561$ such codes. All codes number $10^4 = 10\,000$. Each code either has a 7 or has no 7, so the codes with at least one 7 number
$$ 10\,000 - 6561 = 3439. $$

## The complement of a set

We write $|A|$ for the number of elements of a finite set $A$. For example, if $A = \{2, 4, 6, 8\}$, then $|A| = 4$. In a counting problem, all the objects of the problem make one finite set $U$, such as the set of all codes. The objects that we want make a subset $A$ of $U$. The objects of $U$ that are not in $A$ make the complement of $A$, and we write it as $A^c$. @fig:inx-complement shows a set and its complement.

::: figure fig:inx-complement {fig=s21-inx-complement width=0.8}
The rectangle is the set $U$ of all 10 000 codes. The shaded disc is the set $A$ of the codes with at least one 7. The rest of the rectangle is the complement $A^c$, the 6561 codes with no 7.
:::

::: proposition prop:inx-complement (The count of a complement)
Let $A$ be a subset of a finite set $U$. Then
$$ |A| = |U| - |A^c|. $$
:::

::: proof
Each element of $U$ is either in $A$ or in $A^c$, and no element is in both. So by the [[addition-principle]], $|U| = |A| + |A^c|$. Subtract $|A^c|$ from both sides.
:::

::: definition def:inx-complementary (Complementary counting)
To count a set $A$ by counting its complement $A^c$ and computing $|U| - |A^c|$ is **complementary counting**.
:::

Complementary counting helps when the complement is easier to count than the set. Words such as "at least one", "not all" and "some" are a sign of this. The set "at least one 7" has many cases, but its complement "no 7" has only one case.

::: example ex:inx-repeat (A repeated digit)
How many numbers from 100 to 999 have at least one digit that repeats, such as 717 or 335?

There are $999 - 100 + 1 = 900$ such numbers. Count the complement, the numbers with three different digits. The first digit has 9 choices, from 1 to 9. The second digit has 9 choices: the 10 digits except the first one. The third digit has 8 choices. So $9 \cdot 9 \cdot 8 = 648$ numbers have three different digits, and $900 - 648 = 252$ numbers have a digit that repeats.
:::

::: example ex:inx-committee (A committee with a man)
A club has 6 women and 4 men. How many committees of 4 members have at least one man?

There are $\binom{10}{4} = 210$ committees in all. The committees with no man have 4 women, and there are $\binom{6}{4} = 15$ of them. So $210 - 15 = 195$ committees have at least one man.
:::

## Counting the same case twice

A hand is a set of 5 cards from a deck of 52 cards. How many hands contain at least one ace? Complementary counting gives the answer at once. There are $\binom{52}{5} = 2\,598\,960$ hands in all. A hand with no ace has its 5 cards among the 48 cards that are not aces, so there are $\binom{48}{5} = 1\,712\,304$ such hands. So
$$ \binom{52}{5} - \binom{48}{5} = 2\,598\,960 - 1\,712\,304 = 886\,656 $$
hands have at least one ace.

::: pitfall pit:inx-double (One ace first)
Lan counts the hands with at least one ace in another way. "First choose one ace, in 4 ways. Then choose the other 4 cards from the 51 cards that are left, in $\binom{51}{4} = 249\,900$ ways. So there are $4 \cdot 249\,900 = 999\,600$ hands." Her answer is too large. Look at the hand with the ace of spades, the ace of hearts, and the 2, 3 and 4 of clubs. Lan's method makes it twice: once with the ace of spades as the first ace, and once with the ace of hearts as the first ace. @fig:inx-aces shows the two ways. A hand with three aces comes three times, and a hand with four aces comes four times.
:::

::: figure fig:inx-aces {fig=s21-inx-aces width=0.9}
Lan's method makes the same hand in two ways. Above, the first ace is the ace of spades, and the ace of hearts is among the other 4 cards. Below, the first ace is the ace of hearts. The two choices give one hand.
:::

The pitfall shows the test for a method of counting: find one object that the method makes in two ways. If such an object exists, the method counts too much. There are two cures. The first cure is complementary counting, as above. The second cure is to sort the objects into groups, so that each object is in exactly one group, and to add the counts of the groups. For the aces, the groups are the hands with exactly 1, 2, 3 and 4 aces. A hand with exactly $k$ aces has $k$ aces from 4 and $5 - k$ other cards from 48, so the [[multiplication-principle]] gives $\binom{4}{k}\binom{48}{5-k}$ hands.

| Aces | Hands |
| --- | --- |
| 1 | $\binom{4}{1}\binom{48}{4} = 4 \cdot 194\,580 = 778\,320$ |
| 2 | $\binom{4}{2}\binom{48}{3} = 6 \cdot 17\,296 = 103\,776$ |
| 3 | $\binom{4}{3}\binom{48}{2} = 4 \cdot 1128 = 4512$ |
| 4 | $\binom{4}{4}\binom{48}{1} = 1 \cdot 48 = 48$ |
| Sum | $886\,656$ |

The two cures give the same number, as they must. Lan's count is too large by $999\,600 - 886\,656 = 112\,944$. @exr:inx-lan explains this difference.

::: check chk:inx-complement
1. How many codes of 4 digits, from 0000 to 9999, have at least one digit that is 0 or 1?
2. How many strings of 5 letters, from the 26 letters A to Z, have at least one vowel? The vowels are A, E, I, O and U.
3. A class has 12 girls and 10 boys. How many teams of 5 pupils have at least one girl?
4. Tom says: "To count the teams of 3 from 5 girls and 5 boys with at least one girl, first choose a girl in 5 ways, then 2 more pupils from 9 in 36 ways. So there are 180 teams." Find a team that Tom counts twice, and find the right answer.
:::
