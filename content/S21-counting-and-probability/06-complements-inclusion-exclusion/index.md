---
title: "Count what you do not want: complements and inclusion-exclusion"
---

Five friends, Ana, Ben, Chi, Dan and Eva, play Secret Santa. Each friend writes a name on a card, the five cards go into a hat, and each friend draws one card. Each friend then buys a small present for the person on the card. The draw fails when a friend draws a card with their own name. There are $5! = 120$ ways to draw the cards. How many of them do not fail?

::: figure fig:inx-opening {fig=s21-inx-opening width=0.9}
One draw of Secret Santa. An arrow goes from each friend to the name on the card. In this draw no friend has their own name, so the draw does not fail.
:::

A direct count is hard. We want the draws where Ana does not have Ana, and Ben does not have Ben, and so on for all five friends. Each "not" removes some draws, but the removed draws overlap. A draw can fail for Ana and for Ben at the same time. This chapter gives two tools for such counts. The first tool counts the cases that we do not want and subtracts them from all cases. The second tool, the inclusion-exclusion principle, counts a union of sets that overlap, with no case counted twice. At the end of the chapter, the two tools together give the answer: 44 of the 120 draws do not fail.

::: note {for=teachers}
@sec:inx-complement counts the complement of a set and takes it away from the whole. It also shows the usual mistake of the double count with hands of cards, and two cures for it. @sec:inx-two draws Venn diagrams and proves the rule for the union of two sets. @sec:inx-three proves the rule for three sets by counting how often each element is counted, and then states and proves the inclusion-exclusion principle for any number of sets. @sec:inx-derange uses the principle to count the derangements, the draws of Secret Santa that do not fail. The usual mistake of the chapter is to count a case twice. Ask students to name one object that their method gives in two ways. If they find one, the method counts too much.
:::

## Goals

After this chapter you can:

1. count the objects that you want as all the objects minus the objects that you do not want;
2. find an object that a method counts twice, and correct the method;
3. draw a Venn diagram of two or three sets and fill in the number of elements of each region;
4. count a union of two or three sets with the inclusion-exclusion principle;
5. count the derangements of $n$ objects, and the arrangements with a given number of objects in their own places.

## What you need

From Chapter 1 you need the [[multiplication-principle]] and the [[addition-principle]], and the [[school-subset|subsets]] of a set. From Chapter 2 you need the [[n-factorial>|factorial]] $n!$, and from Chapter 3 the [[binomial-coefficient-school>|binomial coefficients]] $\binom{n}{k}$. One proof in @sec:inx-three uses the [[binomial-theorem-school|binomial theorem]] of Chapter 5. From S13, Chapter 7, you need the [[complementary-event|complement]] of an event, "not A", with the probability $1 - P(A)$. This chapter uses the same idea for counts.
